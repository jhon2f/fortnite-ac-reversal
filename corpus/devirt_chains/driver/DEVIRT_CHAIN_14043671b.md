# Devirtualized pseudocode — chain driver_14043671b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043671b` |
| seed | `0x416b8e4e97a8827e` |
| insns_emulated | `3781` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1114 |
| raw mem_writes | 6434 |
| stmts after lifting | 2566 |
| constant-only writes before fold | 1304 |
| constant-only writes after fold  | 1304 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 687 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259de
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2934)
    t2 = concat(extract<63:8>(v3711), (extract<7:0>(v2934) ^ 0x1))
    t3 = concat(extract<63:8>(v3711), ((extract<7:0>(v2934) ^ 0x1) | 0x1))
    t4 = zext<?>(v3755)
    t5 = zext<?>(v3758)
    t6 = (v3773 * v3766)
    t7 = (v3779 + v3775)
    t8 = (v3781 * v2053)
    t9 = (v3999 * v3709)
   t10 = (v4005 - v4001)
   t11 = (v4021 + v4001)
   t12 = (v4029 + v4070)
   t13 = (v4208 * v3709)
   t14 = (v4253 + v4261)
   t15 = (v4420 * v3709)
   t16 = (v4455 + v4463)
   t17 = (v4606 * v3709)
   t18 = (v4614 - v4608)
   t19 = (v4632 + v4608)
   t20 = (v4640 + v4650)
   t21 = (v4694 * v3709)
   t22 = (v4702 - v4696)
   t23 = (v4718 + v4696)
   t24 = (v4726 + v4734)
   t25 = (v4812 * v4700)
   t26 = (v4839 + v4847)
   t27 = (v4868 - v4630)
   t28 = (v4870 - v4861)
   t29 = (v4886 + v4878)
   t30 = (v4800 * v5115)
   t31 = (v5107 - v5117)
   t32 = (v5137 + v5117)
   t33 = (v5145 + v5129)
   t34 = (v5258 ^ v5254)
   t35 = (v5260 * v5254)
   t36 = (v5271 >> 0x3c)
   t37 = (v5280 >> 0x20)
   t38 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t39 = (v5289 ^ v5267)
   t40 = (v5307 ^ v5305)
   t41 = (v5309 * v5305)
   t42 = (v5320 >> 0x3c)
   t43 = (v5329 >> 0x20)
   t44 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t45 = (v5303 * v5254)
   t46 = (v5338 ^ v5316)
   t47 = (v5349 * v5305)
   t48 = (v5362 ^ v5360)
   t49 = (v5364 * v5360)
   t50 = (v5375 >> 0x3c)
   t51 = (v5384 >> 0x20)
   t52 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t53 = (v5393 ^ v5371)
   t54 = (v5400 * v5360)
   t55 = (v5407 ^ v5356)
   t56 = (v5418 ^ v5411)
   t57 = (v5429 ^ v5427)
   t58 = (v5431 * v5427)
   t59 = (v5442 >> 0x3c)
   t60 = (v5451 >> 0x20)
   t61 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t62 = (v5460 ^ v5438)
   t63 = (v5467 * v5427)
   t64 = (v5474 ^ v5356)
   t65 = (v5485 ^ v5478)
   t66 = (v5345 ^ v5356)
   t67 = (v5512 + v5494)
   t68 = (v5487 | v5420)
   t69 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t70 = (v5540 ^ v5538)
   t71 = (v5542 * v5538)
   t72 = (v5553 >> 0x3c)
   t73 = (v5562 >> 0x20)
   t74 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t75 = (v5571 ^ v5549)
   t76 = (v5578 * v5538)
   t77 = (v5585 ^ v5356)
   t78 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5610)
   t80 = (v5514 * v5611)
   t81 = (v5646 - v5629)
   t82 = (v5779 - v5771)
   t83 = (v5789 + v5781)
   t84 = (v5904 - v5863)
   t85 = (v5933 - v5931)
   t86 = (v5889 - v5863)
   t87 = (v5973 + v5965)
   t88 = (v5983 + v3806)
   t89 = -(v6023)
   t90 = (v6041 + v6049)
   t91 = (v6051 + 0x8d894)
   t92 = (v6039 + v6073)
   t93 = zext<?>(v6342)
   t94 = zext<?>(v6345)
   t95 = zext<?>(v6355)
   t96 = zext<?>(v6358)
   t97 = zext<?>(v6366)
   t98 = zext<?>(v6375)
   t99 = zext<?>(v6384)
  t100 = zext<?>(v6392)
  t101 = zext<?>(v6401)
  t102 = zext<?>(v6404)
  t103 = zext<?>(v6413)
  t104 = (v6421 >> 0x15)
  t105 = zext<?>(v6430)
  t106 = zext<?>(v6433)
  t107 = (v6441 >> 0x14)
  t108 = zext<?>(v6450)
  t109 = concat(0x0, (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6496)
  t111 = zext<?>(v6507)
  t112 = zext<?>(v6516)
  t113 = (v6517 << 0x15)
  t114 = (v6414 | v6527)
  t115 = zext<?>(v6541)
  t116 = (v5256 >> 0x2a)
  t117 = zext<?>(v6556)
  t118 = zext<?>(v6559)
  t119 = (v6567 >> 0x29)
  t120 = zext<?>(v6576)
  t121 = zext<?>(v6584)
  t122 = concat(0x0, (((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6626)
  t124 = zext<?>(v6634)
  t125 = concat(0x0, ((v6655 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6659)
  t127 = zext<?>(v6662)
  t128 = zext<?>(v6670)
  t129 = zext<?>(v6686)
  t130 = zext<?>(v6697)
  t131 = zext<?>(v6706)
  t132 = (v6707 << 0x2a)
  t133 = (v6534 & v6724)
  t134 = (v6726 | v6717)
  t135 = (v6740 >> 0x3f)
  t136 = zext<?>(v6749)
  t137 = (v6757 >> 0x3e)
  t138 = concat(extract<63:8>(v6759), (extract<7:0>(v6759) ^ extract<7:0>(v6749)))
  t139 = zext<?>(v6773)
  t140 = zext<?>(v6781)
  t141 = concat(0x1fff, (((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x1fff, ((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6759) ^ extract<7:0>(v6749))))
  t143 = concat(0x0, (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))))
  t145 = zext<?>(v6820)
  t146 = zext<?>(v6828)
  t147 = concat(extract<63:8>(v6759), ((v6842 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v6759), (((v6842 == 1) ? 0x1 : 0x0) & ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)))))
  t149 = concat(0x0, (((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) | (((v6842 == 1) ? 0x1 : 0x0) & ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))))))
  t151 = concat(0x0, (((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) | (((v6842 == 1) ? 0x1 : 0x0) & ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6759) ^ extract<7:0>(v6749)))))
  t152 = zext<?>(v6878)
  t153 = (v6879 << 0x3f)
  t154 = ((extract<0:0>((v6733 >> 0x3f)) == 0) ? v6733 : (v6733 & (v6733 - 0x8000000000000000)))
  t155 = (v6889 | v6881)
  t156 = (v6898 - v6900)
  t157 = (v6916 - v6900)
  t158 = (v7059 * v7027)
  t159 = -(v7066)
  t160 = (v7027 - v7066)
  t161 = (v7151 * v6891)
  t162 = (v6891 - v6340)
  t163 = (v7153 - v6340)
  t164 = (v7197 * v7149)
  t165 = (v7289 & v7291)
  t166 = (v7279 & v7291)
  t167 = (v7307 >> 0x2a)
  t168 = zext<?>(v7327)
  t169 = zext<?>(v7343)
  t170 = zext<?>(v7367)
  t171 = (v7368 << 0x2a)
  t172 = -(v7383)
  t173 = zext<?>(v7414)
  t174 = zext<?>(v7422)
  t175 = (v7435 - v7404)
  t176 = zext<?>(v7471)
  t177 = (v7486 >> 0x18)
  t178 = zext<?>(v7513)
  t179 = zext<?>(v7516)
  t180 = concat(0x0, (((~(v7533) & ~(v7537)) == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7558)
  t183 = zext<?>(v7569)
  t184 = zext<?>(v7577)
  t185 = zext<?>(v7586)
  t186 = zext<?>(v7595)
  t187 = (v7587 << 0x18)
  t188 = (v7268 >> 0x30)
  t189 = zext<?>(v7633)
  t190 = concat(0x0, (((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7658)
  t192 = concat(0x0, ((v7679 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7683)
  t194 = zext<?>(v7691)
  t195 = concat(0x0, (((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7783)
  t197 = zext<?>(v7792)
  t198 = concat(0x0, ((v7813 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7817)
  t200 = zext<?>(v7825)
  t201 = zext<?>(v7833)
  t202 = zext<?>(v7842)
  t203 = zext<?>(v7851)
  t204 = zext<?>(v7860)
  t205 = (v7869 & v7610)
  t206 = (v7861 << 0x30)
  t207 = (v7871 - v7404)
  t208 = (v7885 + v7878)
  t209 = (v8224 - v8226)
  t210 = (v8220 - v8226)
  t211 = (v8256 + v8248)
  t212 = (v8216 * v8226)
  t213 = (v8359 - v8357)
  t214 = (v8369 + v8361)
  t215 = (v8391 - v8383)
  t216 = (v8413 - v8405)
  t217 = (v8423 + v8415)
  t218 = (v8447 * v8451)
  t219 = (v8457 + v8453)
  t220 = (v8479 + v8471)
  t221 = (v8501 + v8493)
  t222 = (v8517 + v8525)
  t223 = (v8527 + 0x65606)
  t224 = (v8541 - v8439)
  t225 = (v8557 + v8565)
  t226 = (v8586 * v8597)
  t227 = (v8439 + v3806)
  t228 = (v8751 + v8743)
  t229 = (v8449 * v8780)
  t230 = (v8782 + v3884)
  t231 = (v8834 + v8826)
  t232 = (v8836 + v6083)
  t233 = (v9020 * v9018)
  t234 = (v9026 >> 0x20)
  t235 = (v9035 >> 0x3c)
  t236 = (v9028 >> (zext<64>(extract<7:0>(v9037)) & 0x3f))
  t237 = (v9044 ^ v9022)
  t238 = (v9053 * v9018)
  t239 = (v9060 ^ v9014)
  t240 = (v9085 * v9064)
  t241 = -(v9087)
  t242 = (v9103 * v9064)
  t243 = (v9109 ^ v9014)
  t244 = (v9111 ^ v9105)
  t245 = (v9125 * v9064)
  t246 = (v9131 - v9127)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v2807)
  t332 = extract<55:48>(v2807)
  t333 = extract<47:40>(v2807)
  t334 = extract<39:32>(v2807)
  t335 = extract<31:24>(v2807)
  t336 = extract<23:16>(v2807)
  t337 = extract<15:8>(v2807)
  t338 = (extract<31:0>(v2807) >> 0x1f)
  t339 = extract<63:56>(v2935)
  t340 = extract<55:48>(v2935)
  t341 = extract<47:40>(v2935)
  t342 = extract<39:32>(v2935)
  t343 = extract<31:24>(v2934)
  t344 = extract<23:16>(v2934)
  t345 = extract<15:8>(v2934)
  t346 = ((extract<7:0>(v2934) ^ 0x1) | 0x1)
  t347 = zext<?>(v3754)
  t348 = (v3755 & 0x1)
  t349 = extract<63:56>(v3791)
  t350 = extract<55:48>(v3791)
  t351 = extract<47:40>(v3791)
  t352 = extract<39:32>(v3791)
  t353 = extract<31:24>(v3791)
  t354 = extract<23:16>(v3791)
  t355 = extract<15:8>(v3791)
  t356 = extract<63:56>(v3819)
  t357 = extract<55:48>(v3819)
  t358 = extract<47:40>(v3819)
  t359 = extract<39:32>(v3819)
  t360 = extract<31:24>(v3819)
  t361 = extract<23:16>(v3819)
  t362 = extract<15:8>(v3819)
  t363 = extract<63:56>(v3832)
  t364 = extract<55:48>(v3832)
  t365 = extract<47:40>(v3832)
  t366 = extract<39:32>(v3832)
  t367 = extract<31:24>(v3832)
  t368 = extract<23:16>(v3832)
  t369 = extract<15:8>(v3832)
  t370 = extract<63:56>(v3858)
  t371 = extract<55:48>(v3858)
  t372 = extract<47:40>(v3858)
  t373 = extract<39:32>(v3858)
  t374 = extract<31:24>(v3858)
  t375 = extract<23:16>(v3858)
  t376 = extract<15:8>(v3858)
  t377 = extract<63:56>(v3871)
  t378 = extract<55:48>(v3871)
  t379 = extract<47:40>(v3871)
  t380 = extract<39:32>(v3871)
  t381 = extract<31:24>(v3871)
  t382 = extract<23:16>(v3871)
  t383 = extract<15:8>(v3871)
  t384 = extract<63:56>(v3886)
  t385 = extract<55:48>(v3886)
  t386 = extract<47:40>(v3886)
  t387 = extract<39:32>(v3886)
  t388 = extract<31:24>(v3886)
  t389 = extract<23:16>(v3886)
  t390 = extract<15:8>(v3886)
  t391 = extract<63:56>(v3899)
  t392 = extract<55:48>(v3899)
  t393 = extract<47:40>(v3899)
  t394 = extract<39:32>(v3899)
  t395 = extract<31:24>(v3899)
  t396 = extract<23:16>(v3899)
  t397 = extract<15:8>(v3899)
  t398 = extract<63:56>(v3912)
  t399 = extract<55:48>(v3912)
  t400 = extract<47:40>(v3912)
  t401 = extract<39:32>(v3912)
  t402 = extract<31:24>(v3912)
  t403 = extract<23:16>(v3912)
  t404 = extract<15:8>(v3912)
  t405 = extract<63:56>(v3925)
  t406 = extract<55:48>(v3925)
  t407 = extract<47:40>(v3925)
  t408 = extract<39:32>(v3925)
  t409 = extract<31:24>(v3925)
  t410 = extract<23:16>(v3925)
  t411 = extract<15:8>(v3925)
  t412 = extract<63:56>(v3938)
  t413 = extract<55:48>(v3938)
  t414 = extract<47:40>(v3938)
  t415 = extract<39:32>(v3938)
  t416 = extract<31:24>(v3938)
  t417 = extract<23:16>(v3938)
  t418 = extract<15:8>(v3938)
  t419 = extract<63:56>(v4748)
  t420 = extract<55:48>(v4748)
  t421 = extract<47:40>(v4748)
  t422 = extract<39:32>(v4748)
  t423 = extract<31:24>(v4748)
  t424 = extract<23:16>(v4748)
  t425 = extract<15:8>(v4748)
  t426 = extract<63:56>(v5153)
  t427 = extract<55:48>(v5153)
  t428 = extract<47:40>(v5153)
  t429 = extract<39:32>(v5153)
  t430 = extract<31:24>(v5153)
  t431 = extract<23:16>(v5153)
  t432 = extract<15:8>(v5153)
  t433 = extract<63:56>(v5494)
  t434 = extract<55:48>(v5494)
  t435 = extract<47:40>(v5494)
  t436 = extract<39:32>(v5494)
  t437 = extract<31:24>(v5494)
  t438 = extract<23:16>(v5494)
  t439 = extract<15:8>(v5494)
  t440 = (v5589 - v5596)
  t441 = (extract<31:0>(v5608) & extract<31:0>(v5536))
  t442 = extract<63:56>(v5611)
  t443 = extract<55:48>(v5611)
  t444 = extract<47:40>(v5611)
  t445 = extract<39:32>(v5611)
  t446 = extract<31:24>(v5610)
  t447 = extract<23:16>(v5610)
  t448 = extract<15:8>(v5610)
  t449 = extract<63:56>(v6083)
  t450 = extract<55:48>(v6083)
  t451 = extract<47:40>(v6083)
  t452 = extract<39:32>(v6083)
  t453 = extract<31:24>(v6083)
  t454 = extract<23:16>(v6083)
  t455 = extract<15:8>(v6083)
  t456 = extract<31:0>(v6340)
  t457 = (v6342 & 0x1fffff)
  t458 = (v6355 & 0x94fe1)
  t459 = (v6358 + v6358)
  t460 = (0x94fe1 + extract<31:0>(v6340))
  t461 = (v6375 & 0x1fffff)
  t462 = -(v6366)
  t463 = extract<31:0>((v5256 + v6393))
  t464 = (v6401 + 0x94fe1)
  t465 = (v6404 & 0x1fffff)
  t466 = extract<31:0>(v6423)
  t467 = (v6430 & 0x1fffff)
  t468 = (extract<31:0>(v6443) & 0x1e93ce)
  t469 = (v6413 - v6384)
  t470 = (v6384 - v6345)
  t471 = ((extract<31:0>(v6423) + 0xf49e7) + zext<?>(v6490))
  t472 = (v6496 - v6450)
  t473 = (v6507 - extract<31:0>(v6473))
  t474 = (v6516 & 0x1fffff)
  t475 = extract<31:0>(v6549)
  t476 = (v6556 & 0x1fffff)
  t477 = (extract<31:0>(v6569) & 0xcda12)
  t478 = (v6496 & 0x1fffff)
  t479 = (v6541 - v6584)
  t480 = (v6450 | extract<31:0>(v6473))
  t481 = -(v6626)
  t482 = (v6634 & 0x1fffff)
  t483 = extract<31:0>(v6657)
  t484 = (v6659 & extract<31:0>(v6473))
  t485 = (v6662 | extract<31:0>(v6607))
  t486 = (v6584 - v6433)
  t487 = ((extract<31:0>(v6549) + 0x166d09) + zext<?>(v6680))
  t488 = (v6686 - v6576)
  t489 = (v6697 - v6670)
  t490 = (extract<31:0>(v6742) ^ 0xd6f053d7)
  t491 = (v6706 & 0x1fffff)
  t492 = (v6686 & 0x1fffff)
  t493 = (v6559 - v6781)
  t494 = (v6670 | v6576)
  t495 = -(v6820)
  t496 = (v6828 & 0x1fffff)
  t497 = (v6773 - v6781)
  t498 = (((((~(v6855) & ~(v6859)) == 1) ? 0x1 : 0x0) | (((v6842 == 1) ? 0x1 : 0x0) & ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | (((v6655 == 1) ? 0x1 : 0x0) & (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6759) ^ extract<7:0>(v6749))))
  t499 = zext<?>(v6877)
  t500 = extract<63:56>(v7004)
  t501 = extract<55:48>(v7004)
  t502 = extract<47:40>(v7004)
  t503 = extract<39:32>(v7004)
  t504 = extract<31:24>(v7004)
  t505 = extract<23:16>(v7004)
  t506 = extract<15:8>(v7004)
  t507 = extract<63:56>(v7037)
  t508 = extract<55:48>(v7037)
  t509 = extract<47:40>(v7037)
  t510 = extract<39:32>(v7037)
  t511 = extract<63:56>(v7130)
  t512 = extract<55:48>(v7130)
  t513 = extract<47:40>(v7130)
  t514 = extract<39:32>(v7130)
  t515 = extract<31:24>(v7130)
  t516 = extract<23:16>(v7130)
  t517 = extract<15:8>(v7130)
  t518 = extract<63:56>(v7245)
  t519 = extract<55:48>(v7245)
  t520 = extract<47:40>(v7245)
  t521 = extract<39:32>(v7245)
  t522 = extract<31:24>(v7245)
  t523 = extract<23:16>(v7245)
  t524 = extract<15:8>(v7245)
  t525 = extract<31:0>(v7309)
  t526 = (v7300 - v7293)
  t527 = (extract<31:0>(v7309) + zext<?>(v7337))
  t528 = (v7343 - (v7327 + zext<?>(v7361)))
  t529 = extract<31:0>(v7268)
  t530 = extract<63:56>(v7437)
  t531 = extract<55:48>(v7437)
  t532 = extract<47:40>(v7437)
  t533 = extract<39:32>(v7437)
  t534 = extract<31:24>(v7437)
  t535 = extract<23:16>(v7437)
  t536 = extract<15:8>(v7437)
  t537 = (v7422 & 0xffffff)
  t538 = extract<31:0>(v7488)
  t539 = -(v7471)
  t540 = (v7513 + extract<31:0>(v7539))
  t541 = (v7558 & 0xffffff)
  t542 = (v7558 - v7516)
  t543 = (v7577 - extract<31:0>(v7556))
  t544 = (0xffffff & v7586)
  t545 = extract<31:0>(v7617)
  t546 = -(v7569)
  t547 = (extract<31:0>(v7488) + extract<31:0>(v7539))
  t548 = (v7658 & 0xffffff)
  t549 = (extract<31:0>(v7681) & extract<31:0>(v7539))
  t550 = (v7683 | extract<31:0>(v7656))
  t551 = (v7595 - v7569)
  t552 = extract<63:56>(v7716)
  t553 = extract<55:48>(v7716)
  t554 = extract<47:40>(v7716)
  t555 = extract<39:32>(v7716)
  t556 = extract<31:24>(v7716)
  t557 = extract<23:16>(v7716)
  t558 = extract<15:8>(v7716)
  t559 = extract<63:56>(v7742)
  t560 = extract<55:48>(v7742)
  t561 = extract<47:40>(v7742)
  t562 = extract<39:32>(v7742)
  t563 = extract<31:24>(v7742)
  t564 = extract<23:16>(v7742)
  t565 = extract<15:8>(v7742)
  t566 = extract<63:56>(v7755)
  t567 = extract<55:48>(v7755)
  t568 = extract<47:40>(v7755)
  t569 = extract<39:32>(v7755)
  t570 = extract<31:24>(v7755)
  t571 = extract<23:16>(v7755)
  t572 = extract<15:8>(v7755)
  t573 = extract<63:56>(v7770)
  t574 = extract<55:48>(v7770)
  t575 = extract<47:40>(v7770)
  t576 = extract<39:32>(v7770)
  t577 = extract<31:24>(v7770)
  t578 = extract<23:16>(v7770)
  t579 = extract<15:8>(v7770)
  t580 = (v7516 + extract<31:0>(v7556))
  t581 = -(v7783)
  t582 = (v7792 & 0xffffff)
  t583 = (extract<31:0>(v7815) & extract<31:0>(v7556))
  t584 = (v7817 | extract<31:0>(v7768))
  t585 = (v7825 + v7633)
  t586 = (v7842 + v7691)
  t587 = (v7851 - v7833)
  t588 = extract<63:56>(v7945)
  t589 = extract<55:48>(v7945)
  t590 = extract<47:40>(v7945)
  t591 = extract<39:32>(v7945)
  t592 = extract<31:24>(v7945)
  t593 = extract<23:16>(v7945)
  t594 = extract<15:8>(v7945)
  t595 = extract<63:56>(v8174)
  t596 = extract<55:48>(v8174)
  t597 = extract<47:40>(v8174)
  t598 = extract<39:32>(v8174)
  t599 = extract<31:24>(v8174)
  t600 = extract<23:16>(v8174)
  t601 = extract<15:8>(v8174)
  t602 = extract<63:56>(v8322)
  t603 = extract<55:48>(v8322)
  t604 = extract<47:40>(v8322)
  t605 = extract<39:32>(v8322)
  t606 = extract<31:24>(v8322)
  t607 = extract<23:16>(v8322)
  t608 = extract<15:8>(v8322)
  t609 = extract<63:56>(v8609)
  t610 = extract<55:48>(v8609)
  t611 = extract<47:40>(v8609)
  t612 = extract<39:32>(v8609)
  t613 = extract<31:24>(v8609)
  t614 = extract<23:16>(v8609)
  t615 = extract<15:8>(v8609)
  t616 = extract<63:56>(v8761)
  t617 = extract<55:48>(v8761)
  t618 = extract<47:40>(v8761)
  t619 = extract<39:32>(v8761)
  t620 = extract<31:24>(v8761)
  t621 = extract<23:16>(v8761)
  t622 = extract<15:8>(v8761)
  t623 = extract<63:56>(v8892)
  t624 = extract<55:48>(v8892)
  t625 = extract<47:40>(v8892)
  t626 = extract<39:32>(v8892)
  t627 = extract<31:24>(v8892)
  t628 = extract<23:16>(v8892)
  t629 = extract<15:8>(v8892)
  t630 = extract<63:56>(v8900)
  t631 = extract<55:48>(v8900)
  t632 = extract<47:40>(v8900)
  t633 = extract<39:32>(v8900)
  t634 = extract<31:24>(v8900)
  t635 = extract<23:16>(v8900)
  t636 = extract<15:8>(v8900)
  t637 = extract<63:56>(v8932)
  t638 = extract<55:48>(v8932)
  t639 = extract<47:40>(v8932)
  t640 = extract<39:32>(v8932)
  t641 = extract<31:24>(v8932)
  t642 = extract<23:16>(v8932)
  t643 = extract<15:8>(v8932)
  t644 = extract<63:56>(v8930)
  t645 = extract<55:48>(v8930)
  t646 = extract<47:40>(v8930)
  t647 = extract<39:32>(v8930)
  t648 = extract<31:24>(v8930)
  t649 = extract<23:16>(v8930)
  t650 = extract<15:8>(v8930)
  t651 = extract<7:0>(v9078)
  t652 = (0x2 * extract<7:0>(v9078))
  t653 = (0x3 * extract<7:0>(v9078))
  t654 = (0x4 * extract<7:0>(v9078))
  t655 = (0x5 * extract<7:0>(v9078))
  t656 = (0x6 * extract<7:0>(v9078))
  t657 = (0x7 * extract<7:0>(v9078))
  t658 = (0x8 * extract<7:0>(v9078))
  t659 = (0x9 * extract<7:0>(v9078))
  t660 = (0xa * extract<7:0>(v9078))
  t661 = (0xb * extract<7:0>(v9078))
  t662 = (0xc * extract<7:0>(v9078))
  t663 = (0xd * extract<7:0>(v9078))
  t664 = (0xe * extract<7:0>(v9078))
  t665 = (0xf * extract<7:0>(v9078))
  t666 = (0x10 * extract<7:0>(v9078))
  t667 = (0x11 * extract<7:0>(v9078))
  t668 = (0x12 * extract<7:0>(v9078))
  t669 = (0x13 * extract<7:0>(v9078))
  t670 = (0x14 * extract<7:0>(v9078))
  t671 = (0x15 * extract<7:0>(v9078))
  t672 = (0x16 * extract<7:0>(v9078))
  t673 = (0x17 * extract<7:0>(v9078))
  t674 = (0x18 * extract<7:0>(v9078))
  t675 = (0x19 * extract<7:0>(v9078))
  t676 = (0x1a * extract<7:0>(v9078))
  t677 = (0x1b * extract<7:0>(v9078))
  t678 = (0x1c * extract<7:0>(v9078))
  t679 = (0x1d * extract<7:0>(v9078))
  t680 = (0x1e * extract<7:0>(v9078))
  t681 = (0x1f * extract<7:0>(v9078))
  t682 = (0x20 * extract<7:0>(v9078))
  t683 = (0x21 * extract<7:0>(v9078))
  t684 = (0x22 * extract<7:0>(v9078))
  t685 = (0x23 * extract<7:0>(v9078))
  t686 = (0x24 * extract<7:0>(v9078))
  t687 = (0x25 * extract<7:0>(v9078))
  t688 = (0x26 * extract<7:0>(v9078))
  t689 = (0x27 * extract<7:0>(v9078))
  t690 = (0x28 * extract<7:0>(v9078))
  t691 = (0x29 * extract<7:0>(v9078))
  t692 = (0x2a * extract<7:0>(v9078))
  t693 = (0x2b * extract<7:0>(v9078))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14231e642: mov rax, qword ptr [r12]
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

    // 0x141c4d125: add r9, rcx
    r9 = v2918;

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
    rcx = t3;

    // 0x141c4d3b1: movzx ecx, cl
    rcx = t4;

    // 0x141c4d3b4: and ecx, eax
    rcx = t5;

    // 0x141c4d3b6: or rcx, rsi
    rcx = v3759;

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

    // 0x141c4d5d1: sub r11, r8
    r11 = v4322;

    // 0x141c4d5e4: add rdi, r8
    rdi = v4354;

    // 0x141c4d5e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3643;

    // 0x141c4d5ef: add rdi, r14
    rdi = v4362;

    // 0x141c4d614: mov rdi, rax
    rdi = v3981;

    // 0x141c4d647: imul r11, r15
    r11 = t15;

    // 0x141c4d64b: add rdi, r11
    rdi = t16;

    // 0x141c4d672: add r8, r11
    r8 = v4506;

    // 0x141c4d679: sub r8, rdi
    r8 = v4514;

    // 0x141c4d68c: add rcx, rdi
    rcx = v4544;

    // 0x141c4d693: add rcx, r9
    rcx = v4552;

    // 0x141c4d6c9: imul r8, r15
    r8 = t17;

    // 0x141c4d6cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v2877;

    // 0x141c4d6d4: sub rdi, r8
    rdi = t18;

    // 0x141c4d6d7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x141c4d6de: add rcx, r8
    rcx = t19;

    // 0x141c4d6e1: mov r14, qword ptr [rbp - 0x18]
    r14 = v4057;

    // 0x141c4d6e5: imul rdi, r14
    rdi = v4622;

    // 0x141c4d6e9: add rcx, rdi
    rcx = t20;

    // 0x141c4d718: imul r8, r15
    r8 = t21;

    // 0x141c4d71c: mov rsi, r15
    rsi = v3709;

    // 0x141c4d722: sub rdi, r8
    rdi = t22;

    // 0x141c4d728: add rcx, r8
    rcx = t23;

    // 0x141c4d72b: imul rdi, r14
    rdi = v4710;

    // 0x141c4d72f: add rcx, rdi
    rcx = t24;

    // 0x141c4d73c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3899;

    // 0x141c4d7a3: imul r14, rsi
    r14 = t25;

    // 0x141c4d7a7: add rdx, r14
    rdx = t26;

    // 0x141c4d7b7: mov rax, qword ptr [rbp - 0x70]
    rax = v3871;

    // 0x141c4d7bb: sub rax, rbx
    rax = t27;

    // 0x141c4d7be: sub rax, r11
    rax = t28;

    // 0x141c4d7cb: add r14, rax
    r14 = t29;

    // 0x141c4d7ce: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3245;

    // 0x141c4d7d9: add r11, r14
    r11 = v4902;

    // 0x141c4d7dc: mov r8, r13
    r8 = v4330;

    // 0x141c4d7e3: sub r11, rdx
    r11 = v4910;

    // 0x141c4d860: add r13, rcx
    r13 = v5059;

    // 0x141c4d867: sub r13, r11
    r13 = v5067;

    // 0x141c4d877: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3643;

    // 0x141c4d887: mov r13, qword ptr [rbp - 0x28]
    r13 = v2935;

    // 0x141c4d88b: imul r15, r13
    r15 = t30;

    // 0x141c4d88f: sub rdi, r15
    rdi = t31;

    // 0x141c4d892: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5121;

    // 0x141c4d897: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x141c4d89b: mov rbx, qword ptr [rbp - 8]
    rbx = v4763;

    // 0x141c4d8a2: add rbx, r15
    rbx = t32;

    // 0x141c4d8a5: add rbx, rdi
    rbx = t33;

    // 0x141c4d8af: mov rbx, rcx
    rbx = v5133;

    // 0x141c4d8b2: add r9, rdx
    r9 = v5172;

    // 0x141c4d8b5: add r9, rsi
    r9 = v5182;

    // 0x141c4d8c2: add r14, r11
    r14 = v5209;

    // 0x141c4d8d2: add rcx, rax
    rcx = v5227;

    // 0x141c4d8e6: mov r12, qword ptr [rbp - 0x78]
    r12 = v3858;

    // 0x141c4d8ea: mov rax, r12
    rax = v5256;

    // 0x141c4d8ed: xor rax, rsi
    rax = t34;

    // 0x141c4d8f0: imul rax, rsi
    rax = t35;

    // 0x141c4d8f4: mov rcx, rax
    rcx = v5267;

    // 0x141c4d8f7: shr rcx, 0x3c
    rcx = t36;

    // 0x141c4d8fb: mov rdx, rax
    rdx = v5267;

    // 0x141c4d8fe: shr rdx, 0x20
    rdx = t37;

    // 0x141c4d902: shr rdx, cl
    rdx = t38;

    // 0x141c4d905: xor rdx, rax
    rdx = t39;

    // 0x141c4d908: mov r8, rdx
    r8 = v5296;

    // 0x141c4d915: mov rdi, r12
    rdi = v5256;

    // 0x141c4d918: xor rdi, rdx
    rdi = t40;

    // 0x141c4d91b: imul rdi, rdx
    rdi = t41;

    // 0x141c4d91f: mov rcx, rdi
    rcx = v5316;

    // 0x141c4d922: shr rcx, 0x3c
    rcx = t42;

    // 0x141c4d926: mov rax, rdi
    rax = v5316;

    // 0x141c4d929: shr rax, 0x20
    rax = t43;

    // 0x141c4d92d: shr rax, cl
    rax = t44;

    // 0x141c4d930: imul r8, rsi
    r8 = t45;

    // 0x141c4d934: xor rax, rdi
    rax = t46;

    // 0x141c4d937: imul rax, rdx
    rax = t47;

    // 0x141c4d945: mov rsi, r12
    rsi = v5256;

    // 0x141c4d948: xor rsi, rdx
    rsi = t48;

    // 0x141c4d94b: imul rsi, rdx
    rsi = t49;

    // 0x141c4d94f: mov rcx, rsi
    rcx = v5371;

    // 0x141c4d952: shr rcx, 0x3c
    rcx = t50;

    // 0x141c4d956: mov rdi, rsi
    rdi = v5371;

    // 0x141c4d959: shr rdi, 0x20
    rdi = t51;

    // 0x141c4d95d: shr rdi, cl
    rdi = t52;

    // 0x141c4d960: xor rdi, rsi
    rdi = t53;

    // 0x141c4d963: imul rdi, rdx
    rdi = t54;

    // 0x141c4d967: xor rdi, rax
    rdi = t55;

    // 0x141c4d974: xor r10, rdi
    r10 = t56;

    // 0x141c4d981: mov rsi, r12
    rsi = v5256;

    // 0x141c4d984: xor rsi, rdx
    rsi = t57;

    // 0x141c4d987: imul rsi, rdx
    rsi = t58;

    // 0x141c4d98b: mov rcx, rsi
    rcx = v5438;

    // 0x141c4d98e: shr rcx, 0x3c
    rcx = t59;

    // 0x141c4d992: mov rdi, rsi
    rdi = v5438;

    // 0x141c4d995: shr rdi, 0x20
    rdi = t60;

    // 0x141c4d999: shr rdi, cl
    rdi = t61;

    // 0x141c4d99c: xor rdi, rsi
    rdi = t62;

    // 0x141c4d99f: imul rdi, rdx
    rdi = t63;

    // 0x141c4d9a3: xor rdi, rax
    rdi = t64;

    // 0x141c4d9b0: xor rcx, rdi
    rcx = t65;

    // 0x141c4d9b3: xor r8, rax
    r8 = t66;

    // 0x141c4d9c4: add rsi, r8
    rsi = t67;

    // 0x141c4d9c9: or rcx, r10
    rcx = t68;

    // 0x141c4d9cc: sete dil
    rdi = t69;

    // 0x141c4d9da: mov r8, r12
    r8 = v5256;

    // 0x141c4d9dd: xor r8, rdx
    r8 = t70;

    // 0x141c4d9e0: imul r8, rdx
    r8 = t71;

    // 0x141c4d9e4: mov rcx, r8
    rcx = v5549;

    // 0x141c4d9e7: shr rcx, 0x3c
    rcx = t72;

    // 0x141c4d9eb: mov r10, r8
    r10 = v5549;

    // 0x141c4d9ee: shr r10, 0x20
    r10 = t73;

    // 0x141c4d9f2: shr r10, cl
    r10 = t74;

    // 0x141c4d9f5: xor r10, r8
    r10 = t75;

    // 0x141c4d9f8: imul r10, rdx
    r10 = t76;

    // 0x141c4d9fc: xor r10, rax
    r10 = t77;

    // 0x141c4da11: sete al
    rax = t78;

    // 0x141c4da14: and eax, edi
    rax = t79;

    // 0x141c4da1a: imul rsi, rax
    rsi = t80;

    // 0x141c4da1e: mov r15, qword ptr [rbp - 0x80]
    r15 = v2820;

    // 0x141c4da25: mov r11, qword ptr [rbp - 0x30]
    r11 = v2862;

    // 0x141c4da36: sub rax, rsi
    rax = t81;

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
    rax = v5629;

    // 0x141c4da99: mov rcx, r14
    rcx = v5753;

    // 0x141c4da9c: sub rcx, rax
    rcx = t82;

    // 0x141c4daa9: add r8, rcx
    r8 = t83;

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

    // 0x141c4db02: sub rcx, r8
    rcx = t84;

    // 0x141c4db09: mov r10, rax
    r10 = v5902;

    // 0x141c4db10: lea rax, [r8 + rcx]
    rax = v5863;

    // 0x141c4db1e: sub rdx, rax
    rdx = t85;

    // 0x141c4db21: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4db29: sub rsi, r8
    rsi = t86;

    // 0x141c4db2c: sub rsi, rcx
    rsi = v5949;

    // 0x141c4db2f: sub rsi, rdx
    rsi = v5957;

    // 0x141c4db3c: add rdi, rsi
    rdi = t87;

    // 0x141c4db3f: mov rsi, r8
    rsi = v5863;

    // 0x141c4db42: add rsi, qword ptr [rbp - 0xe8]
    rsi = t88;

    // 0x141c4db49: add rsi, rcx
    rsi = v5985;

    // 0x141c4db4c: add rax, rdx
    rax = v5931;

    // 0x141c4db4f: add rsi, rdx
    rsi = v5993;

    // 0x141c4db52: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3616;

    // 0x141c4db5d: add rax, rdi
    rax = v6001;

    // 0x141c4db60: add rsi, rdi
    rsi = v6009;

    // 0x141c4db63: mov rcx, rsi
    rcx = v6031;

    // 0x141c4db66: neg rax
    rax = t89;

    // 0x141c4db73: add rax, rdx
    rax = t90;

    // 0x141c4db76: add rax, 0x8d894
    rax = t91;

    // 0x141c4db7c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3676;

    // 0x141c4db91: add rcx, rdx
    rcx = t92;

    // 0x141c4db94: add rcx, rax
    rcx = v6075;

    // 0x141c4db9b: mov rax, r15
    rax = v5633;

    // 0x141c4dba6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4386;

    // 0x141c4dbad: mov rdx, rdi
    rdx = v6121;

    // 0x141c4dbc3: sub rcx, rdx
    rcx = v6141;

    // 0x141c4dbd7: add rax, rdx
    rax = v6125;

    // 0x141c4dbda: mov r11, qword ptr [rbp - 0x98]
    r11 = v3819;

    // 0x141c4dbe1: sub r11, rax
    r11 = v6179;

    // 0x141c4dbe4: mov rcx, r14
    rcx = v5810;

    // 0x141c4dbe7: or rcx, r10
    rcx = v5918;

    // 0x141c4dbea: mov r9, rcx
    r9 = v6191;

    // 0x141c4dbfa: mov rdx, rdi
    rdx = v6121;

    // 0x141c4dc00: mov rcx, r11
    rcx = v6181;

    // 0x141c4dc07: sub rdx, rax
    rdx = v6230;

    // 0x141c4dc0a: add rax, rcx
    rax = v6239;

    // 0x141c4dc0d: sub rdx, rcx
    rdx = v6243;

    // 0x141c4dc10: sub r11, rcx
    r11 = v6181;

    // 0x141c4dc17: add rax, rdx
    rax = v6275;

    // 0x141c4dc1a: mov rcx, r11
    rcx = v6267;

    // 0x141c4dc1d: sub rcx, rdx
    rcx = v6287;

    // 0x141c4dc20: or r8, rsi
    r8 = v6067;

    // 0x141c4dc2b: add rcx, rax
    rcx = v6279;

    // 0x141c4dc3a: mov r14, r12
    r14 = v5256;

    // 0x141c4dc3d: mov ecx, r14d
    rcx = t93;

    // 0x141c4dc40: and ecx, ebx
    rcx = t94;

    // 0x141c4dc47: mov eax, r14d
    rax = t95;

    // 0x141c4dc4a: and eax, edx
    rax = t96;

    // 0x141c4dc4c: add eax, eax
    rax = t97;

    // 0x141c4dc4e: add edx, r14d
    rdx = t98;

    // 0x141c4dc51: and edx, ebx
    rdx = t99;

    // 0x141c4dc53: neg eax
    rax = t100;

    // 0x141c4dc55: lea edi, [r12 + rax]
    rdi = t101;

    // 0x141c4dc59: add edi, 0x94fe1
    rdi = t102;

    // 0x141c4dc5f: and edi, ebx
    rdi = t103;

    // 0x141c4dc61: mov r10, r12
    r10 = v5256;

    // 0x141c4dc64: shr r10, 0x15
    r10 = t104;

    // 0x141c4dc68: mov eax, r10d
    rax = t105;

    // 0x141c4dc6b: and eax, ebx
    rax = t106;

    // 0x141c4dc6d: mov r11, r12
    r11 = v5256;

    // 0x141c4dc70: shr r11, 0x14
    r11 = t107;

    // 0x141c4dc74: and r11d, 0x1e93ce
    r11 = t108;

    // 0x141c4dc80: seta r15b
    r15 = t109;

    // 0x141c4dc8e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4084;

    // 0x141c4dc95: mov r9, qword ptr [rbp - 8]
    r9 = v5153;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    r10 = t110;

    // 0x141c4dca6: mov ecx, r10d
    rcx = t110;

    // 0x141c4dca9: sub ecx, r11d
    rcx = t111;

    // 0x141c4dcac: sub ecx, r15d
    rcx = t112;

    // 0x141c4dcaf: mov r8d, ecx
    r8 = t112;

    // 0x141c4dcb2: shl rcx, 0x15
    rcx = t113;

    // 0x141c4dcb6: or rdi, rcx
    rdi = t114;

    // 0x141c4dcb9: and r8d, ebx
    r8 = t115;

    // 0x141c4dcbc: shr r12, 0x2a
    r12 = t116;

    // 0x141c4dcc0: mov esi, r12d
    rsi = t117;

    // 0x141c4dcc3: and esi, ebx
    rsi = t118;

    // 0x141c4dcc5: mov rdx, r14
    rdx = v6340;

    // 0x141c4dcc8: shr rdx, 0x29
    rdx = t119;

    // 0x141c4dccc: and edx, 0xcda12
    rdx = t120;

    // 0x141c4dcd2: and r10d, ebx
    r10 = t121;

    // 0x141c4dcda: seta cl
    rcx = t122;

    // 0x141c4dce7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5190;

    // 0x141c4dcee: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5235;

    // 0x141c4dcf9: or r11d, r15d
    r11 = t123;

    // 0x141c4dcfc: neg r11d
    r11 = t124;

    // 0x141c4dd09: sete r8b
    r8 = t125;

    // 0x141c4dd0d: mov r11d, r8d
    r11 = t126;

    // 0x141c4dd10: and r11d, r15d
    r11 = t127;

    // 0x141c4dd13: or r11d, ecx
    r11 = t128;

    // 0x141c4dd19: adc r12d, 0x166d09
    r12 = t129;

    // 0x141c4dd20: mov r9d, r12d
    r9 = t129;

    // 0x141c4dd23: sub r9d, edx
    r9 = t130;

    // 0x141c4dd26: sub r9d, r11d
    r9 = t131;

    // 0x141c4dd29: mov r10d, r9d
    r10 = t131;

    // 0x141c4dd2c: shl r9, 0x2a
    r9 = t132;

    // 0x141c4dd3a: and rdi, rax
    rdi = t133;

    // 0x141c4dd3d: or rdi, r9
    rdi = t134;

    // 0x141c4dd40: mov r9, r14
    r9 = v6340;

    // 0x141c4dd43: shr r9, 0x3f
    r9 = t135;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    r9 = t136;

    // 0x141c4dd4b: mov rax, r14
    rax = v6340;

    // 0x141c4dd4e: shr rax, 0x3e
    rax = t137;

    // 0x141c4dd52: xor al, r9b
    rax = t138;

    // 0x141c4dd55: and r10d, ebx
    r10 = t139;

    // 0x141c4dd58: and r12d, ebx
    r12 = t140;

    // 0x141c4dd5e: seta bl
    rbx = t141;

    // 0x141c4dd61: xor bl, al
    rbx = t142;

    // 0x141c4dd63: and r8b, r15b
    r8 = t143;

    // 0x141c4dd66: or cl, r8b
    rcx = t144;

    // 0x141c4dd69: or r11d, edx
    r11 = t145;

    // 0x141c4dd6c: neg r11d
    r11 = t146;

    // 0x141c4dd76: sete al
    rax = t147;

    // 0x141c4dd79: and al, cl
    rax = t148;

    // 0x141c4dd7e: seta cl
    rcx = t149;

    // 0x141c4dd81: or cl, al
    rcx = t150;

    // 0x141c4dd83: xor cl, bl
    rcx = t151;

    // 0x141c4dd85: movzx eax, cl
    rax = t152;

    // 0x141c4dd88: shl rax, 0x3f
    rax = t153;

    // 0x141c4dd8c: btr rdi, 0x3f
    rdi = t154;

    // 0x141c4dd91: or rdi, rax
    rdi = t155;

    // 0x141c4dd94: mov rax, rdi
    rax = v6891;

    // 0x141c4dd97: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3912;

    // 0x141c4dd9e: sub rax, rdx
    rax = t156;

    // 0x141c4dda1: mov r10, qword ptr [rbp - 0x18]
    r10 = v5639;

    // 0x141c4dda9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3832;

    // 0x141c4ddb0: sub rsi, rdx
    rsi = t157;

    // 0x141c4ddb3: sub rsi, rax
    rsi = v6918;

    // 0x141c4ddb6: mov rcx, rsi
    rcx = v6926;

    // 0x141c4ddb9: mov r9, qword ptr [rbp - 0x20]
    r9 = v6191;

    // 0x141c4ddc1: add rax, rcx
    rax = v6938;

    // 0x141c4ddc4: sub rsi, rcx
    rsi = v6926;

    // 0x141c4ddc7: mov rcx, rdx
    rcx = v6900;

    // 0x141c4ddca: add rcx, rax
    rcx = v6958;

    // 0x141c4ddd0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3645;

    // 0x141c4ddd8: add rcx, rax
    rcx = v6960;

    // 0x141c4dddb: sub rsi, rax
    rsi = v6950;

    // 0x141c4ddde: mov r13, qword ptr [rbp - 0x10]
    r13 = v6297;

    // 0x141c4dde6: add rsi, rcx
    rsi = v6982;

    // 0x141c4ddf0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3845;

    // 0x141c4ddf7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3953;

    // 0x141c4ddfe: sub rsi, rcx
    rsi = v7023;

    // 0x141c4de01: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5611;

    // 0x141c4de05: or rbx, r10
    rbx = v7035;

    // 0x141c4de0c: mov rax, r9
    rax = v6936;

    // 0x141c4de0f: mov r11, r9
    r11 = v6936;

    // 0x141c4de12: or rax, rbx
    rax = v7037;

    // 0x141c4de15: imul rax, rsi
    rax = t158;

    // 0x141c4de19: mov r8, qword ptr [rbp - 0x108]
    r8 = v4174;

    // 0x141c4de20: sub r8, rcx
    r8 = v7070;

    // 0x141c4de23: add rcx, rax
    rcx = v7066;

    // 0x141c4de26: sub r8, rax
    r8 = t159;

    // 0x141c4de29: sub rsi, rax
    rsi = t160;

    // 0x141c4de30: add rcx, r8
    rcx = v7080;

    // 0x141c4de33: mov rax, rsi
    rax = v7096;

    // 0x141c4de36: sub rax, r8
    rax = v7116;

    // 0x141c4de3d: add rax, rcx
    rax = v7108;

    // 0x141c4de55: imul rcx, rdi
    rcx = t161;

    // 0x141c4de59: sub rdi, r14
    rdi = t162;

    // 0x141c4de60: sub rcx, r14
    rcx = t163;

    // 0x141c4de63: sub rcx, rdi
    rcx = v7169;

    // 0x141c4de6b: add rcx, rdi
    rcx = v7165;

    // 0x141c4de6e: mov rsi, r14
    rsi = v6340;

    // 0x141c4de71: lea rdx, [rcx + r14]
    rdx = v6340;

    // 0x141c4de75: imul rsi, rax
    rsi = t164;

    // 0x141c4de79: sub rsi, rcx
    rsi = v7201;

    // 0x141c4de81: add rdx, rsi
    rdx = v7199;

    // 0x141c4de84: add rsi, rcx
    rsi = v7189;

    // 0x141c4de92: add rsi, rdx
    rsi = v7217;

    // 0x141c4de99: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4386;

    // 0x141c4dea0: mov rax, r8
    rax = v7264;

    // 0x141c4dea3: mov r14, qword ptr [rbp - 0x120]
    r14 = v3925;

    // 0x141c4deaa: or rax, r14
    rax = v7268;

    // 0x141c4dead: lea rcx, [r8 + r14]
    rcx = v7268;

    // 0x141c4deb1: mov rdx, rcx
    rdx = v7277;

    // 0x141c4deb7: mov rax, r14
    rax = v7268;

    // 0x141c4dec4: and rax, r15
    rax = t165;

    // 0x141c4dec7: and rdx, r15
    rdx = t166;

    // 0x141c4deca: mov rsi, r14
    rsi = v7268;

    // 0x141c4decd: shr rsi, 0x2a
    rsi = t167;

    // 0x141c4ded1: mov rdi, r8
    rdi = v7264;

    // 0x141c4deda: or ebx, esi
    rbx = t168;

    // 0x141c4dedf: adc edi, esi
    rdi = t169;

    // 0x141c4dee7: sbb edi, ebx
    rdi = t170;

    // 0x141c4dee9: shl rdi, 0x2a
    rdi = t171;

    // 0x141c4deed: or rdi, rcx
    rdi = v7376;

    // 0x141c4def0: mov r9, r8
    r9 = v7264;

    // 0x141c4def3: sub r9, rdi
    r9 = t172;

    // 0x141c4defa: add r9, rdi
    r9 = v7383;

    // 0x141c4df00: or edx, r14d
    rdx = t173;

    // 0x141c4df03: lea ecx, [r8 + r14]
    rcx = t174;

    // 0x141c4df07: mov eax, ecx
    rax = t174;

    // 0x141c4df0b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3886;

    // 0x141c4df12: sub r13, r9
    r13 = t175;

    // 0x141c4df2a: and eax, edx
    rax = t176;

    // 0x141c4df2e: mov rdi, r14
    rdi = v7268;

    // 0x141c4df31: shr rdi, 0x18
    rdi = t177;

    // 0x141c4df35: mov r15, r8
    r15 = v7264;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    r11 = t178;

    // 0x141c4df46: or r15d, edi
    r15 = t179;

    // 0x141c4df4d: seta bl
    rbx = t180;

    // 0x141c4df54: seta sil
    rsi = t181;

    // 0x141c4df58: add r11d, ebx
    r11 = t182;

    // 0x141c4df5b: mov eax, r11d
    rax = t182;

    // 0x141c4df5e: and eax, edx
    rax = t183;

    // 0x141c4df60: sub r11d, r15d
    r11 = t184;

    // 0x141c4df63: sub r11d, esi
    r11 = t185;

    // 0x141c4df66: and edx, r11d
    rdx = t186;

    // 0x141c4df69: shl r11, 0x18
    r11 = t187;

    // 0x141c4df6d: or rcx, r11
    rcx = v7603;

    // 0x141c4df70: shr r14, 0x30
    r14 = t188;

    // 0x141c4df7b: or r11d, r14d
    r11 = t189;

    // 0x141c4df84: seta r12b
    r12 = t190;

    // 0x141c4df88: add edi, ebx
    rdi = t191;

    // 0x141c4df93: sete r10b
    r10 = t192;

    // 0x141c4df97: and r10d, ebx
    r10 = t193;

    // 0x141c4df9a: or r10d, r12d
    r10 = t194;

    // 0x141c4dfa1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x141c4dfa8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6083;

    // 0x141c4dfaf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6319;

    // 0x141c4dfba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7004;

    // 0x141c4dfc5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7130;

    // 0x141c4dfd0: seta dil
    rdi = t195;

    // 0x141c4dfd4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7245;

    // 0x141c4dfdc: add r15d, esi
    r15 = t196;

    // 0x141c4dfdf: neg r15d
    r15 = t197;

    // 0x141c4dfeb: sete al
    rax = t198;

    // 0x141c4dfee: and eax, esi
    rax = t199;

    // 0x141c4dff0: or eax, edi
    rax = t200;

    // 0x141c4dff2: add eax, r11d
    rax = t201;

    // 0x141c4dff5: add r8d, r14d
    r8 = t202;

    // 0x141c4dff8: add r8d, r10d
    r8 = t203;

    // 0x141c4dffb: sub r8d, eax
    r8 = t204;

    // 0x141c4e008: and rax, rcx
    rax = t205;

    // 0x141c4e00b: shl r8, 0x30
    r8 = t206;

    // 0x141c4e00f: sub rax, r9
    rax = t207;

    // 0x141c4e012: add rax, r8
    rax = t208;

    // 0x141c4e015: lea rcx, [r9 + r13]
    rcx = v7404;

    // 0x141c4e019: sub rax, r13
    rax = v7893;

    // 0x141c4e01c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7437;

    // 0x141c4e023: sub rdx, r13
    rdx = v7911;

    // 0x141c4e02b: add rcx, rax
    rcx = v7901;

    // 0x141c4e02e: sub rdx, rax
    rdx = v7913;

    // 0x141c4e036: add rdx, rcx
    rdx = v7925;

    // 0x141c4e04a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4084;

    // 0x141c4e055: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x141c4e05c: sub rax, rdx
    rax = v7966;

    // 0x141c4e05f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5639;

    // 0x141c4e067: add rdx, rax
    rdx = v7984;

    // 0x141c4e06a: sub rcx, rdx
    rcx = v7968;

    // 0x141c4e06d: mov r12, qword ptr [rbp - 0x58]
    r12 = v5735;

    // 0x141c4e07f: mov r9, qword ptr [rbp - 0x80]
    r9 = v2820;

    // 0x141c4e086: sub rsi, rdx
    rsi = v8014;

    // 0x141c4e089: sub rsi, rcx
    rsi = v8021;

    // 0x141c4e099: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5000;

    // 0x141c4e09d: sub rsi, rdx
    rsi = v8047;

    // 0x141c4e0a0: add rdx, rcx
    rdx = v8006;

    // 0x141c4e0a3: add rax, rcx
    rax = v8006;

    // 0x141c4e0a6: sub rsi, rcx
    rsi = v8049;

    // 0x141c4e0a9: mov r10, qword ptr [rbp - 0x28]
    r10 = v5902;

    // 0x141c4e0b1: add rdx, rdi
    rdx = v8083;

    // 0x141c4e0b4: add rax, rdi
    rax = v8083;

    // 0x141c4e0b7: sub rsi, rdi
    rsi = v8073;

    // 0x141c4e0bd: mov r8, qword ptr [rbp - 0x140]
    r8 = v3658;

    // 0x141c4e0c8: add rdx, rax
    rdx = v8121;

    // 0x141c4e0cb: sub rsi, rax
    rsi = v8103;

    // 0x141c4e0e3: add rax, rdx
    rax = v8125;

    // 0x141c4e0ed: mov rax, qword ptr [rbp - 0x138]
    rax = v3791;

    // 0x141c4e112: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x141c4e12e: mov rsi, rax
    rsi = v8208;

    // 0x141c4e131: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3899;

    // 0x141c4e138: sub rsi, r9
    rsi = t209;

    // 0x141c4e13f: sub rdx, r9
    rdx = t210;

    // 0x141c4e142: sub rdx, rsi
    rdx = v8240;

    // 0x141c4e14f: add rdi, rdx
    rdi = t211;

    // 0x141c4e156: add rdi, rsi
    rdi = v8236;

    // 0x141c4e159: imul rcx, r9
    rcx = t212;

    // 0x141c4e15d: sub rcx, rdi
    rcx = v8278;

    // 0x141c4e164: add rcx, rdi
    rcx = v8270;

    // 0x141c4e167: add r9, rcx
    r9 = v8226;

    // 0x141c4e175: add rcx, r9
    rcx = v8302;

    // 0x141c4e17f: mov r15, qword ptr [rbp - 8]
    r15 = v7037;

    // 0x141c4e183: or r15, r10
    r15 = v8341;

    // 0x141c4e186: or r15, r8
    r15 = v8343;

    // 0x141c4e189: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5494;

    // 0x141c4e18d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5753;

    // 0x141c4e191: sub rsi, rdx
    rsi = t213;

    // 0x141c4e19e: add rcx, rsi
    rcx = t214;

    // 0x141c4e1a5: add rcx, rdx
    rcx = v8357;

    // 0x141c4e1b2: sub rdx, rcx
    rdx = t215;

    // 0x141c4e1b9: add rdx, rcx
    rdx = v8383;

    // 0x141c4e1bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5882;

    // 0x141c4e1c0: sub rsi, rdx
    rsi = t216;

    // 0x141c4e1cd: add rcx, rsi
    rcx = t217;

    // 0x141c4e1d0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3616;

    // 0x141c4e1db: add rcx, rdx
    rcx = v8405;

    // 0x141c4e1de: mov r14, qword ptr [rbp - 0x38]
    r14 = v5611;

    // 0x141c4e1e2: mov rdx, r14
    rdx = v8447;

    // 0x141c4e1ef: imul r14, rsi
    r14 = t218;

    // 0x141c4e1fd: add rsi, r14
    rsi = t219;

    // 0x141c4e204: sub r14, rsi
    r14 = v8453;

    // 0x141c4e211: add rdi, r14
    rdi = t220;

    // 0x141c4e219: sub r14, rdi
    r14 = v8471;

    // 0x141c4e226: add r8, r14
    r8 = t221;

    // 0x141c4e229: mov r13, qword ptr [rbp - 0x50]
    r13 = v3645;

    // 0x141c4e231: sub r14, r8
    r14 = v8493;

    // 0x141c4e23e: lea r11, [r14 + r10]
    r11 = t222;

    // 0x141c4e242: add r11, 0x65606
    r11 = t223;

    // 0x141c4e257: sub r9, rcx
    r9 = t224;

    // 0x141c4e25a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3676;

    // 0x141c4e265: sub r14, r11
    r14 = v8517;

    // 0x141c4e272: add r14, r10
    r14 = t225;

    // 0x141c4e279: or rbx, r12
    rbx = v8004;

    // 0x141c4e27c: or rbx, r15
    rbx = v8350;

    // 0x141c4e286: mov r12, qword ptr [rbp - 0x150]
    r12 = v2807;

    // 0x141c4e28d: sub r12, r15
    r12 = v8595;

    // 0x141c4e290: imul rbx, r12
    rbx = t226;

    // 0x141c4e294: add rbx, r15
    rbx = v8605;

    // 0x141c4e297: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x141c4e2a5: mov r12, qword ptr [rbp - 0x130]
    r12 = v4574;

    // 0x141c4e2ac: sub rax, r12
    rax = v8208;

    // 0x141c4e2b4: mov r15, qword ptr [rbp - 0x148]
    r15 = v3938;

    // 0x141c4e2bb: sub r15, r12
    r15 = v8644;

    // 0x141c4e2be: sub r15, rax
    r15 = v8646;

    // 0x141c4e2c1: mov rbx, r15
    rbx = v8654;

    // 0x141c4e2c9: add rax, rbx
    rax = v8664;

    // 0x141c4e2cc: add r12, rax
    r12 = v8668;

    // 0x141c4e2d6: sub r15, rbx
    r15 = v8654;

    // 0x141c4e2d9: add r12, rax
    r12 = v8692;

    // 0x141c4e2dc: sub r15, rax
    r15 = v8696;

    // 0x141c4e2e4: add r15, r12
    r15 = v8704;

    // 0x141c4e2ee: add rcx, qword ptr [rbp - 0xe8]
    rcx = t227;

    // 0x141c4e2ff: add rax, rcx
    rax = t228;

    // 0x141c4e302: add rax, r9
    rax = v8753;

    // 0x141c4e316: imul rdx, rax
    rdx = t229;

    // 0x141c4e31a: add rdx, qword ptr [rbp - 0x128]
    rdx = t230;

    // 0x141c4e321: add rdx, rsi
    rdx = v8786;

    // 0x141c4e324: add rdx, rdi
    rdx = v8794;

    // 0x141c4e327: add rdx, r8
    rdx = v8802;

    // 0x141c4e32a: add rdx, r11
    rdx = v8810;

    // 0x141c4e32d: add rdx, r14
    rdx = v8818;

    // 0x141c4e33a: add rax, rdx
    rax = t231;

    // 0x141c4e33d: add rax, qword ptr [rbp - 0x30]
    rax = t232;

    // 0x141c4e341: mov r12, r10
    r12 = v8617;

    // 0x141c4e34b: pop rbp
    rbp = v2057;

    // 0x1403d2e92: mov rsp, r12
    rsp = v8852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7729;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7742;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7755;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7770;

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
    r9 = v7945;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8155;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8174;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8322;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8609;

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
    rdx = v8724;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8886;

    // 0x14014ff7b: mov rax, rcx
    rax = v8880;

    // 0x14014ff88: mov r10, rsi
    r10 = v9014;

    // 0x14014ff8b: imul r10, r8
    r10 = t233;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9022;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t234;

    // 0x14014ff96: mov rcx, r10
    rcx = v9022;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t235;

    // 0x14014ff9d: shr rbx, cl
    rbx = t236;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8936;

    // 0x14014ffa3: xor rbx, r10
    rbx = t237;

    // 0x14014ffa6: imul rbx, r8
    rbx = t238;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t239;

    // 0x14014ffb1: or rax, r9
    rax = v8910;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t240;

    // 0x14014ffc9: neg rcx
    rcx = t241;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t242;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t243;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t244;

    // 0x14014fff8: imul rdx, rbx
    rdx = t245;

    // 0x140150003: sub r9, rdx
    r9 = t246;

    // 0x140150006: mov rdx, rax
    rdx = v9078;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x140436732: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14231e653: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14231e664: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c4d095: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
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
    *(uint8_t*)0x7fff001fece7 = t331;
    *(uint8_t*)0x7fff001fece6 = t332;
    *(uint8_t*)0x7fff001fece5 = t333;
    *(uint8_t*)0x7fff001fece4 = t334;
    *(uint8_t*)0x7fff001fece3 = t335;
    *(uint8_t*)0x7fff001fece2 = t336;
    *(uint8_t*)0x7fff001fece1 = t337;
    *(uint64_t*)0x7fff001fece0 = v2807;

    // 0x141c4d0e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdbd9662739cc5eb7;

    // 0x141c4d0f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdbd9662739cc5eb8;

    // 0x141c4d0fc: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x141c4d10a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141c4d128: shr edx, 0x1f
    *(bytes<0>*)<sym> = t338;

    // 0x141c4d12b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t339;
    *(uint8_t*)0x7fff001fee0e = t340;
    *(uint8_t*)0x7fff001fee0d = t341;
    *(uint8_t*)0x7fff001fee0c = t342;
    *(uint8_t*)0x7fff001fee0b = t343;
    *(uint8_t*)0x7fff001fee0a = t344;
    *(uint8_t*)0x7fff001fee09 = t345;
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x141c4d13b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc537861f0e89af1c;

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
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x141c4d3b4: and ecx, eax
    *(bytes<0>*)<sym> = t348;

    // 0x141c4d3e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t349;
    *(uint8_t*)0x7fff001fecfe = t350;
    *(uint8_t*)0x7fff001fecfd = t351;
    *(uint8_t*)0x7fff001fecfc = t352;
    *(uint8_t*)0x7fff001fecfb = t353;
    *(uint8_t*)0x7fff001fecfa = t354;
    *(uint8_t*)0x7fff001fecf9 = t355;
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
    *(uint8_t*)0x7fff001fed9f = t356;
    *(uint8_t*)0x7fff001fed9e = t357;
    *(uint8_t*)0x7fff001fed9d = t358;
    *(uint8_t*)0x7fff001fed9c = t359;
    *(uint8_t*)0x7fff001fed9b = t360;
    *(uint8_t*)0x7fff001fed9a = t361;
    *(uint8_t*)0x7fff001fed99 = t362;
    *(uint64_t*)0x7fff001fed98 = v3819;

    // 0x141c4d403: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v3832;

    // 0x141c4d40e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3845;

    // 0x141c4d419: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t370;
    *(uint8_t*)0x7fff001fedbe = t371;
    *(uint8_t*)0x7fff001fedbd = t372;
    *(uint8_t*)0x7fff001fedbc = t373;
    *(uint8_t*)0x7fff001fedbb = t374;
    *(uint8_t*)0x7fff001fedba = t375;
    *(uint8_t*)0x7fff001fedb9 = t376;
    *(uint64_t*)0x7fff001fedb8 = v3858;

    // 0x141c4d424: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x141c4d436: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v3886;

    // 0x141c4d444: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t391;
    *(uint8_t*)0x7fff001fed5e = t392;
    *(uint8_t*)0x7fff001fed5d = t393;
    *(uint8_t*)0x7fff001fed5c = t394;
    *(uint8_t*)0x7fff001fed5b = t395;
    *(uint8_t*)0x7fff001fed5a = t396;
    *(uint8_t*)0x7fff001fed59 = t397;
    *(uint64_t*)0x7fff001fed58 = v3899;

    // 0x141c4d452: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v3912;

    // 0x141c4d460: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t405;
    *(uint8_t*)0x7fff001fed16 = t406;
    *(uint8_t*)0x7fff001fed15 = t407;
    *(uint8_t*)0x7fff001fed14 = t408;
    *(uint8_t*)0x7fff001fed13 = t409;
    *(uint8_t*)0x7fff001fed12 = t410;
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint64_t*)0x7fff001fed10 = v3925;

    // 0x141c4d46e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t412;
    *(uint8_t*)0x7fff001fecee = t413;
    *(uint8_t*)0x7fff001feced = t414;
    *(uint8_t*)0x7fff001fecec = t415;
    *(uint8_t*)0x7fff001feceb = t416;
    *(uint8_t*)0x7fff001fecea = t417;
    *(uint8_t*)0x7fff001fece9 = t418;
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
    *(uint8_t*)0x7fff001fecdf = t419;
    *(uint8_t*)0x7fff001fecde = t420;
    *(uint8_t*)0x7fff001fecdd = t421;
    *(uint8_t*)0x7fff001fecdc = t422;
    *(uint8_t*)0x7fff001fecdb = t423;
    *(uint8_t*)0x7fff001fecda = t424;
    *(uint8_t*)0x7fff001fecd9 = t425;
    *(uint64_t*)0x7fff001fecd8 = v4748;

    // 0x141c4d754: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4763;

    // 0x141c4d80d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x93;
    *(uint8_t*)0x7fff001fedb6 = 0x64;
    *(uint8_t*)0x7fff001fedb5 = 0xa6;
    *(uint8_t*)0x7fff001fedb4 = 0xa3;
    *(uint8_t*)0x7fff001fedb3 = 0xd6;
    *(uint8_t*)0x7fff001fedb2 = 0xf0;
    *(uint8_t*)0x7fff001fedb1 = 0x53;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x141c4d83b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x26;
    *(uint8_t*)0x7fff001fedc6 = 0xfd;
    *(uint8_t*)0x7fff001fedc5 = 0x25;
    *(uint8_t*)0x7fff001fedc4 = 0xb;
    *(uint8_t*)0x7fff001fedc3 = 0x34;
    *(uint8_t*)0x7fff001fedc2 = 0x58;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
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
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v5153;

    // 0x141c4d8b8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x1d;
    *(uint8_t*)0x7fff001fed3e = 0x97;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0xc;
    *(uint8_t*)0x7fff001fed3b = 0x2d;
    *(uint8_t*)0x7fff001fed3a = 0xe6;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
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
    *(uint8_t*)0x7fff001fedf7 = t433;
    *(uint8_t*)0x7fff001fedf6 = t434;
    *(uint8_t*)0x7fff001fedf5 = t435;
    *(uint8_t*)0x7fff001fedf4 = t436;
    *(uint8_t*)0x7fff001fedf3 = t437;
    *(uint8_t*)0x7fff001fedf2 = t438;
    *(uint8_t*)0x7fff001fedf1 = t439;
    *(uint64_t*)0x7fff001fedf0 = v5494;

    // 0x141c4da09: cmp r10, rax
    *(bytes<0>*)<sym> = t440;

    // 0x141c4da14: and eax, edi
    *(bytes<0>*)<sym> = t441;

    // 0x141c4da16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t442;
    *(uint8_t*)0x7fff001fedfe = t443;
    *(uint8_t*)0x7fff001fedfd = t444;
    *(uint8_t*)0x7fff001fedfc = t445;
    *(uint8_t*)0x7fff001fedfb = t446;
    *(uint8_t*)0x7fff001fedfa = t447;
    *(uint8_t*)0x7fff001fedf9 = t448;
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

    // 0x141c4db0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5902;

    // 0x141c4db97: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v6083;

    // 0x141c4dbed: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6191;

    // 0x141c4dc23: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6297;

    // 0x141c4dc2e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6319;

    // 0x141c4dc3d: mov ecx, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x141c4dc40: and ecx, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x141c4dc47: mov eax, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x141c4dc4a: and eax, edx
    *(bytes<0>*)<sym> = t458;

    // 0x141c4dc4c: add eax, eax
    *(bytes<0>*)<sym> = t459;

    // 0x141c4dc4e: add edx, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x141c4dc51: and edx, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x141c4dc53: neg eax
    *(bytes<0>*)<sym> = t462;

    // 0x141c4dc55: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t463;

    // 0x141c4dc59: add edi, 0x94fe1
    *(bytes<0>*)<sym> = t464;

    // 0x141c4dc5f: and edi, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x141c4dc68: mov eax, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x141c4dc6b: and eax, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x141c4dc74: and r11d, 0x1e93ce
    *(bytes<0>*)<sym> = t468;

    // 0x141c4dc7e: cmp edi, edx
    *(bytes<0>*)<sym> = t469;

    // 0x141c4dc99: mov dword ptr [rsi + r9], r8d
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141c4dc9d: cmp edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x141c4dc9f: adc r10d, 0xf49e7
    *(bytes<0>*)<sym> = t471;

    // 0x141c4dca9: sub ecx, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x141c4dcac: sub ecx, r15d
    *(bytes<0>*)<sym> = t473;

    // 0x141c4dcb9: and r8d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x141c4dcc0: mov esi, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x141c4dcc3: and esi, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x141c4dccc: and edx, 0xcda12
    *(bytes<0>*)<sym> = t477;

    // 0x141c4dcd2: and r10d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x141c4dcd7: cmp r8d, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x141c4dcf5: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6613;

    // 0x141c4dcf9: or r11d, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x141c4dcfc: neg r11d
    *(bytes<0>*)<sym> = t481;

    // 0x141c4dd02: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t482;

    // 0x141c4dd0d: mov r11d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x141c4dd10: and r11d, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x141c4dd13: or r11d, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x141c4dd16: cmp r10d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141c4dd19: adc r12d, 0x166d09
    *(bytes<0>*)<sym> = t487;

    // 0x141c4dd23: sub r9d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141c4dd26: sub r9d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x141c4dd47: xor r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t490;

    // 0x141c4dd55: and r10d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x141c4dd58: and r12d, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x141c4dd5b: cmp esi, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x141c4dd69: or r11d, edx
    *(bytes<0>*)<sym> = t494;

    // 0x141c4dd6c: neg r11d
    *(bytes<0>*)<sym> = t495;

    // 0x141c4dd6f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t496;

    // 0x141c4dd7b: cmp r10d, r12d
    *(bytes<0>*)<sym> = t497;

    // 0x141c4dd85: movzx eax, cl
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x141c4dde9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v7004;

    // 0x141c4de08: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t507;
    *(uint8_t*)0x7fff001fee2e = t508;
    *(uint8_t*)0x7fff001fee2d = t509;
    *(uint8_t*)0x7fff001fee2c = t510;
    *(uint8_t*)0x7fff001fee2b = t446;
    *(uint8_t*)0x7fff001fee2a = t447;
    *(uint8_t*)0x7fff001fee29 = t448;
    *(uint64_t*)0x7fff001fee28 = v7037;

    // 0x141c4de40: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t511;
    *(uint8_t*)0x7fff001fed8e = t512;
    *(uint8_t*)0x7fff001fed8d = t513;
    *(uint8_t*)0x7fff001fed8c = t514;
    *(uint8_t*)0x7fff001fed8b = t515;
    *(uint8_t*)0x7fff001fed8a = t516;
    *(uint8_t*)0x7fff001fed89 = t517;
    *(uint64_t*)0x7fff001fed88 = v7130;

    // 0x141c4de95: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t518;
    *(uint8_t*)0x7fff001fedbe = t519;
    *(uint8_t*)0x7fff001fedbd = t520;
    *(uint8_t*)0x7fff001fedbc = t521;
    *(uint8_t*)0x7fff001fedbb = t522;
    *(uint8_t*)0x7fff001fedba = t523;
    *(uint8_t*)0x7fff001fedb9 = t524;
    *(uint64_t*)0x7fff001fedb8 = v7245;

    // 0x141c4deda: or ebx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x141c4dedc: cmp rdx, rax
    *(bytes<0>*)<sym> = t526;

    // 0x141c4dedf: adc edi, esi
    *(bytes<0>*)<sym> = t527;

    // 0x141c4dee4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7300;

    // 0x141c4dee7: sbb edi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x141c4df00: or edx, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x141c4df03: lea ecx, [r8 + r14]
    *(bytes<0>*)<sym> = t529;

    // 0x141c4df15: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t530;
    *(uint8_t*)0x7fff001fed86 = t531;
    *(uint8_t*)0x7fff001fed85 = t532;
    *(uint8_t*)0x7fff001fed84 = t533;
    *(uint8_t*)0x7fff001fed83 = t534;
    *(uint8_t*)0x7fff001fed82 = t535;
    *(uint8_t*)0x7fff001fed81 = t536;
    *(uint64_t*)0x7fff001fed80 = v7437;

    // 0x141c4df2a: and eax, edx
    *(bytes<0>*)<sym> = t537;

    // 0x141c4df42: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t538;

    // 0x141c4df46: or r15d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x141c4df4b: cmp esi, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141c4df52: cmp ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141c4df58: add r11d, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x141c4df5e: and eax, edx
    *(bytes<0>*)<sym> = t541;

    // 0x141c4df60: sub r11d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x141c4df63: sub r11d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x141c4df66: and edx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x141c4df7b: or r11d, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x141c4df81: cmp r10d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141c4df88: add edi, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x141c4df8d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t548;

    // 0x141c4df97: and r10d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141c4df9a: or r10d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x141c4df9f: cmp edx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x141c4dfac: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v7716;

    // 0x141c4dfb6: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7729;

    // 0x141c4dfc1: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v7742;

    // 0x141c4dfcc: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t566;
    *(uint8_t*)0x7fff001fee8e = t567;
    *(uint8_t*)0x7fff001fee8d = t568;
    *(uint8_t*)0x7fff001fee8c = t569;
    *(uint8_t*)0x7fff001fee8b = t570;
    *(uint8_t*)0x7fff001fee8a = t571;
    *(uint8_t*)0x7fff001fee89 = t572;
    *(uint64_t*)0x7fff001fee88 = v7755;

    // 0x141c4dfd8: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t573;
    *(uint8_t*)0x7fff001fee96 = t574;
    *(uint8_t*)0x7fff001fee95 = t575;
    *(uint8_t*)0x7fff001fee94 = t576;
    *(uint8_t*)0x7fff001fee93 = t577;
    *(uint8_t*)0x7fff001fee92 = t578;
    *(uint8_t*)0x7fff001fee91 = t579;
    *(uint64_t*)0x7fff001fee90 = v7770;

    // 0x141c4dfdc: add r15d, esi
    *(bytes<0>*)<sym> = t580;

    // 0x141c4dfdf: neg r15d
    *(bytes<0>*)<sym> = t581;

    // 0x141c4dfe4: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t582;

    // 0x141c4dfee: and eax, esi
    *(bytes<0>*)<sym> = t583;

    // 0x141c4dff0: or eax, edi
    *(bytes<0>*)<sym> = t584;

    // 0x141c4dff2: add eax, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x141c4dff5: add r8d, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x141c4dff8: add r8d, r10d
    *(bytes<0>*)<sym> = t586;

    // 0x141c4dffb: sub r8d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141c4e039: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v7945;

    // 0x141c4e0e6: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8155;

    // 0x141c4e0f4: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t595;
    *(uint8_t*)0x7fff001fef3e = t596;
    *(uint8_t*)0x7fff001fef3d = t597;
    *(uint8_t*)0x7fff001fef3c = t598;
    *(uint8_t*)0x7fff001fef3b = t599;
    *(uint8_t*)0x7fff001fef3a = t600;
    *(uint8_t*)0x7fff001fef39 = t601;
    *(uint64_t*)0x7fff001fef38 = v8174;

    // 0x141c4e178: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t602;
    *(uint8_t*)0x7fff001fef46 = t603;
    *(uint8_t*)0x7fff001fef45 = t604;
    *(uint8_t*)0x7fff001fef44 = t605;
    *(uint8_t*)0x7fff001fef43 = t606;
    *(uint8_t*)0x7fff001fef42 = t607;
    *(uint8_t*)0x7fff001fef41 = t608;
    *(uint64_t*)0x7fff001fef40 = v8322;

    // 0x141c4e29e: mov qword ptr [r10 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t609;
    *(uint8_t*)0x7fff001fef66 = t610;
    *(uint8_t*)0x7fff001fef65 = t611;
    *(uint8_t*)0x7fff001fef64 = t612;
    *(uint8_t*)0x7fff001fef63 = t613;
    *(uint8_t*)0x7fff001fef62 = t614;
    *(uint8_t*)0x7fff001fef61 = t615;
    *(uint64_t*)0x7fff001fef60 = v8609;

    // 0x141c4e2e7: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8724;

    // 0x141c4e305: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v8761;

    // 0x1403d2e95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2e9a;

    // 0x1403d2ea2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2ea6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t623;
    *(uint8_t*)0x7fff001feff6 = t624;
    *(uint8_t*)0x7fff001feff5 = t625;
    *(uint8_t*)0x7fff001feff4 = t626;
    *(uint8_t*)0x7fff001feff3 = t627;
    *(uint8_t*)0x7fff001feff2 = t628;
    *(uint8_t*)0x7fff001feff1 = t629;
    *(uint64_t*)0x7fff001feff0 = v8892;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v8900;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t637;
    *(uint8_t*)0x7fff001fefe6 = t638;
    *(uint8_t*)0x7fff001fefe5 = t639;
    *(uint8_t*)0x7fff001fefe4 = t640;
    *(uint8_t*)0x7fff001fefe3 = t641;
    *(uint8_t*)0x7fff001fefe2 = t642;
    *(uint8_t*)0x7fff001fefe1 = t643;
    *(uint64_t*)0x7fff001fefe0 = v8932;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8930;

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
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;
```
