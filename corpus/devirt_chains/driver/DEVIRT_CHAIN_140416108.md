# Devirtualized pseudocode — chain driver_140416108

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416108` |
| seed | `0xcba2b703275c8f7c` |
| insns_emulated | `3862` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1114 |
| raw mem_writes | 6598 |
| stmts after lifting | 2568 |
| constant-only writes before fold | 1203 |
| constant-only writes after fold  | 1203 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a80
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2934)
    t2 = concat(extract<63:8>(v3711), (extract<7:0>(v2934) ^ 0x1))
    t3 = zext<?>(v3755)
    t4 = zext<?>(v3758)
    t5 = (v3759 | v3696)
    t6 = (v3773 * v3766)
    t7 = (v3779 + v3775)
    t8 = (v3781 * v2053)
    t9 = (v3999 * v3709)
   t10 = (v4005 - v4001)
   t11 = (v4021 + v4001)
   t12 = (v4029 + v4070)
   t13 = (v4208 * v3709)
   t14 = (v4253 + v4261)
   t15 = (v4322 - v4332)
   t16 = (v4344 + v4336)
   t17 = (v4354 + v4332)
   t18 = (v4362 + v4372)
   t19 = (v4420 * v3709)
   t20 = (v4455 + v4463)
   t21 = (v4514 - v4522)
   t22 = (v4534 + v4526)
   t23 = (v4544 + v4522)
   t24 = (v4552 + v4560)
   t25 = (v4606 * v3709)
   t26 = (v4614 - v4608)
   t27 = (v4632 + v4608)
   t28 = (v4640 + v4650)
   t29 = (v4694 * v3709)
   t30 = (v4702 - v4696)
   t31 = (v4718 + v4696)
   t32 = (v4726 + v4734)
   t33 = (v4812 * v4700)
   t34 = (v4839 + v4847)
   t35 = (v4868 - v4630)
   t36 = (v4870 - v4861)
   t37 = (v4886 + v4878)
   t38 = (v4910 - v4920)
   t39 = (v4932 + v4924)
   t40 = (v4800 * v5115)
   t41 = (v5107 - v5117)
   t42 = (v5137 + v5117)
   t43 = (v5145 + v5129)
   t44 = (v5172 + v4920)
   t45 = (v5182 + v5099)
   t46 = (v5258 ^ v5254)
   t47 = (v5260 * v5254)
   t48 = (v5271 >> 0x3c)
   t49 = (v5280 >> 0x20)
   t50 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t51 = (v5289 ^ v5267)
   t52 = (v5307 ^ v5305)
   t53 = (v5309 * v5305)
   t54 = (v5320 >> 0x3c)
   t55 = (v5329 >> 0x20)
   t56 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t57 = (v5303 * v5254)
   t58 = (v5338 ^ v5316)
   t59 = (v5349 * v5305)
   t60 = (v5362 ^ v5360)
   t61 = (v5364 * v5360)
   t62 = (v5375 >> 0x3c)
   t63 = (v5384 >> 0x20)
   t64 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t65 = (v5393 ^ v5371)
   t66 = (v5400 * v5360)
   t67 = (v5407 ^ v5356)
   t68 = (v5418 ^ v5411)
   t69 = (v5429 ^ v5427)
   t70 = (v5431 * v5427)
   t71 = (v5442 >> 0x3c)
   t72 = (v5451 >> 0x20)
   t73 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t74 = (v5460 ^ v5438)
   t75 = (v5467 * v5427)
   t76 = (v5474 ^ v5356)
   t77 = (v5485 ^ v5478)
   t78 = (v5345 ^ v5356)
   t79 = (v5512 + v5494)
   t80 = (v5487 | v5420)
   t81 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t82 = (v5540 ^ v5538)
   t83 = (v5542 * v5538)
   t84 = (v5553 >> 0x3c)
   t85 = (v5562 >> 0x20)
   t86 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t87 = (v5571 ^ v5549)
   t88 = (v5578 * v5538)
   t89 = (v5585 ^ v5356)
   t90 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5610)
   t92 = (v5514 * v5611)
   t93 = (v5646 - v5629)
   t94 = (v5656 + v5629)
   t95 = (v5779 - v5771)
   t96 = (v5789 + v5781)
   t97 = concat(0x0, (0x1 & extract<7:0>(v2934)))
   t98 = zext<?>(v5903)
   t99 = (v5906 - v5863)
  t100 = (v5908 * v5904)
  t101 = (v5863 + v5916)
  t102 = (v5935 - v5933)
  t103 = (v5889 - v5863)
  t104 = (v5951 - v5916)
  t105 = (v5959 - v5947)
  t106 = (v5975 + v5967)
  t107 = (v5985 + v3806)
  t108 = (v5987 + v5916)
  t109 = (v5933 + v5947)
  t110 = (v5995 + v5947)
  t111 = -(v6025)
  t112 = (v6043 + v6051)
  t113 = (v6053 + 0x8d894)
  t114 = (v6041 + v6075)
  t115 = (v6181 - v6173)
  t116 = (v6239 * v6200)
  t117 = (v6173 + v6241)
  t118 = (v6245 - v6241)
  t119 = (v6183 - v6241)
  t120 = (v6253 + v6277)
  t121 = (v6289 - v6277)
  t122 = zext<?>(v6344)
  t123 = zext<?>(v6347)
  t124 = zext<?>(v6357)
  t125 = zext<?>(v6360)
  t126 = zext<?>(v6368)
  t127 = zext<?>(v6377)
  t128 = zext<?>(v6386)
  t129 = zext<?>(v6394)
  t130 = zext<?>(v6403)
  t131 = zext<?>(v6406)
  t132 = zext<?>(v6415)
  t133 = (v6423 >> 0x15)
  t134 = zext<?>(v6432)
  t135 = zext<?>(v6435)
  t136 = (v6443 >> 0x14)
  t137 = zext<?>(v6452)
  t138 = concat(0x0, (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6498)
  t140 = zext<?>(v6509)
  t141 = zext<?>(v6518)
  t142 = (v6519 << 0x15)
  t143 = (v6416 | v6529)
  t144 = zext<?>(v6543)
  t145 = (v5256 >> 0x2a)
  t146 = zext<?>(v6558)
  t147 = zext<?>(v6561)
  t148 = (v6569 >> 0x29)
  t149 = zext<?>(v6578)
  t150 = zext<?>(v6586)
  t151 = concat(0x0, (((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6628)
  t153 = zext<?>(v6636)
  t154 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6661)
  t156 = zext<?>(v6664)
  t157 = zext<?>(v6672)
  t158 = zext<?>(v6688)
  t159 = zext<?>(v6699)
  t160 = zext<?>(v6708)
  t161 = (v6709 << 0x2a)
  t162 = (v6536 & v6726)
  t163 = (v6728 | v6719)
  t164 = (v6742 >> 0x3f)
  t165 = zext<?>(v6751)
  t166 = (v6759 >> 0x3e)
  t167 = concat(extract<63:8>(v6761), (extract<7:0>(v6761) ^ extract<7:0>(v6751)))
  t168 = zext<?>(v6775)
  t169 = zext<?>(v6783)
  t170 = concat(0x1fff, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x1fff, ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751))))
  t172 = concat(0x0, (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))
  t174 = zext<?>(v6822)
  t175 = zext<?>(v6830)
  t176 = concat(extract<63:8>(v6761), ((v6844 == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v6761), (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0)))))
  t178 = concat(0x0, (((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, ((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))))
  t180 = concat(0x0, (((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751)))))
  t181 = zext<?>(v6880)
  t182 = (v6881 << 0x3f)
  t183 = ((extract<0:0>((v6735 >> 0x3f)) == 0) ? v6735 : (v6735 & (v6735 - 0x8000000000000000)))
  t184 = (v6891 | v6883)
  t185 = (v6900 - v6902)
  t186 = (v6918 - v6902)
  t187 = (v6920 - v6914)
  t188 = (v6936 * v6938)
  t189 = (v6914 + v6940)
  t190 = (v6928 - v6940)
  t191 = (v6960 + v6944)
  t192 = -(v6944)
  t193 = (v6962 + v6980)
  t194 = (v6952 - v6980)
  t195 = (v7037 | v6912)
  t196 = (v7057 | v7039)
  t197 = (v7061 * v7029)
  t198 = -(v7068)
  t199 = (v7029 - v7068)
  t200 = (v7082 + v7106)
  t201 = (v7118 - v7106)
  t202 = (v7153 * v6893)
  t203 = (v6893 - v6342)
  t204 = (v7155 - v6342)
  t205 = (v7171 - v7167)
  t206 = (v7191 + v6342)
  t207 = (v7199 * v7151)
  t208 = (v7203 - v7191)
  t209 = (v7207 * v5904)
  t210 = (v7201 + v7215)
  t211 = (v7215 + v7191)
  t212 = -(v7227)
  t213 = (v7243 + v7219)
  t214 = (v7291 & v7293)
  t215 = (v7281 & v7293)
  t216 = (v7309 >> 0x2a)
  t217 = zext<?>(v7329)
  t218 = zext<?>(v7345)
  t219 = zext<?>(v7369)
  t220 = (v7370 << 0x2a)
  t221 = -(v7385)
  t222 = (v7402 + v7385)
  t223 = zext<?>(v7416)
  t224 = zext<?>(v7424)
  t225 = (v7437 - v7406)
  t226 = (v7439 * v7059)
  t227 = zext<?>(v7473)
  t228 = (v7488 >> 0x18)
  t229 = zext<?>(v7515)
  t230 = zext<?>(v7518)
  t231 = concat(0x0, (((~(v7535) & ~(v7539)) == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((~(v7552) & ~(v7556)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7560)
  t234 = zext<?>(v7571)
  t235 = zext<?>(v7579)
  t236 = zext<?>(v7588)
  t237 = zext<?>(v7597)
  t238 = (v7589 << 0x18)
  t239 = (v7270 >> 0x30)
  t240 = zext<?>(v7635)
  t241 = concat(0x0, (((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7660)
  t243 = concat(0x0, ((v7681 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7685)
  t245 = zext<?>(v7693)
  t246 = concat(0x0, (((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7785)
  t248 = zext<?>(v7794)
  t249 = concat(0x0, ((v7815 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7819)
  t251 = zext<?>(v7827)
  t252 = zext<?>(v7835)
  t253 = zext<?>(v7844)
  t254 = zext<?>(v7853)
  t255 = zext<?>(v7862)
  t256 = (v7871 & v7612)
  t257 = (v7863 << 0x30)
  t258 = (v7873 - v7406)
  t259 = (v7887 + v7880)
  t260 = (v7406 + v7458)
  t261 = (v7895 - v7458)
  t262 = (v7913 - v7458)
  t263 = (v7903 + v7923)
  t264 = (v7915 - v7923)
  t265 = (v8041 * v8083)
  t266 = (v8075 - v8085)
  t267 = -(v8097)
  t268 = (v8089 + v8123)
  t269 = (v8105 - v8123)
  t270 = (v8143 + v8135)
  t271 = (v8226 - v8228)
  t272 = (v8222 - v8228)
  t273 = (v8242 - v8238)
  t274 = (v8258 + v8250)
  t275 = (v8218 * v8228)
  t276 = (v8280 - v8272)
  t277 = (v8284 * v8083)
  t278 = (v8292 + v8272)
  t279 = (v8228 + v8296)
  t280 = -(v8296)
  t281 = (v8320 + v8304)
  t282 = (v8343 | v8083)
  t283 = (v8345 | v8121)
  t284 = (v8361 - v8359)
  t285 = (v8371 + v8363)
  t286 = (v8393 - v8385)
  t287 = (v8395 * v8083)
  t288 = (v8403 + v8385)
  t289 = (v8415 - v8407)
  t290 = (v8425 + v8417)
  t291 = (v8449 * v8453)
  t292 = (v8459 + v8455)
  t293 = (v8455 - v8469)
  t294 = (v8481 + v8473)
  t295 = (v8483 * v6193)
  t296 = (v8473 - v8491)
  t297 = (v8503 + v8495)
  t298 = (v8495 - v8515)
  t299 = (v8519 + v8527)
  t300 = (v8529 + 0x65606)
  t301 = (v8543 - v8441)
  t302 = (v8559 + v8567)
  t303 = (v8588 * v8599)
  t304 = (v8648 - v8642)
  t305 = (v8664 * v6193)
  t306 = (v8642 + v8666)
  t307 = -(v8670)
  t308 = (v8656 - v8666)
  t309 = (v8678 + v8694)
  t310 = (v8698 - v8694)
  t311 = (v8441 + v3806)
  t312 = (v8753 + v8745)
  t313 = (v8451 * v8782)
  t314 = (v8784 + v3884)
  t315 = (v8788 + v8469)
  t316 = (v8796 + v8491)
  t317 = (v8804 + v8515)
  t318 = (v8836 + v8828)
  t319 = (v8838 + v6085)
  t320 = (v9022 * v9020)
  t321 = (v9028 >> 0x20)
  t322 = (v9037 >> 0x3c)
  t323 = (v9030 >> (zext<64>(extract<7:0>(v9039)) & 0x3f))
  t324 = (v9046 ^ v9024)
  t325 = (v9055 * v9020)
  t326 = (v9062 ^ v9016)
  t327 = (v9018 << 0x30)
  t328 = (v9073 | v8912)
  t329 = (v9087 * v9066)
  t330 = -(v9089)
  t331 = (v9105 * v9066)
  t332 = (v9111 ^ v9016)
  t333 = (v9113 ^ v9107)
  t334 = (v9127 * v9066)
  t335 = (v9133 - v9129)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2807)
  t421 = extract<55:48>(v2807)
  t422 = extract<47:40>(v2807)
  t423 = extract<39:32>(v2807)
  t424 = extract<31:24>(v2807)
  t425 = extract<23:16>(v2807)
  t426 = extract<15:8>(v2807)
  t427 = (extract<31:0>(v2807) >> 0x1f)
  t428 = extract<63:56>(v2935)
  t429 = extract<55:48>(v2935)
  t430 = extract<47:40>(v2935)
  t431 = extract<39:32>(v2935)
  t432 = extract<31:24>(v2934)
  t433 = extract<23:16>(v2934)
  t434 = extract<15:8>(v2934)
  t435 = (extract<7:0>(v2934) ^ 0x1)
  t436 = zext<?>(v3754)
  t437 = (v3755 & 0x1)
  t438 = extract<63:56>(v3791)
  t439 = extract<55:48>(v3791)
  t440 = extract<47:40>(v3791)
  t441 = extract<39:32>(v3791)
  t442 = extract<31:24>(v3791)
  t443 = extract<23:16>(v3791)
  t444 = extract<15:8>(v3791)
  t445 = extract<63:56>(v3819)
  t446 = extract<55:48>(v3819)
  t447 = extract<47:40>(v3819)
  t448 = extract<39:32>(v3819)
  t449 = extract<31:24>(v3819)
  t450 = extract<23:16>(v3819)
  t451 = extract<15:8>(v3819)
  t452 = extract<63:56>(v3832)
  t453 = extract<55:48>(v3832)
  t454 = extract<47:40>(v3832)
  t455 = extract<39:32>(v3832)
  t456 = extract<31:24>(v3832)
  t457 = extract<23:16>(v3832)
  t458 = extract<15:8>(v3832)
  t459 = extract<63:56>(v3858)
  t460 = extract<55:48>(v3858)
  t461 = extract<47:40>(v3858)
  t462 = extract<39:32>(v3858)
  t463 = extract<31:24>(v3858)
  t464 = extract<23:16>(v3858)
  t465 = extract<15:8>(v3858)
  t466 = extract<63:56>(v3871)
  t467 = extract<55:48>(v3871)
  t468 = extract<47:40>(v3871)
  t469 = extract<39:32>(v3871)
  t470 = extract<31:24>(v3871)
  t471 = extract<23:16>(v3871)
  t472 = extract<15:8>(v3871)
  t473 = extract<63:56>(v3886)
  t474 = extract<55:48>(v3886)
  t475 = extract<47:40>(v3886)
  t476 = extract<39:32>(v3886)
  t477 = extract<31:24>(v3886)
  t478 = extract<23:16>(v3886)
  t479 = extract<15:8>(v3886)
  t480 = extract<63:56>(v3899)
  t481 = extract<55:48>(v3899)
  t482 = extract<47:40>(v3899)
  t483 = extract<39:32>(v3899)
  t484 = extract<31:24>(v3899)
  t485 = extract<23:16>(v3899)
  t486 = extract<15:8>(v3899)
  t487 = extract<63:56>(v3912)
  t488 = extract<55:48>(v3912)
  t489 = extract<47:40>(v3912)
  t490 = extract<39:32>(v3912)
  t491 = extract<31:24>(v3912)
  t492 = extract<23:16>(v3912)
  t493 = extract<15:8>(v3912)
  t494 = extract<63:56>(v3925)
  t495 = extract<55:48>(v3925)
  t496 = extract<47:40>(v3925)
  t497 = extract<39:32>(v3925)
  t498 = extract<31:24>(v3925)
  t499 = extract<23:16>(v3925)
  t500 = extract<15:8>(v3925)
  t501 = extract<63:56>(v3938)
  t502 = extract<55:48>(v3938)
  t503 = extract<47:40>(v3938)
  t504 = extract<39:32>(v3938)
  t505 = extract<31:24>(v3938)
  t506 = extract<23:16>(v3938)
  t507 = extract<15:8>(v3938)
  t508 = extract<63:56>(v4748)
  t509 = extract<55:48>(v4748)
  t510 = extract<47:40>(v4748)
  t511 = extract<39:32>(v4748)
  t512 = extract<31:24>(v4748)
  t513 = extract<23:16>(v4748)
  t514 = extract<15:8>(v4748)
  t515 = extract<63:56>(v5153)
  t516 = extract<55:48>(v5153)
  t517 = extract<47:40>(v5153)
  t518 = extract<39:32>(v5153)
  t519 = extract<31:24>(v5153)
  t520 = extract<23:16>(v5153)
  t521 = extract<15:8>(v5153)
  t522 = extract<63:56>(v5190)
  t523 = extract<55:48>(v5190)
  t524 = extract<47:40>(v5190)
  t525 = extract<39:32>(v5190)
  t526 = extract<31:24>(v5190)
  t527 = extract<23:16>(v5190)
  t528 = extract<15:8>(v5190)
  t529 = extract<63:56>(v5494)
  t530 = extract<55:48>(v5494)
  t531 = extract<47:40>(v5494)
  t532 = extract<39:32>(v5494)
  t533 = extract<31:24>(v5494)
  t534 = extract<23:16>(v5494)
  t535 = extract<15:8>(v5494)
  t536 = (v5589 - v5596)
  t537 = (extract<31:0>(v5608) & extract<31:0>(v5536))
  t538 = extract<63:56>(v5611)
  t539 = extract<55:48>(v5611)
  t540 = extract<47:40>(v5611)
  t541 = extract<39:32>(v5611)
  t542 = extract<31:24>(v5610)
  t543 = extract<23:16>(v5610)
  t544 = extract<15:8>(v5610)
  t545 = (0x1 & extract<7:0>(v2934))
  t546 = zext<?>(v5902)
  t547 = extract<63:56>(v5904)
  t548 = extract<55:48>(v5904)
  t549 = extract<47:40>(v5904)
  t550 = extract<39:32>(v5904)
  t551 = extract<31:24>(v5903)
  t552 = extract<23:16>(v5903)
  t553 = extract<15:8>(v5903)
  t554 = extract<63:56>(v6085)
  t555 = extract<55:48>(v6085)
  t556 = extract<47:40>(v6085)
  t557 = extract<39:32>(v6085)
  t558 = extract<31:24>(v6085)
  t559 = extract<23:16>(v6085)
  t560 = extract<15:8>(v6085)
  t561 = extract<63:56>(v6193)
  t562 = extract<55:48>(v6193)
  t563 = extract<47:40>(v6193)
  t564 = extract<39:32>(v6193)
  t565 = extract<63:56>(v6321)
  t566 = extract<55:48>(v6321)
  t567 = extract<47:40>(v6321)
  t568 = extract<39:32>(v6321)
  t569 = extract<31:24>(v6321)
  t570 = extract<23:16>(v6321)
  t571 = extract<15:8>(v6321)
  t572 = extract<31:0>(v6342)
  t573 = (v6344 & 0x1fffff)
  t574 = (v6357 & 0x94fe1)
  t575 = (v6360 + v6360)
  t576 = (0x94fe1 + extract<31:0>(v6342))
  t577 = (v6377 & 0x1fffff)
  t578 = -(v6368)
  t579 = extract<31:0>((v5256 + v6395))
  t580 = (v6403 + 0x94fe1)
  t581 = (v6406 & 0x1fffff)
  t582 = extract<31:0>(v6425)
  t583 = (v6432 & 0x1fffff)
  t584 = (extract<31:0>(v6445) & 0x1e93ce)
  t585 = (v6415 - v6386)
  t586 = (v6386 - v6347)
  t587 = ((extract<31:0>(v6425) + 0xf49e7) + zext<?>(v6492))
  t588 = (v6498 - v6452)
  t589 = (v6509 - extract<31:0>(v6475))
  t590 = (v6518 & 0x1fffff)
  t591 = extract<31:0>(v6551)
  t592 = (v6558 & 0x1fffff)
  t593 = (extract<31:0>(v6571) & 0xcda12)
  t594 = (v6498 & 0x1fffff)
  t595 = (v6543 - v6586)
  t596 = (v6452 | extract<31:0>(v6475))
  t597 = -(v6628)
  t598 = (v6636 & 0x1fffff)
  t599 = extract<31:0>(v6659)
  t600 = (v6661 & extract<31:0>(v6475))
  t601 = (v6664 | extract<31:0>(v6609))
  t602 = (v6586 - v6435)
  t603 = ((extract<31:0>(v6551) + 0x166d09) + zext<?>(v6682))
  t604 = (v6688 - v6578)
  t605 = (v6699 - v6672)
  t606 = (extract<31:0>(v6744) ^ 0x29e2f43f)
  t607 = (v6708 & 0x1fffff)
  t608 = (v6688 & 0x1fffff)
  t609 = (v6561 - v6783)
  t610 = (v6672 | v6578)
  t611 = -(v6822)
  t612 = (v6830 & 0x1fffff)
  t613 = (v6775 - v6783)
  t614 = (((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751))))
  t615 = zext<?>(v6879)
  t616 = extract<63:56>(v7006)
  t617 = extract<55:48>(v7006)
  t618 = extract<47:40>(v7006)
  t619 = extract<39:32>(v7006)
  t620 = extract<31:24>(v7006)
  t621 = extract<23:16>(v7006)
  t622 = extract<15:8>(v7006)
  t623 = extract<63:56>(v7039)
  t624 = extract<55:48>(v7039)
  t625 = extract<47:40>(v7039)
  t626 = extract<39:32>(v7039)
  t627 = extract<31:24>(v7039)
  t628 = extract<23:16>(v7039)
  t629 = extract<15:8>(v7039)
  t630 = extract<63:56>(v7132)
  t631 = extract<55:48>(v7132)
  t632 = extract<47:40>(v7132)
  t633 = extract<39:32>(v7132)
  t634 = extract<31:24>(v7132)
  t635 = extract<23:16>(v7132)
  t636 = extract<15:8>(v7132)
  t637 = extract<63:56>(v7247)
  t638 = extract<55:48>(v7247)
  t639 = extract<47:40>(v7247)
  t640 = extract<39:32>(v7247)
  t641 = extract<31:24>(v7247)
  t642 = extract<23:16>(v7247)
  t643 = extract<15:8>(v7247)
  t644 = extract<31:0>(v7311)
  t645 = (v7302 - v7295)
  t646 = (extract<31:0>(v7311) + zext<?>(v7339))
  t647 = (v7345 - (v7329 + zext<?>(v7363)))
  t648 = extract<31:0>(v7270)
  t649 = extract<63:56>(v7439)
  t650 = extract<55:48>(v7439)
  t651 = extract<47:40>(v7439)
  t652 = extract<39:32>(v7439)
  t653 = extract<31:24>(v7439)
  t654 = extract<23:16>(v7439)
  t655 = extract<15:8>(v7439)
  t656 = (v7424 & 0xffffff)
  t657 = extract<31:0>(v7490)
  t658 = -(v7473)
  t659 = (v7515 + extract<31:0>(v7541))
  t660 = (v7560 & 0xffffff)
  t661 = (v7560 - v7518)
  t662 = (v7579 - extract<31:0>(v7558))
  t663 = (0xffffff & v7588)
  t664 = extract<31:0>(v7619)
  t665 = -(v7571)
  t666 = (extract<31:0>(v7490) + extract<31:0>(v7541))
  t667 = (v7660 & 0xffffff)
  t668 = (extract<31:0>(v7683) & extract<31:0>(v7541))
  t669 = (v7685 | extract<31:0>(v7658))
  t670 = (v7597 - v7571)
  t671 = extract<63:56>(v7718)
  t672 = extract<55:48>(v7718)
  t673 = extract<47:40>(v7718)
  t674 = extract<39:32>(v7718)
  t675 = extract<31:24>(v7718)
  t676 = extract<23:16>(v7718)
  t677 = extract<15:8>(v7718)
  t678 = extract<63:56>(v7731)
  t679 = extract<55:48>(v7731)
  t680 = extract<47:40>(v7731)
  t681 = extract<39:32>(v7731)
  t682 = extract<31:24>(v7731)
  t683 = extract<23:16>(v7731)
  t684 = extract<15:8>(v7731)
  t685 = extract<63:56>(v7744)
  t686 = extract<55:48>(v7744)
  t687 = extract<47:40>(v7744)
  t688 = extract<39:32>(v7744)
  t689 = extract<31:24>(v7744)
  t690 = extract<23:16>(v7744)
  t691 = extract<15:8>(v7744)
  t692 = extract<63:56>(v7757)
  t693 = extract<55:48>(v7757)
  t694 = extract<47:40>(v7757)
  t695 = extract<39:32>(v7757)
  t696 = extract<31:24>(v7757)
  t697 = extract<23:16>(v7757)
  t698 = extract<15:8>(v7757)
  t699 = extract<63:56>(v7772)
  t700 = extract<55:48>(v7772)
  t701 = extract<47:40>(v7772)
  t702 = extract<39:32>(v7772)
  t703 = extract<31:24>(v7772)
  t704 = extract<23:16>(v7772)
  t705 = extract<15:8>(v7772)
  t706 = (v7518 + extract<31:0>(v7558))
  t707 = -(v7785)
  t708 = (v7794 & 0xffffff)
  t709 = (extract<31:0>(v7817) & extract<31:0>(v7558))
  t710 = (v7819 | extract<31:0>(v7770))
  t711 = (v7827 + v7635)
  t712 = (v7844 + v7693)
  t713 = (v7853 - v7835)
  t714 = extract<63:56>(v7947)
  t715 = extract<55:48>(v7947)
  t716 = extract<47:40>(v7947)
  t717 = extract<39:32>(v7947)
  t718 = extract<31:24>(v7947)
  t719 = extract<23:16>(v7947)
  t720 = extract<15:8>(v7947)
  t721 = extract<63:56>(v8157)
  t722 = extract<55:48>(v8157)
  t723 = extract<47:40>(v8157)
  t724 = extract<39:32>(v8157)
  t725 = extract<31:24>(v8157)
  t726 = extract<23:16>(v8157)
  t727 = extract<15:8>(v8157)
  t728 = extract<63:56>(v8176)
  t729 = extract<55:48>(v8176)
  t730 = extract<47:40>(v8176)
  t731 = extract<39:32>(v8176)
  t732 = extract<31:24>(v8176)
  t733 = extract<23:16>(v8176)
  t734 = extract<15:8>(v8176)
  t735 = extract<63:56>(v8324)
  t736 = extract<55:48>(v8324)
  t737 = extract<47:40>(v8324)
  t738 = extract<39:32>(v8324)
  t739 = extract<31:24>(v8324)
  t740 = extract<23:16>(v8324)
  t741 = extract<15:8>(v8324)
  t742 = extract<63:56>(v8611)
  t743 = extract<55:48>(v8611)
  t744 = extract<47:40>(v8611)
  t745 = extract<39:32>(v8611)
  t746 = extract<31:24>(v8611)
  t747 = extract<23:16>(v8611)
  t748 = extract<15:8>(v8611)
  t749 = extract<63:56>(v8726)
  t750 = extract<55:48>(v8726)
  t751 = extract<47:40>(v8726)
  t752 = extract<39:32>(v8726)
  t753 = extract<31:24>(v8726)
  t754 = extract<23:16>(v8726)
  t755 = extract<15:8>(v8726)
  t756 = extract<63:56>(v8763)
  t757 = extract<55:48>(v8763)
  t758 = extract<47:40>(v8763)
  t759 = extract<39:32>(v8763)
  t760 = extract<31:24>(v8763)
  t761 = extract<23:16>(v8763)
  t762 = extract<15:8>(v8763)
  t763 = extract<63:56>(v8894)
  t764 = extract<55:48>(v8894)
  t765 = extract<47:40>(v8894)
  t766 = extract<39:32>(v8894)
  t767 = extract<31:24>(v8894)
  t768 = extract<23:16>(v8894)
  t769 = extract<15:8>(v8894)
  t770 = extract<63:56>(v8902)
  t771 = extract<55:48>(v8902)
  t772 = extract<47:40>(v8902)
  t773 = extract<39:32>(v8902)
  t774 = extract<31:24>(v8902)
  t775 = extract<23:16>(v8902)
  t776 = extract<15:8>(v8902)
  t777 = extract<63:56>(v8934)
  t778 = extract<55:48>(v8934)
  t779 = extract<47:40>(v8934)
  t780 = extract<39:32>(v8934)
  t781 = extract<31:24>(v8934)
  t782 = extract<23:16>(v8934)
  t783 = extract<15:8>(v8934)
  t784 = extract<63:56>(v8932)
  t785 = extract<55:48>(v8932)
  t786 = extract<47:40>(v8932)
  t787 = extract<39:32>(v8932)
  t788 = extract<31:24>(v8932)
  t789 = extract<23:16>(v8932)
  t790 = extract<15:8>(v8932)
  t791 = extract<7:0>(v9080)
  t792 = (0x2 * extract<7:0>(v9080))
  t793 = (0x3 * extract<7:0>(v9080))
  t794 = (0x4 * extract<7:0>(v9080))
  t795 = (0x5 * extract<7:0>(v9080))
  t796 = (0x6 * extract<7:0>(v9080))
  t797 = (0x7 * extract<7:0>(v9080))
  t798 = (0x8 * extract<7:0>(v9080))
  t799 = (0x9 * extract<7:0>(v9080))
  t800 = (0xa * extract<7:0>(v9080))
  t801 = (0xb * extract<7:0>(v9080))
  t802 = (0xc * extract<7:0>(v9080))
  t803 = (0xd * extract<7:0>(v9080))
  t804 = (0xe * extract<7:0>(v9080))
  t805 = (0xf * extract<7:0>(v9080))
  t806 = (0x10 * extract<7:0>(v9080))
  t807 = (0x11 * extract<7:0>(v9080))
  t808 = (0x12 * extract<7:0>(v9080))
  t809 = (0x13 * extract<7:0>(v9080))
  t810 = (0x14 * extract<7:0>(v9080))
  t811 = (0x15 * extract<7:0>(v9080))
  t812 = (0x16 * extract<7:0>(v9080))
  t813 = (0x17 * extract<7:0>(v9080))
  t814 = (0x18 * extract<7:0>(v9080))
  t815 = (0x19 * extract<7:0>(v9080))
  t816 = (0x1a * extract<7:0>(v9080))
  t817 = (0x1b * extract<7:0>(v9080))
  t818 = (0x1c * extract<7:0>(v9080))
  t819 = (0x1d * extract<7:0>(v9080))
  t820 = (0x1e * extract<7:0>(v9080))
  t821 = (0x1f * extract<7:0>(v9080))
  t822 = (0x20 * extract<7:0>(v9080))
  t823 = (0x21 * extract<7:0>(v9080))
  t824 = (0x22 * extract<7:0>(v9080))
  t825 = (0x23 * extract<7:0>(v9080))
  t826 = (0x24 * extract<7:0>(v9080))
  t827 = (0x25 * extract<7:0>(v9080))
  t828 = (0x26 * extract<7:0>(v9080))
  t829 = (0x27 * extract<7:0>(v9080))
  t830 = (0x28 * extract<7:0>(v9080))
  t831 = (0x29 * extract<7:0>(v9080))
  t832 = (0x2a * extract<7:0>(v9080))
  t833 = (0x2b * extract<7:0>(v9080))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414edd92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c4d096: mov rbp, rsp
    rbp = v2770;

    // 0x141c4d0a0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c4d0ac: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141c4d0b4: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c4d0c3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141c4d11e: imul rcx, rsi
    rcx = v2906;

    // 0x141c4d128: shr edx, 0x1f
    rdx = t1;

    // 0x141c4d141: mov r15, rcx
    r15 = v2970;

    // 0x141c4d14e: mov rsi, r14
    rsi = v2805;

    // 0x141c4d151: xor rsi, rdx
    rsi = v2974;

    // 0x141c4d158: mov rcx, rsi
    rcx = v2985;

    // 0x141c4d15f: mov rax, rsi
    rax = v2985;

    // 0x141c4d176: mov r11, r14
    r11 = v2805;

    // 0x141c4d179: xor r11, rsi
    r11 = v3021;

    // 0x141c4d180: mov rcx, r11
    rcx = v3032;

    // 0x141c4d187: mov rdi, r11
    rdi = v3032;

    // 0x141c4d1a9: mov rsi, r14
    rsi = v2805;

    // 0x141c4d1ac: xor rsi, rdx
    rsi = v3083;

    // 0x141c4d1b3: mov rcx, rsi
    rcx = v3094;

    // 0x141c4d1ba: mov r11, rsi
    r11 = v3094;

    // 0x141c4d201: mov rdx, r14
    rdx = v2805;

    // 0x141c4d204: xor rdx, rax
    rdx = v3192;

    // 0x141c4d20b: mov rcx, rdx
    rcx = v3203;

    // 0x141c4d212: mov rsi, rdx
    rsi = v3203;

    // 0x141c4d251: mov r11, r14
    r11 = v2805;

    // 0x141c4d254: xor r11, rsi
    r11 = v3299;

    // 0x141c4d25b: mov rcx, r11
    rcx = v3310;

    // 0x141c4d262: mov rax, r11
    rax = v3310;

    // 0x141c4d27d: mov r12, r14
    r12 = v2805;

    // 0x141c4d280: xor r12, rdx
    r12 = v3339;

    // 0x141c4d287: mov rcx, r12
    rcx = v3361;

    // 0x141c4d28e: mov r13, r12
    r13 = v3361;

    // 0x141c4d2c0: mov rdx, r14
    rdx = v2805;

    // 0x141c4d2ca: xor r14, rsi
    r14 = v3428;

    // 0x141c4d2d1: mov rcx, r14
    rcx = v3450;

    // 0x141c4d2d8: mov r12, r14
    r12 = v3450;

    // 0x141c4d314: mov r12, rdx
    r12 = v3430;

    // 0x141c4d317: xor r12, r14
    r12 = v3535;

    // 0x141c4d31e: mov rcx, r12
    rcx = v3546;

    // 0x141c4d325: mov r13, r12
    r13 = v3546;

    // 0x141c4d364: mov r13, r15
    r13 = v2972;

    // 0x141c4d36f: or rax, rdx
    rax = v3645;

    // 0x141c4d383: or rax, rcx
    rax = v3658;

    // 0x141c4d386: mov rsi, rax
    rsi = v3689;

    // 0x141c4d390: mov r15, qword ptr [rbp - 0x28]
    r15 = v2935;

    // 0x141c4d394: mov ecx, r15d
    rcx = t1;

    // 0x141c4d397: xor cl, 1
    rcx = t2;

    // 0x141c4d39e: or cl, r8b
    rcx = t2;

    // 0x141c4d3b1: movzx ecx, cl
    rcx = t3;

    // 0x141c4d3b4: and ecx, eax
    rcx = t4;

    // 0x141c4d3b6: or rcx, rsi
    rcx = t5;

    // 0x141c4d3c3: imul rax, rcx
    rax = t6;

    // 0x141c4d3d1: add rcx, rax
    rcx = t7;

    // 0x141c4d3d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x141c4d3db: imul rcx, qword ptr [rdi + 0xf8]
    rcx = t8;

    // 0x141c4d3ea: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x141c4d3f4: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x141c4d3ff: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x141c4d415: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x141c4d41d: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x141c4d428: mov r12, qword ptr [rdi + 0xc0]
    r12 = v2390;

    // 0x141c4d42f: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x141c4d43d: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x141c4d44b: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x141c4d459: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x141c4d467: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x141c4d49e: mov rax, r9
    rax = v3975;

    // 0x141c4d4a1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x141c4d4b9: imul r14, r15
    r14 = t9;

    // 0x141c4d4c1: sub r11, r14
    r11 = t10;

    // 0x141c4d4c7: add rcx, r14
    rcx = t11;

    // 0x141c4d4dc: imul r11, rdx
    r11 = v4013;

    // 0x141c4d4e0: add rcx, r11
    rcx = t12;

    // 0x141c4d505: mov r8, rax
    r8 = v3981;

    // 0x141c4d518: mov r8, rbx
    r8 = v3979;

    // 0x141c4d535: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3245;

    // 0x141c4d53d: add rcx, r11
    rcx = v4148;

    // 0x141c4d540: imul rcx, r13
    rcx = v4162;

    // 0x141c4d55c: mov rcx, rax
    rcx = v3981;

    // 0x141c4d57c: mov rcx, rbx
    rcx = v3979;

    // 0x141c4d595: imul r14, r15
    r14 = t13;

    // 0x141c4d599: add r8, r14
    r8 = t14;

    // 0x141c4d5ac: mov r14, r9
    r14 = v4282;

    // 0x141c4d5c6: add r11, r13
    r11 = v4314;

    // 0x141c4d5c9: mov r13, qword ptr [rbp - 0x30]
    r13 = v2862;

    // 0x141c4d5cd: imul r8, r13
    r8 = v4265;

    // 0x141c4d5d1: sub r11, r8
    r11 = t15;

    // 0x141c4d5de: add r14, r11
    r14 = t16;

    // 0x141c4d5e4: add rdi, r8
    rdi = t17;

    // 0x141c4d5e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3643;

    // 0x141c4d5eb: imul r14, rsi
    r14 = v4346;

    // 0x141c4d5ef: add rdi, r14
    rdi = t18;

    // 0x141c4d614: mov rdi, rax
    rdi = v3981;

    // 0x141c4d647: imul r11, r15
    r11 = t19;

    // 0x141c4d64b: add rdi, r11
    rdi = t20;

    // 0x141c4d672: add r8, r11
    r8 = v4506;

    // 0x141c4d675: imul rdi, r13
    rdi = v4467;

    // 0x141c4d679: sub r8, rdi
    r8 = t21;

    // 0x141c4d686: add r9, r8
    r9 = t22;

    // 0x141c4d68c: add rcx, rdi
    rcx = t23;

    // 0x141c4d68f: imul r9, rsi
    r9 = v4536;

    // 0x141c4d693: add rcx, r9
    rcx = t24;

    // 0x141c4d6c9: imul r8, r15
    r8 = t25;

    // 0x141c4d6cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v2877;

    // 0x141c4d6d4: sub rdi, r8
    rdi = t26;

    // 0x141c4d6d7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x141c4d6de: add rcx, r8
    rcx = t27;

    // 0x141c4d6e1: mov r14, qword ptr [rbp - 0x18]
    r14 = v4057;

    // 0x141c4d6e5: imul rdi, r14
    rdi = v4622;

    // 0x141c4d6e9: add rcx, rdi
    rcx = t28;

    // 0x141c4d718: imul r8, r15
    r8 = t29;

    // 0x141c4d71c: mov rsi, r15
    rsi = v3709;

    // 0x141c4d722: sub rdi, r8
    rdi = t30;

    // 0x141c4d728: add rcx, r8
    rcx = t31;

    // 0x141c4d72b: imul rdi, r14
    rdi = v4710;

    // 0x141c4d72f: add rcx, rdi
    rcx = t32;

    // 0x141c4d73c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3899;

    // 0x141c4d7a3: imul r14, rsi
    r14 = t33;

    // 0x141c4d7a7: add rdx, r14
    rdx = t34;

    // 0x141c4d7b7: mov rax, qword ptr [rbp - 0x70]
    rax = v3871;

    // 0x141c4d7bb: sub rax, rbx
    rax = t35;

    // 0x141c4d7be: sub rax, r11
    rax = t36;

    // 0x141c4d7cb: add r14, rax
    r14 = t37;

    // 0x141c4d7ce: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3245;

    // 0x141c4d7d9: add r11, r14
    r11 = v4902;

    // 0x141c4d7dc: mov r8, r13
    r8 = v4330;

    // 0x141c4d7df: imul rdx, r13
    rdx = v4851;

    // 0x141c4d7e3: sub r11, rdx
    r11 = t38;

    // 0x141c4d7f0: add rsi, r11
    rsi = t39;

    // 0x141c4d860: add r13, rcx
    r13 = v5059;

    // 0x141c4d863: imul r11, r8
    r11 = v4981;

    // 0x141c4d877: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3643;

    // 0x141c4d87b: imul rsi, rcx
    rsi = v4934;

    // 0x141c4d87f: imul rax, rcx
    rax = v5089;

    // 0x141c4d887: mov r13, qword ptr [rbp - 0x28]
    r13 = v2935;

    // 0x141c4d88b: imul r15, r13
    r15 = t40;

    // 0x141c4d88f: sub rdi, r15
    rdi = t41;

    // 0x141c4d892: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5121;

    // 0x141c4d897: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x141c4d89b: mov rbx, qword ptr [rbp - 8]
    rbx = v4763;

    // 0x141c4d8a2: add rbx, r15
    rbx = t42;

    // 0x141c4d8a5: add rbx, rdi
    rbx = t43;

    // 0x141c4d8af: mov rbx, rcx
    rbx = v5133;

    // 0x141c4d8b2: add r9, rdx
    r9 = t44;

    // 0x141c4d8b5: add r9, rsi
    r9 = t45;

    // 0x141c4d8e6: mov r12, qword ptr [rbp - 0x78]
    r12 = v3858;

    // 0x141c4d8ea: mov rax, r12
    rax = v5256;

    // 0x141c4d8ed: xor rax, rsi
    rax = t46;

    // 0x141c4d8f0: imul rax, rsi
    rax = t47;

    // 0x141c4d8f4: mov rcx, rax
    rcx = v5267;

    // 0x141c4d8f7: shr rcx, 0x3c
    rcx = t48;

    // 0x141c4d8fb: mov rdx, rax
    rdx = v5267;

    // 0x141c4d8fe: shr rdx, 0x20
    rdx = t49;

    // 0x141c4d902: shr rdx, cl
    rdx = t50;

    // 0x141c4d905: xor rdx, rax
    rdx = t51;

    // 0x141c4d908: mov r8, rdx
    r8 = v5296;

    // 0x141c4d915: mov rdi, r12
    rdi = v5256;

    // 0x141c4d918: xor rdi, rdx
    rdi = t52;

    // 0x141c4d91b: imul rdi, rdx
    rdi = t53;

    // 0x141c4d91f: mov rcx, rdi
    rcx = v5316;

    // 0x141c4d922: shr rcx, 0x3c
    rcx = t54;

    // 0x141c4d926: mov rax, rdi
    rax = v5316;

    // 0x141c4d929: shr rax, 0x20
    rax = t55;

    // 0x141c4d92d: shr rax, cl
    rax = t56;

    // 0x141c4d930: imul r8, rsi
    r8 = t57;

    // 0x141c4d934: xor rax, rdi
    rax = t58;

    // 0x141c4d937: imul rax, rdx
    rax = t59;

    // 0x141c4d945: mov rsi, r12
    rsi = v5256;

    // 0x141c4d948: xor rsi, rdx
    rsi = t60;

    // 0x141c4d94b: imul rsi, rdx
    rsi = t61;

    // 0x141c4d94f: mov rcx, rsi
    rcx = v5371;

    // 0x141c4d952: shr rcx, 0x3c
    rcx = t62;

    // 0x141c4d956: mov rdi, rsi
    rdi = v5371;

    // 0x141c4d959: shr rdi, 0x20
    rdi = t63;

    // 0x141c4d95d: shr rdi, cl
    rdi = t64;

    // 0x141c4d960: xor rdi, rsi
    rdi = t65;

    // 0x141c4d963: imul rdi, rdx
    rdi = t66;

    // 0x141c4d967: xor rdi, rax
    rdi = t67;

    // 0x141c4d974: xor r10, rdi
    r10 = t68;

    // 0x141c4d981: mov rsi, r12
    rsi = v5256;

    // 0x141c4d984: xor rsi, rdx
    rsi = t69;

    // 0x141c4d987: imul rsi, rdx
    rsi = t70;

    // 0x141c4d98b: mov rcx, rsi
    rcx = v5438;

    // 0x141c4d98e: shr rcx, 0x3c
    rcx = t71;

    // 0x141c4d992: mov rdi, rsi
    rdi = v5438;

    // 0x141c4d995: shr rdi, 0x20
    rdi = t72;

    // 0x141c4d999: shr rdi, cl
    rdi = t73;

    // 0x141c4d99c: xor rdi, rsi
    rdi = t74;

    // 0x141c4d99f: imul rdi, rdx
    rdi = t75;

    // 0x141c4d9a3: xor rdi, rax
    rdi = t76;

    // 0x141c4d9b0: xor rcx, rdi
    rcx = t77;

    // 0x141c4d9b3: xor r8, rax
    r8 = t78;

    // 0x141c4d9c4: add rsi, r8
    rsi = t79;

    // 0x141c4d9c9: or rcx, r10
    rcx = t80;

    // 0x141c4d9cc: sete dil
    rdi = t81;

    // 0x141c4d9da: mov r8, r12
    r8 = v5256;

    // 0x141c4d9dd: xor r8, rdx
    r8 = t82;

    // 0x141c4d9e0: imul r8, rdx
    r8 = t83;

    // 0x141c4d9e4: mov rcx, r8
    rcx = v5549;

    // 0x141c4d9e7: shr rcx, 0x3c
    rcx = t84;

    // 0x141c4d9eb: mov r10, r8
    r10 = v5549;

    // 0x141c4d9ee: shr r10, 0x20
    r10 = t85;

    // 0x141c4d9f2: shr r10, cl
    r10 = t86;

    // 0x141c4d9f5: xor r10, r8
    r10 = t87;

    // 0x141c4d9f8: imul r10, rdx
    r10 = t88;

    // 0x141c4d9fc: xor r10, rax
    r10 = t89;

    // 0x141c4da11: sete al
    rax = t90;

    // 0x141c4da14: and eax, edi
    rax = t91;

    // 0x141c4da1a: imul rsi, rax
    rsi = t92;

    // 0x141c4da1e: mov r15, qword ptr [rbp - 0x80]
    r15 = v2820;

    // 0x141c4da25: mov r11, qword ptr [rbp - 0x30]
    r11 = v2862;

    // 0x141c4da36: sub rax, rsi
    rax = t93;

    // 0x141c4da39: imul rax, r9
    rax = v5648;

    // 0x141c4da41: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3174;

    // 0x141c4da5c: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x141c4da63: mov r8, r10
    r8 = v5691;

    // 0x141c4da66: xor r8, rdi
    r8 = v5689;

    // 0x141c4da6d: mov rcx, r8
    rcx = v5702;

    // 0x141c4da74: mov r14, r8
    r14 = v5702;

    // 0x141c4da81: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3286;

    // 0x141c4da96: add rax, rsi
    rax = t94;

    // 0x141c4da99: mov rcx, r14
    rcx = v5753;

    // 0x141c4da9c: sub rcx, rax
    rcx = t95;

    // 0x141c4daa9: add r8, rcx
    r8 = t96;

    // 0x141c4daac: and r11b, r13b
    r11 = t97;

    // 0x141c4dab3: mov r14, rdx
    r14 = v5735;

    // 0x141c4dac4: mov rsi, r10
    rsi = v5691;

    // 0x141c4dac7: xor rsi, rdx
    rsi = v5823;

    // 0x141c4dace: mov rcx, rsi
    rcx = v5834;

    // 0x141c4dad5: mov rdi, rsi
    rdi = v5834;

    // 0x141c4dadf: add r8, rax
    r8 = v5771;

    // 0x141c4daed: mov rsi, rdi
    rsi = v5882;

    // 0x141c4daf4: movzx eax, r11b
    rax = t98;

    // 0x141c4db02: sub rcx, r8
    rcx = t99;

    // 0x141c4db05: imul rcx, rax
    rcx = t100;

    // 0x141c4db09: mov r10, rax
    r10 = v5904;

    // 0x141c4db10: lea rax, [r8 + rcx]
    rax = t101;

    // 0x141c4db1e: sub rdx, rax
    rdx = t102;

    // 0x141c4db21: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4db25: imul rdx, r13
    rdx = v5937;

    // 0x141c4db29: sub rsi, r8
    rsi = t103;

    // 0x141c4db2c: sub rsi, rcx
    rsi = t104;

    // 0x141c4db2f: sub rsi, rdx
    rsi = t105;

    // 0x141c4db3c: add rdi, rsi
    rdi = t106;

    // 0x141c4db3f: mov rsi, r8
    rsi = v5863;

    // 0x141c4db42: add rsi, qword ptr [rbp - 0xe8]
    rsi = t107;

    // 0x141c4db49: add rsi, rcx
    rsi = t108;

    // 0x141c4db4c: add rax, rdx
    rax = t109;

    // 0x141c4db4f: add rsi, rdx
    rsi = t110;

    // 0x141c4db52: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3616;

    // 0x141c4db5d: add rax, rdi
    rax = v6003;

    // 0x141c4db60: add rsi, rdi
    rsi = v6011;

    // 0x141c4db63: mov rcx, rsi
    rcx = v6033;

    // 0x141c4db66: neg rax
    rax = t111;

    // 0x141c4db73: add rax, rdx
    rax = t112;

    // 0x141c4db76: add rax, 0x8d894
    rax = t113;

    // 0x141c4db7c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3676;

    // 0x141c4db91: add rcx, rdx
    rcx = t114;

    // 0x141c4db94: add rcx, rax
    rcx = v6077;

    // 0x141c4db9b: mov rax, r15
    rax = v5633;

    // 0x141c4dba6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4386;

    // 0x141c4dbad: mov rdx, rdi
    rdx = v6123;

    // 0x141c4dbc3: sub rcx, rdx
    rcx = v6143;

    // 0x141c4dbd3: imul rax, r9
    rax = v6161;

    // 0x141c4dbd7: add rax, rdx
    rax = v6169;

    // 0x141c4dbda: mov r11, qword ptr [rbp - 0x98]
    r11 = v3819;

    // 0x141c4dbe1: sub r11, rax
    r11 = t115;

    // 0x141c4dbe4: mov rcx, r14
    rcx = v5810;

    // 0x141c4dbe7: or rcx, r10
    rcx = v5920;

    // 0x141c4dbea: mov r9, rcx
    r9 = v6193;

    // 0x141c4dbfa: mov rdx, rdi
    rdx = v6123;

    // 0x141c4dc00: mov rcx, r11
    rcx = v6183;

    // 0x141c4dc03: imul rcx, r9
    rcx = t116;

    // 0x141c4dc0a: add rax, rcx
    rax = t117;

    // 0x141c4dc0d: sub rdx, rcx
    rdx = t118;

    // 0x141c4dc10: sub r11, rcx
    r11 = t119;

    // 0x141c4dc13: imul rdx, r13
    rdx = v6261;

    // 0x141c4dc17: add rax, rdx
    rax = t120;

    // 0x141c4dc1a: mov rcx, r11
    rcx = v6269;

    // 0x141c4dc1d: sub rcx, rdx
    rcx = t121;

    // 0x141c4dc20: or r8, rsi
    r8 = v6069;

    // 0x141c4dc2b: add rcx, rax
    rcx = v6281;

    // 0x141c4dc3a: mov r14, r12
    r14 = v5256;

    // 0x141c4dc3d: mov ecx, r14d
    rcx = t122;

    // 0x141c4dc40: and ecx, ebx
    rcx = t123;

    // 0x141c4dc47: mov eax, r14d
    rax = t124;

    // 0x141c4dc4a: and eax, edx
    rax = t125;

    // 0x141c4dc4c: add eax, eax
    rax = t126;

    // 0x141c4dc4e: add edx, r14d
    rdx = t127;

    // 0x141c4dc51: and edx, ebx
    rdx = t128;

    // 0x141c4dc53: neg eax
    rax = t129;

    // 0x141c4dc55: lea edi, [r12 + rax]
    rdi = t130;

    // 0x141c4dc59: add edi, 0x94fe1
    rdi = t131;

    // 0x141c4dc5f: and edi, ebx
    rdi = t132;

    // 0x141c4dc61: mov r10, r12
    r10 = v5256;

    // 0x141c4dc64: shr r10, 0x15
    r10 = t133;

    // 0x141c4dc68: mov eax, r10d
    rax = t134;

    // 0x141c4dc6b: and eax, ebx
    rax = t135;

    // 0x141c4dc6d: mov r11, r12
    r11 = v5256;

    // 0x141c4dc70: shr r11, 0x14
    r11 = t136;

    // 0x141c4dc74: and r11d, 0x1e93ce
    r11 = t137;

    // 0x141c4dc80: seta r15b
    r15 = t138;

    // 0x141c4dc8e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4084;

    // 0x141c4dc95: mov r9, qword ptr [rbp - 8]
    r9 = v5153;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    r10 = t139;

    // 0x141c4dca6: mov ecx, r10d
    rcx = t139;

    // 0x141c4dca9: sub ecx, r11d
    rcx = t140;

    // 0x141c4dcac: sub ecx, r15d
    rcx = t141;

    // 0x141c4dcaf: mov r8d, ecx
    r8 = t141;

    // 0x141c4dcb2: shl rcx, 0x15
    rcx = t142;

    // 0x141c4dcb6: or rdi, rcx
    rdi = t143;

    // 0x141c4dcb9: and r8d, ebx
    r8 = t144;

    // 0x141c4dcbc: shr r12, 0x2a
    r12 = t145;

    // 0x141c4dcc0: mov esi, r12d
    rsi = t146;

    // 0x141c4dcc3: and esi, ebx
    rsi = t147;

    // 0x141c4dcc5: mov rdx, r14
    rdx = v6342;

    // 0x141c4dcc8: shr rdx, 0x29
    rdx = t148;

    // 0x141c4dccc: and edx, 0xcda12
    rdx = t149;

    // 0x141c4dcd2: and r10d, ebx
    r10 = t150;

    // 0x141c4dcda: seta cl
    rcx = t151;

    // 0x141c4dce7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5190;

    // 0x141c4dcee: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5235;

    // 0x141c4dcf9: or r11d, r15d
    r11 = t152;

    // 0x141c4dcfc: neg r11d
    r11 = t153;

    // 0x141c4dd09: sete r8b
    r8 = t154;

    // 0x141c4dd0d: mov r11d, r8d
    r11 = t155;

    // 0x141c4dd10: and r11d, r15d
    r11 = t156;

    // 0x141c4dd13: or r11d, ecx
    r11 = t157;

    // 0x141c4dd19: adc r12d, 0x166d09
    r12 = t158;

    // 0x141c4dd20: mov r9d, r12d
    r9 = t158;

    // 0x141c4dd23: sub r9d, edx
    r9 = t159;

    // 0x141c4dd26: sub r9d, r11d
    r9 = t160;

    // 0x141c4dd29: mov r10d, r9d
    r10 = t160;

    // 0x141c4dd2c: shl r9, 0x2a
    r9 = t161;

    // 0x141c4dd3a: and rdi, rax
    rdi = t162;

    // 0x141c4dd3d: or rdi, r9
    rdi = t163;

    // 0x141c4dd40: mov r9, r14
    r9 = v6342;

    // 0x141c4dd43: shr r9, 0x3f
    r9 = t164;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    r9 = t165;

    // 0x141c4dd4b: mov rax, r14
    rax = v6342;

    // 0x141c4dd4e: shr rax, 0x3e
    rax = t166;

    // 0x141c4dd52: xor al, r9b
    rax = t167;

    // 0x141c4dd55: and r10d, ebx
    r10 = t168;

    // 0x141c4dd58: and r12d, ebx
    r12 = t169;

    // 0x141c4dd5e: seta bl
    rbx = t170;

    // 0x141c4dd61: xor bl, al
    rbx = t171;

    // 0x141c4dd63: and r8b, r15b
    r8 = t172;

    // 0x141c4dd66: or cl, r8b
    rcx = t173;

    // 0x141c4dd69: or r11d, edx
    r11 = t174;

    // 0x141c4dd6c: neg r11d
    r11 = t175;

    // 0x141c4dd76: sete al
    rax = t176;

    // 0x141c4dd79: and al, cl
    rax = t177;

    // 0x141c4dd7e: seta cl
    rcx = t178;

    // 0x141c4dd81: or cl, al
    rcx = t179;

    // 0x141c4dd83: xor cl, bl
    rcx = t180;

    // 0x141c4dd85: movzx eax, cl
    rax = t181;

    // 0x141c4dd88: shl rax, 0x3f
    rax = t182;

    // 0x141c4dd8c: btr rdi, 0x3f
    rdi = t183;

    // 0x141c4dd91: or rdi, rax
    rdi = t184;

    // 0x141c4dd94: mov rax, rdi
    rax = v6893;

    // 0x141c4dd97: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3912;

    // 0x141c4dd9e: sub rax, rdx
    rax = t185;

    // 0x141c4dda1: mov r10, qword ptr [rbp - 0x18]
    r10 = v5639;

    // 0x141c4dda5: imul rax, r10
    rax = v6904;

    // 0x141c4dda9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3832;

    // 0x141c4ddb0: sub rsi, rdx
    rsi = t186;

    // 0x141c4ddb3: sub rsi, rax
    rsi = t187;

    // 0x141c4ddb6: mov rcx, rsi
    rcx = v6928;

    // 0x141c4ddb9: mov r9, qword ptr [rbp - 0x20]
    r9 = v6193;

    // 0x141c4ddbd: imul rcx, r9
    rcx = t188;

    // 0x141c4ddc1: add rax, rcx
    rax = t189;

    // 0x141c4ddc4: sub rsi, rcx
    rsi = t190;

    // 0x141c4ddc7: mov rcx, rdx
    rcx = v6902;

    // 0x141c4ddca: add rcx, rax
    rcx = t191;

    // 0x141c4ddcd: neg rax
    rax = t192;

    // 0x141c4ddd0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3645;

    // 0x141c4ddd4: imul rax, rdx
    rax = v6970;

    // 0x141c4ddd8: add rcx, rax
    rcx = t193;

    // 0x141c4dddb: sub rsi, rax
    rsi = t194;

    // 0x141c4ddde: mov r13, qword ptr [rbp - 0x10]
    r13 = v6299;

    // 0x141c4dde6: add rsi, rcx
    rsi = v6984;

    // 0x141c4ddf0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3845;

    // 0x141c4ddf7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3953;

    // 0x141c4ddfe: sub rsi, rcx
    rsi = v7025;

    // 0x141c4de01: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5611;

    // 0x141c4de05: or rbx, r10
    rbx = t195;

    // 0x141c4de0c: mov rax, r9
    rax = v6938;

    // 0x141c4de0f: mov r11, r9
    r11 = v6938;

    // 0x141c4de12: or rax, rbx
    rax = t196;

    // 0x141c4de15: imul rax, rsi
    rax = t197;

    // 0x141c4de19: mov r8, qword ptr [rbp - 0x108]
    r8 = v4174;

    // 0x141c4de20: sub r8, rcx
    r8 = v7072;

    // 0x141c4de23: add rcx, rax
    rcx = v7068;

    // 0x141c4de26: sub r8, rax
    r8 = t198;

    // 0x141c4de29: sub rsi, rax
    rsi = t199;

    // 0x141c4de2c: imul r8, rdx
    r8 = v7090;

    // 0x141c4de30: add rcx, r8
    rcx = t200;

    // 0x141c4de33: mov rax, rsi
    rax = v7098;

    // 0x141c4de36: sub rax, r8
    rax = t201;

    // 0x141c4de3d: add rax, rcx
    rax = v7110;

    // 0x141c4de55: imul rcx, rdi
    rcx = t202;

    // 0x141c4de59: sub rdi, r14
    rdi = t203;

    // 0x141c4de5c: imul rdi, r10
    rdi = v7159;

    // 0x141c4de60: sub rcx, r14
    rcx = t204;

    // 0x141c4de63: sub rcx, rdi
    rcx = t205;

    // 0x141c4de6b: add rcx, rdi
    rcx = v7167;

    // 0x141c4de6e: mov rsi, r14
    rsi = v6342;

    // 0x141c4de71: lea rdx, [rcx + r14]
    rdx = t206;

    // 0x141c4de75: imul rsi, rax
    rsi = t207;

    // 0x141c4de79: sub rsi, rcx
    rsi = t208;

    // 0x141c4de7c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t209;

    // 0x141c4de81: add rdx, rsi
    rdx = t210;

    // 0x141c4de84: add rsi, rcx
    rsi = t211;

    // 0x141c4de87: neg rsi
    rsi = t212;

    // 0x141c4de8a: imul rsi, qword ptr [rbp - 0xe0]
    rsi = v7235;

    // 0x141c4de92: add rsi, rdx
    rsi = t213;

    // 0x141c4de99: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4386;

    // 0x141c4dea0: mov rax, r8
    rax = v7266;

    // 0x141c4dea3: mov r14, qword ptr [rbp - 0x120]
    r14 = v3925;

    // 0x141c4deaa: or rax, r14
    rax = v7270;

    // 0x141c4dead: lea rcx, [r8 + r14]
    rcx = v7270;

    // 0x141c4deb1: mov rdx, rcx
    rdx = v7279;

    // 0x141c4deb7: mov rax, r14
    rax = v7270;

    // 0x141c4dec4: and rax, r15
    rax = t214;

    // 0x141c4dec7: and rdx, r15
    rdx = t215;

    // 0x141c4deca: mov rsi, r14
    rsi = v7270;

    // 0x141c4decd: shr rsi, 0x2a
    rsi = t216;

    // 0x141c4ded1: mov rdi, r8
    rdi = v7266;

    // 0x141c4deda: or ebx, esi
    rbx = t217;

    // 0x141c4dedf: adc edi, esi
    rdi = t218;

    // 0x141c4dee7: sbb edi, ebx
    rdi = t219;

    // 0x141c4dee9: shl rdi, 0x2a
    rdi = t220;

    // 0x141c4deed: or rdi, rcx
    rdi = v7378;

    // 0x141c4def0: mov r9, r8
    r9 = v7266;

    // 0x141c4def3: sub r9, rdi
    r9 = t221;

    // 0x141c4def6: imul r9, r10
    r9 = v7394;

    // 0x141c4defa: add r9, rdi
    r9 = t222;

    // 0x141c4df00: or edx, r14d
    rdx = t223;

    // 0x141c4df03: lea ecx, [r8 + r14]
    rcx = t224;

    // 0x141c4df07: mov eax, ecx
    rax = t224;

    // 0x141c4df0b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3886;

    // 0x141c4df12: sub r13, r9
    r13 = t225;

    // 0x141c4df1c: imul r13, r11
    r13 = t226;

    // 0x141c4df2a: and eax, edx
    rax = t227;

    // 0x141c4df2e: mov rdi, r14
    rdi = v7270;

    // 0x141c4df31: shr rdi, 0x18
    rdi = t228;

    // 0x141c4df35: mov r15, r8
    r15 = v7266;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    r11 = t229;

    // 0x141c4df46: or r15d, edi
    r15 = t230;

    // 0x141c4df4d: seta bl
    rbx = t231;

    // 0x141c4df54: seta sil
    rsi = t232;

    // 0x141c4df58: add r11d, ebx
    r11 = t233;

    // 0x141c4df5b: mov eax, r11d
    rax = t233;

    // 0x141c4df5e: and eax, edx
    rax = t234;

    // 0x141c4df60: sub r11d, r15d
    r11 = t235;

    // 0x141c4df63: sub r11d, esi
    r11 = t236;

    // 0x141c4df66: and edx, r11d
    rdx = t237;

    // 0x141c4df69: shl r11, 0x18
    r11 = t238;

    // 0x141c4df6d: or rcx, r11
    rcx = v7605;

    // 0x141c4df70: shr r14, 0x30
    r14 = t239;

    // 0x141c4df7b: or r11d, r14d
    r11 = t240;

    // 0x141c4df84: seta r12b
    r12 = t241;

    // 0x141c4df88: add edi, ebx
    rdi = t242;

    // 0x141c4df93: sete r10b
    r10 = t243;

    // 0x141c4df97: and r10d, ebx
    r10 = t244;

    // 0x141c4df9a: or r10d, r12d
    r10 = t245;

    // 0x141c4dfa1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x141c4dfa8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6085;

    // 0x141c4dfaf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6321;

    // 0x141c4dfba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7006;

    // 0x141c4dfc5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7132;

    // 0x141c4dfd0: seta dil
    rdi = t246;

    // 0x141c4dfd4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7247;

    // 0x141c4dfdc: add r15d, esi
    r15 = t247;

    // 0x141c4dfdf: neg r15d
    r15 = t248;

    // 0x141c4dfeb: sete al
    rax = t249;

    // 0x141c4dfee: and eax, esi
    rax = t250;

    // 0x141c4dff0: or eax, edi
    rax = t251;

    // 0x141c4dff2: add eax, r11d
    rax = t252;

    // 0x141c4dff5: add r8d, r14d
    r8 = t253;

    // 0x141c4dff8: add r8d, r10d
    r8 = t254;

    // 0x141c4dffb: sub r8d, eax
    r8 = t255;

    // 0x141c4e008: and rax, rcx
    rax = t256;

    // 0x141c4e00b: shl r8, 0x30
    r8 = t257;

    // 0x141c4e00f: sub rax, r9
    rax = t258;

    // 0x141c4e012: add rax, r8
    rax = t259;

    // 0x141c4e015: lea rcx, [r9 + r13]
    rcx = t260;

    // 0x141c4e019: sub rax, r13
    rax = t261;

    // 0x141c4e01c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7439;

    // 0x141c4e023: sub rdx, r13
    rdx = t262;

    // 0x141c4e026: imul rax, qword ptr [rbp - 0x50]
    rax = v7905;

    // 0x141c4e02b: add rcx, rax
    rcx = t263;

    // 0x141c4e02e: sub rdx, rax
    rdx = t264;

    // 0x141c4e036: add rdx, rcx
    rdx = v7927;

    // 0x141c4e04a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4084;

    // 0x141c4e055: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x141c4e05c: sub rax, rdx
    rax = v7968;

    // 0x141c4e05f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5639;

    // 0x141c4e067: add rdx, rax
    rdx = v7986;

    // 0x141c4e06a: sub rcx, rdx
    rcx = v7970;

    // 0x141c4e06d: mov r12, qword ptr [rbp - 0x58]
    r12 = v5735;

    // 0x141c4e07f: mov r9, qword ptr [rbp - 0x80]
    r9 = v2820;

    // 0x141c4e086: sub rsi, rdx
    rsi = v8016;

    // 0x141c4e089: sub rsi, rcx
    rsi = v8023;

    // 0x141c4e099: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5000;

    // 0x141c4e09d: sub rsi, rdx
    rsi = v8049;

    // 0x141c4e0a0: add rdx, rcx
    rdx = v8008;

    // 0x141c4e0a3: add rax, rcx
    rax = v8008;

    // 0x141c4e0a6: sub rsi, rcx
    rsi = v8051;

    // 0x141c4e0a9: mov r10, qword ptr [rbp - 0x28]
    r10 = v5904;

    // 0x141c4e0ad: imul rdi, r10
    rdi = t265;

    // 0x141c4e0b1: add rdx, rdi
    rdx = v8085;

    // 0x141c4e0b4: add rax, rdi
    rax = v8085;

    // 0x141c4e0b7: sub rsi, rdi
    rsi = t266;

    // 0x141c4e0ba: neg rax
    rax = t267;

    // 0x141c4e0bd: mov r8, qword ptr [rbp - 0x140]
    r8 = v3658;

    // 0x141c4e0c4: imul rax, r8
    rax = v8113;

    // 0x141c4e0c8: add rdx, rax
    rdx = t268;

    // 0x141c4e0cb: sub rsi, rax
    rsi = t269;

    // 0x141c4e0d8: add rax, rsi
    rax = t270;

    // 0x141c4e0e3: add rax, rdx
    rax = v8127;

    // 0x141c4e0ed: mov rax, qword ptr [rbp - 0x138]
    rax = v3791;

    // 0x141c4e112: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x141c4e12e: mov rsi, rax
    rsi = v8210;

    // 0x141c4e131: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3899;

    // 0x141c4e138: sub rsi, r9
    rsi = t271;

    // 0x141c4e13b: imul rsi, r11
    rsi = v8230;

    // 0x141c4e13f: sub rdx, r9
    rdx = t272;

    // 0x141c4e142: sub rdx, rsi
    rdx = t273;

    // 0x141c4e14f: add rdi, rdx
    rdi = t274;

    // 0x141c4e156: add rdi, rsi
    rdi = v8238;

    // 0x141c4e159: imul rcx, r9
    rcx = t275;

    // 0x141c4e15d: sub rcx, rdi
    rcx = t276;

    // 0x141c4e160: imul rcx, r10
    rcx = t277;

    // 0x141c4e164: add rcx, rdi
    rcx = t278;

    // 0x141c4e167: add r9, rcx
    r9 = t279;

    // 0x141c4e16a: neg rcx
    rcx = t280;

    // 0x141c4e16d: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v8312;

    // 0x141c4e175: add rcx, r9
    rcx = t281;

    // 0x141c4e17f: mov r15, qword ptr [rbp - 8]
    r15 = v7039;

    // 0x141c4e183: or r15, r10
    r15 = t282;

    // 0x141c4e186: or r15, r8
    r15 = t283;

    // 0x141c4e189: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5494;

    // 0x141c4e18d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5753;

    // 0x141c4e191: sub rsi, rdx
    rsi = t284;

    // 0x141c4e19e: add rcx, rsi
    rcx = t285;

    // 0x141c4e1a5: add rcx, rdx
    rcx = v8359;

    // 0x141c4e1b2: sub rdx, rcx
    rdx = t286;

    // 0x141c4e1b5: imul rdx, r10
    rdx = t287;

    // 0x141c4e1b9: add rdx, rcx
    rdx = t288;

    // 0x141c4e1bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5882;

    // 0x141c4e1c0: sub rsi, rdx
    rsi = t289;

    // 0x141c4e1cd: add rcx, rsi
    rcx = t290;

    // 0x141c4e1d0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3616;

    // 0x141c4e1db: add rcx, rdx
    rcx = v8407;

    // 0x141c4e1de: mov r14, qword ptr [rbp - 0x38]
    r14 = v5611;

    // 0x141c4e1e2: mov rdx, r14
    rdx = v8449;

    // 0x141c4e1ef: imul r14, rsi
    r14 = t291;

    // 0x141c4e1fd: add rsi, r14
    rsi = t292;

    // 0x141c4e200: imul rsi, r11
    rsi = v8461;

    // 0x141c4e204: sub r14, rsi
    r14 = t293;

    // 0x141c4e211: add rdi, r14
    rdi = t294;

    // 0x141c4e214: imul rdi, qword ptr [rbp - 0x20]
    rdi = t295;

    // 0x141c4e219: sub r14, rdi
    r14 = t296;

    // 0x141c4e226: add r8, r14
    r8 = t297;

    // 0x141c4e229: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4e22d: imul r8, r13
    r8 = v8505;

    // 0x141c4e231: sub r14, r8
    r14 = t298;

    // 0x141c4e23e: lea r11, [r14 + r10]
    r11 = t299;

    // 0x141c4e242: add r11, 0x65606
    r11 = t300;

    // 0x141c4e257: sub r9, rcx
    r9 = t301;

    // 0x141c4e25a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3676;

    // 0x141c4e265: sub r14, r11
    r14 = v8519;

    // 0x141c4e272: add r14, r10
    r14 = t302;

    // 0x141c4e279: or rbx, r12
    rbx = v8006;

    // 0x141c4e27c: or rbx, r15
    rbx = v8352;

    // 0x141c4e286: mov r12, qword ptr [rbp - 0x150]
    r12 = v2807;

    // 0x141c4e28d: sub r12, r15
    r12 = v8597;

    // 0x141c4e290: imul rbx, r12
    rbx = t303;

    // 0x141c4e294: add rbx, r15
    rbx = v8607;

    // 0x141c4e297: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x141c4e2a5: mov r12, qword ptr [rbp - 0x130]
    r12 = v4574;

    // 0x141c4e2ac: sub rax, r12
    rax = v8210;

    // 0x141c4e2af: imul rax, qword ptr [rbp - 0x18]
    rax = v8634;

    // 0x141c4e2b4: mov r15, qword ptr [rbp - 0x148]
    r15 = v3938;

    // 0x141c4e2bb: sub r15, r12
    r15 = v8646;

    // 0x141c4e2be: sub r15, rax
    r15 = t304;

    // 0x141c4e2c1: mov rbx, r15
    rbx = v8656;

    // 0x141c4e2c4: imul rbx, qword ptr [rbp - 0x20]
    rbx = t305;

    // 0x141c4e2c9: add rax, rbx
    rax = t306;

    // 0x141c4e2cc: add r12, rax
    r12 = v8670;

    // 0x141c4e2cf: neg rax
    rax = t307;

    // 0x141c4e2d2: imul rax, r13
    rax = v8686;

    // 0x141c4e2d6: sub r15, rbx
    r15 = t308;

    // 0x141c4e2d9: add r12, rax
    r12 = t309;

    // 0x141c4e2dc: sub r15, rax
    r15 = t310;

    // 0x141c4e2e4: add r15, r12
    r15 = v8706;

    // 0x141c4e2ee: add rcx, qword ptr [rbp - 0xe8]
    rcx = t311;

    // 0x141c4e2ff: add rax, rcx
    rax = t312;

    // 0x141c4e302: add rax, r9
    rax = v8755;

    // 0x141c4e316: imul rdx, rax
    rdx = t313;

    // 0x141c4e31a: add rdx, qword ptr [rbp - 0x128]
    rdx = t314;

    // 0x141c4e321: add rdx, rsi
    rdx = t315;

    // 0x141c4e324: add rdx, rdi
    rdx = t316;

    // 0x141c4e327: add rdx, r8
    rdx = t317;

    // 0x141c4e32a: add rdx, r11
    rdx = v8812;

    // 0x141c4e32d: add rdx, r14
    rdx = v8820;

    // 0x141c4e33a: add rax, rdx
    rax = t318;

    // 0x141c4e33d: add rax, qword ptr [rbp - 0x30]
    rax = t319;

    // 0x141c4e341: mov r12, r10
    r12 = v8619;

    // 0x141c4e34b: pop rbp
    rbp = v2057;

    // 0x1403c8305: mov rsp, r12
    rsp = v8854;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7731;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7744;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7757;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7772;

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
    r9 = v7947;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8157;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8176;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8324;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8611;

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
    rdx = v8726;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8888;

    // 0x14014ff7b: mov rax, rcx
    rax = v8882;

    // 0x14014ff88: mov r10, rsi
    r10 = v9016;

    // 0x14014ff8b: imul r10, r8
    r10 = t320;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9024;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t321;

    // 0x14014ff96: mov rcx, r10
    rcx = v9024;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t322;

    // 0x14014ff9d: shr rbx, cl
    rbx = t323;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8938;

    // 0x14014ffa3: xor rbx, r10
    rbx = t324;

    // 0x14014ffa6: imul rbx, r8
    rbx = t325;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t326;

    // 0x14014ffad: shl rax, 0x30
    rax = t327;

    // 0x14014ffb1: or rax, r9
    rax = t328;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t329;

    // 0x14014ffc9: neg rcx
    rcx = t330;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t331;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t332;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t333;

    // 0x14014fff8: imul rdx, rbx
    rdx = t334;

    // 0x140150003: sub r9, rdx
    r9 = t335;

    // 0x140150006: mov rdx, rax
    rdx = v9080;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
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
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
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
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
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

    // 0x14041611f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414edda3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414eddb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c4d095: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c4d0a8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141c4d0bc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t420;
    *(uint8_t*)0x7fff001fece6 = t421;
    *(uint8_t*)0x7fff001fece5 = t422;
    *(uint8_t*)0x7fff001fece4 = t423;
    *(uint8_t*)0x7fff001fece3 = t424;
    *(uint8_t*)0x7fff001fece2 = t425;
    *(uint8_t*)0x7fff001fece1 = t426;
    *(uint64_t*)0x7fff001fece0 = v2807;

    // 0x141c4d0e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ccaf1cf8cbeff1f;

    // 0x141c4d0f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ccaf1cf8cbeff20;

    // 0x141c4d0fc: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x141c4d10a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141c4d128: shr edx, 0x1f
    *(bytes<0>*)<sym> = t427;

    // 0x141c4d12b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t428;
    *(uint8_t*)0x7fff001fee0e = t429;
    *(uint8_t*)0x7fff001fee0d = t430;
    *(uint8_t*)0x7fff001fee0c = t431;
    *(uint8_t*)0x7fff001fee0b = t432;
    *(uint8_t*)0x7fff001fee0a = t433;
    *(uint8_t*)0x7fff001fee09 = t434;
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x141c4d13b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x162911c7617c4f84;

    // 0x141c4d1d1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3125;

    // 0x141c4d1df: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x141c4d1f0: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xca;
    *(uint8_t*)0x7fff001fed36 = 0x54;
    *(uint8_t*)0x7fff001fed35 = 0xf7;
    *(uint8_t*)0x7fff001fed34 = 0x7f;
    *(uint8_t*)0x7fff001fed33 = 0xc2;
    *(uint8_t*)0x7fff001fed32 = 0xb5;
    *(uint8_t*)0x7fff001fed31 = 0x1b;
    *(uint64_t*)0x7fff001fed30 = v3174;

    // 0x141c4d22a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3245;

    // 0x141c4d243: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3286;

    // 0x141c4d276: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141c4d2c3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141c4d2ec: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3397;

    // 0x141c4d346: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe0b0e2155b72eab1;

    // 0x141c4d357: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3616;

    // 0x141c4d36b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3645;

    // 0x141c4d372: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3658;

    // 0x141c4d37c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3676;

    // 0x141c4d389: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3689;

    // 0x141c4d3b1: movzx ecx, cl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x141c4d3b4: and ecx, eax
    *(bytes<0>*)<sym> = t437;

    // 0x141c4d3e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t438;
    *(uint8_t*)0x7fff001fecfe = t439;
    *(uint8_t*)0x7fff001fecfd = t440;
    *(uint8_t*)0x7fff001fecfc = t441;
    *(uint8_t*)0x7fff001fecfb = t442;
    *(uint8_t*)0x7fff001fecfa = t443;
    *(uint8_t*)0x7fff001fecf9 = t444;
    *(uint64_t*)0x7fff001fecf8 = v3791;

    // 0x141c4d3ed: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0xca;
    *(uint8_t*)0x7fff001fed4d = 0x38;
    *(uint8_t*)0x7fff001fed4c = 0xe3;
    *(uint8_t*)0x7fff001fed4b = 0xa3;
    *(uint8_t*)0x7fff001fed4a = 0xec;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v3806;

    // 0x141c4d3f8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v3819;

    // 0x141c4d403: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t452;
    *(uint8_t*)0x7fff001fed96 = t453;
    *(uint8_t*)0x7fff001fed95 = t454;
    *(uint8_t*)0x7fff001fed94 = t455;
    *(uint8_t*)0x7fff001fed93 = t456;
    *(uint8_t*)0x7fff001fed92 = t457;
    *(uint8_t*)0x7fff001fed91 = t458;
    *(uint64_t*)0x7fff001fed90 = v3832;

    // 0x141c4d40e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3845;

    // 0x141c4d419: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t459;
    *(uint8_t*)0x7fff001fedbe = t460;
    *(uint8_t*)0x7fff001fedbd = t461;
    *(uint8_t*)0x7fff001fedbc = t462;
    *(uint8_t*)0x7fff001fedbb = t463;
    *(uint8_t*)0x7fff001fedba = t464;
    *(uint8_t*)0x7fff001fedb9 = t465;
    *(uint64_t*)0x7fff001fedb8 = v3858;

    // 0x141c4d424: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x141c4d436: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t473;
    *(uint8_t*)0x7fff001fed86 = t474;
    *(uint8_t*)0x7fff001fed85 = t475;
    *(uint8_t*)0x7fff001fed84 = t476;
    *(uint8_t*)0x7fff001fed83 = t477;
    *(uint8_t*)0x7fff001fed82 = t478;
    *(uint8_t*)0x7fff001fed81 = t479;
    *(uint64_t*)0x7fff001fed80 = v3886;

    // 0x141c4d444: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t480;
    *(uint8_t*)0x7fff001fed5e = t481;
    *(uint8_t*)0x7fff001fed5d = t482;
    *(uint8_t*)0x7fff001fed5c = t483;
    *(uint8_t*)0x7fff001fed5b = t484;
    *(uint8_t*)0x7fff001fed5a = t485;
    *(uint8_t*)0x7fff001fed59 = t486;
    *(uint64_t*)0x7fff001fed58 = v3899;

    // 0x141c4d452: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t487;
    *(uint8_t*)0x7fff001fed26 = t488;
    *(uint8_t*)0x7fff001fed25 = t489;
    *(uint8_t*)0x7fff001fed24 = t490;
    *(uint8_t*)0x7fff001fed23 = t491;
    *(uint8_t*)0x7fff001fed22 = t492;
    *(uint8_t*)0x7fff001fed21 = t493;
    *(uint64_t*)0x7fff001fed20 = v3912;

    // 0x141c4d460: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t494;
    *(uint8_t*)0x7fff001fed16 = t495;
    *(uint8_t*)0x7fff001fed15 = t496;
    *(uint8_t*)0x7fff001fed14 = t497;
    *(uint8_t*)0x7fff001fed13 = t498;
    *(uint8_t*)0x7fff001fed12 = t499;
    *(uint8_t*)0x7fff001fed11 = t500;
    *(uint64_t*)0x7fff001fed10 = v3925;

    // 0x141c4d46e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t501;
    *(uint8_t*)0x7fff001fecee = t502;
    *(uint8_t*)0x7fff001feced = t503;
    *(uint8_t*)0x7fff001fecec = t504;
    *(uint8_t*)0x7fff001feceb = t505;
    *(uint8_t*)0x7fff001fecea = t506;
    *(uint8_t*)0x7fff001fece9 = t507;
    *(uint64_t*)0x7fff001fece8 = v3938;

    // 0x141c4d483: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3953;

    // 0x141c4d4ca: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3643;

    // 0x141c4d4d8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4057;

    // 0x141c4d4f1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4084;

    // 0x141c4d548: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4174;

    // 0x141c4d600: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4386;

    // 0x141c4d6a4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4574;

    // 0x141c4d6f6: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001fecd8 = v4574;

    // 0x141c4d743: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fecdf = t508;
    *(uint8_t*)0x7fff001fecde = t509;
    *(uint8_t*)0x7fff001fecdd = t510;
    *(uint8_t*)0x7fff001fecdc = t511;
    *(uint8_t*)0x7fff001fecdb = t512;
    *(uint8_t*)0x7fff001fecda = t513;
    *(uint8_t*)0x7fff001fecd9 = t514;
    *(uint64_t*)0x7fff001fecd8 = v4748;

    // 0x141c4d754: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4763;

    // 0x141c4d80d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xe4;
    *(uint8_t*)0x7fff001fedb6 = 0x56;
    *(uint8_t*)0x7fff001fedb5 = 0x32;
    *(uint8_t*)0x7fff001fedb4 = 0x4c;
    *(uint8_t*)0x7fff001fedb3 = 0x29;
    *(uint8_t*)0x7fff001fedb2 = 0xe2;
    *(uint8_t*)0x7fff001fedb1 = 0xf4;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x141c4d83b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0xcf;
    *(uint8_t*)0x7fff001fedc5 = 0xb1;
    *(uint8_t*)0x7fff001fedc4 = 0xe4;
    *(uint8_t*)0x7fff001fedc3 = 0xcb;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x4a;
    *(uint64_t*)0x7fff001fedc0 = v5000;

    // 0x141c4d83f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3884;

    // 0x141c4d8a8: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t515;
    *(uint8_t*)0x7fff001fee2e = t516;
    *(uint8_t*)0x7fff001fee2d = t517;
    *(uint8_t*)0x7fff001fee2c = t518;
    *(uint8_t*)0x7fff001fee2b = t519;
    *(uint8_t*)0x7fff001fee2a = t520;
    *(uint8_t*)0x7fff001fee29 = t521;
    *(uint64_t*)0x7fff001fee28 = v5153;

    // 0x141c4d8b8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t522;
    *(uint8_t*)0x7fff001fed3e = t523;
    *(uint8_t*)0x7fff001fed3d = t524;
    *(uint8_t*)0x7fff001fed3c = t525;
    *(uint8_t*)0x7fff001fed3b = t526;
    *(uint8_t*)0x7fff001fed3a = t527;
    *(uint8_t*)0x7fff001fed39 = t528;
    *(uint64_t*)0x7fff001fed38 = v5190;

    // 0x141c4d8d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v5235;

    // 0x141c4d9b6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t529;
    *(uint8_t*)0x7fff001fedf6 = t530;
    *(uint8_t*)0x7fff001fedf5 = t531;
    *(uint8_t*)0x7fff001fedf4 = t532;
    *(uint8_t*)0x7fff001fedf3 = t533;
    *(uint8_t*)0x7fff001fedf2 = t534;
    *(uint8_t*)0x7fff001fedf1 = t535;
    *(uint64_t*)0x7fff001fedf0 = v5494;

    // 0x141c4da09: cmp r10, rax
    *(bytes<0>*)<sym> = t536;

    // 0x141c4da14: and eax, edi
    *(bytes<0>*)<sym> = t537;

    // 0x141c4da16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t538;
    *(uint8_t*)0x7fff001fedfe = t539;
    *(uint8_t*)0x7fff001fedfd = t540;
    *(uint8_t*)0x7fff001fedfc = t541;
    *(uint8_t*)0x7fff001fedfb = t542;
    *(uint8_t*)0x7fff001fedfa = t543;
    *(uint8_t*)0x7fff001fedf9 = t544;
    *(uint64_t*)0x7fff001fedf8 = v5611;

    // 0x141c4da3d: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5639;

    // 0x141c4da92: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x9a;
    *(uint8_t*)0x7fff001fedce = 0x2b;
    *(uint8_t*)0x7fff001fedcd = 0x5d;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0xac;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v5753;

    // 0x141c4dab6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5735;

    // 0x141c4daf0: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xfa;
    *(uint8_t*)0x7fff001fedd6 = 0x86;
    *(uint8_t*)0x7fff001fedd5 = 0xb2;
    *(uint8_t*)0x7fff001fedd4 = 0x3d;
    *(uint8_t*)0x7fff001fedd3 = 0x57;
    *(uint8_t*)0x7fff001fedd2 = 0x18;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v5882;

    // 0x141c4daf4: movzx eax, r11b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x141c4db0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t547;
    *(uint8_t*)0x7fff001fee0e = t548;
    *(uint8_t*)0x7fff001fee0d = t549;
    *(uint8_t*)0x7fff001fee0c = t550;
    *(uint8_t*)0x7fff001fee0b = t551;
    *(uint8_t*)0x7fff001fee0a = t552;
    *(uint8_t*)0x7fff001fee09 = t553;
    *(uint64_t*)0x7fff001fee08 = v5904;

    // 0x141c4db97: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t554;
    *(uint8_t*)0x7fff001fee06 = t555;
    *(uint8_t*)0x7fff001fee05 = t556;
    *(uint8_t*)0x7fff001fee04 = t557;
    *(uint8_t*)0x7fff001fee03 = t558;
    *(uint8_t*)0x7fff001fee02 = t559;
    *(uint8_t*)0x7fff001fee01 = t560;
    *(uint64_t*)0x7fff001fee00 = v6085;

    // 0x141c4dbed: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t561;
    *(uint8_t*)0x7fff001fee16 = t562;
    *(uint8_t*)0x7fff001fee15 = t563;
    *(uint8_t*)0x7fff001fee14 = t564;
    *(uint8_t*)0x7fff001fee13 = t551;
    *(uint8_t*)0x7fff001fee12 = t552;
    *(uint8_t*)0x7fff001fee11 = t553;
    *(uint64_t*)0x7fff001fee10 = v6193;

    // 0x141c4dc23: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6299;

    // 0x141c4dc2e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t565;
    *(uint8_t*)0x7fff001fed9e = t566;
    *(uint8_t*)0x7fff001fed9d = t567;
    *(uint8_t*)0x7fff001fed9c = t568;
    *(uint8_t*)0x7fff001fed9b = t569;
    *(uint8_t*)0x7fff001fed9a = t570;
    *(uint8_t*)0x7fff001fed99 = t571;
    *(uint64_t*)0x7fff001fed98 = v6321;

    // 0x141c4dc3d: mov ecx, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x141c4dc40: and ecx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141c4dc47: mov eax, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x141c4dc4a: and eax, edx
    *(bytes<0>*)<sym> = t574;

    // 0x141c4dc4c: add eax, eax
    *(bytes<0>*)<sym> = t575;

    // 0x141c4dc4e: add edx, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x141c4dc51: and edx, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141c4dc53: neg eax
    *(bytes<0>*)<sym> = t578;

    // 0x141c4dc55: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t579;

    // 0x141c4dc59: add edi, 0x94fe1
    *(bytes<0>*)<sym> = t580;

    // 0x141c4dc5f: and edi, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x141c4dc68: mov eax, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141c4dc6b: and eax, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x141c4dc74: and r11d, 0x1e93ce
    *(bytes<0>*)<sym> = t584;

    // 0x141c4dc7e: cmp edi, edx
    *(bytes<0>*)<sym> = t585;

    // 0x141c4dc99: mov dword ptr [rsi + r9], r8d
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141c4dc9d: cmp edx, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    *(bytes<0>*)<sym> = t587;

    // 0x141c4dca9: sub ecx, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x141c4dcac: sub ecx, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x141c4dcb9: and r8d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x141c4dcc0: mov esi, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x141c4dcc3: and esi, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x141c4dccc: and edx, 0xcda12
    *(bytes<0>*)<sym> = t593;

    // 0x141c4dcd2: and r10d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x141c4dcd7: cmp r8d, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x141c4dcf5: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6615;

    // 0x141c4dcf9: or r11d, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x141c4dcfc: neg r11d
    *(bytes<0>*)<sym> = t597;

    // 0x141c4dd02: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t598;

    // 0x141c4dd0d: mov r11d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x141c4dd10: and r11d, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x141c4dd13: or r11d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x141c4dd16: cmp r10d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141c4dd19: adc r12d, 0x166d09
    *(bytes<0>*)<sym> = t603;

    // 0x141c4dd23: sub r9d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x141c4dd26: sub r9d, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t606;

    // 0x141c4dd55: and r10d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x141c4dd58: and r12d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141c4dd5b: cmp esi, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x141c4dd69: or r11d, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141c4dd6c: neg r11d
    *(bytes<0>*)<sym> = t611;

    // 0x141c4dd6f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t612;

    // 0x141c4dd7b: cmp r10d, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x141c4dd85: movzx eax, cl
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x141c4dde9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t616;
    *(uint8_t*)0x7fff001fed96 = t617;
    *(uint8_t*)0x7fff001fed95 = t618;
    *(uint8_t*)0x7fff001fed94 = t619;
    *(uint8_t*)0x7fff001fed93 = t620;
    *(uint8_t*)0x7fff001fed92 = t621;
    *(uint8_t*)0x7fff001fed91 = t622;
    *(uint64_t*)0x7fff001fed90 = v7006;

    // 0x141c4de08: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t623;
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2d = t625;
    *(uint8_t*)0x7fff001fee2c = t626;
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2a = t628;
    *(uint8_t*)0x7fff001fee29 = t629;
    *(uint64_t*)0x7fff001fee28 = v7039;

    // 0x141c4de40: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t630;
    *(uint8_t*)0x7fff001fed8e = t631;
    *(uint8_t*)0x7fff001fed8d = t632;
    *(uint8_t*)0x7fff001fed8c = t633;
    *(uint8_t*)0x7fff001fed8b = t634;
    *(uint8_t*)0x7fff001fed8a = t635;
    *(uint8_t*)0x7fff001fed89 = t636;
    *(uint64_t*)0x7fff001fed88 = v7132;

    // 0x141c4de95: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v7247;

    // 0x141c4deda: or ebx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x141c4dedc: cmp rdx, rax
    *(bytes<0>*)<sym> = t645;

    // 0x141c4dedf: adc edi, esi
    *(bytes<0>*)<sym> = t646;

    // 0x141c4dee4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7302;

    // 0x141c4dee7: sbb edi, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x141c4df00: or edx, r14d
    *(bytes<0>*)<sym> = t648;

    // 0x141c4df03: lea ecx, [r8 + r14]
    *(bytes<0>*)<sym> = t648;

    // 0x141c4df15: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t649;
    *(uint8_t*)0x7fff001fed86 = t650;
    *(uint8_t*)0x7fff001fed85 = t651;
    *(uint8_t*)0x7fff001fed84 = t652;
    *(uint8_t*)0x7fff001fed83 = t653;
    *(uint8_t*)0x7fff001fed82 = t654;
    *(uint8_t*)0x7fff001fed81 = t655;
    *(uint64_t*)0x7fff001fed80 = v7439;

    // 0x141c4df2a: and eax, edx
    *(bytes<0>*)<sym> = t656;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t657;

    // 0x141c4df46: or r15d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x141c4df4b: cmp esi, eax
    *(bytes<0>*)<sym> = t658;

    // 0x141c4df52: cmp ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x141c4df58: add r11d, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x141c4df5e: and eax, edx
    *(bytes<0>*)<sym> = t660;

    // 0x141c4df60: sub r11d, r15d
    *(bytes<0>*)<sym> = t661;

    // 0x141c4df63: sub r11d, esi
    *(bytes<0>*)<sym> = t662;

    // 0x141c4df66: and edx, r11d
    *(bytes<0>*)<sym> = t663;

    // 0x141c4df7b: or r11d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x141c4df81: cmp r10d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x141c4df88: add edi, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x141c4df8d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t667;

    // 0x141c4df97: and r10d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141c4df9a: or r10d, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x141c4df9f: cmp edx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x141c4dfac: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t671;
    *(uint8_t*)0x7fff001fee46 = t672;
    *(uint8_t*)0x7fff001fee45 = t673;
    *(uint8_t*)0x7fff001fee44 = t674;
    *(uint8_t*)0x7fff001fee43 = t675;
    *(uint8_t*)0x7fff001fee42 = t676;
    *(uint8_t*)0x7fff001fee41 = t677;
    *(uint64_t*)0x7fff001fee40 = v7718;

    // 0x141c4dfb6: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t678;
    *(uint8_t*)0x7fff001fee4e = t679;
    *(uint8_t*)0x7fff001fee4d = t680;
    *(uint8_t*)0x7fff001fee4c = t681;
    *(uint8_t*)0x7fff001fee4b = t682;
    *(uint8_t*)0x7fff001fee4a = t683;
    *(uint8_t*)0x7fff001fee49 = t684;
    *(uint64_t*)0x7fff001fee48 = v7731;

    // 0x141c4dfc1: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t685;
    *(uint8_t*)0x7fff001fee76 = t686;
    *(uint8_t*)0x7fff001fee75 = t687;
    *(uint8_t*)0x7fff001fee74 = t688;
    *(uint8_t*)0x7fff001fee73 = t689;
    *(uint8_t*)0x7fff001fee72 = t690;
    *(uint8_t*)0x7fff001fee71 = t691;
    *(uint64_t*)0x7fff001fee70 = v7744;

    // 0x141c4dfcc: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t692;
    *(uint8_t*)0x7fff001fee8e = t693;
    *(uint8_t*)0x7fff001fee8d = t694;
    *(uint8_t*)0x7fff001fee8c = t695;
    *(uint8_t*)0x7fff001fee8b = t696;
    *(uint8_t*)0x7fff001fee8a = t697;
    *(uint8_t*)0x7fff001fee89 = t698;
    *(uint64_t*)0x7fff001fee88 = v7757;

    // 0x141c4dfd8: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t699;
    *(uint8_t*)0x7fff001fee96 = t700;
    *(uint8_t*)0x7fff001fee95 = t701;
    *(uint8_t*)0x7fff001fee94 = t702;
    *(uint8_t*)0x7fff001fee93 = t703;
    *(uint8_t*)0x7fff001fee92 = t704;
    *(uint8_t*)0x7fff001fee91 = t705;
    *(uint64_t*)0x7fff001fee90 = v7772;

    // 0x141c4dfdc: add r15d, esi
    *(bytes<0>*)<sym> = t706;

    // 0x141c4dfdf: neg r15d
    *(bytes<0>*)<sym> = t707;

    // 0x141c4dfe4: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t708;

    // 0x141c4dfee: and eax, esi
    *(bytes<0>*)<sym> = t709;

    // 0x141c4dff0: or eax, edi
    *(bytes<0>*)<sym> = t710;

    // 0x141c4dff2: add eax, r11d
    *(bytes<0>*)<sym> = t711;

    // 0x141c4dff5: add r8d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x141c4dff8: add r8d, r10d
    *(bytes<0>*)<sym> = t712;

    // 0x141c4dffb: sub r8d, eax
    *(bytes<0>*)<sym> = t713;

    // 0x141c4e039: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t714;
    *(uint8_t*)0x7fff001fef2e = t715;
    *(uint8_t*)0x7fff001fef2d = t716;
    *(uint8_t*)0x7fff001fef2c = t717;
    *(uint8_t*)0x7fff001fef2b = t718;
    *(uint8_t*)0x7fff001fef2a = t719;
    *(uint8_t*)0x7fff001fef29 = t720;
    *(uint64_t*)0x7fff001fef28 = v7947;

    // 0x141c4e0e6: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t721;
    *(uint8_t*)0x7fff001fef36 = t722;
    *(uint8_t*)0x7fff001fef35 = t723;
    *(uint8_t*)0x7fff001fef34 = t724;
    *(uint8_t*)0x7fff001fef33 = t725;
    *(uint8_t*)0x7fff001fef32 = t726;
    *(uint8_t*)0x7fff001fef31 = t727;
    *(uint64_t*)0x7fff001fef30 = v8157;

    // 0x141c4e0f4: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t728;
    *(uint8_t*)0x7fff001fef3e = t729;
    *(uint8_t*)0x7fff001fef3d = t730;
    *(uint8_t*)0x7fff001fef3c = t731;
    *(uint8_t*)0x7fff001fef3b = t732;
    *(uint8_t*)0x7fff001fef3a = t733;
    *(uint8_t*)0x7fff001fef39 = t734;
    *(uint64_t*)0x7fff001fef38 = v8176;

    // 0x141c4e178: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t735;
    *(uint8_t*)0x7fff001fef46 = t736;
    *(uint8_t*)0x7fff001fef45 = t737;
    *(uint8_t*)0x7fff001fef44 = t738;
    *(uint8_t*)0x7fff001fef43 = t739;
    *(uint8_t*)0x7fff001fef42 = t740;
    *(uint8_t*)0x7fff001fef41 = t741;
    *(uint64_t*)0x7fff001fef40 = v8324;

    // 0x141c4e29e: mov qword ptr [r10 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v8611;

    // 0x141c4e2e7: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t749;
    *(uint8_t*)0x7fff001fefb6 = t750;
    *(uint8_t*)0x7fff001fefb5 = t751;
    *(uint8_t*)0x7fff001fefb4 = t752;
    *(uint8_t*)0x7fff001fefb3 = t753;
    *(uint8_t*)0x7fff001fefb2 = t754;
    *(uint8_t*)0x7fff001fefb1 = t755;
    *(uint64_t*)0x7fff001fefb0 = v8726;

    // 0x141c4e305: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v8763;

    // 0x1403c8308: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1403c830d;

    // 0x1403c8315: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1403c8319;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t763;
    *(uint8_t*)0x7fff001feff6 = t764;
    *(uint8_t*)0x7fff001feff5 = t765;
    *(uint8_t*)0x7fff001feff4 = t766;
    *(uint8_t*)0x7fff001feff3 = t767;
    *(uint8_t*)0x7fff001feff2 = t768;
    *(uint8_t*)0x7fff001feff1 = t769;
    *(uint64_t*)0x7fff001feff0 = v8894;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t770;
    *(uint8_t*)0x7fff001fefee = t771;
    *(uint8_t*)0x7fff001fefed = t772;
    *(uint8_t*)0x7fff001fefec = t773;
    *(uint8_t*)0x7fff001fefeb = t774;
    *(uint8_t*)0x7fff001fefea = t775;
    *(uint8_t*)0x7fff001fefe9 = t776;
    *(uint64_t*)0x7fff001fefe8 = v8902;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t777;
    *(uint8_t*)0x7fff001fefe6 = t778;
    *(uint8_t*)0x7fff001fefe5 = t779;
    *(uint8_t*)0x7fff001fefe4 = t780;
    *(uint8_t*)0x7fff001fefe3 = t781;
    *(uint8_t*)0x7fff001fefe2 = t782;
    *(uint8_t*)0x7fff001fefe1 = t783;
    *(uint64_t*)0x7fff001fefe0 = v8934;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t784;
    *(uint8_t*)0x7fff001fefde = t785;
    *(uint8_t*)0x7fff001fefdd = t786;
    *(uint8_t*)0x7fff001fefdc = t787;
    *(uint8_t*)0x7fff001fefdb = t788;
    *(uint8_t*)0x7fff001fefda = t789;
    *(uint8_t*)0x7fff001fefd9 = t790;
    *(uint64_t*)0x7fff001fefd8 = v8932;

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
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;
```
