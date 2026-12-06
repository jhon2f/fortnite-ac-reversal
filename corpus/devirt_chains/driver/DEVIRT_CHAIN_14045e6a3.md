# Devirtualized pseudocode — chain driver_14045e6a3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e6a3` |
| seed | `0x86d9716463cbcbb5` |
| insns_emulated | `4000` |
| expected_insns | `1149` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x756b14dee98b65d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1117 |
| raw mem_writes | 6928 |
| stmts after lifting | 8045 |
| constant-only writes before fold | 6734 |
| constant-only writes after fold  | 6734 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 6200 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001fef98
   r12 = 0x142c7696f8799960
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x756b14dee98b65d3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2934)
    t2 = concat(extract<63:8>(v3711), (extract<7:0>(v2934) ^ 0x1))
    t3 = zext<?>(v3755)
    t4 = zext<?>(v3758)
    t5 = (v3773 * v3766)
    t6 = (v3779 + v3775)
    t7 = (v3781 * v2053)
    t8 = (v3999 * v3709)
    t9 = (v4005 - v4001)
   t10 = (v4021 + v4001)
   t11 = (v4208 * v3709)
   t12 = (v4253 + v4261)
   t13 = (v4322 - v4332)
   t14 = (v4344 + v4336)
   t15 = (v4354 + v4332)
   t16 = (v4420 * v3709)
   t17 = (v4455 + v4463)
   t18 = (v4514 - v4522)
   t19 = (v4534 + v4526)
   t20 = (v4544 + v4522)
   t21 = (v4606 * v3709)
   t22 = (v4614 - v4608)
   t23 = (v4632 + v4608)
   t24 = (v4694 * v3709)
   t25 = (v4702 - v4696)
   t26 = (v4718 + v4696)
   t27 = (v4812 * v4700)
   t28 = (v4839 + v4847)
   t29 = (v4868 - v4630)
   t30 = (v4870 - v4861)
   t31 = (v4886 + v4878)
   t32 = (v4910 - v4920)
   t33 = (v4932 + v4924)
   t34 = (v4800 * v5115)
   t35 = (v5107 - v5117)
   t36 = (v5137 + v5117)
   t37 = (v5172 + v4920)
   t38 = (v5258 ^ v5254)
   t39 = (v5260 * v5254)
   t40 = (v5271 >> 0x3c)
   t41 = (v5280 >> 0x20)
   t42 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t43 = (v5289 ^ v5267)
   t44 = (v5307 ^ v5305)
   t45 = (v5309 * v5305)
   t46 = (v5320 >> 0x3c)
   t47 = (v5329 >> 0x20)
   t48 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t49 = (v5303 * v5254)
   t50 = (v5338 ^ v5316)
   t51 = (v5349 * v5305)
   t52 = (v5362 ^ v5360)
   t53 = (v5364 * v5360)
   t54 = (v5375 >> 0x3c)
   t55 = (v5384 >> 0x20)
   t56 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t57 = (v5393 ^ v5371)
   t58 = (v5400 * v5360)
   t59 = (v5407 ^ v5356)
   t60 = (v5418 ^ v5411)
   t61 = (v5429 ^ v5427)
   t62 = (v5431 * v5427)
   t63 = (v5442 >> 0x3c)
   t64 = (v5451 >> 0x20)
   t65 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t66 = (v5460 ^ v5438)
   t67 = (v5467 * v5427)
   t68 = (v5474 ^ v5356)
   t69 = (v5485 ^ v5478)
   t70 = (v5345 ^ v5356)
   t71 = (v5512 + v5494)
   t72 = (v5487 | v5420)
   t73 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t74 = (v5540 ^ v5538)
   t75 = (v5542 * v5538)
   t76 = (v5553 >> 0x3c)
   t77 = (v5562 >> 0x20)
   t78 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t79 = (v5571 ^ v5549)
   t80 = (v5578 * v5538)
   t81 = (v5585 ^ v5356)
   t82 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5610)
   t84 = (v5514 * v5611)
   t85 = (v5646 - v5629)
   t86 = (v5656 + v5629)
   t87 = (v5779 - v5771)
   t88 = (v5789 + v5781)
   t89 = concat(0x0, (0x1 & extract<7:0>(v2934)))
   t90 = zext<?>(v5903)
   t91 = (v5906 - v5863)
   t92 = (v5908 * v5904)
   t93 = (v5863 + v5916)
   t94 = (v5935 - v5933)
   t95 = (v5889 - v5863)
   t96 = (v5951 - v5916)
   t97 = (v5975 + v5967)
   t98 = (v5985 + v3806)
   t99 = (v5987 + v5916)
  t100 = -(v6025)
  t101 = (v6043 + v6051)
  t102 = (v6053 + 0x8d894)
  t103 = (v6041 + v6075)
  t104 = (v6181 - v6173)
  t105 = (v6239 * v6200)
  t106 = (v6173 + v6241)
  t107 = (v6245 - v6241)
  t108 = (v6183 - v6241)
  t109 = zext<?>(v6344)
  t110 = zext<?>(v6347)
  t111 = zext<?>(v6357)
  t112 = zext<?>(v6360)
  t113 = zext<?>(v6368)
  t114 = zext<?>(v6377)
  t115 = zext<?>(v6386)
  t116 = zext<?>(v6394)
  t117 = zext<?>(v6403)
  t118 = zext<?>(v6406)
  t119 = zext<?>(v6415)
  t120 = (v6423 >> 0x15)
  t121 = zext<?>(v6432)
  t122 = zext<?>(v6435)
  t123 = (v6443 >> 0x14)
  t124 = zext<?>(v6452)
  t125 = concat(0x0, (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6498)
  t127 = zext<?>(v6509)
  t128 = zext<?>(v6518)
  t129 = (v6519 << 0x15)
  t130 = (v6416 | v6529)
  t131 = zext<?>(v6543)
  t132 = (v5256 >> 0x2a)
  t133 = zext<?>(v6558)
  t134 = zext<?>(v6561)
  t135 = (v6569 >> 0x29)
  t136 = zext<?>(v6578)
  t137 = zext<?>(v6586)
  t138 = concat(0x0, (((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6628)
  t140 = zext<?>(v6636)
  t141 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6661)
  t143 = zext<?>(v6664)
  t144 = zext<?>(v6672)
  t145 = zext<?>(v6688)
  t146 = zext<?>(v6699)
  t147 = zext<?>(v6708)
  t148 = (v6709 << 0x2a)
  t149 = (v6536 & v6726)
  t150 = (v6728 | v6719)
  t151 = (v6742 >> 0x3f)
  t152 = zext<?>(v6751)
  t153 = (v6759 >> 0x3e)
  t154 = concat(extract<63:8>(v6761), (extract<7:0>(v6761) ^ extract<7:0>(v6751)))
  t155 = zext<?>(v6775)
  t156 = zext<?>(v6783)
  t157 = concat(0x1fff, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x1fff, ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751))))
  t159 = concat(0x0, (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))
  t161 = zext<?>(v6822)
  t162 = zext<?>(v6830)
  t163 = concat(extract<63:8>(v6761), ((v6844 == 1) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v6761), (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0)))))
  t165 = concat(0x0, (((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))))
  t167 = concat(0x0, (((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751)))))
  t168 = zext<?>(v6880)
  t169 = (v6881 << 0x3f)
  t170 = ((extract<0:0>((v6735 >> 0x3f)) == 0) ? v6735 : (v6735 & (v6735 - 0x8000000000000000)))
  t171 = (v6891 | v6883)
  t172 = (v6900 - v6902)
  t173 = (v6918 - v6902)
  t174 = (v6920 - v6914)
  t175 = (v6936 * v6938)
  t176 = (v6914 + v6940)
  t177 = (v6928 - v6940)
  t178 = (v6960 + v6944)
  t179 = -(v6944)
  t180 = (v7037 | v6912)
  t181 = (v7057 | v7039)
  t182 = (v7061 * v7029)
  t183 = -(v7068)
  t184 = (v7029 - v7068)
  t185 = (v7153 * v6893)
  t186 = (v6893 - v6342)
  t187 = (v7155 - v6342)
  t188 = (v7171 - v7167)
  t189 = (v7191 + v6342)
  t190 = (v7199 * v7151)
  t191 = (v7203 - v7191)
  t192 = (v7207 * v5904)
  t193 = (v7201 + v7215)
  t194 = (v7215 + v7191)
  t195 = -(v7227)
  t196 = (v7291 & v7293)
  t197 = (v7281 & v7293)
  t198 = (v7309 >> 0x2a)
  t199 = zext<?>(v7329)
  t200 = zext<?>(v7345)
  t201 = zext<?>(v7369)
  t202 = (v7370 << 0x2a)
  t203 = -(v7385)
  t204 = (v7402 + v7385)
  t205 = zext<?>(v7416)
  t206 = zext<?>(v7424)
  t207 = (v7437 - v7406)
  t208 = (v7439 * v7059)
  t209 = zext<?>(v7473)
  t210 = (v7488 >> 0x18)
  t211 = zext<?>(v7515)
  t212 = zext<?>(v7518)
  t213 = concat(0x0, (((~(v7535) & ~(v7539)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v7552) & ~(v7556)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v7560)
  t216 = zext<?>(v7571)
  t217 = zext<?>(v7579)
  t218 = zext<?>(v7588)
  t219 = zext<?>(v7597)
  t220 = (v7589 << 0x18)
  t221 = (v7270 >> 0x30)
  t222 = zext<?>(v7635)
  t223 = concat(0x0, (((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7660)
  t225 = concat(0x0, ((v7681 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7685)
  t227 = zext<?>(v7693)
  t228 = concat(0x0, (((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7785)
  t230 = zext<?>(v7794)
  t231 = concat(0x0, ((v7815 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7819)
  t233 = zext<?>(v7827)
  t234 = zext<?>(v7835)
  t235 = zext<?>(v7844)
  t236 = zext<?>(v7853)
  t237 = zext<?>(v7862)
  t238 = (v7871 & v7612)
  t239 = (v7863 << 0x30)
  t240 = (v7873 - v7406)
  t241 = (v7887 + v7880)
  t242 = (v7406 + v7458)
  t243 = (v7895 - v7458)
  t244 = (v7913 - v7458)
  t245 = (v8226 - v8228)
  t246 = (v8222 - v8228)
  t247 = (v8242 - v8238)
  t248 = (v8258 + v8250)
  t249 = (v8218 * v8228)
  t250 = (v8280 - v8272)
  t251 = (v8284 * v8083)
  t252 = (v8292 + v8272)
  t253 = (v8228 + v8296)
  t254 = -(v8296)
  t255 = (v8343 | v8083)
  t256 = (v8361 - v8359)
  t257 = (v8371 + v8363)
  t258 = (v8393 - v8385)
  t259 = (v8395 * v8083)
  t260 = (v8403 + v8385)
  t261 = (v8415 - v8407)
  t262 = (v8425 + v8417)
  t263 = (v8449 * v8453)
  t264 = (v8459 + v8455)
  t265 = (v8455 - v8469)
  t266 = (v8481 + v8473)
  t267 = (v8483 * v6193)
  t268 = (v8473 - v8491)
  t269 = (v8503 + v8495)
  t270 = (v8519 + v8527)
  t271 = (v8529 + 0x65606)
  t272 = (v8543 - v8441)
  t273 = (v8559 + v8567)
  t274 = (v8588 * v8599)
  t275 = (v8648 - v8642)
  t276 = (v8664 * v6193)
  t277 = (v8642 + v8666)
  t278 = -(v8670)
  t279 = (v8656 - v8666)
  t280 = (v8441 + v3806)
  t281 = (v8753 + v8745)
  t282 = (v8451 * v8782)
  t283 = (v8784 + v3884)
  t284 = (v8788 + v8469)
  t285 = (v8796 + v8491)
  t286 = (v8836 + v8828)
  t287 = (v8838 + v6085)
  t288 = (v8888 * v9098)
  t289 = (v9104 >> 0x20)
  t290 = (v9113 >> 0x3c)
  t291 = (v9106 >> (zext<64>(extract<7:0>(v9115)) & 0x3f))
  t292 = (v9122 ^ v9100)
  t293 = (v9129 * v9098)
  t294 = (v9136 ^ v9064)
  t295 = (v9149 * v9140)
  t296 = (v9155 ^ v9064)
  t297 = (v9157 ^ v9151)
  t298 = (v9096 * v9140)
  t299 = (v9175 - v9171)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2807)
  t385 = extract<55:48>(v2807)
  t386 = extract<47:40>(v2807)
  t387 = extract<39:32>(v2807)
  t388 = extract<31:24>(v2807)
  t389 = extract<23:16>(v2807)
  t390 = extract<15:8>(v2807)
  t391 = (extract<31:0>(v2807) >> 0x1f)
  t392 = extract<63:56>(v2935)
  t393 = extract<55:48>(v2935)
  t394 = extract<47:40>(v2935)
  t395 = extract<39:32>(v2935)
  t396 = extract<31:24>(v2934)
  t397 = extract<23:16>(v2934)
  t398 = extract<15:8>(v2934)
  t399 = (extract<7:0>(v2934) ^ 0x1)
  t400 = zext<?>(v3754)
  t401 = (v3755 & 0x1)
  t402 = extract<63:56>(v3791)
  t403 = extract<55:48>(v3791)
  t404 = extract<47:40>(v3791)
  t405 = extract<39:32>(v3791)
  t406 = extract<31:24>(v3791)
  t407 = extract<23:16>(v3791)
  t408 = extract<15:8>(v3791)
  t409 = extract<63:56>(v3819)
  t410 = extract<55:48>(v3819)
  t411 = extract<47:40>(v3819)
  t412 = extract<39:32>(v3819)
  t413 = extract<31:24>(v3819)
  t414 = extract<23:16>(v3819)
  t415 = extract<15:8>(v3819)
  t416 = extract<63:56>(v3832)
  t417 = extract<55:48>(v3832)
  t418 = extract<47:40>(v3832)
  t419 = extract<39:32>(v3832)
  t420 = extract<31:24>(v3832)
  t421 = extract<23:16>(v3832)
  t422 = extract<15:8>(v3832)
  t423 = extract<63:56>(v3858)
  t424 = extract<55:48>(v3858)
  t425 = extract<47:40>(v3858)
  t426 = extract<39:32>(v3858)
  t427 = extract<31:24>(v3858)
  t428 = extract<23:16>(v3858)
  t429 = extract<15:8>(v3858)
  t430 = extract<63:56>(v3871)
  t431 = extract<55:48>(v3871)
  t432 = extract<47:40>(v3871)
  t433 = extract<39:32>(v3871)
  t434 = extract<31:24>(v3871)
  t435 = extract<23:16>(v3871)
  t436 = extract<15:8>(v3871)
  t437 = extract<63:56>(v3886)
  t438 = extract<55:48>(v3886)
  t439 = extract<47:40>(v3886)
  t440 = extract<39:32>(v3886)
  t441 = extract<31:24>(v3886)
  t442 = extract<23:16>(v3886)
  t443 = extract<15:8>(v3886)
  t444 = extract<63:56>(v3899)
  t445 = extract<55:48>(v3899)
  t446 = extract<47:40>(v3899)
  t447 = extract<39:32>(v3899)
  t448 = extract<31:24>(v3899)
  t449 = extract<23:16>(v3899)
  t450 = extract<15:8>(v3899)
  t451 = extract<63:56>(v3912)
  t452 = extract<55:48>(v3912)
  t453 = extract<47:40>(v3912)
  t454 = extract<39:32>(v3912)
  t455 = extract<31:24>(v3912)
  t456 = extract<23:16>(v3912)
  t457 = extract<15:8>(v3912)
  t458 = extract<63:56>(v3925)
  t459 = extract<55:48>(v3925)
  t460 = extract<47:40>(v3925)
  t461 = extract<39:32>(v3925)
  t462 = extract<31:24>(v3925)
  t463 = extract<23:16>(v3925)
  t464 = extract<15:8>(v3925)
  t465 = extract<63:56>(v3938)
  t466 = extract<55:48>(v3938)
  t467 = extract<47:40>(v3938)
  t468 = extract<39:32>(v3938)
  t469 = extract<31:24>(v3938)
  t470 = extract<23:16>(v3938)
  t471 = extract<15:8>(v3938)
  t472 = extract<63:56>(v4748)
  t473 = extract<55:48>(v4748)
  t474 = extract<47:40>(v4748)
  t475 = extract<39:32>(v4748)
  t476 = extract<31:24>(v4748)
  t477 = extract<23:16>(v4748)
  t478 = extract<15:8>(v4748)
  t479 = extract<63:56>(v5153)
  t480 = extract<55:48>(v5153)
  t481 = extract<47:40>(v5153)
  t482 = extract<39:32>(v5153)
  t483 = extract<31:24>(v5153)
  t484 = extract<23:16>(v5153)
  t485 = extract<15:8>(v5153)
  t486 = extract<63:56>(v5190)
  t487 = extract<55:48>(v5190)
  t488 = extract<47:40>(v5190)
  t489 = extract<39:32>(v5190)
  t490 = extract<31:24>(v5190)
  t491 = extract<23:16>(v5190)
  t492 = extract<15:8>(v5190)
  t493 = extract<63:56>(v5494)
  t494 = extract<55:48>(v5494)
  t495 = extract<47:40>(v5494)
  t496 = extract<39:32>(v5494)
  t497 = extract<31:24>(v5494)
  t498 = extract<23:16>(v5494)
  t499 = extract<15:8>(v5494)
  t500 = (v5589 - v5596)
  t501 = (extract<31:0>(v5608) & extract<31:0>(v5536))
  t502 = extract<63:56>(v5611)
  t503 = extract<55:48>(v5611)
  t504 = extract<47:40>(v5611)
  t505 = extract<39:32>(v5611)
  t506 = extract<31:24>(v5610)
  t507 = extract<23:16>(v5610)
  t508 = extract<15:8>(v5610)
  t509 = (0x1 & extract<7:0>(v2934))
  t510 = zext<?>(v5902)
  t511 = extract<63:56>(v5904)
  t512 = extract<55:48>(v5904)
  t513 = extract<47:40>(v5904)
  t514 = extract<39:32>(v5904)
  t515 = extract<31:24>(v5903)
  t516 = extract<23:16>(v5903)
  t517 = extract<15:8>(v5903)
  t518 = extract<63:56>(v6085)
  t519 = extract<55:48>(v6085)
  t520 = extract<47:40>(v6085)
  t521 = extract<39:32>(v6085)
  t522 = extract<31:24>(v6085)
  t523 = extract<23:16>(v6085)
  t524 = extract<15:8>(v6085)
  t525 = extract<63:56>(v6193)
  t526 = extract<55:48>(v6193)
  t527 = extract<47:40>(v6193)
  t528 = extract<39:32>(v6193)
  t529 = extract<63:56>(v6321)
  t530 = extract<55:48>(v6321)
  t531 = extract<47:40>(v6321)
  t532 = extract<39:32>(v6321)
  t533 = extract<31:24>(v6321)
  t534 = extract<23:16>(v6321)
  t535 = extract<15:8>(v6321)
  t536 = extract<31:0>(v6342)
  t537 = (v6344 & 0x1fffff)
  t538 = (v6357 & 0x94fe1)
  t539 = (v6360 + v6360)
  t540 = (0x94fe1 + extract<31:0>(v6342))
  t541 = (v6377 & 0x1fffff)
  t542 = -(v6368)
  t543 = extract<31:0>((v5256 + v6395))
  t544 = (v6403 + 0x94fe1)
  t545 = (v6406 & 0x1fffff)
  t546 = extract<31:0>(v6425)
  t547 = (v6432 & 0x1fffff)
  t548 = (extract<31:0>(v6445) & 0x1e93ce)
  t549 = (v6415 - v6386)
  t550 = (v6386 - v6347)
  t551 = ((extract<31:0>(v6425) + 0xf49e7) + zext<?>(v6492))
  t552 = (v6498 - v6452)
  t553 = (v6509 - extract<31:0>(v6475))
  t554 = (v6518 & 0x1fffff)
  t555 = extract<31:0>(v6551)
  t556 = (v6558 & 0x1fffff)
  t557 = (extract<31:0>(v6571) & 0xcda12)
  t558 = (v6498 & 0x1fffff)
  t559 = (v6543 - v6586)
  t560 = (v6452 | extract<31:0>(v6475))
  t561 = -(v6628)
  t562 = (v6636 & 0x1fffff)
  t563 = extract<31:0>(v6659)
  t564 = (v6661 & extract<31:0>(v6475))
  t565 = (v6664 | extract<31:0>(v6609))
  t566 = (v6586 - v6435)
  t567 = ((extract<31:0>(v6551) + 0x166d09) + zext<?>(v6682))
  t568 = (v6688 - v6578)
  t569 = (v6699 - v6672)
  t570 = (extract<31:0>(v6744) ^ 0x5af6b02f)
  t571 = (v6708 & 0x1fffff)
  t572 = (v6688 & 0x1fffff)
  t573 = (v6561 - v6783)
  t574 = (v6672 | v6578)
  t575 = -(v6822)
  t576 = (v6830 & 0x1fffff)
  t577 = (v6775 - v6783)
  t578 = (((((~(v6857) & ~(v6861)) == 1) ? 0x1 : 0x0) | (((v6844 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6657 == 1) ? 0x1 : 0x0) & (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6761) ^ extract<7:0>(v6751))))
  t579 = zext<?>(v6879)
  t580 = extract<63:56>(v7006)
  t581 = extract<55:48>(v7006)
  t582 = extract<47:40>(v7006)
  t583 = extract<39:32>(v7006)
  t584 = extract<31:24>(v7006)
  t585 = extract<23:16>(v7006)
  t586 = extract<15:8>(v7006)
  t587 = extract<63:56>(v7039)
  t588 = extract<55:48>(v7039)
  t589 = extract<47:40>(v7039)
  t590 = extract<39:32>(v7039)
  t591 = extract<31:24>(v7039)
  t592 = extract<23:16>(v7039)
  t593 = extract<15:8>(v7039)
  t594 = extract<63:56>(v7132)
  t595 = extract<55:48>(v7132)
  t596 = extract<47:40>(v7132)
  t597 = extract<39:32>(v7132)
  t598 = extract<31:24>(v7132)
  t599 = extract<23:16>(v7132)
  t600 = extract<15:8>(v7132)
  t601 = extract<63:56>(v7247)
  t602 = extract<55:48>(v7247)
  t603 = extract<47:40>(v7247)
  t604 = extract<39:32>(v7247)
  t605 = extract<31:24>(v7247)
  t606 = extract<23:16>(v7247)
  t607 = extract<15:8>(v7247)
  t608 = extract<31:0>(v7311)
  t609 = (v7302 - v7295)
  t610 = (extract<31:0>(v7311) + zext<?>(v7339))
  t611 = (v7345 - (v7329 + zext<?>(v7363)))
  t612 = extract<31:0>(v7270)
  t613 = extract<63:56>(v7439)
  t614 = extract<55:48>(v7439)
  t615 = extract<47:40>(v7439)
  t616 = extract<39:32>(v7439)
  t617 = extract<31:24>(v7439)
  t618 = extract<23:16>(v7439)
  t619 = extract<15:8>(v7439)
  t620 = (v7424 & 0xffffff)
  t621 = extract<31:0>(v7490)
  t622 = -(v7473)
  t623 = (v7515 + extract<31:0>(v7541))
  t624 = (v7560 & 0xffffff)
  t625 = (v7560 - v7518)
  t626 = (v7579 - extract<31:0>(v7558))
  t627 = (0xffffff & v7588)
  t628 = extract<31:0>(v7619)
  t629 = -(v7571)
  t630 = (extract<31:0>(v7490) + extract<31:0>(v7541))
  t631 = (v7660 & 0xffffff)
  t632 = (extract<31:0>(v7683) & extract<31:0>(v7541))
  t633 = (v7685 | extract<31:0>(v7658))
  t634 = (v7597 - v7571)
  t635 = extract<63:56>(v7718)
  t636 = extract<55:48>(v7718)
  t637 = extract<47:40>(v7718)
  t638 = extract<39:32>(v7718)
  t639 = extract<31:24>(v7718)
  t640 = extract<23:16>(v7718)
  t641 = extract<15:8>(v7718)
  t642 = extract<63:56>(v7731)
  t643 = extract<55:48>(v7731)
  t644 = extract<47:40>(v7731)
  t645 = extract<39:32>(v7731)
  t646 = extract<31:24>(v7731)
  t647 = extract<23:16>(v7731)
  t648 = extract<15:8>(v7731)
  t649 = extract<63:56>(v7744)
  t650 = extract<55:48>(v7744)
  t651 = extract<47:40>(v7744)
  t652 = extract<39:32>(v7744)
  t653 = extract<31:24>(v7744)
  t654 = extract<23:16>(v7744)
  t655 = extract<15:8>(v7744)
  t656 = extract<63:56>(v7757)
  t657 = extract<55:48>(v7757)
  t658 = extract<47:40>(v7757)
  t659 = extract<39:32>(v7757)
  t660 = extract<31:24>(v7757)
  t661 = extract<23:16>(v7757)
  t662 = extract<15:8>(v7757)
  t663 = extract<63:56>(v7772)
  t664 = extract<55:48>(v7772)
  t665 = extract<47:40>(v7772)
  t666 = extract<39:32>(v7772)
  t667 = extract<31:24>(v7772)
  t668 = extract<23:16>(v7772)
  t669 = extract<15:8>(v7772)
  t670 = (v7518 + extract<31:0>(v7558))
  t671 = -(v7785)
  t672 = (v7794 & 0xffffff)
  t673 = (extract<31:0>(v7817) & extract<31:0>(v7558))
  t674 = (v7819 | extract<31:0>(v7770))
  t675 = (v7827 + v7635)
  t676 = (v7844 + v7693)
  t677 = (v7853 - v7835)
  t678 = extract<63:56>(v7947)
  t679 = extract<55:48>(v7947)
  t680 = extract<47:40>(v7947)
  t681 = extract<39:32>(v7947)
  t682 = extract<31:24>(v7947)
  t683 = extract<23:16>(v7947)
  t684 = extract<15:8>(v7947)
  t685 = extract<63:56>(v8176)
  t686 = extract<55:48>(v8176)
  t687 = extract<47:40>(v8176)
  t688 = extract<39:32>(v8176)
  t689 = extract<31:24>(v8176)
  t690 = extract<23:16>(v8176)
  t691 = extract<15:8>(v8176)
  t692 = extract<63:56>(v8324)
  t693 = extract<55:48>(v8324)
  t694 = extract<47:40>(v8324)
  t695 = extract<39:32>(v8324)
  t696 = extract<31:24>(v8324)
  t697 = extract<23:16>(v8324)
  t698 = extract<15:8>(v8324)
  t699 = extract<63:56>(v8611)
  t700 = extract<55:48>(v8611)
  t701 = extract<47:40>(v8611)
  t702 = extract<39:32>(v8611)
  t703 = extract<31:24>(v8611)
  t704 = extract<23:16>(v8611)
  t705 = extract<15:8>(v8611)
  t706 = extract<63:56>(v8726)
  t707 = extract<55:48>(v8726)
  t708 = extract<47:40>(v8726)
  t709 = extract<39:32>(v8726)
  t710 = extract<31:24>(v8726)
  t711 = extract<23:16>(v8726)
  t712 = extract<15:8>(v8726)
  t713 = extract<63:56>(v8763)
  t714 = extract<55:48>(v8763)
  t715 = extract<47:40>(v8763)
  t716 = extract<39:32>(v8763)
  t717 = extract<31:24>(v8763)
  t718 = extract<23:16>(v8763)
  t719 = extract<15:8>(v8763)
  t720 = extract<63:56>(v8918)
  t721 = extract<55:48>(v8918)
  t722 = extract<47:40>(v8918)
  t723 = extract<39:32>(v8918)
  t724 = extract<31:24>(v8918)
  t725 = extract<23:16>(v8918)
  t726 = extract<15:8>(v8918)
  t727 = extract<63:56>(v8894)
  t728 = extract<55:48>(v8894)
  t729 = extract<47:40>(v8894)
  t730 = extract<39:32>(v8894)
  t731 = extract<31:24>(v8894)
  t732 = extract<23:16>(v8894)
  t733 = extract<15:8>(v8894)
  t734 = extract<63:56>(v8916)
  t735 = extract<55:48>(v8916)
  t736 = extract<47:40>(v8916)
  t737 = extract<39:32>(v8916)
  t738 = extract<31:24>(v8916)
  t739 = extract<23:16>(v8916)
  t740 = extract<15:8>(v8916)
  t741 = extract<63:56>(v8892)
  t742 = extract<55:48>(v8892)
  t743 = extract<47:40>(v8892)
  t744 = extract<39:32>(v8892)
  t745 = extract<31:24>(v8892)
  t746 = extract<23:16>(v8892)
  t747 = extract<15:8>(v8892)
  t748 = extract<63:56>(v8902)
  t749 = extract<55:48>(v8902)
  t750 = extract<47:40>(v8902)
  t751 = extract<39:32>(v8902)
  t752 = extract<31:24>(v8902)
  t753 = extract<23:16>(v8902)
  t754 = extract<15:8>(v8902)
  t755 = extract<63:56>(v8934)
  t756 = extract<55:48>(v8934)
  t757 = extract<47:40>(v8934)
  t758 = extract<39:32>(v8934)
  t759 = extract<31:24>(v8934)
  t760 = extract<23:16>(v8934)
  t761 = extract<15:8>(v8934)
  t762 = extract<63:56>(v8924)
  t763 = extract<55:48>(v8924)
  t764 = extract<47:40>(v8924)
  t765 = extract<39:32>(v8924)
  t766 = extract<31:24>(v8924)
  t767 = extract<23:16>(v8924)
  t768 = extract<15:8>(v8924)
  t769 = extract<63:56>(v8932)
  t770 = extract<55:48>(v8932)
  t771 = extract<47:40>(v8932)
  t772 = extract<39:32>(v8932)
  t773 = extract<31:24>(v8932)
  t774 = extract<23:16>(v8932)
  t775 = extract<15:8>(v8932)
  t776 = extract<63:56>(v8882)
  t777 = extract<55:48>(v8882)
  t778 = extract<47:40>(v8882)
  t779 = extract<39:32>(v8882)
  t780 = extract<31:24>(v8882)
  t781 = extract<23:16>(v8882)
  t782 = extract<15:8>(v8882)
  t783 = extract<63:56>(v9081)
  t784 = extract<55:48>(v9081)
  t785 = extract<47:40>(v9081)
  t786 = extract<39:32>(v9081)
  t787 = extract<31:24>(v9081)
  t788 = extract<23:16>(v9081)
  t789 = extract<15:8>(v9081)
  t790 = extract<63:56>(v8912)
  t791 = extract<55:48>(v8912)
  t792 = extract<47:40>(v8912)
  t793 = extract<39:32>(v8912)
  t794 = extract<31:24>(v8912)
  t795 = extract<23:16>(v8912)
  t796 = extract<15:8>(v8912)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a0f4e: mov rax, qword ptr [r12]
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
    rax = v3676;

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
    rcx = v3759;

    // 0x141c4d3c3: imul rax, rcx
    rax = t5;

    // 0x141c4d3d1: add rcx, rax
    rcx = t6;

    // 0x141c4d3d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x141c4d3db: imul rcx, qword ptr [rdi + 0xf8]
    rcx = t7;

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
    r14 = t8;

    // 0x141c4d4c1: sub r11, r14
    r11 = t9;

    // 0x141c4d4c7: add rcx, r14
    rcx = t10;

    // 0x141c4d4e0: add rcx, r11
    rcx = v4029;

    // 0x141c4d505: mov r8, rax
    r8 = v3981;

    // 0x141c4d518: mov r8, rbx
    r8 = v3979;

    // 0x141c4d535: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3245;

    // 0x141c4d53d: add rcx, r11
    rcx = v4148;

    // 0x141c4d55c: mov rcx, rax
    rcx = v3981;

    // 0x141c4d57c: mov rcx, rbx
    rcx = v3979;

    // 0x141c4d595: imul r14, r15
    r14 = t11;

    // 0x141c4d599: add r8, r14
    r8 = t12;

    // 0x141c4d5ac: mov r14, r9
    r14 = v4282;

    // 0x141c4d5c6: add r11, r13
    r11 = v4314;

    // 0x141c4d5c9: mov r13, qword ptr [rbp - 0x30]
    r13 = v2862;

    // 0x141c4d5cd: imul r8, r13
    r8 = v4265;

    // 0x141c4d5d1: sub r11, r8
    r11 = t13;

    // 0x141c4d5de: add r14, r11
    r14 = t14;

    // 0x141c4d5e4: add rdi, r8
    rdi = t15;

    // 0x141c4d5e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3643;

    // 0x141c4d5ef: add rdi, r14
    rdi = v4362;

    // 0x141c4d614: mov rdi, rax
    rdi = v3981;

    // 0x141c4d647: imul r11, r15
    r11 = t16;

    // 0x141c4d64b: add rdi, r11
    rdi = t17;

    // 0x141c4d672: add r8, r11
    r8 = v4506;

    // 0x141c4d675: imul rdi, r13
    rdi = v4467;

    // 0x141c4d679: sub r8, rdi
    r8 = t18;

    // 0x141c4d686: add r9, r8
    r9 = t19;

    // 0x141c4d68c: add rcx, rdi
    rcx = t20;

    // 0x141c4d693: add rcx, r9
    rcx = v4552;

    // 0x141c4d6c9: imul r8, r15
    r8 = t21;

    // 0x141c4d6cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v2877;

    // 0x141c4d6d4: sub rdi, r8
    rdi = t22;

    // 0x141c4d6d7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x141c4d6de: add rcx, r8
    rcx = t23;

    // 0x141c4d6e1: mov r14, qword ptr [rbp - 0x18]
    r14 = v4057;

    // 0x141c4d6e9: add rcx, rdi
    rcx = v4640;

    // 0x141c4d718: imul r8, r15
    r8 = t24;

    // 0x141c4d71c: mov rsi, r15
    rsi = v3709;

    // 0x141c4d722: sub rdi, r8
    rdi = t25;

    // 0x141c4d728: add rcx, r8
    rcx = t26;

    // 0x141c4d72f: add rcx, rdi
    rcx = v4726;

    // 0x141c4d73c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3899;

    // 0x141c4d7a3: imul r14, rsi
    r14 = t27;

    // 0x141c4d7a7: add rdx, r14
    rdx = t28;

    // 0x141c4d7b7: mov rax, qword ptr [rbp - 0x70]
    rax = v3871;

    // 0x141c4d7bb: sub rax, rbx
    rax = t29;

    // 0x141c4d7be: sub rax, r11
    rax = t30;

    // 0x141c4d7cb: add r14, rax
    r14 = t31;

    // 0x141c4d7ce: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3245;

    // 0x141c4d7d9: add r11, r14
    r11 = v4902;

    // 0x141c4d7dc: mov r8, r13
    r8 = v4330;

    // 0x141c4d7df: imul rdx, r13
    rdx = v4851;

    // 0x141c4d7e3: sub r11, rdx
    r11 = t32;

    // 0x141c4d7f0: add rsi, r11
    rsi = t33;

    // 0x141c4d860: add r13, rcx
    r13 = v5059;

    // 0x141c4d863: imul r11, r8
    r11 = v4981;

    // 0x141c4d877: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3643;

    // 0x141c4d887: mov r13, qword ptr [rbp - 0x28]
    r13 = v2935;

    // 0x141c4d88b: imul r15, r13
    r15 = t34;

    // 0x141c4d88f: sub rdi, r15
    rdi = t35;

    // 0x141c4d897: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x141c4d89b: mov rbx, qword ptr [rbp - 8]
    rbx = v4763;

    // 0x141c4d8a2: add rbx, r15
    rbx = t36;

    // 0x141c4d8a5: add rbx, rdi
    rbx = v5145;

    // 0x141c4d8af: mov rbx, rcx
    rbx = v5133;

    // 0x141c4d8b2: add r9, rdx
    r9 = t37;

    // 0x141c4d8b5: add r9, rsi
    r9 = v5182;

    // 0x141c4d8d2: add rcx, rax
    rcx = v5227;

    // 0x141c4d8e6: mov r12, qword ptr [rbp - 0x78]
    r12 = v3858;

    // 0x141c4d8ea: mov rax, r12
    rax = v5256;

    // 0x141c4d8ed: xor rax, rsi
    rax = t38;

    // 0x141c4d8f0: imul rax, rsi
    rax = t39;

    // 0x141c4d8f4: mov rcx, rax
    rcx = v5267;

    // 0x141c4d8f7: shr rcx, 0x3c
    rcx = t40;

    // 0x141c4d8fb: mov rdx, rax
    rdx = v5267;

    // 0x141c4d8fe: shr rdx, 0x20
    rdx = t41;

    // 0x141c4d902: shr rdx, cl
    rdx = t42;

    // 0x141c4d905: xor rdx, rax
    rdx = t43;

    // 0x141c4d908: mov r8, rdx
    r8 = v5296;

    // 0x141c4d915: mov rdi, r12
    rdi = v5256;

    // 0x141c4d918: xor rdi, rdx
    rdi = t44;

    // 0x141c4d91b: imul rdi, rdx
    rdi = t45;

    // 0x141c4d91f: mov rcx, rdi
    rcx = v5316;

    // 0x141c4d922: shr rcx, 0x3c
    rcx = t46;

    // 0x141c4d926: mov rax, rdi
    rax = v5316;

    // 0x141c4d929: shr rax, 0x20
    rax = t47;

    // 0x141c4d92d: shr rax, cl
    rax = t48;

    // 0x141c4d930: imul r8, rsi
    r8 = t49;

    // 0x141c4d934: xor rax, rdi
    rax = t50;

    // 0x141c4d937: imul rax, rdx
    rax = t51;

    // 0x141c4d945: mov rsi, r12
    rsi = v5256;

    // 0x141c4d948: xor rsi, rdx
    rsi = t52;

    // 0x141c4d94b: imul rsi, rdx
    rsi = t53;

    // 0x141c4d94f: mov rcx, rsi
    rcx = v5371;

    // 0x141c4d952: shr rcx, 0x3c
    rcx = t54;

    // 0x141c4d956: mov rdi, rsi
    rdi = v5371;

    // 0x141c4d959: shr rdi, 0x20
    rdi = t55;

    // 0x141c4d95d: shr rdi, cl
    rdi = t56;

    // 0x141c4d960: xor rdi, rsi
    rdi = t57;

    // 0x141c4d963: imul rdi, rdx
    rdi = t58;

    // 0x141c4d967: xor rdi, rax
    rdi = t59;

    // 0x141c4d974: xor r10, rdi
    r10 = t60;

    // 0x141c4d981: mov rsi, r12
    rsi = v5256;

    // 0x141c4d984: xor rsi, rdx
    rsi = t61;

    // 0x141c4d987: imul rsi, rdx
    rsi = t62;

    // 0x141c4d98b: mov rcx, rsi
    rcx = v5438;

    // 0x141c4d98e: shr rcx, 0x3c
    rcx = t63;

    // 0x141c4d992: mov rdi, rsi
    rdi = v5438;

    // 0x141c4d995: shr rdi, 0x20
    rdi = t64;

    // 0x141c4d999: shr rdi, cl
    rdi = t65;

    // 0x141c4d99c: xor rdi, rsi
    rdi = t66;

    // 0x141c4d99f: imul rdi, rdx
    rdi = t67;

    // 0x141c4d9a3: xor rdi, rax
    rdi = t68;

    // 0x141c4d9b0: xor rcx, rdi
    rcx = t69;

    // 0x141c4d9b3: xor r8, rax
    r8 = t70;

    // 0x141c4d9c4: add rsi, r8
    rsi = t71;

    // 0x141c4d9c9: or rcx, r10
    rcx = t72;

    // 0x141c4d9cc: sete dil
    rdi = t73;

    // 0x141c4d9da: mov r8, r12
    r8 = v5256;

    // 0x141c4d9dd: xor r8, rdx
    r8 = t74;

    // 0x141c4d9e0: imul r8, rdx
    r8 = t75;

    // 0x141c4d9e4: mov rcx, r8
    rcx = v5549;

    // 0x141c4d9e7: shr rcx, 0x3c
    rcx = t76;

    // 0x141c4d9eb: mov r10, r8
    r10 = v5549;

    // 0x141c4d9ee: shr r10, 0x20
    r10 = t77;

    // 0x141c4d9f2: shr r10, cl
    r10 = t78;

    // 0x141c4d9f5: xor r10, r8
    r10 = t79;

    // 0x141c4d9f8: imul r10, rdx
    r10 = t80;

    // 0x141c4d9fc: xor r10, rax
    r10 = t81;

    // 0x141c4da11: sete al
    rax = t82;

    // 0x141c4da14: and eax, edi
    rax = t83;

    // 0x141c4da1a: imul rsi, rax
    rsi = t84;

    // 0x141c4da1e: mov r15, qword ptr [rbp - 0x80]
    r15 = v2820;

    // 0x141c4da25: mov r11, qword ptr [rbp - 0x30]
    r11 = v2862;

    // 0x141c4da36: sub rax, rsi
    rax = t85;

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
    rax = t86;

    // 0x141c4da99: mov rcx, r14
    rcx = v5753;

    // 0x141c4da9c: sub rcx, rax
    rcx = t87;

    // 0x141c4daa9: add r8, rcx
    r8 = t88;

    // 0x141c4daac: and r11b, r13b
    r11 = t89;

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
    rax = t90;

    // 0x141c4db02: sub rcx, r8
    rcx = t91;

    // 0x141c4db05: imul rcx, rax
    rcx = t92;

    // 0x141c4db09: mov r10, rax
    r10 = v5904;

    // 0x141c4db10: lea rax, [r8 + rcx]
    rax = t93;

    // 0x141c4db1e: sub rdx, rax
    rdx = t94;

    // 0x141c4db21: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4db29: sub rsi, r8
    rsi = t95;

    // 0x141c4db2c: sub rsi, rcx
    rsi = t96;

    // 0x141c4db2f: sub rsi, rdx
    rsi = v5959;

    // 0x141c4db3c: add rdi, rsi
    rdi = t97;

    // 0x141c4db3f: mov rsi, r8
    rsi = v5863;

    // 0x141c4db42: add rsi, qword ptr [rbp - 0xe8]
    rsi = t98;

    // 0x141c4db49: add rsi, rcx
    rsi = t99;

    // 0x141c4db4c: add rax, rdx
    rax = v5933;

    // 0x141c4db4f: add rsi, rdx
    rsi = v5995;

    // 0x141c4db52: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3616;

    // 0x141c4db5d: add rax, rdi
    rax = v6003;

    // 0x141c4db60: add rsi, rdi
    rsi = v6011;

    // 0x141c4db63: mov rcx, rsi
    rcx = v6033;

    // 0x141c4db66: neg rax
    rax = t100;

    // 0x141c4db73: add rax, rdx
    rax = t101;

    // 0x141c4db76: add rax, 0x8d894
    rax = t102;

    // 0x141c4db7c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3676;

    // 0x141c4db91: add rcx, rdx
    rcx = t103;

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
    r11 = t104;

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
    rcx = t105;

    // 0x141c4dc0a: add rax, rcx
    rax = t106;

    // 0x141c4dc0d: sub rdx, rcx
    rdx = t107;

    // 0x141c4dc10: sub r11, rcx
    r11 = t108;

    // 0x141c4dc17: add rax, rdx
    rax = v6253;

    // 0x141c4dc1a: mov rcx, r11
    rcx = v6269;

    // 0x141c4dc1d: sub rcx, rdx
    rcx = v6289;

    // 0x141c4dc20: or r8, rsi
    r8 = v6069;

    // 0x141c4dc2b: add rcx, rax
    rcx = v6281;

    // 0x141c4dc3a: mov r14, r12
    r14 = v5256;

    // 0x141c4dc3d: mov ecx, r14d
    rcx = t109;

    // 0x141c4dc40: and ecx, ebx
    rcx = t110;

    // 0x141c4dc47: mov eax, r14d
    rax = t111;

    // 0x141c4dc4a: and eax, edx
    rax = t112;

    // 0x141c4dc4c: add eax, eax
    rax = t113;

    // 0x141c4dc4e: add edx, r14d
    rdx = t114;

    // 0x141c4dc51: and edx, ebx
    rdx = t115;

    // 0x141c4dc53: neg eax
    rax = t116;

    // 0x141c4dc55: lea edi, [r12 + rax]
    rdi = t117;

    // 0x141c4dc59: add edi, 0x94fe1
    rdi = t118;

    // 0x141c4dc5f: and edi, ebx
    rdi = t119;

    // 0x141c4dc61: mov r10, r12
    r10 = v5256;

    // 0x141c4dc64: shr r10, 0x15
    r10 = t120;

    // 0x141c4dc68: mov eax, r10d
    rax = t121;

    // 0x141c4dc6b: and eax, ebx
    rax = t122;

    // 0x141c4dc6d: mov r11, r12
    r11 = v5256;

    // 0x141c4dc70: shr r11, 0x14
    r11 = t123;

    // 0x141c4dc74: and r11d, 0x1e93ce
    r11 = t124;

    // 0x141c4dc80: seta r15b
    r15 = t125;

    // 0x141c4dc8e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4084;

    // 0x141c4dc95: mov r9, qword ptr [rbp - 8]
    r9 = v5153;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    r10 = t126;

    // 0x141c4dca6: mov ecx, r10d
    rcx = t126;

    // 0x141c4dca9: sub ecx, r11d
    rcx = t127;

    // 0x141c4dcac: sub ecx, r15d
    rcx = t128;

    // 0x141c4dcaf: mov r8d, ecx
    r8 = t128;

    // 0x141c4dcb2: shl rcx, 0x15
    rcx = t129;

    // 0x141c4dcb6: or rdi, rcx
    rdi = t130;

    // 0x141c4dcb9: and r8d, ebx
    r8 = t131;

    // 0x141c4dcbc: shr r12, 0x2a
    r12 = t132;

    // 0x141c4dcc0: mov esi, r12d
    rsi = t133;

    // 0x141c4dcc3: and esi, ebx
    rsi = t134;

    // 0x141c4dcc5: mov rdx, r14
    rdx = v6342;

    // 0x141c4dcc8: shr rdx, 0x29
    rdx = t135;

    // 0x141c4dccc: and edx, 0xcda12
    rdx = t136;

    // 0x141c4dcd2: and r10d, ebx
    r10 = t137;

    // 0x141c4dcda: seta cl
    rcx = t138;

    // 0x141c4dce7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5190;

    // 0x141c4dcee: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5235;

    // 0x141c4dcf9: or r11d, r15d
    r11 = t139;

    // 0x141c4dcfc: neg r11d
    r11 = t140;

    // 0x141c4dd09: sete r8b
    r8 = t141;

    // 0x141c4dd0d: mov r11d, r8d
    r11 = t142;

    // 0x141c4dd10: and r11d, r15d
    r11 = t143;

    // 0x141c4dd13: or r11d, ecx
    r11 = t144;

    // 0x141c4dd19: adc r12d, 0x166d09
    r12 = t145;

    // 0x141c4dd20: mov r9d, r12d
    r9 = t145;

    // 0x141c4dd23: sub r9d, edx
    r9 = t146;

    // 0x141c4dd26: sub r9d, r11d
    r9 = t147;

    // 0x141c4dd29: mov r10d, r9d
    r10 = t147;

    // 0x141c4dd2c: shl r9, 0x2a
    r9 = t148;

    // 0x141c4dd3a: and rdi, rax
    rdi = t149;

    // 0x141c4dd3d: or rdi, r9
    rdi = t150;

    // 0x141c4dd40: mov r9, r14
    r9 = v6342;

    // 0x141c4dd43: shr r9, 0x3f
    r9 = t151;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    r9 = t152;

    // 0x141c4dd4b: mov rax, r14
    rax = v6342;

    // 0x141c4dd4e: shr rax, 0x3e
    rax = t153;

    // 0x141c4dd52: xor al, r9b
    rax = t154;

    // 0x141c4dd55: and r10d, ebx
    r10 = t155;

    // 0x141c4dd58: and r12d, ebx
    r12 = t156;

    // 0x141c4dd5e: seta bl
    rbx = t157;

    // 0x141c4dd61: xor bl, al
    rbx = t158;

    // 0x141c4dd63: and r8b, r15b
    r8 = t159;

    // 0x141c4dd66: or cl, r8b
    rcx = t160;

    // 0x141c4dd69: or r11d, edx
    r11 = t161;

    // 0x141c4dd6c: neg r11d
    r11 = t162;

    // 0x141c4dd76: sete al
    rax = t163;

    // 0x141c4dd79: and al, cl
    rax = t164;

    // 0x141c4dd7e: seta cl
    rcx = t165;

    // 0x141c4dd81: or cl, al
    rcx = t166;

    // 0x141c4dd83: xor cl, bl
    rcx = t167;

    // 0x141c4dd85: movzx eax, cl
    rax = t168;

    // 0x141c4dd88: shl rax, 0x3f
    rax = t169;

    // 0x141c4dd8c: btr rdi, 0x3f
    rdi = t170;

    // 0x141c4dd91: or rdi, rax
    rdi = t171;

    // 0x141c4dd94: mov rax, rdi
    rax = v6893;

    // 0x141c4dd97: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3912;

    // 0x141c4dd9e: sub rax, rdx
    rax = t172;

    // 0x141c4dda1: mov r10, qword ptr [rbp - 0x18]
    r10 = v5639;

    // 0x141c4dda5: imul rax, r10
    rax = v6904;

    // 0x141c4dda9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3832;

    // 0x141c4ddb0: sub rsi, rdx
    rsi = t173;

    // 0x141c4ddb3: sub rsi, rax
    rsi = t174;

    // 0x141c4ddb6: mov rcx, rsi
    rcx = v6928;

    // 0x141c4ddb9: mov r9, qword ptr [rbp - 0x20]
    r9 = v6193;

    // 0x141c4ddbd: imul rcx, r9
    rcx = t175;

    // 0x141c4ddc1: add rax, rcx
    rax = t176;

    // 0x141c4ddc4: sub rsi, rcx
    rsi = t177;

    // 0x141c4ddc7: mov rcx, rdx
    rcx = v6902;

    // 0x141c4ddca: add rcx, rax
    rcx = t178;

    // 0x141c4ddcd: neg rax
    rax = t179;

    // 0x141c4ddd0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3645;

    // 0x141c4ddd8: add rcx, rax
    rcx = v6962;

    // 0x141c4dddb: sub rsi, rax
    rsi = v6952;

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
    rbx = t180;

    // 0x141c4de0c: mov rax, r9
    rax = v6938;

    // 0x141c4de0f: mov r11, r9
    r11 = v6938;

    // 0x141c4de12: or rax, rbx
    rax = t181;

    // 0x141c4de15: imul rax, rsi
    rax = t182;

    // 0x141c4de19: mov r8, qword ptr [rbp - 0x108]
    r8 = v4174;

    // 0x141c4de20: sub r8, rcx
    r8 = v7072;

    // 0x141c4de23: add rcx, rax
    rcx = v7068;

    // 0x141c4de26: sub r8, rax
    r8 = t183;

    // 0x141c4de29: sub rsi, rax
    rsi = t184;

    // 0x141c4de30: add rcx, r8
    rcx = v7082;

    // 0x141c4de33: mov rax, rsi
    rax = v7098;

    // 0x141c4de36: sub rax, r8
    rax = v7118;

    // 0x141c4de3d: add rax, rcx
    rax = v7110;

    // 0x141c4de55: imul rcx, rdi
    rcx = t185;

    // 0x141c4de59: sub rdi, r14
    rdi = t186;

    // 0x141c4de5c: imul rdi, r10
    rdi = v7159;

    // 0x141c4de60: sub rcx, r14
    rcx = t187;

    // 0x141c4de63: sub rcx, rdi
    rcx = t188;

    // 0x141c4de6b: add rcx, rdi
    rcx = v7167;

    // 0x141c4de6e: mov rsi, r14
    rsi = v6342;

    // 0x141c4de71: lea rdx, [rcx + r14]
    rdx = t189;

    // 0x141c4de75: imul rsi, rax
    rsi = t190;

    // 0x141c4de79: sub rsi, rcx
    rsi = t191;

    // 0x141c4de7c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t192;

    // 0x141c4de81: add rdx, rsi
    rdx = t193;

    // 0x141c4de84: add rsi, rcx
    rsi = t194;

    // 0x141c4de87: neg rsi
    rsi = t195;

    // 0x141c4de92: add rsi, rdx
    rsi = v7219;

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
    rax = t196;

    // 0x141c4dec7: and rdx, r15
    rdx = t197;

    // 0x141c4deca: mov rsi, r14
    rsi = v7270;

    // 0x141c4decd: shr rsi, 0x2a
    rsi = t198;

    // 0x141c4ded1: mov rdi, r8
    rdi = v7266;

    // 0x141c4deda: or ebx, esi
    rbx = t199;

    // 0x141c4dedf: adc edi, esi
    rdi = t200;

    // 0x141c4dee7: sbb edi, ebx
    rdi = t201;

    // 0x141c4dee9: shl rdi, 0x2a
    rdi = t202;

    // 0x141c4deed: or rdi, rcx
    rdi = v7378;

    // 0x141c4def0: mov r9, r8
    r9 = v7266;

    // 0x141c4def3: sub r9, rdi
    r9 = t203;

    // 0x141c4def6: imul r9, r10
    r9 = v7394;

    // 0x141c4defa: add r9, rdi
    r9 = t204;

    // 0x141c4df00: or edx, r14d
    rdx = t205;

    // 0x141c4df03: lea ecx, [r8 + r14]
    rcx = t206;

    // 0x141c4df07: mov eax, ecx
    rax = t206;

    // 0x141c4df0b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3886;

    // 0x141c4df12: sub r13, r9
    r13 = t207;

    // 0x141c4df1c: imul r13, r11
    r13 = t208;

    // 0x141c4df2a: and eax, edx
    rax = t209;

    // 0x141c4df2e: mov rdi, r14
    rdi = v7270;

    // 0x141c4df31: shr rdi, 0x18
    rdi = t210;

    // 0x141c4df35: mov r15, r8
    r15 = v7266;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    r11 = t211;

    // 0x141c4df46: or r15d, edi
    r15 = t212;

    // 0x141c4df4d: seta bl
    rbx = t213;

    // 0x141c4df54: seta sil
    rsi = t214;

    // 0x141c4df58: add r11d, ebx
    r11 = t215;

    // 0x141c4df5b: mov eax, r11d
    rax = t215;

    // 0x141c4df5e: and eax, edx
    rax = t216;

    // 0x141c4df60: sub r11d, r15d
    r11 = t217;

    // 0x141c4df63: sub r11d, esi
    r11 = t218;

    // 0x141c4df66: and edx, r11d
    rdx = t219;

    // 0x141c4df69: shl r11, 0x18
    r11 = t220;

    // 0x141c4df6d: or rcx, r11
    rcx = v7605;

    // 0x141c4df70: shr r14, 0x30
    r14 = t221;

    // 0x141c4df7b: or r11d, r14d
    r11 = t222;

    // 0x141c4df84: seta r12b
    r12 = t223;

    // 0x141c4df88: add edi, ebx
    rdi = t224;

    // 0x141c4df93: sete r10b
    r10 = t225;

    // 0x141c4df97: and r10d, ebx
    r10 = t226;

    // 0x141c4df9a: or r10d, r12d
    r10 = t227;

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
    rdi = t228;

    // 0x141c4dfd4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7247;

    // 0x141c4dfdc: add r15d, esi
    r15 = t229;

    // 0x141c4dfdf: neg r15d
    r15 = t230;

    // 0x141c4dfeb: sete al
    rax = t231;

    // 0x141c4dfee: and eax, esi
    rax = t232;

    // 0x141c4dff0: or eax, edi
    rax = t233;

    // 0x141c4dff2: add eax, r11d
    rax = t234;

    // 0x141c4dff5: add r8d, r14d
    r8 = t235;

    // 0x141c4dff8: add r8d, r10d
    r8 = t236;

    // 0x141c4dffb: sub r8d, eax
    r8 = t237;

    // 0x141c4e008: and rax, rcx
    rax = t238;

    // 0x141c4e00b: shl r8, 0x30
    r8 = t239;

    // 0x141c4e00f: sub rax, r9
    rax = t240;

    // 0x141c4e012: add rax, r8
    rax = t241;

    // 0x141c4e015: lea rcx, [r9 + r13]
    rcx = t242;

    // 0x141c4e019: sub rax, r13
    rax = t243;

    // 0x141c4e01c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7439;

    // 0x141c4e023: sub rdx, r13
    rdx = t244;

    // 0x141c4e02b: add rcx, rax
    rcx = v7903;

    // 0x141c4e02e: sub rdx, rax
    rdx = v7915;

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

    // 0x141c4e0b1: add rdx, rdi
    rdx = v8085;

    // 0x141c4e0b4: add rax, rdi
    rax = v8085;

    // 0x141c4e0b7: sub rsi, rdi
    rsi = v8075;

    // 0x141c4e0bd: mov r8, qword ptr [rbp - 0x140]
    r8 = v3658;

    // 0x141c4e0c8: add rdx, rax
    rdx = v8123;

    // 0x141c4e0cb: sub rsi, rax
    rsi = v8105;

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
    rsi = t245;

    // 0x141c4e13b: imul rsi, r11
    rsi = v8230;

    // 0x141c4e13f: sub rdx, r9
    rdx = t246;

    // 0x141c4e142: sub rdx, rsi
    rdx = t247;

    // 0x141c4e14f: add rdi, rdx
    rdi = t248;

    // 0x141c4e156: add rdi, rsi
    rdi = v8238;

    // 0x141c4e159: imul rcx, r9
    rcx = t249;

    // 0x141c4e15d: sub rcx, rdi
    rcx = t250;

    // 0x141c4e160: imul rcx, r10
    rcx = t251;

    // 0x141c4e164: add rcx, rdi
    rcx = t252;

    // 0x141c4e167: add r9, rcx
    r9 = t253;

    // 0x141c4e16a: neg rcx
    rcx = t254;

    // 0x141c4e175: add rcx, r9
    rcx = v8304;

    // 0x141c4e17f: mov r15, qword ptr [rbp - 8]
    r15 = v7039;

    // 0x141c4e183: or r15, r10
    r15 = t255;

    // 0x141c4e186: or r15, r8
    r15 = v8345;

    // 0x141c4e189: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5494;

    // 0x141c4e18d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5753;

    // 0x141c4e191: sub rsi, rdx
    rsi = t256;

    // 0x141c4e19e: add rcx, rsi
    rcx = t257;

    // 0x141c4e1a5: add rcx, rdx
    rcx = v8359;

    // 0x141c4e1b2: sub rdx, rcx
    rdx = t258;

    // 0x141c4e1b5: imul rdx, r10
    rdx = t259;

    // 0x141c4e1b9: add rdx, rcx
    rdx = t260;

    // 0x141c4e1bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5882;

    // 0x141c4e1c0: sub rsi, rdx
    rsi = t261;

    // 0x141c4e1cd: add rcx, rsi
    rcx = t262;

    // 0x141c4e1d0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3616;

    // 0x141c4e1db: add rcx, rdx
    rcx = v8407;

    // 0x141c4e1de: mov r14, qword ptr [rbp - 0x38]
    r14 = v5611;

    // 0x141c4e1e2: mov rdx, r14
    rdx = v8449;

    // 0x141c4e1ef: imul r14, rsi
    r14 = t263;

    // 0x141c4e1fd: add rsi, r14
    rsi = t264;

    // 0x141c4e200: imul rsi, r11
    rsi = v8461;

    // 0x141c4e204: sub r14, rsi
    r14 = t265;

    // 0x141c4e211: add rdi, r14
    rdi = t266;

    // 0x141c4e214: imul rdi, qword ptr [rbp - 0x20]
    rdi = t267;

    // 0x141c4e219: sub r14, rdi
    r14 = t268;

    // 0x141c4e226: add r8, r14
    r8 = t269;

    // 0x141c4e229: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4e231: sub r14, r8
    r14 = v8495;

    // 0x141c4e23e: lea r11, [r14 + r10]
    r11 = t270;

    // 0x141c4e242: add r11, 0x65606
    r11 = t271;

    // 0x141c4e257: sub r9, rcx
    r9 = t272;

    // 0x141c4e25a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3676;

    // 0x141c4e265: sub r14, r11
    r14 = v8519;

    // 0x141c4e272: add r14, r10
    r14 = t273;

    // 0x141c4e279: or rbx, r12
    rbx = v8006;

    // 0x141c4e27c: or rbx, r15
    rbx = v8352;

    // 0x141c4e286: mov r12, qword ptr [rbp - 0x150]
    r12 = v2807;

    // 0x141c4e28d: sub r12, r15
    r12 = v8597;

    // 0x141c4e290: imul rbx, r12
    rbx = t274;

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
    r15 = t275;

    // 0x141c4e2c1: mov rbx, r15
    rbx = v8656;

    // 0x141c4e2c4: imul rbx, qword ptr [rbp - 0x20]
    rbx = t276;

    // 0x141c4e2c9: add rax, rbx
    rax = t277;

    // 0x141c4e2cc: add r12, rax
    r12 = v8670;

    // 0x141c4e2cf: neg rax
    rax = t278;

    // 0x141c4e2d6: sub r15, rbx
    r15 = t279;

    // 0x141c4e2d9: add r12, rax
    r12 = v8678;

    // 0x141c4e2dc: sub r15, rax
    r15 = v8698;

    // 0x141c4e2e4: add r15, r12
    r15 = v8706;

    // 0x141c4e2ee: add rcx, qword ptr [rbp - 0xe8]
    rcx = t280;

    // 0x141c4e2ff: add rax, rcx
    rax = t281;

    // 0x141c4e302: add rax, r9
    rax = v8755;

    // 0x141c4e316: imul rdx, rax
    rdx = t282;

    // 0x141c4e31a: add rdx, qword ptr [rbp - 0x128]
    rdx = t283;

    // 0x141c4e321: add rdx, rsi
    rdx = t284;

    // 0x141c4e324: add rdx, rdi
    rdx = t285;

    // 0x141c4e327: add rdx, r8
    rdx = v8804;

    // 0x141c4e32a: add rdx, r11
    rdx = v8812;

    // 0x141c4e32d: add rdx, r14
    rdx = v8820;

    // 0x141c4e33a: add rax, rdx
    rax = t286;

    // 0x141c4e33d: add rax, qword ptr [rbp - 0x30]
    rax = t287;

    // 0x141c4e341: mov r12, r10
    r12 = v8619;

    // 0x141c4e34b: pop rbp
    rbp = v2057;

    // 0x14048f280: mov rsp, r12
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

    // 0x1401b2b62: mov rdi, r8
    rdi = v8888;

    // 0x1401b2b65: mov rsi, rdx
    rsi = v8938;

    // 0x1401b2b6d: mov rbx, qword ptr [rsp + 0xd0]
    rbx = v4574;

    // 0x1401b2b75: mov rax, qword ptr [rsp + 0xc8]
    rax = v4748;

    // 0x1401b2b82: mov eax, dword ptr [rsp + 0xc0]
    rax = 0x0;

    // 0x1401b2b9d: imul r8, rdx
    r8 = t288;

    // 0x1401b2ba1: mov rbp, r8
    rbp = v9100;

    // 0x1401b2ba4: shr rbp, 0x20
    rbp = t289;

    // 0x1401b2ba8: mov rcx, r8
    rcx = v9100;

    // 0x1401b2bab: shr rcx, 0x3c
    rcx = t290;

    // 0x1401b2baf: shr rbp, cl
    rbp = t291;

    // 0x1401b2bb2: xor rbp, r8
    rbp = t292;

    // 0x1401b2bb5: imul rbp, rdx
    rbp = t293;

    // 0x1401b2bb9: xor rbp, rdi
    rbp = t294;

    // 0x1401b2bbc: mov r13, qword ptr [rbx + 0x660]
    r13 = 0x0;

    // 0x1401b2bcd: imul rcx, rbp
    rcx = t295;

    // 0x1401b2bdb: xor r12, rdi
    r12 = t296;

    // 0x1401b2bde: xor r12, rcx
    r12 = t297;

    // 0x1401b2be1: imul r14, rbp
    r14 = t298;

    // 0x1401b2bec: sub r10, r14
    r10 = t299;

    // 0x1401b2bf8: lea r15, [rsp + 0x38]
    r15 = 0x7fff001fef98;

    // 0x1401b2bfd: mov rcx, rbx
    rcx = v9079;

    // 0x1401b2c00: mov rdx, r15
    rdx = v9203;

    // 0x1401b2c03: xor r8d, r8d
    r8 = 0x0;

    // 0x1401b2c06: mov r9, r12
    r9 = v9164;

    // 0x1401b2c09: call r10
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045e6ba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a0f5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a0f70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c4d095: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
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
    *(uint8_t*)0x7fff001fece7 = t384;
    *(uint8_t*)0x7fff001fece6 = t385;
    *(uint8_t*)0x7fff001fece5 = t386;
    *(uint8_t*)0x7fff001fece4 = t387;
    *(uint8_t*)0x7fff001fece3 = t388;
    *(uint8_t*)0x7fff001fece2 = t389;
    *(uint8_t*)0x7fff001fece1 = t390;
    *(uint64_t*)0x7fff001fece0 = v2807;

    // 0x141c4d0e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1266be3abdd2bb0f;

    // 0x141c4d0f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1266be3abdd2bb10;

    // 0x141c4d0fc: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x141c4d10a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141c4d128: shr edx, 0x1f
    *(bytes<0>*)<sym> = t391;

    // 0x141c4d12b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x141c4d13b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfbc4de3292900b74;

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
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x141c4d3b4: and ecx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x141c4d3e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t402;
    *(uint8_t*)0x7fff001fecfe = t403;
    *(uint8_t*)0x7fff001fecfd = t404;
    *(uint8_t*)0x7fff001fecfc = t405;
    *(uint8_t*)0x7fff001fecfb = t406;
    *(uint8_t*)0x7fff001fecfa = t407;
    *(uint8_t*)0x7fff001fecf9 = t408;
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
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v3819;

    // 0x141c4d403: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t416;
    *(uint8_t*)0x7fff001fed96 = t417;
    *(uint8_t*)0x7fff001fed95 = t418;
    *(uint8_t*)0x7fff001fed94 = t419;
    *(uint8_t*)0x7fff001fed93 = t420;
    *(uint8_t*)0x7fff001fed92 = t421;
    *(uint8_t*)0x7fff001fed91 = t422;
    *(uint64_t*)0x7fff001fed90 = v3832;

    // 0x141c4d40e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3845;

    // 0x141c4d419: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v3858;

    // 0x141c4d424: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t430;
    *(uint8_t*)0x7fff001fedc6 = t431;
    *(uint8_t*)0x7fff001fedc5 = t432;
    *(uint8_t*)0x7fff001fedc4 = t433;
    *(uint8_t*)0x7fff001fedc3 = t434;
    *(uint8_t*)0x7fff001fedc2 = t435;
    *(uint8_t*)0x7fff001fedc1 = t436;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x141c4d436: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t437;
    *(uint8_t*)0x7fff001fed86 = t438;
    *(uint8_t*)0x7fff001fed85 = t439;
    *(uint8_t*)0x7fff001fed84 = t440;
    *(uint8_t*)0x7fff001fed83 = t441;
    *(uint8_t*)0x7fff001fed82 = t442;
    *(uint8_t*)0x7fff001fed81 = t443;
    *(uint64_t*)0x7fff001fed80 = v3886;

    // 0x141c4d444: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t444;
    *(uint8_t*)0x7fff001fed5e = t445;
    *(uint8_t*)0x7fff001fed5d = t446;
    *(uint8_t*)0x7fff001fed5c = t447;
    *(uint8_t*)0x7fff001fed5b = t448;
    *(uint8_t*)0x7fff001fed5a = t449;
    *(uint8_t*)0x7fff001fed59 = t450;
    *(uint64_t*)0x7fff001fed58 = v3899;

    // 0x141c4d452: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t455;
    *(uint8_t*)0x7fff001fed22 = t456;
    *(uint8_t*)0x7fff001fed21 = t457;
    *(uint64_t*)0x7fff001fed20 = v3912;

    // 0x141c4d460: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t458;
    *(uint8_t*)0x7fff001fed16 = t459;
    *(uint8_t*)0x7fff001fed15 = t460;
    *(uint8_t*)0x7fff001fed14 = t461;
    *(uint8_t*)0x7fff001fed13 = t462;
    *(uint8_t*)0x7fff001fed12 = t463;
    *(uint8_t*)0x7fff001fed11 = t464;
    *(uint64_t*)0x7fff001fed10 = v3925;

    // 0x141c4d46e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t465;
    *(uint8_t*)0x7fff001fecee = t466;
    *(uint8_t*)0x7fff001feced = t467;
    *(uint8_t*)0x7fff001fecec = t468;
    *(uint8_t*)0x7fff001feceb = t469;
    *(uint8_t*)0x7fff001fecea = t470;
    *(uint8_t*)0x7fff001fece9 = t471;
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
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4574;

    // 0x141c4d743: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001ff02f = t472;
    *(uint8_t*)0x7fff001ff02e = t473;
    *(uint8_t*)0x7fff001ff02d = t474;
    *(uint8_t*)0x7fff001ff02c = t475;
    *(uint8_t*)0x7fff001ff02b = t476;
    *(uint8_t*)0x7fff001ff02a = t477;
    *(uint8_t*)0x7fff001ff029 = t478;
    *(uint64_t*)0x7fff001ff028 = v4748;

    // 0x141c4d754: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4763;

    // 0x141c4d80d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xf1;
    *(uint8_t*)0x7fff001fedb5 = 0xfe;
    *(uint8_t*)0x7fff001fedb4 = 0xb7;
    *(uint8_t*)0x7fff001fedb3 = 0x5a;
    *(uint8_t*)0x7fff001fedb2 = 0xf6;
    *(uint8_t*)0x7fff001fedb1 = 0xb0;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x141c4d83b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x7c;
    *(uint8_t*)0x7fff001fedc6 = 0x68;
    *(uint8_t*)0x7fff001fedc5 = 0x7d;
    *(uint8_t*)0x7fff001fedc4 = 0x1f;
    *(uint8_t*)0x7fff001fedc3 = 0xb8;
    *(uint8_t*)0x7fff001fedc2 = 0x5e;
    *(uint8_t*)0x7fff001fedc1 = 0xe;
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
    *(uint8_t*)0x7fff001fee2f = t479;
    *(uint8_t*)0x7fff001fee2e = t480;
    *(uint8_t*)0x7fff001fee2d = t481;
    *(uint8_t*)0x7fff001fee2c = t482;
    *(uint8_t*)0x7fff001fee2b = t483;
    *(uint8_t*)0x7fff001fee2a = t484;
    *(uint8_t*)0x7fff001fee29 = t485;
    *(uint64_t*)0x7fff001fee28 = v5153;

    // 0x141c4d8b8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t486;
    *(uint8_t*)0x7fff001fed3e = t487;
    *(uint8_t*)0x7fff001fed3d = t488;
    *(uint8_t*)0x7fff001fed3c = t489;
    *(uint8_t*)0x7fff001fed3b = t490;
    *(uint8_t*)0x7fff001fed3a = t491;
    *(uint8_t*)0x7fff001fed39 = t492;
    *(uint64_t*)0x7fff001fed38 = v5190;

    // 0x141c4d8d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint64_t*)0x7fff001fed40 = v5235;

    // 0x141c4d9b6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t493;
    *(uint8_t*)0x7fff001fedf6 = t494;
    *(uint8_t*)0x7fff001fedf5 = t495;
    *(uint8_t*)0x7fff001fedf4 = t496;
    *(uint8_t*)0x7fff001fedf3 = t497;
    *(uint8_t*)0x7fff001fedf2 = t498;
    *(uint8_t*)0x7fff001fedf1 = t499;
    *(uint64_t*)0x7fff001fedf0 = v5494;

    // 0x141c4da09: cmp r10, rax
    *(bytes<0>*)<sym> = t500;

    // 0x141c4da14: and eax, edi
    *(bytes<0>*)<sym> = t501;

    // 0x141c4da16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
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
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x141c4db0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v5904;

    // 0x141c4db97: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v6085;

    // 0x141c4dbed: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t525;
    *(uint8_t*)0x7fff001fee16 = t526;
    *(uint8_t*)0x7fff001fee15 = t527;
    *(uint8_t*)0x7fff001fee14 = t528;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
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
    *(uint8_t*)0x7fff001fed9f = t529;
    *(uint8_t*)0x7fff001fed9e = t530;
    *(uint8_t*)0x7fff001fed9d = t531;
    *(uint8_t*)0x7fff001fed9c = t532;
    *(uint8_t*)0x7fff001fed9b = t533;
    *(uint8_t*)0x7fff001fed9a = t534;
    *(uint8_t*)0x7fff001fed99 = t535;
    *(uint64_t*)0x7fff001fed98 = v6321;

    // 0x141c4dc3d: mov ecx, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x141c4dc40: and ecx, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x141c4dc47: mov eax, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x141c4dc4a: and eax, edx
    *(bytes<0>*)<sym> = t538;

    // 0x141c4dc4c: add eax, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141c4dc4e: add edx, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x141c4dc51: and edx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x141c4dc53: neg eax
    *(bytes<0>*)<sym> = t542;

    // 0x141c4dc55: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t543;

    // 0x141c4dc59: add edi, 0x94fe1
    *(bytes<0>*)<sym> = t544;

    // 0x141c4dc5f: and edi, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141c4dc68: mov eax, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x141c4dc6b: and eax, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x141c4dc74: and r11d, 0x1e93ce
    *(bytes<0>*)<sym> = t548;

    // 0x141c4dc7e: cmp edi, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141c4dc99: mov dword ptr [rsi + r9], r8d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x141c4dc9d: cmp edx, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    *(bytes<0>*)<sym> = t551;

    // 0x141c4dca9: sub ecx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x141c4dcac: sub ecx, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x141c4dcb9: and r8d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x141c4dcc0: mov esi, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x141c4dcc3: and esi, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141c4dccc: and edx, 0xcda12
    *(bytes<0>*)<sym> = t557;

    // 0x141c4dcd2: and r10d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x141c4dcd7: cmp r8d, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x141c4dcf5: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x2b;
    *(uint64_t*)0x7fff001ff008 = v6615;

    // 0x141c4dcf9: or r11d, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x141c4dcfc: neg r11d
    *(bytes<0>*)<sym> = t561;

    // 0x141c4dd02: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t562;

    // 0x141c4dd0d: mov r11d, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x141c4dd10: and r11d, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x141c4dd13: or r11d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x141c4dd16: cmp r10d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141c4dd19: adc r12d, 0x166d09
    *(bytes<0>*)<sym> = t567;

    // 0x141c4dd23: sub r9d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x141c4dd26: sub r9d, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t570;

    // 0x141c4dd55: and r10d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x141c4dd58: and r12d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x141c4dd5b: cmp esi, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x141c4dd69: or r11d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x141c4dd6c: neg r11d
    *(bytes<0>*)<sym> = t575;

    // 0x141c4dd6f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t576;

    // 0x141c4dd7b: cmp r10d, r12d
    *(bytes<0>*)<sym> = t577;

    // 0x141c4dd85: movzx eax, cl
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x141c4dde9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t580;
    *(uint8_t*)0x7fff001fed96 = t581;
    *(uint8_t*)0x7fff001fed95 = t582;
    *(uint8_t*)0x7fff001fed94 = t583;
    *(uint8_t*)0x7fff001fed93 = t584;
    *(uint8_t*)0x7fff001fed92 = t585;
    *(uint8_t*)0x7fff001fed91 = t586;
    *(uint64_t*)0x7fff001fed90 = v7006;

    // 0x141c4de08: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t587;
    *(uint8_t*)0x7fff001fee2e = t588;
    *(uint8_t*)0x7fff001fee2d = t589;
    *(uint8_t*)0x7fff001fee2c = t590;
    *(uint8_t*)0x7fff001fee2b = t591;
    *(uint8_t*)0x7fff001fee2a = t592;
    *(uint8_t*)0x7fff001fee29 = t593;
    *(uint64_t*)0x7fff001fee28 = v7039;

    // 0x141c4de40: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t594;
    *(uint8_t*)0x7fff001fed8e = t595;
    *(uint8_t*)0x7fff001fed8d = t596;
    *(uint8_t*)0x7fff001fed8c = t597;
    *(uint8_t*)0x7fff001fed8b = t598;
    *(uint8_t*)0x7fff001fed8a = t599;
    *(uint8_t*)0x7fff001fed89 = t600;
    *(uint64_t*)0x7fff001fed88 = v7132;

    // 0x141c4de95: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t601;
    *(uint8_t*)0x7fff001fedbe = t602;
    *(uint8_t*)0x7fff001fedbd = t603;
    *(uint8_t*)0x7fff001fedbc = t604;
    *(uint8_t*)0x7fff001fedbb = t605;
    *(uint8_t*)0x7fff001fedba = t606;
    *(uint8_t*)0x7fff001fedb9 = t607;
    *(uint64_t*)0x7fff001fedb8 = v7247;

    // 0x141c4deda: or ebx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x141c4dedc: cmp rdx, rax
    *(bytes<0>*)<sym> = t609;

    // 0x141c4dedf: adc edi, esi
    *(bytes<0>*)<sym> = t610;

    // 0x141c4dee4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7302;

    // 0x141c4dee7: sbb edi, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x141c4df00: or edx, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x141c4df03: lea ecx, [r8 + r14]
    *(bytes<0>*)<sym> = t612;

    // 0x141c4df15: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t613;
    *(uint8_t*)0x7fff001fed86 = t614;
    *(uint8_t*)0x7fff001fed85 = t615;
    *(uint8_t*)0x7fff001fed84 = t616;
    *(uint8_t*)0x7fff001fed83 = t617;
    *(uint8_t*)0x7fff001fed82 = t618;
    *(uint8_t*)0x7fff001fed81 = t619;
    *(uint64_t*)0x7fff001fed80 = v7439;

    // 0x141c4df2a: and eax, edx
    *(bytes<0>*)<sym> = t620;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t621;

    // 0x141c4df46: or r15d, edi
    *(bytes<0>*)<sym> = t621;

    // 0x141c4df4b: cmp esi, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141c4df52: cmp ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141c4df58: add r11d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x141c4df5e: and eax, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141c4df60: sub r11d, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x141c4df63: sub r11d, esi
    *(bytes<0>*)<sym> = t626;

    // 0x141c4df66: and edx, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x141c4df7b: or r11d, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x141c4df81: cmp r10d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141c4df88: add edi, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x141c4df8d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t631;

    // 0x141c4df97: and r10d, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x141c4df9a: or r10d, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x141c4df9f: cmp edx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x141c4dfac: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v7718;

    // 0x141c4dfb6: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v7731;

    // 0x141c4dfc1: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t649;
    *(uint8_t*)0x7fff001fee76 = t650;
    *(uint8_t*)0x7fff001fee75 = t651;
    *(uint8_t*)0x7fff001fee74 = t652;
    *(uint8_t*)0x7fff001fee73 = t653;
    *(uint8_t*)0x7fff001fee72 = t654;
    *(uint8_t*)0x7fff001fee71 = t655;
    *(uint64_t*)0x7fff001fee70 = v7744;

    // 0x141c4dfcc: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t656;
    *(uint8_t*)0x7fff001fee8e = t657;
    *(uint8_t*)0x7fff001fee8d = t658;
    *(uint8_t*)0x7fff001fee8c = t659;
    *(uint8_t*)0x7fff001fee8b = t660;
    *(uint8_t*)0x7fff001fee8a = t661;
    *(uint8_t*)0x7fff001fee89 = t662;
    *(uint64_t*)0x7fff001fee88 = v7757;

    // 0x141c4dfd8: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t663;
    *(uint8_t*)0x7fff001fee96 = t664;
    *(uint8_t*)0x7fff001fee95 = t665;
    *(uint8_t*)0x7fff001fee94 = t666;
    *(uint8_t*)0x7fff001fee93 = t667;
    *(uint8_t*)0x7fff001fee92 = t668;
    *(uint8_t*)0x7fff001fee91 = t669;
    *(uint64_t*)0x7fff001fee90 = v7772;

    // 0x141c4dfdc: add r15d, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141c4dfdf: neg r15d
    *(bytes<0>*)<sym> = t671;

    // 0x141c4dfe4: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t672;

    // 0x141c4dfee: and eax, esi
    *(bytes<0>*)<sym> = t673;

    // 0x141c4dff0: or eax, edi
    *(bytes<0>*)<sym> = t674;

    // 0x141c4dff2: add eax, r11d
    *(bytes<0>*)<sym> = t675;

    // 0x141c4dff5: add r8d, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x141c4dff8: add r8d, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x141c4dffb: sub r8d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x141c4e039: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t678;
    *(uint8_t*)0x7fff001fef2e = t679;
    *(uint8_t*)0x7fff001fef2d = t680;
    *(uint8_t*)0x7fff001fef2c = t681;
    *(uint8_t*)0x7fff001fef2b = t682;
    *(uint8_t*)0x7fff001fef2a = t683;
    *(uint8_t*)0x7fff001fef29 = t684;
    *(uint64_t*)0x7fff001fef28 = v7947;

    // 0x141c4e0e6: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8157;

    // 0x141c4e0f4: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t685;
    *(uint8_t*)0x7fff001fef3e = t686;
    *(uint8_t*)0x7fff001fef3d = t687;
    *(uint8_t*)0x7fff001fef3c = t688;
    *(uint8_t*)0x7fff001fef3b = t689;
    *(uint8_t*)0x7fff001fef3a = t690;
    *(uint8_t*)0x7fff001fef39 = t691;
    *(uint64_t*)0x7fff001fef38 = v8176;

    // 0x141c4e178: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t692;
    *(uint8_t*)0x7fff001fef46 = t693;
    *(uint8_t*)0x7fff001fef45 = t694;
    *(uint8_t*)0x7fff001fef44 = t695;
    *(uint8_t*)0x7fff001fef43 = t696;
    *(uint8_t*)0x7fff001fef42 = t697;
    *(uint8_t*)0x7fff001fef41 = t698;
    *(uint64_t*)0x7fff001fef40 = v8324;

    // 0x141c4e29e: mov qword ptr [r10 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t699;
    *(uint8_t*)0x7fff001fef66 = t700;
    *(uint8_t*)0x7fff001fef65 = t701;
    *(uint8_t*)0x7fff001fef64 = t702;
    *(uint8_t*)0x7fff001fef63 = t703;
    *(uint8_t*)0x7fff001fef62 = t704;
    *(uint8_t*)0x7fff001fef61 = t705;
    *(uint64_t*)0x7fff001fef60 = v8611;

    // 0x141c4e2e7: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t706;
    *(uint8_t*)0x7fff001fefb6 = t707;
    *(uint8_t*)0x7fff001fefb5 = t708;
    *(uint8_t*)0x7fff001fefb4 = t709;
    *(uint8_t*)0x7fff001fefb3 = t710;
    *(uint8_t*)0x7fff001fefb2 = t711;
    *(uint8_t*)0x7fff001fefb1 = t712;
    *(uint64_t*)0x7fff001fefb0 = v8726;

    // 0x141c4e305: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t713;
    *(uint8_t*)0x7fff001fefde = t714;
    *(uint8_t*)0x7fff001fefdd = t715;
    *(uint8_t*)0x7fff001fefdc = t716;
    *(uint8_t*)0x7fff001fefdb = t717;
    *(uint8_t*)0x7fff001fefda = t718;
    *(uint8_t*)0x7fff001fefd9 = t719;
    *(uint64_t*)0x7fff001fefd8 = v8763;

    // 0x14048f283: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x14048f288;

    // 0x14048f290: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x14048f294;

    // 0x1401b2b52: push r15
    *(uint8_t*)0x7fff001feff7 = t720;
    *(uint8_t*)0x7fff001feff6 = t721;
    *(uint8_t*)0x7fff001feff5 = t722;
    *(uint8_t*)0x7fff001feff4 = t723;
    *(uint8_t*)0x7fff001feff3 = t724;
    *(uint8_t*)0x7fff001feff2 = t725;
    *(uint8_t*)0x7fff001feff1 = t726;
    *(uint64_t*)0x7fff001feff0 = v8918;

    // 0x1401b2b54: push r14
    *(uint8_t*)0x7fff001fefef = t727;
    *(uint8_t*)0x7fff001fefee = t728;
    *(uint8_t*)0x7fff001fefed = t729;
    *(uint8_t*)0x7fff001fefec = t730;
    *(uint8_t*)0x7fff001fefeb = t731;
    *(uint8_t*)0x7fff001fefea = t732;
    *(uint8_t*)0x7fff001fefe9 = t733;
    *(uint64_t*)0x7fff001fefe8 = v8894;

    // 0x1401b2b56: push r13
    *(uint8_t*)0x7fff001fefe7 = t734;
    *(uint8_t*)0x7fff001fefe6 = t735;
    *(uint8_t*)0x7fff001fefe5 = t736;
    *(uint8_t*)0x7fff001fefe4 = t737;
    *(uint8_t*)0x7fff001fefe3 = t738;
    *(uint8_t*)0x7fff001fefe2 = t739;
    *(uint8_t*)0x7fff001fefe1 = t740;
    *(uint64_t*)0x7fff001fefe0 = v8916;

    // 0x1401b2b58: push r12
    *(uint8_t*)0x7fff001fefdf = t741;
    *(uint8_t*)0x7fff001fefde = t742;
    *(uint8_t*)0x7fff001fefdd = t743;
    *(uint8_t*)0x7fff001fefdc = t744;
    *(uint8_t*)0x7fff001fefdb = t745;
    *(uint8_t*)0x7fff001fefda = t746;
    *(uint8_t*)0x7fff001fefd9 = t747;
    *(uint64_t*)0x7fff001fefd8 = v8892;

    // 0x1401b2b5a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t748;
    *(uint8_t*)0x7fff001fefd6 = t749;
    *(uint8_t*)0x7fff001fefd5 = t750;
    *(uint8_t*)0x7fff001fefd4 = t751;
    *(uint8_t*)0x7fff001fefd3 = t752;
    *(uint8_t*)0x7fff001fefd2 = t753;
    *(uint8_t*)0x7fff001fefd1 = t754;
    *(uint64_t*)0x7fff001fefd0 = v8902;

    // 0x1401b2b5b: push rdi
    *(uint8_t*)0x7fff001fefcf = t755;
    *(uint8_t*)0x7fff001fefce = t756;
    *(uint8_t*)0x7fff001fefcd = t757;
    *(uint8_t*)0x7fff001fefcc = t758;
    *(uint8_t*)0x7fff001fefcb = t759;
    *(uint8_t*)0x7fff001fefca = t760;
    *(uint8_t*)0x7fff001fefc9 = t761;
    *(uint64_t*)0x7fff001fefc8 = v8934;

    // 0x1401b2b5c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t762;
    *(uint8_t*)0x7fff001fefc6 = t763;
    *(uint8_t*)0x7fff001fefc5 = t764;
    *(uint8_t*)0x7fff001fefc4 = t765;
    *(uint8_t*)0x7fff001fefc3 = t766;
    *(uint8_t*)0x7fff001fefc2 = t767;
    *(uint8_t*)0x7fff001fefc1 = t768;
    *(uint64_t*)0x7fff001fefc0 = v8924;

    // 0x1401b2b5d: push rbx
    *(uint8_t*)0x7fff001fefbf = t769;
    *(uint8_t*)0x7fff001fefbe = t770;
    *(uint8_t*)0x7fff001fefbd = t771;
    *(uint8_t*)0x7fff001fefbc = t772;
    *(uint8_t*)0x7fff001fefbb = t773;
    *(uint8_t*)0x7fff001fefba = t774;
    *(uint8_t*)0x7fff001fefb9 = t775;
    *(uint64_t*)0x7fff001fefb8 = v8932;

    // 0x1401b2b68: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fefaf = t776;
    *(uint8_t*)0x7fff001fefae = t777;
    *(uint8_t*)0x7fff001fefad = t778;
    *(uint8_t*)0x7fff001fefac = t779;
    *(uint8_t*)0x7fff001fefab = t780;
    *(uint8_t*)0x7fff001fefaa = t781;
    *(uint8_t*)0x7fff001fefa9 = t782;
    *(uint64_t*)0x7fff001fefa8 = v8882;

    // 0x1401b2b7d: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fefb7 = t783;
    *(uint8_t*)0x7fff001fefb6 = t784;
    *(uint8_t*)0x7fff001fefb5 = t785;
    *(uint8_t*)0x7fff001fefb4 = t786;
    *(uint8_t*)0x7fff001fefb3 = t787;
    *(uint8_t*)0x7fff001fefb2 = t788;
    *(uint8_t*)0x7fff001fefb1 = t789;
    *(uint64_t*)0x7fff001fefb0 = v9081;

    // 0x1401b2bef: mov dword ptr [rsp + 0x28], eax
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint32_t*)0x7fff001fef88 = 0x0;

    // 0x1401b2bf3: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fef87 = t790;
    *(uint8_t*)0x7fff001fef86 = t791;
    *(uint8_t*)0x7fff001fef85 = t792;
    *(uint8_t*)0x7fff001fef84 = t793;
    *(uint8_t*)0x7fff001fef83 = t794;
    *(uint8_t*)0x7fff001fef82 = t795;
    *(uint8_t*)0x7fff001fef81 = t796;
    *(uint64_t*)0x7fff001fef80 = v8912;

    // 0x1401b2c09: call r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x1b;
    *(uint8_t*)0x7fff001fef59 = 0x2c;
    *(uint64_t*)0x7fff001fef58 = 0x1401b2c0c;

    // 0x756b14dee98b65d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
