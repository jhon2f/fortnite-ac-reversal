# Devirtualized pseudocode — chain driver_1404498bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404498bc` |
| seed | `0x49262a7845e88913` |
| insns_emulated | `1491` |
| expected_insns | `1347` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1304 |
| raw mem_writes | 1840 |
| stmts after lifting | 3144 |
| constant-only writes before fold | 1876 |
| constant-only writes after fold  | 1876 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1124 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4333 * v3409)
    t2 = zext<?>(v4341)
    t3 = zext<?>(v4344)
    t4 = zext<?>(v4361)
    t5 = zext<?>(v4364)
    t6 = (v4372 >> 0x17)
    t7 = zext<?>(v4405)
    t8 = zext<?>(v4408)
    t9 = zext<?>(v4435)
   t10 = zext<?>(v4438)
   t11 = (v4439 << 0x17)
   t12 = (v4365 | v4449)
   t13 = zext<?>(v4463)
   t14 = (v4471 >> 0x2e)
   t15 = zext<?>(v4499)
   t16 = (v4500 << 0x2e)
   t17 = (v4456 & v4515)
   t18 = (v4517 | v4508)
   t19 = (v4579 - v4581)
   t20 = (v5302 ^ v5298)
   t21 = (v5304 * v5298)
   t22 = (v5315 >> 0x3c)
   t23 = (v5324 >> 0x20)
   t24 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
   t25 = (v5333 ^ v5311)
   t26 = (v5351 ^ v5349)
   t27 = (v5353 * v5349)
   t28 = (v5364 >> 0x3c)
   t29 = (v5373 >> 0x20)
   t30 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t31 = (v5347 * v5298)
   t32 = (v5382 ^ v5360)
   t33 = (v5393 * v5349)
   t34 = (v5406 ^ v5404)
   t35 = (v5408 * v5404)
   t36 = (v5419 >> 0x3c)
   t37 = (v5428 >> 0x20)
   t38 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t39 = (v5437 ^ v5415)
   t40 = (v5444 * v5404)
   t41 = (v5451 ^ v5400)
   t42 = (v5462 ^ v5455)
   t43 = (v5473 ^ v5471)
   t44 = (v5475 * v5471)
   t45 = (v5486 >> 0x3c)
   t46 = (v5495 >> 0x20)
   t47 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t48 = (v5504 ^ v5482)
   t49 = (v5511 * v5471)
   t50 = (v5518 ^ v5400)
   t51 = (v5529 ^ v5522)
   t52 = (v5389 ^ v5400)
   t53 = (v5571 + v5553)
   t54 = (v5531 | v5464)
   t55 = concat(0x0, ((v5593 == 1) ? 0x1 : 0x0))
   t56 = (v5599 ^ v5597)
   t57 = (v5601 * v5597)
   t58 = (v5612 >> 0x3c)
   t59 = (v5621 >> 0x20)
   t60 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t61 = (v5630 ^ v5608)
   t62 = (v5637 * v5597)
   t63 = (v5644 ^ v5400)
   t64 = concat(0x0, ((v5663 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5669)
   t66 = (v5573 * v5677)
   t67 = (v5783 - v5759)
   t68 = (v5741 - v5797)
   t69 = (v5815 ^ v5813)
   t70 = (v5817 * v5813)
   t71 = (v5828 >> 0x3c)
   t72 = (v5837 >> 0x20)
   t73 = (v5839 >> (zext<64>(extract<7:0>(v5830)) & 0x3f))
   t74 = (v5853 + v5805)
   t75 = (v5846 ^ v5824)
   t76 = (v5863 * v5813)
   t77 = (v5876 ^ v5874)
   t78 = (v5878 * v5874)
   t79 = (v5889 >> 0x3c)
   t80 = (v5898 >> 0x20)
   t81 = (v5900 >> (zext<64>(extract<7:0>(v5891)) & 0x3f))
   t82 = (v5907 ^ v5885)
   t83 = (v5914 * v5874)
   t84 = (v5921 ^ v5870)
   t85 = concat(extract<63:8>(v5648), ((v5966 == 1) ? 0x1 : 0x0))
   t86 = (v5976 ^ v5974)
   t87 = (v5978 * v5974)
   t88 = (v5989 >> 0x3c)
   t89 = (v5998 >> 0x20)
   t90 = (v6000 >> (zext<64>(extract<7:0>(v5991)) & 0x3f))
   t91 = (v6007 ^ v5985)
   t92 = (v6014 * v5974)
   t93 = (v6021 ^ v5870)
   t94 = concat(0x0, ((v6040 == 1) ? 0x1 : 0x0))
   t95 = (v6050 ^ v6048)
   t96 = (v6052 * v6048)
   t97 = (v6063 >> 0x3c)
   t98 = (v6072 >> 0x20)
   t99 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t100 = (v6081 ^ v6059)
  t101 = (v6088 * v6048)
  t102 = (v6095 ^ v5870)
  t103 = concat(extract<63:8>(v5677), ((v6114 == 1) ? 0x1 : 0x0))
  t104 = (v5300 ^ v6122)
  t105 = (v6124 * v6122)
  t106 = (v6135 >> 0x3c)
  t107 = (v6144 >> 0x20)
  t108 = (v6146 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
  t109 = (v6153 ^ v6131)
  t110 = (v6160 * v6122)
  t111 = (v6167 ^ v5870)
  t112 = (v6171 - v6178)
  t113 = (v6234 + v6186)
  t114 = zext<?>(v6262)
  t115 = concat(extract<63:8>(v6263), (((v6040 == 1) ? 0x1 : 0x0) & ((v5966 == 1) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v6263), ((((v6040 == 1) ? 0x1 : 0x0) & ((v5966 == 1) ? 0x1 : 0x0)) & ((v6114 == 1) ? 0x1 : 0x0)))
  t117 = zext<?>(v6280)
  t118 = (v6318 - v6316)
  t119 = (v6255 - v6316)
  t120 = (v6403 + v6353)
  t121 = (v6790 - v6178)
  t122 = (v6829 + v6821)
  t123 = (v6316 + v3396)
  t124 = (v6944 + v6924)
  t125 = (v6988 * v4524)
  t126 = (v6990 + v7046)
  t127 = zext<?>(v7200)
  t128 = zext<?>(v7213)
  t129 = zext<?>(v7221)
  t130 = zext<?>(v7230)
  t131 = concat(0x0, (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7327)
  t133 = zext<?>(v7348)
  t134 = zext<?>(v7359)
  t135 = concat(0x0, (((~(v7385) & ~(v7389)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7393)
  t137 = zext<?>(v7402)
  t138 = (v7403 << 0x17)
  t139 = (v7231 | v7413)
  t140 = zext<?>(v7429)
  t141 = concat(0x0, (((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((v7486 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v7490)
  t144 = zext<?>(v7498)
  t145 = concat(0x0, (((~(v7561) & ~(v7565)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((v7581 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7585)
  t148 = zext<?>(v7593)
  t149 = zext<?>(v7609)
  t150 = zext<?>(v7634)
  t151 = (v7635 << 0x2e)
  t152 = (v7420 & v7650)
  t153 = (v7652 | v7643)
  t154 = (v7659 >>a 0x7)
  t155 = (v7694 + v7668)
  t156 = (v6924 + v4335)
  t157 = (v7825 * v7827)
  t158 = (v7827 - v7833)
  t159 = (v7829 - v7849)
  t160 = (v7891 - v7881)
  t161 = (v7893 - v7905)
  t162 = (v7928 + v7920)
  t163 = (v7981 + v7912)
  t164 = (v7912 - v7833)
  t165 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v5966 == 1) ? 0x1 : 0x0) & ((v6114 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, ((((v5966 == 1) ? 0x1 : 0x0) & ((v6114 == 1) ? 0x1 : 0x0)) & ((v6040 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v8139)
  t169 = (v8820 * v8810)
  t170 = (v8839 * v8804)
  t171 = (v8841 - v8831)
  t172 = (v8810 - v8868)
  t173 = zext<?>(v8913)
  t174 = zext<?>(v8916)
  t175 = zext<?>(v8924)
  t176 = zext<?>(v8933)
  t177 = zext<?>(v8938)
  t178 = zext<?>(v8946)
  t179 = zext<?>(v8955)
  t180 = zext<?>(v8958)
  t181 = zext<?>(v8967)
  t182 = (v8977 >> 0x17)
  t183 = (v8986 >> 0x16)
  t184 = zext<?>(v8995)
  t185 = concat(0x0, ((v9012 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((~(v9029) & ~(v9033)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v9037)
  t188 = zext<?>(v9048)
  t189 = zext<?>(v9053)
  t190 = zext<?>(v9061)
  t191 = zext<?>(v9070)
  t192 = zext<?>(v9079)
  t193 = (v9071 << 0x17)
  t194 = (v8968 | v9087)
  t195 = (v9101 >> 0x2e)
  t196 = (v8911 >> 0x2d)
  t197 = zext<?>(v9117)
  t198 = concat(0x0, ((v9134 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, ((v9154 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9158)
  t201 = zext<?>(v9166)
  t202 = zext<?>(v9181)
  t203 = concat(0x0, ((v9187 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v9191)
  t205 = (0x98eef + (v9214 + v9216))
  t206 = concat(0x0, (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9352)
  t208 = zext<?>(v9360)
  t209 = zext<?>(v9368)
  t210 = zext<?>(v9377)
  t211 = (v9094 & v9386)
  t212 = zext<?>(v9395)
  t213 = (v9396 << 0x2e)
  t214 = (v9388 - v9411)
  t215 = (v9421 + v9404)
  t216 = (v9437 * v3552)
  t217 = (v9439 - v9411)
  t218 = (v9524 - v9526)
  t219 = (v9550 - v9542)
  t220 = (v9560 + v9552)
  t221 = (v9584 - v9576)
  t222 = (v9576 + v3396)
  t223 = (v9602 + v9594)
  t224 = (v9637 * v9639)
  t225 = (v9645 * v9639)
  t226 = (v9651 + v9647)
  t227 = (v9673 + v9665)
  t228 = (v9687 + v9695)
  t229 = (v9214 + v9703)
  t230 = (v9731 + v9723)
  t231 = (v9745 + v9695)
  t232 = (v9641 + v3487)
  t233 = (v9821 + v9813)
  t234 = (v9823 + v9218)
  t235 = (v9921 * v10136)
  t236 = (v10142 >> 0x20)
  t237 = (v10151 >> 0x3c)
  t238 = (v10144 >> (zext<64>(extract<7:0>(v10153)) & 0x3f))
  t239 = (v10160 ^ v10138)
  t240 = (v10169 * v10136)
  t241 = (v10176 ^ v10132)
  t242 = (v10187 * v10180)
  t243 = (v10193 ^ v10189)
  t244 = concat(extract<63:8>(v10195), 0x0)
  t245 = concat(extract<63:8>(v10195), 0x8)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3409)
  t331 = extract<55:48>(v3409)
  t332 = extract<47:40>(v3409)
  t333 = extract<39:32>(v3409)
  t334 = extract<31:24>(v3409)
  t335 = extract<23:16>(v3409)
  t336 = extract<15:8>(v3409)
  t337 = extract<63:56>(v3422)
  t338 = extract<55:48>(v3422)
  t339 = extract<47:40>(v3422)
  t340 = extract<39:32>(v3422)
  t341 = extract<31:24>(v3422)
  t342 = extract<23:16>(v3422)
  t343 = extract<15:8>(v3422)
  t344 = extract<63:56>(v3435)
  t345 = extract<55:48>(v3435)
  t346 = extract<47:40>(v3435)
  t347 = extract<39:32>(v3435)
  t348 = extract<31:24>(v3435)
  t349 = extract<23:16>(v3435)
  t350 = extract<15:8>(v3435)
  t351 = extract<63:56>(v3474)
  t352 = extract<55:48>(v3474)
  t353 = extract<47:40>(v3474)
  t354 = extract<39:32>(v3474)
  t355 = extract<31:24>(v3474)
  t356 = extract<23:16>(v3474)
  t357 = extract<15:8>(v3474)
  t358 = extract<63:56>(v3500)
  t359 = extract<55:48>(v3500)
  t360 = extract<47:40>(v3500)
  t361 = extract<39:32>(v3500)
  t362 = extract<31:24>(v3500)
  t363 = extract<23:16>(v3500)
  t364 = extract<15:8>(v3500)
  t365 = extract<63:56>(v3513)
  t366 = extract<55:48>(v3513)
  t367 = extract<47:40>(v3513)
  t368 = extract<39:32>(v3513)
  t369 = extract<31:24>(v3513)
  t370 = extract<23:16>(v3513)
  t371 = extract<15:8>(v3513)
  t372 = extract<63:56>(v3526)
  t373 = extract<55:48>(v3526)
  t374 = extract<47:40>(v3526)
  t375 = extract<39:32>(v3526)
  t376 = extract<31:24>(v3526)
  t377 = extract<23:16>(v3526)
  t378 = extract<15:8>(v3526)
  t379 = extract<63:56>(v3539)
  t380 = extract<55:48>(v3539)
  t381 = extract<47:40>(v3539)
  t382 = extract<39:32>(v3539)
  t383 = extract<31:24>(v3539)
  t384 = extract<23:16>(v3539)
  t385 = extract<15:8>(v3539)
  t386 = extract<63:56>(v3552)
  t387 = extract<55:48>(v3552)
  t388 = extract<47:40>(v3552)
  t389 = extract<39:32>(v3552)
  t390 = extract<31:24>(v3552)
  t391 = extract<23:16>(v3552)
  t392 = extract<15:8>(v3552)
  t393 = extract<31:0>(v4335)
  t394 = (v4341 & 0x7fffff)
  t395 = extract<31:24>(v4344)
  t396 = extract<23:16>(v4344)
  t397 = extract<15:8>(v4344)
  t398 = extract<7:0>(v4344)
  t399 = extract<31:0>((0x2 + v4335))
  t400 = (v4361 & 0x7fffff)
  t401 = extract<63:56>(v4335)
  t402 = extract<55:48>(v4335)
  t403 = extract<47:40>(v4335)
  t404 = extract<39:32>(v4335)
  t405 = extract<31:24>(v4335)
  t406 = extract<23:16>(v4335)
  t407 = extract<15:8>(v4335)
  t408 = extract<63:56>(v4387)
  t409 = extract<55:48>(v4387)
  t410 = extract<47:40>(v4387)
  t411 = extract<39:32>(v4387)
  t412 = extract<31:24>(v4387)
  t413 = extract<23:16>(v4387)
  t414 = extract<15:8>(v4387)
  t415 = extract<31:0>(v4387)
  t416 = (v4405 & 0x7fffff)
  t417 = extract<31:24>(v4408)
  t418 = extract<23:16>(v4408)
  t419 = extract<15:8>(v4408)
  t420 = extract<7:0>(v4408)
  t421 = (v4364 - v4344)
  t422 = (v4435 + zext<?>(v4429))
  t423 = (v4438 & 0x7fffff)
  t424 = extract<63:56>(v4473)
  t425 = extract<55:48>(v4473)
  t426 = extract<47:40>(v4473)
  t427 = extract<39:32>(v4473)
  t428 = extract<31:24>(v4473)
  t429 = extract<23:16>(v4473)
  t430 = extract<15:8>(v4473)
  t431 = (v4463 - v4408)
  t432 = (extract<31:0>(v4473) + zext<?>(v4493))
  t433 = extract<63:56>(v4524)
  t434 = extract<55:48>(v4524)
  t435 = extract<47:40>(v4524)
  t436 = extract<39:32>(v4524)
  t437 = extract<31:24>(v4524)
  t438 = extract<23:16>(v4524)
  t439 = extract<15:8>(v4524)
  t440 = extract<63:56>(v5553)
  t441 = extract<55:48>(v5553)
  t442 = extract<47:40>(v5553)
  t443 = extract<39:32>(v5553)
  t444 = extract<31:24>(v5553)
  t445 = extract<23:16>(v5553)
  t446 = extract<15:8>(v5553)
  t447 = (v5648 - v5655)
  t448 = (extract<31:0>(v5667) & extract<31:0>(v5595))
  t449 = extract<63:56>(v5670)
  t450 = extract<55:48>(v5670)
  t451 = extract<47:40>(v5670)
  t452 = extract<39:32>(v5670)
  t453 = extract<31:24>(v5669)
  t454 = extract<23:16>(v5669)
  t455 = extract<15:8>(v5669)
  t456 = (v5951 - v5958)
  t457 = ((v5966 == 1) ? 0x1 : 0x0)
  t458 = (v6025 - v6032)
  t459 = ((v6040 == 1) ? 0x1 : 0x0)
  t460 = (v6099 - v6106)
  t461 = ((v6114 == 1) ? 0x1 : 0x0)
  t462 = extract<31:0>(v6042)
  t463 = ((((v6040 == 1) ? 0x1 : 0x0) & ((v5966 == 1) ? 0x1 : 0x0)) & ((v6114 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v6279)
  t465 = extract<63:56>(v6867)
  t466 = extract<55:48>(v6867)
  t467 = extract<47:40>(v6867)
  t468 = extract<39:32>(v6867)
  t469 = extract<31:24>(v6867)
  t470 = extract<23:16>(v6867)
  t471 = extract<15:8>(v6867)
  t472 = extract<31:0>(v7198)
  t473 = (v7200 & 0x7fffff)
  t474 = (v7200 + 0x2)
  t475 = (v7221 & 0x7fffff)
  t476 = (v4344 - v7213)
  t477 = extract<31:0>(v7306)
  t478 = (extract<31:0>(v7346) + v7327)
  t479 = (v7348 & 0x7fffff)
  t480 = (v7213 - v7230)
  t481 = extract<31:0>(v7391)
  t482 = (v7348 + v7393)
  t483 = (v7402 & 0x7fffff)
  t484 = (v4408 - v7359)
  t485 = (v7327 & 0x7fffff)
  t486 = (extract<31:0>(v7488) & extract<31:0>(v7306))
  t487 = (v7490 | extract<31:0>(v7472))
  t488 = (v7359 - v7429)
  t489 = (v7393 & 0x7fffff)
  t490 = (extract<31:0>(v7583) & extract<31:0>(v7391))
  t491 = (v7585 | extract<31:0>(v7567))
  t492 = (v7498 + extract<31:0>(v4473))
  t493 = (v7609 + v7593)
  t494 = extract<63:56>(v7985)
  t495 = extract<55:48>(v7985)
  t496 = extract<47:40>(v7985)
  t497 = extract<39:32>(v7985)
  t498 = extract<31:24>(v7985)
  t499 = extract<23:16>(v7985)
  t500 = extract<15:8>(v7985)
  t501 = extract<63:56>(v8103)
  t502 = extract<55:48>(v8103)
  t503 = extract<47:40>(v8103)
  t504 = extract<39:32>(v8103)
  t505 = extract<31:24>(v8103)
  t506 = extract<23:16>(v8103)
  t507 = extract<15:8>(v8103)
  t508 = ((((v5966 == 1) ? 0x1 : 0x0) & ((v6114 == 1) ? 0x1 : 0x0)) & ((v6040 == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v8138)
  t510 = extract<63:56>(v8435)
  t511 = extract<55:48>(v8435)
  t512 = extract<47:40>(v8435)
  t513 = extract<39:32>(v8435)
  t514 = extract<31:24>(v8435)
  t515 = extract<23:16>(v8435)
  t516 = extract<15:8>(v8435)
  t517 = extract<63:56>(v8689)
  t518 = extract<55:48>(v8689)
  t519 = extract<47:40>(v8689)
  t520 = extract<39:32>(v8689)
  t521 = extract<31:24>(v8689)
  t522 = extract<23:16>(v8689)
  t523 = extract<15:8>(v8689)
  t524 = extract<63:56>(v8831)
  t525 = extract<55:48>(v8831)
  t526 = extract<47:40>(v8831)
  t527 = extract<39:32>(v8831)
  t528 = extract<31:24>(v8831)
  t529 = extract<23:16>(v8831)
  t530 = extract<15:8>(v8831)
  t531 = extract<63:56>(v8890)
  t532 = extract<55:48>(v8890)
  t533 = extract<47:40>(v8890)
  t534 = extract<39:32>(v8890)
  t535 = extract<31:24>(v8890)
  t536 = extract<23:16>(v8890)
  t537 = extract<15:8>(v8890)
  t538 = extract<31:0>(v8911)
  t539 = (v8913 & 0x6c16f)
  t540 = (v8916 + v8916)
  t541 = extract<31:0>((v8911 + v8909))
  t542 = (v8933 & 0x7fffff)
  t543 = -(v8924)
  t544 = extract<31:0>((v8911 + v8947))
  t545 = (v8955 + 0x6c16f)
  t546 = (v8958 & 0x7fffff)
  t547 = (extract<31:0>(v8988) & 0xa3f7a)
  t548 = (v8938 - 0x6c16f)
  t549 = (v8967 - v8938)
  t550 = (extract<31:0>(v8979) + extract<31:0>(v9018))
  t551 = extract<31:0>((v9038 + v9046))
  t552 = (v9048 & 0x7fffff)
  t553 = (v9048 - v8995)
  t554 = (v9061 - extract<31:0>(v9035))
  t555 = (0x7fffff & v9070)
  t556 = (extract<31:0>(v9110) & 0x17b2e)
  t557 = (v9053 - 0x51fbd)
  t558 = (v9037 & 0x7fffff)
  t559 = (extract<31:0>(v9156) & extract<31:0>(v9018))
  t560 = (v9158 | extract<31:0>(v9140))
  t561 = (v8995 | extract<31:0>(v9035))
  t562 = (extract<31:0>(v9189) & extract<31:0>(v9035))
  t563 = (v9079 - v9053)
  t564 = extract<63:56>(v9218)
  t565 = extract<55:48>(v9218)
  t566 = extract<47:40>(v9218)
  t567 = extract<39:32>(v9218)
  t568 = extract<31:24>(v9218)
  t569 = extract<23:16>(v9218)
  t570 = extract<15:8>(v9218)
  t571 = extract<63:56>(v9246)
  t572 = extract<55:48>(v9246)
  t573 = extract<47:40>(v9246)
  t574 = extract<39:32>(v9246)
  t575 = extract<31:24>(v9246)
  t576 = extract<23:16>(v9246)
  t577 = extract<15:8>(v9246)
  t578 = extract<63:56>(v9259)
  t579 = extract<55:48>(v9259)
  t580 = extract<47:40>(v9259)
  t581 = extract<39:32>(v9259)
  t582 = extract<31:24>(v9259)
  t583 = extract<23:16>(v9259)
  t584 = extract<15:8>(v9259)
  t585 = extract<63:56>(v9298)
  t586 = extract<55:48>(v9298)
  t587 = extract<47:40>(v9298)
  t588 = extract<39:32>(v9298)
  t589 = extract<31:24>(v9298)
  t590 = extract<23:16>(v9298)
  t591 = extract<15:8>(v9298)
  t592 = extract<63:56>(v9311)
  t593 = extract<55:48>(v9311)
  t594 = extract<47:40>(v9311)
  t595 = extract<39:32>(v9311)
  t596 = extract<31:24>(v9311)
  t597 = extract<23:16>(v9311)
  t598 = extract<15:8>(v9311)
  t599 = extract<63:56>(v8800)
  t600 = extract<55:48>(v8800)
  t601 = extract<47:40>(v8800)
  t602 = extract<39:32>(v8800)
  t603 = extract<31:24>(v8800)
  t604 = extract<23:16>(v8800)
  t605 = extract<15:8>(v8800)
  t606 = (extract<31:0>(v9337) | v9191)
  t607 = (v9352 | v9117)
  t608 = (v9166 + extract<31:0>(v9103))
  t609 = (v9368 - v9360)
  t610 = (v9377 + 0x2bd97)
  t611 = extract<63:56>(v9505)
  t612 = extract<55:48>(v9505)
  t613 = extract<47:40>(v9505)
  t614 = extract<39:32>(v9505)
  t615 = extract<31:24>(v9505)
  t616 = extract<23:16>(v9505)
  t617 = extract<15:8>(v9505)
  t618 = extract<63:56>(v9618)
  t619 = extract<55:48>(v9618)
  t620 = extract<47:40>(v9618)
  t621 = extract<39:32>(v9618)
  t622 = extract<31:24>(v9618)
  t623 = extract<23:16>(v9618)
  t624 = extract<15:8>(v9618)
  t625 = extract<63:56>(v9901)
  t626 = extract<55:48>(v9901)
  t627 = extract<47:40>(v9901)
  t628 = extract<39:32>(v9901)
  t629 = extract<31:24>(v9901)
  t630 = extract<23:16>(v9901)
  t631 = extract<15:8>(v9901)
  t632 = extract<63:56>(v9877)
  t633 = extract<55:48>(v9877)
  t634 = extract<47:40>(v9877)
  t635 = extract<39:32>(v9877)
  t636 = extract<31:24>(v9877)
  t637 = extract<23:16>(v9877)
  t638 = extract<15:8>(v9877)
  t639 = extract<63:56>(v9899)
  t640 = extract<55:48>(v9899)
  t641 = extract<47:40>(v9899)
  t642 = extract<39:32>(v9899)
  t643 = extract<31:24>(v9899)
  t644 = extract<23:16>(v9899)
  t645 = extract<15:8>(v9899)
  t646 = extract<63:56>(v9885)
  t647 = extract<55:48>(v9885)
  t648 = extract<47:40>(v9885)
  t649 = extract<39:32>(v9885)
  t650 = extract<31:24>(v9885)
  t651 = extract<23:16>(v9885)
  t652 = extract<15:8>(v9885)
  t653 = extract<63:56>(v9917)
  t654 = extract<55:48>(v9917)
  t655 = extract<47:40>(v9917)
  t656 = extract<39:32>(v9917)
  t657 = extract<31:24>(v9917)
  t658 = extract<23:16>(v9917)
  t659 = extract<15:8>(v9917)
  t660 = extract<63:56>(v9915)
  t661 = extract<55:48>(v9915)
  t662 = extract<47:40>(v9915)
  t663 = extract<39:32>(v9915)
  t664 = extract<31:24>(v9915)
  t665 = extract<23:16>(v9915)
  t666 = extract<15:8>(v9915)
  t667 = (v10195 - 0x40)
  t668 = (v10195 - 0x320)
  t669 = extract<63:56>(v10195)
  t670 = extract<55:48>(v10195)
  t671 = extract<47:40>(v10195)
  t672 = extract<39:32>(v10195)
  t673 = extract<31:24>(v10195)
  t674 = extract<23:16>(v10195)
  t675 = extract<15:8>(v10195)
  t676 = extract<63:56>(v10132)
  t677 = extract<55:48>(v10132)
  t678 = extract<47:40>(v10132)
  t679 = extract<39:32>(v10132)
  t680 = extract<31:24>(v10132)
  t681 = extract<23:16>(v10132)
  t682 = extract<15:8>(v10132)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141837a07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141480730: mov rbp, rsp
    rbp = v2770;

    // 0x14148073a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141480742: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14148074e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141480777: mov r9, rcx
    r9 = v2820;

    // 0x14148077a: mov rsi, rcx
    rsi = v2820;

    // 0x14148077d: xor r9, rdi
    r9 = v2822;

    // 0x141480784: mov rcx, r9
    rcx = v2835;

    // 0x14148078b: mov r8, r9
    r8 = v2835;

    // 0x1414807a9: mov rbx, rsi
    rbx = v2826;

    // 0x1414807ac: mov rdi, rsi
    rdi = v2826;

    // 0x1414807af: xor rbx, r11
    rbx = v2883;

    // 0x1414807b6: mov rcx, rbx
    rcx = v2896;

    // 0x1414807bd: mov rsi, rbx
    rsi = v2896;

    // 0x141480805: mov rbx, rdi
    rbx = v2887;

    // 0x141480808: xor rbx, r8
    rbx = v2982;

    // 0x14148080f: mov rcx, rbx
    rcx = v3004;

    // 0x141480816: mov r14, rbx
    r14 = v3004;

    // 0x14148084b: or rcx, r11
    rcx = v2962;

    // 0x14148085b: mov r11, rdi
    r11 = v2887;

    // 0x14148085e: xor r11, r8
    r11 = v3107;

    // 0x141480865: mov rcx, r11
    rcx = v3118;

    // 0x14148086c: mov r14, r11
    r14 = v3118;

    // 0x141480873: shr r14, cl
    r14 = v3133;

    // 0x1414808aa: imul rcx, rsi
    rcx = v3206;

    // 0x1414808ae: mov rdi, rsi
    rdi = v3199;

    // 0x1414808dc: mov rsi, r11
    rsi = v3261;

    // 0x141480925: mov r14, rdx
    r14 = v2792;

    // 0x14148092b: mov rcx, r11
    rcx = v3312;

    // 0x14148092e: or rcx, rsi
    rcx = v3369;

    // 0x141480931: mov r15, rsi
    r15 = v3263;

    // 0x141480934: imul r9, rcx
    r9 = v3343;

    // 0x14148094d: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141480958: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141480964: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141480970: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141480994: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1414809a3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1414809b2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1414809c1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1414809d0: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1414809df: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1414809ee: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141480a2a: imul r9, rdi
    r9 = v3605;

    // 0x141480a3a: imul r8, rcx
    r8 = v3619;

    // 0x141480a7e: imul r9, rdi
    r9 = v3700;

    // 0x141480a8e: imul r8, rcx
    r8 = v3714;

    // 0x141480ac2: imul r9, rdi
    r9 = v3790;

    // 0x141480ad2: imul r8, rcx
    r8 = v3804;

    // 0x141480b06: imul r9, rdi
    r9 = v3880;

    // 0x141480b16: imul r8, rcx
    r8 = v3894;

    // 0x141480b4a: imul r9, rdi
    r9 = v3970;

    // 0x141480b5a: imul r8, rcx
    r8 = v3984;

    // 0x141480b92: imul r9, rdi
    r9 = v4060;

    // 0x141480ba0: imul r8, rcx
    r8 = v4096;

    // 0x141480bcc: mov rax, r10
    rax = v2864;

    // 0x141480bfc: imul r8, rdi
    r8 = v4185;

    // 0x141480c08: mov rcx, rbx
    rcx = v3327;

    // 0x141480c0e: sub rcx, r9
    rcx = v4238;

    // 0x141480c21: mov r13, r14
    r13 = v3359;

    // 0x141480c28: add rax, r9
    rax = v4264;

    // 0x141480c2b: mov rdi, r15
    rdi = v3378;

    // 0x141480c36: add rax, r8
    rax = v4285;

    // 0x141480c55: imul rcx, rsi
    rcx = t1;

    // 0x141480c5e: mov edx, ecx
    rdx = t2;

    // 0x141480c60: and edx, eax
    rdx = t3;

    // 0x141480c62: mov r15d, edx
    r15 = t3;

    // 0x141480c6b: lea esi, [rcx + 2]
    rsi = t4;

    // 0x141480c6e: and esi, eax
    rsi = t5;

    // 0x141480c70: mov r14, rcx
    r14 = v4335;

    // 0x141480c73: mov r8, rcx
    r8 = v4335;

    // 0x141480c7a: shr r14, 0x17
    r14 = t6;

    // 0x141480c85: mov ecx, r14d
    rcx = t7;

    // 0x141480c88: and ecx, eax
    rcx = t8;

    // 0x141480c8a: mov r9d, ecx
    r9 = t8;

    // 0x141480c9b: mov eax, r14d
    rax = t9;

    // 0x141480c9e: adc eax, 0
    rax = t10;

    // 0x141480ca1: mov ecx, eax
    rcx = t10;

    // 0x141480ca3: shl rax, 0x17
    rax = t11;

    // 0x141480ca7: or rsi, rax
    rsi = t12;

    // 0x141480caa: and ecx, edx
    rcx = t13;

    // 0x141480cac: mov rax, r8
    rax = v4374;

    // 0x141480caf: shr rax, 0x2e
    rax = t14;

    // 0x141480cbd: adc eax, 0
    rax = t15;

    // 0x141480cc0: shl rax, 0x2e
    rax = t16;

    // 0x141480cce: and rsi, rcx
    rsi = t17;

    // 0x141480cd1: or rsi, rax
    rsi = t18;

    // 0x141480d03: mov rax, rsi
    rax = v4524;

    // 0x141480d0d: sub rax, rdx
    rax = t19;

    // 0x141480d22: mov rax, rcx
    rax = v4595;

    // 0x141480d25: mov r9, rcx
    r9 = v4595;

    // 0x141480d28: xor rax, r14
    rax = v4597;

    // 0x141480d2f: mov rcx, rax
    rcx = v4610;

    // 0x141480d36: mov r8, rax
    r8 = v4610;

    // 0x141480d54: mov rax, r9
    rax = v4601;

    // 0x141480d57: mov r12, r9
    r12 = v4601;

    // 0x141480d5a: xor r12, r15
    r12 = v4646;

    // 0x141480d61: mov rcx, r12
    rcx = v4670;

    // 0x141480d68: mov r9, r12
    r9 = v4670;

    // 0x141480d83: mov r12, r9
    r12 = v4710;

    // 0x141480db7: mov r14, rax
    r14 = v4659;

    // 0x141480dbe: xor r14, r8
    r14 = v4777;

    // 0x141480dc5: mov rcx, r14
    rcx = v4799;

    // 0x141480dcc: mov r15, r14
    r15 = v4799;

    // 0x141480de0: mov rdx, r12
    rdx = v4729;

    // 0x141480e09: mov r12, r8
    r12 = v4896;

    // 0x141480e1d: mov r14, rax
    r14 = v4659;

    // 0x141480e20: xor r14, r8
    r14 = v4911;

    // 0x141480e27: mov rcx, r14
    rcx = v4922;

    // 0x141480e2e: mov r15, r14
    r15 = v4922;

    // 0x141480e6f: imul r11, r12
    r11 = v4571;

    // 0x141480e7a: mov r15, r11
    r15 = v5039;

    // 0x141480e87: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x141480ebf: mov r9, qword ptr [rbp - 0x38]
    r9 = v3282;

    // 0x141480ec7: imul rsi, r12
    rsi = v5070;

    // 0x141480ecb: sub rcx, rbx
    rcx = v5105;

    // 0x141480ed5: add rdi, rbx
    rdi = v5139;

    // 0x141480ed8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3378;

    // 0x141480ee0: add rdi, rcx
    rdi = v5147;

    // 0x141480f04: mov r12, rax
    r12 = v5051;

    // 0x141480f2f: mov rdi, rdx
    rdi = v5155;

    // 0x141480f32: add rsi, r8
    rsi = v5228;

    // 0x141480f45: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2794;

    // 0x141480f5d: mov rax, qword ptr [rbp - 0xd0]
    rax = v3474;

    // 0x141480f64: mov rsi, rax
    rsi = v5300;

    // 0x141480f67: xor rsi, r8
    rsi = t20;

    // 0x141480f6a: imul rsi, r8
    rsi = t21;

    // 0x141480f6e: mov rcx, rsi
    rcx = v5311;

    // 0x141480f71: shr rcx, 0x3c
    rcx = t22;

    // 0x141480f75: mov r10, rsi
    r10 = v5311;

    // 0x141480f78: shr r10, 0x20
    r10 = t23;

    // 0x141480f7c: shr r10, cl
    r10 = t24;

    // 0x141480f7f: xor r10, rsi
    r10 = t25;

    // 0x141480f82: mov r14, r10
    r14 = v5340;

    // 0x141480f8f: mov r11, rax
    r11 = v5300;

    // 0x141480f92: xor r11, r10
    r11 = t26;

    // 0x141480f95: imul r11, r10
    r11 = t27;

    // 0x141480f99: mov rcx, r11
    rcx = v5360;

    // 0x141480f9c: shr rcx, 0x3c
    rcx = t28;

    // 0x141480fa0: mov rsi, r11
    rsi = v5360;

    // 0x141480fa3: shr rsi, 0x20
    rsi = t29;

    // 0x141480fa7: shr rsi, cl
    rsi = t30;

    // 0x141480faa: imul r14, r8
    r14 = t31;

    // 0x141480fae: xor rsi, r11
    rsi = t32;

    // 0x141480fb1: imul rsi, r10
    rsi = t33;

    // 0x141480fbf: mov r10, rax
    r10 = v5300;

    // 0x141480fc2: xor r10, r8
    r10 = t34;

    // 0x141480fc5: imul r10, r8
    r10 = t35;

    // 0x141480fc9: mov rcx, r10
    rcx = v5415;

    // 0x141480fcc: shr rcx, 0x3c
    rcx = t36;

    // 0x141480fd0: mov r11, r10
    r11 = v5415;

    // 0x141480fd3: shr r11, 0x20
    r11 = t37;

    // 0x141480fd7: shr r11, cl
    r11 = t38;

    // 0x141480fda: xor r11, r10
    r11 = t39;

    // 0x141480fdd: imul r11, r8
    r11 = t40;

    // 0x141480fe1: xor r11, rsi
    r11 = t41;

    // 0x141480fee: xor r8, r11
    r8 = t42;

    // 0x141480ffb: mov r11, rax
    r11 = v5300;

    // 0x141480ffe: xor r11, r10
    r11 = t43;

    // 0x141481001: imul r11, r10
    r11 = t44;

    // 0x141481005: mov rcx, r11
    rcx = v5482;

    // 0x141481008: shr rcx, 0x3c
    rcx = t45;

    // 0x14148100c: mov rbx, r11
    rbx = v5482;

    // 0x14148100f: shr rbx, 0x20
    rbx = t46;

    // 0x141481013: shr rbx, cl
    rbx = t47;

    // 0x141481016: xor rbx, r11
    rbx = t48;

    // 0x141481019: imul rbx, r10
    rbx = t49;

    // 0x14148101d: xor rbx, rsi
    rbx = t50;

    // 0x14148102a: xor rcx, rbx
    rcx = t51;

    // 0x141481038: xor r14, rsi
    r14 = t52;

    // 0x14148104c: add r10, r14
    r10 = t53;

    // 0x141481051: or rcx, r8
    rcx = t54;

    // 0x141481054: sete bl
    rbx = t55;

    // 0x141481061: mov r11, rax
    r11 = v5300;

    // 0x141481064: xor r11, r8
    r11 = t56;

    // 0x141481067: imul r11, r8
    r11 = t57;

    // 0x14148106b: mov rcx, r11
    rcx = v5608;

    // 0x14148106e: shr rcx, 0x3c
    rcx = t58;

    // 0x141481072: mov r14, r11
    r14 = v5608;

    // 0x141481075: shr r14, 0x20
    r14 = t59;

    // 0x141481079: shr r14, cl
    r14 = t60;

    // 0x14148107c: xor r14, r11
    r14 = t61;

    // 0x14148107f: imul r14, r8
    r14 = t62;

    // 0x141481083: xor r14, rsi
    r14 = t63;

    // 0x141481098: sete cl
    rcx = t64;

    // 0x14148109b: and ecx, ebx
    rcx = t65;

    // 0x14148109d: mov rdx, rcx
    rdx = v5670;

    // 0x1414810ae: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2887;

    // 0x1414810b2: xor rdi, rsi
    rdi = v5690;

    // 0x1414810b9: mov rcx, rdi
    rcx = v5701;

    // 0x1414810c0: mov r8, rdi
    r8 = v5701;

    // 0x1414810dc: imul r10, rdx
    r10 = t66;

    // 0x1414810f4: sub rsi, r10
    rsi = t67;

    // 0x1414810fb: add rsi, r10
    rsi = v5759;

    // 0x1414810fe: sub r8, rsi
    r8 = t68;

    // 0x14148110b: mov r11, rax
    r11 = v5300;

    // 0x14148110e: xor r11, r10
    r11 = t69;

    // 0x141481111: imul r11, r10
    r11 = t70;

    // 0x141481115: mov rcx, r11
    rcx = v5824;

    // 0x141481118: shr rcx, 0x3c
    rcx = t71;

    // 0x14148111c: mov rdi, r11
    rdi = v5824;

    // 0x14148111f: shr rdi, 0x20
    rdi = t72;

    // 0x141481123: shr rdi, cl
    rdi = t73;

    // 0x141481130: add r15, r8
    r15 = t74;

    // 0x141481133: xor rdi, r11
    rdi = t75;

    // 0x141481136: imul rdi, r10
    rdi = t76;

    // 0x141481144: mov r10, rax
    r10 = v5300;

    // 0x141481147: xor r10, r8
    r10 = t77;

    // 0x14148114a: imul r10, r8
    r10 = t78;

    // 0x14148114e: mov rcx, r10
    rcx = v5885;

    // 0x141481151: shr rcx, 0x3c
    rcx = t79;

    // 0x141481155: mov r11, r10
    r11 = v5885;

    // 0x141481158: shr r11, 0x20
    r11 = t80;

    // 0x14148115c: shr r11, cl
    r11 = t81;

    // 0x14148115f: xor r11, r10
    r11 = t82;

    // 0x141481162: imul r11, r8
    r11 = t83;

    // 0x141481166: mov r13, qword ptr [rbp - 0x18]
    r13 = v3212;

    // 0x141481171: mov rbx, r9
    rbx = v5113;

    // 0x141481178: xor r11, rdi
    r11 = t84;

    // 0x141481188: sete r14b
    r14 = t85;

    // 0x14148119a: mov r10, rax
    r10 = v5300;

    // 0x14148119d: xor r10, r8
    r10 = t86;

    // 0x1414811a0: imul r10, r8
    r10 = t87;

    // 0x1414811a4: mov rcx, r10
    rcx = v5985;

    // 0x1414811a7: shr rcx, 0x3c
    rcx = t88;

    // 0x1414811ab: mov r11, r10
    r11 = v5985;

    // 0x1414811ae: shr r11, 0x20
    r11 = t89;

    // 0x1414811b2: shr r11, cl
    r11 = t90;

    // 0x1414811b5: xor r11, r10
    r11 = t91;

    // 0x1414811b8: imul r11, r8
    r11 = t92;

    // 0x1414811bc: xor r11, rdi
    r11 = t93;

    // 0x1414811cc: sete r9b
    r9 = t94;

    // 0x1414811de: mov r10, rax
    r10 = v5300;

    // 0x1414811e1: xor r10, r8
    r10 = t95;

    // 0x1414811e4: imul r10, r8
    r10 = t96;

    // 0x1414811e8: mov rcx, r10
    rcx = v6059;

    // 0x1414811eb: shr rcx, 0x3c
    rcx = t97;

    // 0x1414811ef: mov r11, r10
    r11 = v6059;

    // 0x1414811f2: shr r11, 0x20
    r11 = t98;

    // 0x1414811f6: shr r11, cl
    r11 = t99;

    // 0x1414811f9: xor r11, r10
    r11 = t100;

    // 0x1414811fc: imul r11, r8
    r11 = t101;

    // 0x141481200: xor r11, rdi
    r11 = t102;

    // 0x141481210: sete dl
    rdx = t103;

    // 0x141481220: xor rax, r10
    rax = t104;

    // 0x141481223: imul rax, r10
    rax = t105;

    // 0x141481227: mov rcx, rax
    rcx = v6131;

    // 0x14148122a: shr rcx, 0x3c
    rcx = t106;

    // 0x14148122e: mov r8, rax
    r8 = v6131;

    // 0x141481231: shr r8, 0x20
    r8 = t107;

    // 0x141481235: shr r8, cl
    r8 = t108;

    // 0x141481238: xor r8, rax
    r8 = t109;

    // 0x14148123b: imul r8, r10
    r8 = t110;

    // 0x14148123f: xor r8, rdi
    r8 = t111;

    // 0x141481242: add r15, rsi
    r15 = v5797;

    // 0x141481245: sub r8, r15
    r8 = t112;

    // 0x141481252: mov r11, qword ptr [rbp - 0x60]
    r11 = v4659;

    // 0x141481256: xor r11, r10
    r11 = v6194;

    // 0x14148125d: mov rcx, r11
    rcx = v6205;

    // 0x141481264: mov rdi, r11
    rdi = v6205;

    // 0x141481278: add rsi, r8
    rsi = t113;

    // 0x141481286: mov eax, r9d
    rax = t114;

    // 0x141481289: and al, r14b
    rax = t115;

    // 0x14148128c: and al, dl
    rax = t116;

    // 0x14148128e: movzx eax, al
    rax = t117;

    // 0x14148129b: mov rax, qword ptr [rbp - 0x30]
    rax = v3378;

    // 0x1414812a4: lea r13, [r15 + rsi]
    r13 = v6178;

    // 0x1414812b2: sub rdx, r13
    rdx = t118;

    // 0x1414812c0: sub rdi, r13
    rdi = t119;

    // 0x1414812c3: sub rdi, rdx
    rdi = v6345;

    // 0x1414812d0: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x1414812d4: mov rbx, r9
    rbx = v6363;

    // 0x1414812d7: xor rbx, r10
    rbx = v6361;

    // 0x1414812de: mov rcx, rbx
    rcx = v6374;

    // 0x1414812e5: mov r8, rbx
    r8 = v6374;

    // 0x1414812f9: add r11, rdi
    r11 = t120;

    // 0x14148130d: mov r10, r9
    r10 = v6363;

    // 0x141481310: xor r10, rdi
    r10 = v6424;

    // 0x141481317: mov rcx, r10
    rcx = v6435;

    // 0x14148131e: mov rbx, r10
    rbx = v6435;

    // 0x14148132f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5017;

    // 0x141481366: mov r8, r9
    r8 = v6363;

    // 0x141481369: xor r8, rdi
    r8 = v6534;

    // 0x141481370: mov rcx, r8
    rcx = v6545;

    // 0x141481377: mov r10, r8
    r10 = v6545;

    // 0x1414813b2: mov r10, r9
    r10 = v6363;

    // 0x1414813b5: xor r10, r8
    r10 = v6627;

    // 0x1414813bc: mov rcx, r10
    rcx = v6638;

    // 0x1414813c3: mov r14, r10
    r14 = v6638;

    // 0x1414813fa: mov rax, rcx
    rax = v6712;

    // 0x141481407: mov r10, r9
    r10 = v6363;

    // 0x14148140a: xor r10, r8
    r10 = v6721;

    // 0x141481411: mov rcx, r10
    rcx = v6732;

    // 0x141481418: mov r14, r10
    r14 = v6732;

    // 0x141481435: sub r14, r15
    r14 = t121;

    // 0x141481438: sub r14, rsi
    r14 = v6797;

    // 0x14148143b: sub r14, rdx
    r14 = v6805;

    // 0x14148143e: sub r14, r11
    r14 = v6813;

    // 0x14148144b: add rcx, r14
    rcx = t122;

    // 0x14148144e: add r13, qword ptr [rbp - 0xe8]
    r13 = t123;

    // 0x141481455: add r13, rdx
    r13 = v6839;

    // 0x141481458: add r13, r11
    r13 = v6847;

    // 0x14148145f: add r13, rcx
    r13 = v6855;

    // 0x141481473: mov r8, r12
    r8 = v5198;

    // 0x1414814a0: add rdx, r12
    rdx = v6924;

    // 0x1414814a8: mov rax, qword ptr [rbp - 0x90]
    rax = v3409;

    // 0x1414814af: add rax, r12
    rax = t124;

    // 0x1414814b2: sub rax, rdx
    rax = v6946;

    // 0x1414814b5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5927;

    // 0x1414814b9: or rcx, qword ptr [rbp - 0x40]
    rcx = v6283;

    // 0x1414814c1: mov rbx, rcx
    rbx = v6971;

    // 0x1414814d5: imul r11, qword ptr [rbp - 0x88]
    r11 = t125;

    // 0x1414814e7: mov r10, qword ptr [rbp - 0x60]
    r10 = v4659;

    // 0x1414814eb: mov rdi, r10
    rdi = v6996;

    // 0x1414814ee: xor rdi, rsi
    rdi = v6994;

    // 0x1414814f5: mov rcx, rdi
    rcx = v7007;

    // 0x1414814fc: mov rax, rdi
    rax = v7007;

    // 0x141481506: mov r15, r12
    r15 = v6924;

    // 0x141481509: sub r15, rbx
    r15 = v7036;

    // 0x14148150c: sub r15, rdx
    r15 = v7038;

    // 0x141481520: mov rdi, r10
    rdi = v6996;

    // 0x141481523: xor rdi, rsi
    rdi = v7065;

    // 0x14148152a: mov rcx, rdi
    rcx = v7076;

    // 0x14148152d: mov r10, rdi
    r10 = v7076;

    // 0x14148155f: add r11, r15
    r11 = t126;

    // 0x141481578: mov rsi, r9
    rsi = v6363;

    // 0x14148157f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4335;

    // 0x141481583: sub r9d, esi
    r9 = t127;

    // 0x141481586: mov eax, r9d
    rax = t127;

    // 0x14148158e: and eax, edi
    rax = t128;

    // 0x141481590: add r9d, r13d
    r9 = t129;

    // 0x141481593: and r9d, edi
    r9 = t130;

    // 0x14148159c: mov rdi, rsi
    rdi = v7186;

    // 0x1414815a3: mov r8, rdi
    r8 = v7242;

    // 0x1414815b6: mov r10, rsi
    r10 = v7276;

    // 0x1414815c8: seta bl
    rbx = t131;

    // 0x1414815cb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5280;

    // 0x1414815d9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5538;

    // 0x1414815e8: mov edi, ebx
    rdi = t132;

    // 0x1414815ea: sub edi, esi
    rdi = t132;

    // 0x1414815ee: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4387;

    // 0x1414815f5: add ecx, edi
    rcx = t133;

    // 0x1414815f7: mov r8d, ecx
    r8 = t133;

    // 0x1414815fa: and r8d, r11d
    r8 = t134;

    // 0x1414815fd: mov r14, r13
    r14 = v7134;

    // 0x14148160a: seta r11b
    r11 = t135;

    // 0x14148160e: add r14d, r11d
    r14 = t136;

    // 0x141481611: add ecx, r14d
    rcx = t137;

    // 0x141481614: mov r10d, ecx
    r10 = t137;

    // 0x141481617: shl rcx, 0x17
    rcx = t138;

    // 0x14148161b: or r9, rcx
    r9 = t139;

    // 0x141481623: and r10d, eax
    r10 = t140;

    // 0x141481626: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x14148163e: seta cl
    rcx = t141;

    // 0x141481649: sete al
    rax = t142;

    // 0x14148164c: and eax, ebx
    rax = t143;

    // 0x14148164e: or eax, ecx
    rax = t144;

    // 0x141481672: seta cl
    rcx = t145;

    // 0x14148167e: sete sil
    rsi = t146;

    // 0x141481682: and esi, r11d
    rsi = t147;

    // 0x141481685: or esi, ecx
    rsi = t148;

    // 0x14148168d: add eax, dword ptr [rbp - 0x130]
    rax = t149;

    // 0x141481693: sub eax, edi
    rax = t149;

    // 0x141481695: add eax, r13d
    rax = t149;

    // 0x141481698: add eax, esi
    rax = t150;

    // 0x14148169a: shl rax, 0x2e
    rax = t151;

    // 0x1414816a8: and r9, r13
    r9 = t152;

    // 0x1414816ab: or r9, rax
    r9 = t153;

    // 0x1414816b1: sar r9, cl
    r9 = t154;

    // 0x1414816be: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5161;

    // 0x1414816c5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5242;

    // 0x1414816d0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7150;

    // 0x1414816d7: sub r15, rcx
    r15 = v7046;

    // 0x1414816da: add r15, r9
    r15 = t155;

    // 0x1414816dd: add r12, qword ptr [rbp - 0x68]
    r12 = t156;

    // 0x1414816e1: sub r12, rdx
    r12 = v7710;

    // 0x1414816e4: add rdx, qword ptr [rbp - 0x100]
    rdx = v6903;

    // 0x1414816eb: mov rax, qword ptr [rbp - 0x90]
    rax = v6971;

    // 0x1414816f2: sub r12, rax
    r12 = v7718;

    // 0x1414816f5: add rdx, rax
    rdx = v7726;

    // 0x1414816f8: sub r12, rcx
    r12 = v7736;

    // 0x1414816fb: add rdx, rcx
    rdx = v7744;

    // 0x1414816fe: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6477;

    // 0x141481706: sub r12, r15
    r12 = v7752;

    // 0x141481709: add rdx, r15
    rdx = v7760;

    // 0x141481719: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6761;

    // 0x141481724: add rax, r12
    rax = v7792;

    // 0x141481735: mov rax, qword ptr [rbp - 0x170]
    rax = v3422;

    // 0x14148173c: imul r14, rax
    r14 = t157;

    // 0x141481740: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3513;

    // 0x141481747: sub rax, rsi
    rax = t158;

    // 0x14148174a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5765;

    // 0x141481752: lea rdx, [r11 + rsi]
    rdx = v7833;

    // 0x141481756: sub r14, rdx
    r14 = t159;

    // 0x14148175e: sub rax, r11
    rax = v7835;

    // 0x141481761: sub rax, r14
    rax = v7863;

    // 0x14148176e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3359;

    // 0x141481775: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3435;

    // 0x14148177c: sub r8, rcx
    r8 = t160;

    // 0x141481789: mov r9, qword ptr [rbp - 0x28]
    r9 = v2807;

    // 0x141481793: sub r8, rcx
    r8 = t161;

    // 0x1414817a0: add r10, r8
    r10 = t162;

    // 0x1414817a3: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4993;

    // 0x1414817aa: or rcx, qword ptr [rbp - 0x140]
    rcx = v4883;

    // 0x1414817b1: mov r15, qword ptr [rbp - 0x58]
    r15 = v3231;

    // 0x1414817b5: or r15, r13
    r15 = v7947;

    // 0x1414817b8: or r15, qword ptr [rbp - 0x148]
    r15 = v7949;

    // 0x1414817bf: or r15, rcx
    r15 = v7956;

    // 0x1414817c6: imul r10, r15
    r10 = v7930;

    // 0x1414817ca: add r10, rdi
    r10 = t163;

    // 0x1414817d1: sub rdi, rsi
    rdi = t164;

    // 0x1414817d4: sub rdi, r11
    rdi = v8004;

    // 0x1414817d7: mov r15, qword ptr [rbp - 0x40]
    r15 = v6283;

    // 0x1414817db: or r15, qword ptr [rbp - 0x48]
    r15 = v6328;

    // 0x1414817df: mov rcx, rax
    rcx = v7871;

    // 0x1414817e6: sub rdi, rcx
    rdi = v8012;

    // 0x1414817e9: sub rdi, r14
    rdi = v8035;

    // 0x1414817ec: add r14, rdx
    r14 = v7849;

    // 0x1414817ef: sub rax, rcx
    rax = v7871;

    // 0x1414817f2: add r14, rcx
    r14 = v8051;

    // 0x1414817f5: mov r12, rbx
    r12 = v7768;

    // 0x1414817fc: sub rax, rdi
    rax = v8059;

    // 0x1414817ff: add r14, rdi
    r14 = v8067;

    // 0x141481806: mov r10, r13
    r10 = v7800;

    // 0x141481809: add r14, rax
    r14 = v8089;

    // 0x141481813: mov al, byte ptr [rbp - 3]
    rax = t165;

    // 0x141481816: and al, byte ptr [rbp - 2]
    rax = t166;

    // 0x141481819: and al, byte ptr [rbp - 4]
    rax = t167;

    // 0x14148181c: movzx eax, al
    rax = t168;

    // 0x141481822: mov rcx, r9
    rcx = v7903;

    // 0x141481828: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3378;

    // 0x14148182e: mov r13, qword ptr [rbp - 0x178]
    r13 = v3312;

    // 0x141481835: or rcx, r13
    rcx = v8162;

    // 0x141481838: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3078;

    // 0x14148183f: or rcx, rdi
    rcx = v8164;

    // 0x141481842: mov r8, qword ptr [rbp - 0x198]
    r8 = v3182;

    // 0x141481849: or rcx, r8
    rcx = v8173;

    // 0x14148184c: or rcx, rax
    rcx = v8182;

    // 0x14148184f: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6697;

    // 0x14148185c: mov rax, rdx
    rax = v8153;

    // 0x141481871: mov rax, qword ptr [rbp - 0x150]
    rax = v4896;

    // 0x141481880: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v2969;

    // 0x141481887: mov rdx, rbx
    rdx = v8216;

    // 0x14148188a: or rdx, rsi
    rdx = v8248;

    // 0x14148188d: or rdx, rcx
    rdx = v8189;

    // 0x141481890: or rdx, rax
    rdx = v8259;

    // 0x14148189d: imul rcx, rdx
    rcx = v8273;

    // 0x1414818a1: mov rax, rdx
    rax = v8266;

    // 0x1414818ae: mul rdx
    rax = v8281;

    // 0x1414818b1: add rdx, rcx
    rdx = v8275;

    // 0x1414818ce: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3461;

    // 0x1414818d9: mov rbx, qword ptr [rbp - 0x190]
    rbx = v3448;

    // 0x1414818eb: add rdx, rbx
    rdx = v8324;

    // 0x1414818ee: add rdx, rcx
    rdx = v8318;

    // 0x1414818f5: mov rax, r8
    rax = v8180;

    // 0x1414818f8: or rax, rsi
    rax = v8248;

    // 0x1414818fb: or rax, rdi
    rax = v8171;

    // 0x1414818fe: or r13, r15
    r13 = v8162;

    // 0x141481901: or rax, r10
    rax = v8101;

    // 0x141481904: or rax, r13
    rax = v8387;

    // 0x141481907: or rax, r12
    rax = v8401;

    // 0x14148190a: mov r9, r12
    r9 = v8075;

    // 0x14148190d: mov rcx, rax
    rcx = v8408;

    // 0x14148191a: imul rax, rcx
    rax = v8419;

    // 0x14148192b: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v3474;

    // 0x14148193c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141481972: mov rcx, rdx
    rcx = v8535;

    // 0x141481979: or r8, rcx
    r8 = v8545;

    // 0x14148197c: mov r12, qword ptr [rbp - 0x60]
    r12 = v7242;

    // 0x1414819ba: or r8, rcx
    r8 = v8650;

    // 0x1414819bd: mov rax, qword ptr [rbp - 0xa8]
    rax = v3500;

    // 0x1414819c4: sub rax, r8
    rax = v8673;

    // 0x1414819c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7963;

    // 0x1414819cb: imul rax, rdx
    rax = v8675;

    // 0x1414819cf: add rax, r8
    rax = v8685;

    // 0x1414819d9: mov rax, rdi
    rax = v8452;

    // 0x1414819dc: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5280;

    // 0x1414819e3: sub rax, rcx
    rax = v8708;

    // 0x1414819ea: add rax, rcx
    rax = v8710;

    // 0x1414819fb: or rax, r10
    rax = v8101;

    // 0x1414819fe: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5927;

    // 0x141481a02: or rax, rsi
    rax = v8761;

    // 0x141481a05: or rax, r13
    rax = v8387;

    // 0x141481a08: or rax, r9
    rax = v8770;

    // 0x141481a15: imul rcx, rax
    rcx = v8784;

    // 0x141481a26: imul r12, qword ptr [rbp - 0x1b0]
    r12 = v3539;

    // 0x141481a2e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3552;

    // 0x141481a35: mov r9, rcx
    r9 = v8804;

    // 0x141481a38: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4320;

    // 0x141481a3c: sub r9, rdx
    r9 = v8806;

    // 0x141481a3f: mov rax, qword ptr [rbp - 0x10]
    rax = v5765;

    // 0x141481a43: or rax, qword ptr [rbp - 0x70]
    rax = v5670;

    // 0x141481a47: imul rax, r9
    rax = t169;

    // 0x141481a4b: add rdx, rax
    rdx = v8827;

    // 0x141481a58: imul r11, rcx
    r11 = t170;

    // 0x141481a5c: sub r11, rdx
    r11 = t171;

    // 0x141481a67: add rax, r11
    rax = v8827;

    // 0x141481a6a: sub r9, rax
    r9 = t172;

    // 0x141481a71: lea rax, [rdx + r11]
    rax = v8831;

    // 0x141481a75: add rax, r9
    rax = v8888;

    // 0x141481a81: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3526;

    // 0x141481a88: mov eax, r8d
    rax = t173;

    // 0x141481a8b: and eax, edx
    rax = t174;

    // 0x141481a8d: add eax, eax
    rax = t175;

    // 0x141481a8f: lea esi, [r8 + rdx]
    rsi = t176;

    // 0x141481a98: and esi, ecx
    rsi = t177;

    // 0x141481a9a: neg eax
    rax = t178;

    // 0x141481a9c: lea r13d, [r8 + rax]
    r13 = t179;

    // 0x141481aa0: add r13d, 0x6c16f
    r13 = t180;

    // 0x141481aa7: and r13d, ecx
    r13 = t181;

    // 0x141481ab0: mov rcx, r8
    rcx = v8911;

    // 0x141481ab3: shr rcx, 0x17
    rcx = t182;

    // 0x141481ab7: mov r10, r8
    r10 = v8911;

    // 0x141481aba: shr r10, 0x16
    r10 = t183;

    // 0x141481abe: and r10d, 0xa3f7a
    r10 = t184;

    // 0x141481ac9: setb dil
    rdi = t185;

    // 0x141481ad3: seta r15b
    r15 = t186;

    // 0x141481ad7: add ecx, edi
    rcx = t187;

    // 0x141481ade: lea esi, [rcx + rbx]
    rsi = t188;

    // 0x141481ae1: mov edx, esi
    rdx = t188;

    // 0x141481ae3: and edx, r14d
    rdx = t189;

    // 0x141481ae6: sub esi, r10d
    rsi = t190;

    // 0x141481ae9: sub esi, r15d
    rsi = t191;

    // 0x141481aec: and r14d, esi
    r14 = t192;

    // 0x141481aef: shl rsi, 0x17
    rsi = t193;

    // 0x141481af3: or r13, rsi
    r13 = t194;

    // 0x141481af6: mov rsi, r8
    rsi = v8911;

    // 0x141481af9: shr rsi, 0x2e
    rsi = t195;

    // 0x141481afd: shr r8, 0x2d
    r8 = t196;

    // 0x141481b01: and r8d, 0x17b2e
    r8 = t197;

    // 0x141481b0c: setb al
    rax = t198;

    // 0x141481b17: sete bl
    rbx = t199;

    // 0x141481b1a: and ebx, edi
    rbx = t200;

    // 0x141481b1c: or ebx, eax
    rbx = t201;

    // 0x141481b20: or r10d, r15d
    r10 = t202;

    // 0x141481b23: sete al
    rax = t203;

    // 0x141481b26: and eax, r15d
    rax = t204;

    // 0x141481b38: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6867;

    // 0x141481b3f: lea r10, [r15 + rdx + 0x98eef]
    r10 = t205;

    // 0x141481b47: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2673;

    // 0x141481b51: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7806;

    // 0x141481b59: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8103;

    // 0x141481b64: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7985;

    // 0x141481b6c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8328;

    // 0x141481b74: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8352;

    // 0x141481b7c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8435;

    // 0x141481b87: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8689;

    // 0x141481b95: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8724;

    // 0x141481ba0: seta cl
    rcx = t206;

    // 0x141481baa: mov r12, rdx
    r12 = v9220;

    // 0x141481bad: or ecx, eax
    rcx = t207;

    // 0x141481baf: or ecx, r8d
    rcx = t208;

    // 0x141481bb2: add ebx, esi
    rbx = t209;

    // 0x141481bb4: sub ebx, ecx
    rbx = t210;

    // 0x141481bc0: and r13, rax
    r13 = t211;

    // 0x141481bc3: add ebx, 0x2bd97
    rbx = t212;

    // 0x141481bc9: shl rbx, 0x2e
    rbx = t213;

    // 0x141481bcd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8831;

    // 0x141481bd1: sub r13, rcx
    r13 = t214;

    // 0x141481bd4: sub r13, r11
    r13 = v9413;

    // 0x141481bd7: add r13, rbx
    r13 = t215;

    // 0x141481be4: imul rax, qword ptr [rbp - 0xe0]
    rax = t216;

    // 0x141481bec: sub rax, rcx
    rax = t217;

    // 0x141481bef: sub rax, r11
    rax = v9443;

    // 0x141481bf2: sub r13, r9
    r13 = v9429;

    // 0x141481bf5: sub rax, r9
    rax = v9451;

    // 0x141481bf8: mov r11, qword ptr [rbp - 0x78]
    r11 = v6477;

    // 0x141481c00: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8890;

    // 0x141481c04: add rcx, r13
    rcx = v9481;

    // 0x141481c07: sub rax, r13
    rax = v9467;

    // 0x141481c0a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6761;

    // 0x141481c15: add rax, rcx
    rax = v9483;

    // 0x141481c29: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5553;

    // 0x141481c30: sub rax, rcx
    rax = t218;

    // 0x141481c33: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5765;

    // 0x141481c3b: add rax, rcx
    rax = v9526;

    // 0x141481c3e: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5741;

    // 0x141481c45: sub rdx, rax
    rdx = t219;

    // 0x141481c52: add rcx, rdx
    rcx = t220;

    // 0x141481c55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5927;

    // 0x141481c5d: add rcx, rax
    rcx = v9542;

    // 0x141481c6a: sub rax, rcx
    rax = t221;

    // 0x141481c6d: add rcx, qword ptr [rbp - 0xe8]
    rcx = t222;

    // 0x141481c7e: add rdx, rcx
    rdx = t223;

    // 0x141481c81: mov r9, qword ptr [rbp - 0x48]
    r9 = v6328;

    // 0x141481c89: add rdx, rax
    rdx = v9604;

    // 0x141481c9e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5670;

    // 0x141481ca2: imul rax, rdx
    rax = t224;

    // 0x141481cb0: imul rcx, rdx
    rcx = t225;

    // 0x141481cbe: add rdx, rcx
    rdx = t226;

    // 0x141481cc5: sub rcx, rdx
    rcx = v9647;

    // 0x141481cd2: add rsi, rcx
    rsi = t227;

    // 0x141481cd9: sub rcx, rsi
    rcx = v9665;

    // 0x141481ce6: lea rdi, [rcx + r8]
    rdi = t228;

    // 0x141481cef: sub rcx, rdi
    rcx = v9687;

    // 0x141481cf2: add r15, rcx
    r15 = t229;

    // 0x141481cf9: sub rcx, r15
    rcx = v9703;

    // 0x141481d06: add r9, rcx
    r9 = t230;

    // 0x141481d0d: sub rcx, r9
    rcx = v9723;

    // 0x141481d10: add rcx, r8
    rcx = t231;

    // 0x141481d17: add rax, qword ptr [rbp - 0xf0]
    rax = t232;

    // 0x141481d1e: add rax, rdx
    rax = v9765;

    // 0x141481d21: add rax, rsi
    rax = v9773;

    // 0x141481d24: add rax, rdi
    rax = v9781;

    // 0x141481d27: add rax, r15
    rax = v9789;

    // 0x141481d2a: add rax, r9
    rax = v9797;

    // 0x141481d2d: add rax, rcx
    rax = v9805;

    // 0x141481d3a: add rcx, rax
    rcx = t233;

    // 0x141481d3d: add rcx, r10
    rcx = t234;

    // 0x141481d47: pop rbp
    rbp = v2057;

    // 0x14049d254: mov rsp, r12
    rsp = v9350;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9233;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9246;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9259;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9298;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9311;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9324;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8800;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9505;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9871;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9921;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9865;

    // 0x14001ac3d: imul rdx, rax
    rdx = t235;

    // 0x14001ac41: mov r15, rdx
    r15 = v10138;

    // 0x14001ac44: shr r15, 0x20
    r15 = t236;

    // 0x14001ac48: mov rcx, rdx
    rcx = v10138;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t237;

    // 0x14001ac4f: shr r15, cl
    r15 = t238;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t239;

    // 0x14001ac5f: imul r15, rax
    r15 = t240;

    // 0x14001ac63: xor r15, rbx
    r15 = t241;

    // 0x14001ac70: imul rax, r15
    rax = t242;

    // 0x14001ac7e: xor r8, rax
    r8 = t243;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v10209;

    // 0x14027c200: mov rax, rcx
    rax = v10211;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t244;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t245;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404498d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141837a18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141837a29: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14148072f: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14148074a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1414807f0: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2969;

    // 0x141480801: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2887;

    // 0x14148082a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2942;

    // 0x141480842: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3078;

    // 0x14148088d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141480894: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3182;

    // 0x1414808bd: cmp r13, r8
    *(bytes<0>*)<sym> = 0xbb248dd502240a5b;

    // 0x1414808c4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3231;

    // 0x1414808d5: cmp r13, r8
    *(bytes<0>*)<sym> = 0xbb248dd502240a5c;

    // 0x1414808ec: cmp r13, r8
    *(bytes<0>*)<sym> = 0xf01015108aca9764;

    // 0x1414808f3: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3282;

    // 0x141480904: cmp r13, r8
    *(bytes<0>*)<sym> = 0xf01015108aca9763;

    // 0x14148090b: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3312;

    // 0x141480951: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0xe9;
    *(uint8_t*)0x7fff001fed4d = 0x20;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0xcc;
    *(uint8_t*)0x7fff001fed49 = 0x75;
    *(uint64_t*)0x7fff001fed48 = v3396;

    // 0x14148095d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t330;
    *(uint8_t*)0x7fff001feda6 = t331;
    *(uint8_t*)0x7fff001feda5 = t332;
    *(uint8_t*)0x7fff001feda4 = t333;
    *(uint8_t*)0x7fff001feda3 = t334;
    *(uint8_t*)0x7fff001feda2 = t335;
    *(uint8_t*)0x7fff001feda1 = t336;
    *(uint64_t*)0x7fff001feda0 = v3409;

    // 0x141480969: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t337;
    *(uint8_t*)0x7fff001fecc6 = t338;
    *(uint8_t*)0x7fff001fecc5 = t339;
    *(uint8_t*)0x7fff001fecc4 = t340;
    *(uint8_t*)0x7fff001fecc3 = t341;
    *(uint8_t*)0x7fff001fecc2 = t342;
    *(uint8_t*)0x7fff001fecc1 = t343;
    *(uint64_t*)0x7fff001fecc0 = v3422;

    // 0x141480975: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v3435;

    // 0x141480981: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3448;

    // 0x14148098d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3461;

    // 0x14148099c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t351;
    *(uint8_t*)0x7fff001fed66 = t352;
    *(uint8_t*)0x7fff001fed65 = t353;
    *(uint8_t*)0x7fff001fed64 = t354;
    *(uint8_t*)0x7fff001fed63 = t355;
    *(uint8_t*)0x7fff001fed62 = t356;
    *(uint8_t*)0x7fff001fed61 = t357;
    *(uint64_t*)0x7fff001fed60 = v3474;

    // 0x1414809ab: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3487;

    // 0x1414809ba: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v3500;

    // 0x1414809c9: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t365;
    *(uint8_t*)0x7fff001fecce = t366;
    *(uint8_t*)0x7fff001feccd = t367;
    *(uint8_t*)0x7fff001feccc = t368;
    *(uint8_t*)0x7fff001feccb = t369;
    *(uint8_t*)0x7fff001fecca = t370;
    *(uint8_t*)0x7fff001fecc9 = t371;
    *(uint64_t*)0x7fff001fecc8 = v3513;

    // 0x1414809d8: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t372;
    *(uint8_t*)0x7fff001fec7e = t373;
    *(uint8_t*)0x7fff001fec7d = t374;
    *(uint8_t*)0x7fff001fec7c = t375;
    *(uint8_t*)0x7fff001fec7b = t376;
    *(uint8_t*)0x7fff001fec7a = t377;
    *(uint8_t*)0x7fff001fec79 = t378;
    *(uint64_t*)0x7fff001fec78 = v3526;

    // 0x1414809e7: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t379;
    *(uint8_t*)0x7fff001fec86 = t380;
    *(uint8_t*)0x7fff001fec85 = t381;
    *(uint8_t*)0x7fff001fec84 = t382;
    *(uint8_t*)0x7fff001fec83 = t383;
    *(uint8_t*)0x7fff001fec82 = t384;
    *(uint8_t*)0x7fff001fec81 = t385;
    *(uint64_t*)0x7fff001fec80 = v3539;

    // 0x1414809f6: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t386;
    *(uint8_t*)0x7fff001fed56 = t387;
    *(uint8_t*)0x7fff001fed55 = t388;
    *(uint8_t*)0x7fff001fed54 = t389;
    *(uint8_t*)0x7fff001fed53 = t390;
    *(uint8_t*)0x7fff001fed52 = t391;
    *(uint8_t*)0x7fff001fed51 = t392;
    *(uint64_t*)0x7fff001fed50 = v3552;

    // 0x141480a5c: mov dword ptr [r9 + rax], r8d
    *(uint32_t*)0x7fff001fec60 = 0x91c04f48;

    // 0x141480b8e: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2864;

    // 0x141480b96: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3212;

    // 0x141480bb7: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x141480bc5: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x141480c24: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3359;

    // 0x141480c2e: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3378;

    // 0x141480c47: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4320;

    // 0x141480c5e: mov edx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x141480c60: and edx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x141480c65: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint32_t*)0x7fff001fed7c = v4344;

    // 0x141480c6b: lea esi, [rcx + 2]
    *(bytes<0>*)<sym> = t399;

    // 0x141480c6e: and esi, eax
    *(bytes<0>*)<sym> = t400;

    // 0x141480c76: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v4335;

    // 0x141480c7e: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t408;
    *(uint8_t*)0x7fff001fed9e = t409;
    *(uint8_t*)0x7fff001fed9d = t410;
    *(uint8_t*)0x7fff001fed9c = t411;
    *(uint8_t*)0x7fff001fed9b = t412;
    *(uint8_t*)0x7fff001fed9a = t413;
    *(uint8_t*)0x7fff001fed99 = t414;
    *(uint64_t*)0x7fff001fed98 = v4387;

    // 0x141480c85: mov ecx, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x141480c88: and ecx, eax
    *(bytes<0>*)<sym> = t416;

    // 0x141480c8d: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = t417;
    *(uint8_t*)0x7fff001fed7a = t418;
    *(uint8_t*)0x7fff001fed79 = t419;
    *(uint8_t*)0x7fff001fed78 = t420;
    *(uint32_t*)0x7fff001fed78 = v4408;

    // 0x141480c98: cmp esi, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x141480c9b: mov eax, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x141480c9e: adc eax, 0
    *(bytes<0>*)<sym> = t422;

    // 0x141480caa: and ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141480cb3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t424;
    *(uint8_t*)0x7fff001fed06 = t425;
    *(uint8_t*)0x7fff001fed05 = t426;
    *(uint8_t*)0x7fff001fed04 = t427;
    *(uint8_t*)0x7fff001fed03 = t428;
    *(uint8_t*)0x7fff001fed02 = t429;
    *(uint8_t*)0x7fff001fed01 = t430;
    *(uint64_t*)0x7fff001fed00 = v4473;

    // 0x141480cba: cmp ecx, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x141480cbd: adc eax, 0
    *(bytes<0>*)<sym> = t432;

    // 0x141480cd4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t433;
    *(uint8_t*)0x7fff001fedae = t434;
    *(uint8_t*)0x7fff001fedad = t435;
    *(uint8_t*)0x7fff001fedac = t436;
    *(uint8_t*)0x7fff001fedab = t437;
    *(uint8_t*)0x7fff001fedaa = t438;
    *(uint8_t*)0x7fff001feda9 = t439;
    *(uint64_t*)0x7fff001feda8 = v4524;

    // 0x141480d4d: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x141480d95: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141480d9c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4755;

    // 0x141480da7: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141480dba: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4659;

    // 0x141480de3: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4729;

    // 0x141480df7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141480dfe: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4883;

    // 0x141480e0c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4896;

    // 0x141480e51: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141480e57: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4993;

    // 0x141480e66: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x141480e73: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v5017;

    // 0x141480ee3: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x31;
    *(uint8_t*)0x7fff001fed0e = 0xee;
    *(uint8_t*)0x7fff001fed0d = 0x9b;
    *(uint8_t*)0x7fff001fed0c = 0xc5;
    *(uint8_t*)0x7fff001fed0b = 0x5d;
    *(uint8_t*)0x7fff001fed0a = 0x3d;
    *(uint8_t*)0x7fff001fed09 = 0xc;
    *(uint64_t*)0x7fff001fed08 = v5161;

    // 0x141480f35: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x1;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v5242;

    // 0x141480f4c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5280;

    // 0x141481031: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5538;

    // 0x14148103b: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t440;
    *(uint8_t*)0x7fff001fecd6 = t441;
    *(uint8_t*)0x7fff001fecd5 = t442;
    *(uint8_t*)0x7fff001fecd4 = t443;
    *(uint8_t*)0x7fff001fecd3 = t444;
    *(uint8_t*)0x7fff001fecd2 = t445;
    *(uint8_t*)0x7fff001fecd1 = t446;
    *(uint64_t*)0x7fff001fecd0 = v5553;

    // 0x141481090: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x14148109b: and ecx, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x1414810a0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t449;
    *(uint8_t*)0x7fff001fedc6 = t450;
    *(uint8_t*)0x7fff001fedc5 = t451;
    *(uint8_t*)0x7fff001fedc4 = t452;
    *(uint8_t*)0x7fff001fedc3 = t453;
    *(uint8_t*)0x7fff001fedc2 = t454;
    *(uint8_t*)0x7fff001fedc1 = t455;
    *(uint64_t*)0x7fff001fedc0 = v5670;

    // 0x1414810d5: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x6e;
    *(uint8_t*)0x7fff001fecde = 0x23;
    *(uint8_t*)0x7fff001fecdd = 0x20;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x7b;
    *(uint8_t*)0x7fff001fecd9 = 0x4c;
    *(uint64_t*)0x7fff001fecd8 = v5741;

    // 0x1414810e6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5765;

    // 0x14148116d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5927;

    // 0x141481185: cmp r11, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x14148118c: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2d = t457;

    // 0x1414811c9: cmp r11, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x1414811d0: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2c = t459;

    // 0x14148120d: cmp r11, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x141481213: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t461;
    *(uint8_t*)0x7fff001fee2e = t461;

    // 0x141481286: mov eax, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x14148128e: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x141481293: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6283;

    // 0x1414812b8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6328;

    // 0x141481335: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6477;

    // 0x14148134c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7a88677988e1d915;

    // 0x141481356: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14148139c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x19428eae7fc158c4;

    // 0x1414813a2: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1414813e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x252314c59ee273cc;

    // 0x1414813ee: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6697;

    // 0x141481424: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6761;

    // 0x141481462: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t465;
    *(uint8_t*)0x7fff001fed1e = t466;
    *(uint8_t*)0x7fff001fed1d = t467;
    *(uint8_t*)0x7fff001fed1c = t468;
    *(uint8_t*)0x7fff001fed1b = t469;
    *(uint8_t*)0x7fff001fed1a = t470;
    *(uint8_t*)0x7fff001fed19 = t471;
    *(uint64_t*)0x7fff001fed18 = v6867;

    // 0x14148148c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xa4;
    *(uint8_t*)0x7fff001fed36 = 0xaf;
    *(uint8_t*)0x7fff001fed35 = 0x8d;
    *(uint8_t*)0x7fff001fed34 = 0xdd;
    *(uint8_t*)0x7fff001fed33 = 0x61;
    *(uint8_t*)0x7fff001fed32 = 0xbd;
    *(uint8_t*)0x7fff001fed31 = 0x4c;
    *(uint64_t*)0x7fff001fed30 = v6903;

    // 0x1414814c4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6971;

    // 0x141481567: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7150;

    // 0x141481583: sub r9d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x14148158e: and eax, edi
    *(bytes<0>*)<sym> = t473;

    // 0x141481590: add r9d, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x141481593: and r9d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x1414815a6: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7242;

    // 0x1414815ac: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414815b9: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7276;

    // 0x1414815c2: cmp dword ptr [rbp - 0xb4], eax
    *(bytes<0>*)<sym> = t476;

    // 0x1414815e0: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7308;

    // 0x1414815e8: mov edi, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1414815f5: add ecx, edi
    *(bytes<0>*)<sym> = t478;

    // 0x1414815fa: and r8d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x141481607: cmp eax, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x14148160e: add r14d, r11d
    *(bytes<0>*)<sym> = t481;

    // 0x141481611: add ecx, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x141481623: and r10d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x14148162e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7439;

    // 0x141481637: cmp dword ptr [rbp - 0xb8], r8d
    *(bytes<0>*)<sym> = t484;

    // 0x141481643: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t485;

    // 0x14148164c: and eax, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x14148164e: or eax, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x141481658: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148166f: cmp r8d, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x141481677: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = t489;

    // 0x141481682: and esi, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x141481685: or esi, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x14148168d: add eax, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t492;

    // 0x141481698: add eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1414816cc: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v7679;

    // 0x141481727: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v7806;

    // 0x1414817c2: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v7963;

    // 0x1414817cd: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t494;
    *(uint8_t*)0x7fff001fede6 = t495;
    *(uint8_t*)0x7fff001fede5 = t496;
    *(uint8_t*)0x7fff001fede4 = t497;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v7985;

    // 0x14148180c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t501;
    *(uint8_t*)0x7fff001fed96 = t502;
    *(uint8_t*)0x7fff001fed95 = t503;
    *(uint8_t*)0x7fff001fed94 = t504;
    *(uint8_t*)0x7fff001fed93 = t505;
    *(uint8_t*)0x7fff001fed92 = t506;
    *(uint8_t*)0x7fff001fed91 = t507;
    *(uint64_t*)0x7fff001fed90 = v8103;

    // 0x14148181c: movzx eax, al
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1414818e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8328;

    // 0x1414818f1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8352;

    // 0x141481933: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v8435;

    // 0x141481960: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141481968: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141481995: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414819d2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t517;
    *(uint8_t*)0x7fff001fed8e = t518;
    *(uint8_t*)0x7fff001fed8d = t519;
    *(uint8_t*)0x7fff001fed8c = t520;
    *(uint8_t*)0x7fff001fed8b = t521;
    *(uint8_t*)0x7fff001fed8a = t522;
    *(uint8_t*)0x7fff001fed89 = t523;
    *(uint64_t*)0x7fff001fed88 = v8689;

    // 0x1414819ed: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8724;

    // 0x141481a5f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t524;
    *(uint8_t*)0x7fff001fedb6 = t525;
    *(uint8_t*)0x7fff001fedb5 = t526;
    *(uint8_t*)0x7fff001fedb4 = t527;
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint64_t*)0x7fff001fedb0 = v8831;

    // 0x141481a78: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t531;
    *(uint8_t*)0x7fff001fedde = t532;
    *(uint8_t*)0x7fff001feddd = t533;
    *(uint8_t*)0x7fff001feddc = t534;
    *(uint8_t*)0x7fff001feddb = t535;
    *(uint8_t*)0x7fff001fedda = t536;
    *(uint8_t*)0x7fff001fedd9 = t537;
    *(uint64_t*)0x7fff001fedd8 = v8890;

    // 0x141481a88: mov eax, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x141481a8b: and eax, edx
    *(bytes<0>*)<sym> = t539;

    // 0x141481a8d: add eax, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141481a8f: lea esi, [r8 + rdx]
    *(bytes<0>*)<sym> = t541;

    // 0x141481a98: and esi, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x141481a9a: neg eax
    *(bytes<0>*)<sym> = t543;

    // 0x141481a9c: lea r13d, [r8 + rax]
    *(bytes<0>*)<sym> = t544;

    // 0x141481aa0: add r13d, 0x6c16f
    *(bytes<0>*)<sym> = t545;

    // 0x141481aa7: and r13d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x141481abe: and r10d, 0xa3f7a
    *(bytes<0>*)<sym> = t547;

    // 0x141481ac7: cmp esi, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141481ad0: cmp r13d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x141481ad7: add ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x141481ade: lea esi, [rcx + rbx]
    *(bytes<0>*)<sym> = t551;

    // 0x141481ae3: and edx, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x141481ae6: sub esi, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x141481ae9: sub esi, r15d
    *(bytes<0>*)<sym> = t554;

    // 0x141481aec: and r14d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x141481b01: and r8d, 0x17b2e
    *(bytes<0>*)<sym> = t556;

    // 0x141481b0a: cmp edx, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x141481b11: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t558;

    // 0x141481b1a: and ebx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x141481b1c: or ebx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141481b20: or r10d, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x141481b26: and eax, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x141481b2b: cmp r14d, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141481b4e: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v9218;

    // 0x141481b55: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v9233;

    // 0x141481b60: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v9246;

    // 0x141481b68: mov qword ptr [rdx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t578;
    *(uint8_t*)0x7fff001fee96 = t579;
    *(uint8_t*)0x7fff001fee95 = t580;
    *(uint8_t*)0x7fff001fee94 = t581;
    *(uint8_t*)0x7fff001fee93 = t582;
    *(uint8_t*)0x7fff001fee92 = t583;
    *(uint8_t*)0x7fff001fee91 = t584;
    *(uint64_t*)0x7fff001fee90 = v9259;

    // 0x141481b70: mov qword ptr [rdx + 0x58], rdi
    *(uint64_t*)0x7fff001fee98 = v9272;

    // 0x141481b78: mov qword ptr [rdx + 0x60], rdi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9285;

    // 0x141481b80: mov qword ptr [rdx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t585;
    *(uint8_t*)0x7fff001feece = t586;
    *(uint8_t*)0x7fff001feecd = t587;
    *(uint8_t*)0x7fff001feecc = t588;
    *(uint8_t*)0x7fff001feecb = t589;
    *(uint8_t*)0x7fff001feeca = t590;
    *(uint8_t*)0x7fff001feec9 = t591;
    *(uint64_t*)0x7fff001feec8 = v9298;

    // 0x141481b8e: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v9311;

    // 0x141481b99: mov qword ptr [rdx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9324;

    // 0x141481ba3: mov qword ptr [rdx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t599;
    *(uint8_t*)0x7fff001fef66 = t600;
    *(uint8_t*)0x7fff001fef65 = t601;
    *(uint8_t*)0x7fff001fef64 = t602;
    *(uint8_t*)0x7fff001fef63 = t603;
    *(uint8_t*)0x7fff001fef62 = t604;
    *(uint8_t*)0x7fff001fef61 = t605;
    *(uint64_t*)0x7fff001fef60 = v8800;

    // 0x141481bad: or ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x141481baf: or ecx, r8d
    *(bytes<0>*)<sym> = t607;

    // 0x141481bb2: add ebx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x141481bb4: sub ebx, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x141481bc3: add ebx, 0x2bd97
    *(bytes<0>*)<sym> = t610;

    // 0x141481c18: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v9505;

    // 0x141481c8c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t618;
    *(uint8_t*)0x7fff001fefde = t619;
    *(uint8_t*)0x7fff001fefdd = t620;
    *(uint8_t*)0x7fff001fefdc = t621;
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint64_t*)0x7fff001fefd8 = v9618;

    // 0x14049d257: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14049d25c;

    // 0x14049d264: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14049d268;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t625;
    *(uint8_t*)0x7fff001feff6 = t626;
    *(uint8_t*)0x7fff001feff5 = t627;
    *(uint8_t*)0x7fff001feff4 = t628;
    *(uint8_t*)0x7fff001feff3 = t629;
    *(uint8_t*)0x7fff001feff2 = t630;
    *(uint8_t*)0x7fff001feff1 = t631;
    *(uint64_t*)0x7fff001feff0 = v9901;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t632;
    *(uint8_t*)0x7fff001fefee = t633;
    *(uint8_t*)0x7fff001fefed = t634;
    *(uint8_t*)0x7fff001fefec = t635;
    *(uint8_t*)0x7fff001fefeb = t636;
    *(uint8_t*)0x7fff001fefea = t637;
    *(uint8_t*)0x7fff001fefe9 = t638;
    *(uint64_t*)0x7fff001fefe8 = v9877;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t639;
    *(uint8_t*)0x7fff001fefe6 = t640;
    *(uint8_t*)0x7fff001fefe5 = t641;
    *(uint8_t*)0x7fff001fefe4 = t642;
    *(uint8_t*)0x7fff001fefe3 = t643;
    *(uint8_t*)0x7fff001fefe2 = t644;
    *(uint8_t*)0x7fff001fefe1 = t645;
    *(uint64_t*)0x7fff001fefe0 = v9899;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9875;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t646;
    *(uint8_t*)0x7fff001fefd6 = t647;
    *(uint8_t*)0x7fff001fefd5 = t648;
    *(uint8_t*)0x7fff001fefd4 = t649;
    *(uint8_t*)0x7fff001fefd3 = t650;
    *(uint8_t*)0x7fff001fefd2 = t651;
    *(uint8_t*)0x7fff001fefd1 = t652;
    *(uint64_t*)0x7fff001fefd0 = v9885;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t653;
    *(uint8_t*)0x7fff001fefce = t654;
    *(uint8_t*)0x7fff001fefcd = t655;
    *(uint8_t*)0x7fff001fefcc = t656;
    *(uint8_t*)0x7fff001fefcb = t657;
    *(uint8_t*)0x7fff001fefca = t658;
    *(uint8_t*)0x7fff001fefc9 = t659;
    *(uint64_t*)0x7fff001fefc8 = v9917;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t660;
    *(uint8_t*)0x7fff001fefc6 = t661;
    *(uint8_t*)0x7fff001fefc5 = t662;
    *(uint8_t*)0x7fff001fefc4 = t663;
    *(uint8_t*)0x7fff001fefc3 = t664;
    *(uint8_t*)0x7fff001fefc2 = t665;
    *(uint8_t*)0x7fff001fefc1 = t666;
    *(uint64_t*)0x7fff001fefc0 = v9915;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t667;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t668;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v10134;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v10236;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t669;
    *(uint8_t*)0x7fff001fee7e = t670;
    *(uint8_t*)0x7fff001fee7d = t671;
    *(uint8_t*)0x7fff001fee7c = t672;
    *(uint8_t*)0x7fff001fee7b = t673;
    *(uint8_t*)0x7fff001fee7a = t674;
    *(uint8_t*)0x7fff001fee79 = t675;
    *(uint64_t*)0x7fff001fee78 = v10195;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10238;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v10211;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v10232;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t676;
    *(uint8_t*)0x7fff001fee26 = t677;
    *(uint8_t*)0x7fff001fee25 = t678;
    *(uint8_t*)0x7fff001fee24 = t679;
    *(uint8_t*)0x7fff001fee23 = t680;
    *(uint8_t*)0x7fff001fee22 = t681;
    *(uint8_t*)0x7fff001fee21 = t682;
    *(uint64_t*)0x7fff001fee20 = v10132;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
