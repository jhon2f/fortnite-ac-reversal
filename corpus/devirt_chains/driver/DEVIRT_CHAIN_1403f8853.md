# Devirtualized pseudocode — chain driver_1403f8853

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8853` |
| seed | `0x179f1c78a1946d79` |
| insns_emulated | `3490` |
| expected_insns | `943` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d255b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 6040 |
| stmts after lifting | 2048 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d255b6
```

## CSE common sub-expressions

```
    t1 = (v2936 + v2057)
    t2 = (v4242 ^ v4240)
    t3 = (v4244 * v4240)
    t4 = (v4255 >> 0x3c)
    t5 = (v4264 >> 0x20)
    t6 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
    t7 = (v4282 ^ v4280)
    t8 = (v4284 * v4280)
    t9 = (v4295 >> 0x3c)
   t10 = (v4304 >> 0x20)
   t11 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t12 = (v4273 ^ v4251)
   t13 = (v4320 * v4240)
   t14 = (v4313 ^ v4291)
   t15 = (v4331 * v4280)
   t16 = (v4327 ^ v4338)
   t17 = (v4349 + v4342)
   t18 = (v4361 ^ v4359)
   t19 = (v4363 * v4359)
   t20 = (v4374 >> 0x3c)
   t21 = (v4383 >> 0x20)
   t22 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t23 = (v4392 ^ v4370)
   t24 = (v4399 * v4359)
   t25 = (v4406 ^ v4338)
   t26 = (v4417 ^ v4410)
   t27 = (v4428 ^ v4426)
   t28 = (v4430 * v4426)
   t29 = (v4441 >> 0x3c)
   t30 = (v4450 >> 0x20)
   t31 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t32 = (v4459 ^ v4437)
   t33 = (v4466 * v4426)
   t34 = (v4473 ^ v4338)
   t35 = (v4484 ^ v4477)
   t36 = (v4486 | v4419)
   t37 = concat(0x0, ((v4505 == 1) ? 0x1 : 0x0))
   t38 = (v3581 ^ v4509)
   t39 = (v4511 * v4509)
   t40 = (v4522 >> 0x3c)
   t41 = (v4531 >> 0x20)
   t42 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t43 = (v4540 ^ v4518)
   t44 = (v4547 * v4509)
   t45 = (v4554 ^ v4338)
   t46 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4579)
   t48 = (v4351 * v4587)
   t49 = (v4910 - v4893)
   t50 = (v5028 - v5035)
   t51 = (v5051 + v5043)
   t52 = (v5069 ^ v5065)
   t53 = (v5071 * v5065)
   t54 = (v5082 >> 0x3c)
   t55 = (v5091 >> 0x20)
   t56 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t57 = (v5100 ^ v5078)
   t58 = (v5115 * v5065)
   t59 = (v5128 ^ v5126)
   t60 = (v5130 * v5126)
   t61 = (v5141 >> 0x3c)
   t62 = (v5150 >> 0x20)
   t63 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t64 = (v5159 ^ v5137)
   t65 = (v5166 * v5126)
   t66 = (v5173 ^ v5122)
   t67 = (v5184 ^ v5177)
   t68 = (v5195 ^ v5193)
   t69 = (v5197 * v5193)
   t70 = (v5208 >> 0x3c)
   t71 = (v5217 >> 0x20)
   t72 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t73 = (v5226 ^ v5204)
   t74 = (v5233 * v5193)
   t75 = (v5240 ^ v5122)
   t76 = (v5253 ^ v5251)
   t77 = (v5255 * v5251)
   t78 = (v5266 >> 0x3c)
   t79 = (v5275 >> 0x20)
   t80 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t81 = (v5291 ^ v5244)
   t82 = (v5293 | v5186)
   t83 = (v5284 ^ v5262)
   t84 = (v5307 * v5251)
   t85 = (v5314 ^ v5122)
   t86 = (v5325 ^ v5318)
   t87 = (v5347 - v5107)
   t88 = (v5327 | v5300)
   t89 = concat(0x0, ((v5386 == 1) ? 0x1 : 0x0))
   t90 = (v5394 ^ v5392)
   t91 = (v5396 * v5392)
   t92 = (v5407 >> 0x3c)
   t93 = (v5416 >> 0x20)
   t94 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t95 = (v5425 ^ v5403)
   t96 = (v5441 * v5392)
   t97 = (v5448 ^ v5122)
   t98 = (v5470 - v5107)
   t99 = (v5492 ^ v5488)
  t100 = (v5494 * v5488)
  t101 = (v5505 >> 0x3c)
  t102 = (v5514 >> 0x20)
  t103 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
  t104 = (v5530 + v5480)
  t105 = (v5523 ^ v5501)
  t106 = (v5540 * v5488)
  t107 = (v5553 ^ v5551)
  t108 = (v5555 * v5551)
  t109 = (v5566 >> 0x3c)
  t110 = (v5575 >> 0x20)
  t111 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
  t112 = (v5584 ^ v5562)
  t113 = (v5591 * v5551)
  t114 = (v5598 ^ v5547)
  t115 = (v5609 ^ v5602)
  t116 = (v5620 ^ v5618)
  t117 = (v5622 * v5618)
  t118 = (v5633 >> 0x3c)
  t119 = (v5642 >> 0x20)
  t120 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t121 = (v5651 ^ v5629)
  t122 = (v5658 * v5618)
  t123 = (v5665 ^ v5547)
  t124 = (v5676 ^ v5669)
  t125 = (v5721 - v5713)
  t126 = (v5678 | v5611)
  t127 = concat(extract<63:8>(v5611), ((v5753 == 1) ? 0x1 : 0x0))
  t128 = (v5759 ^ v5757)
  t129 = (v5761 * v5757)
  t130 = (v5772 >> 0x3c)
  t131 = (v5781 >> 0x20)
  t132 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t133 = concat(extract<63:8>(v5611), 0x0)
  t134 = (v5790 ^ v5768)
  t135 = (v5804 * v5757)
  t136 = (v5811 ^ v5547)
  t137 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
  t138 = (v5845 ^ v5843)
  t139 = (v5847 * v5843)
  t140 = (v5858 >> 0x3c)
  t141 = (v5867 >> 0x20)
  t142 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t143 = (v5876 ^ v5854)
  t144 = (v5892 * v5843)
  t145 = (v5899 ^ v5547)
  t146 = (v5921 - v5107)
  t147 = (v5955 + v5947)
  t148 = (v5713 + v3516)
  t149 = (v5981 + v5973)
  t150 = (v6029 - v6027)
  t151 = (v6041 * v6031)
  t152 = (v6043 + v6027)
  t153 = (v6051 - v6058)
  t154 = (v6068 + v6060)
  t155 = -(v6110)
  t156 = (v6145 - v6027)
  t157 = (v6129 + v6147)
  t158 = (v6183 + v6175)
  t159 = (v6308 * v6039)
  t160 = concat(extract<63:8>(v5815), 0x1)
  t161 = -(v6310)
  t162 = (v6644 + v6635)
  t163 = (v6652 + v6670)
  t164 = (v6691 - v6310)
  t165 = (v6802 - v6800)
  t166 = (v6812 + v6804)
  t167 = concat(extract<63:8>(v6864), 0x1)
  t168 = (v6917 + v6800)
  t169 = (v6919 + v6913)
  t170 = (v6948 * v6950)
  t171 = (v6956 + v6952)
  t172 = (v6927 - v6958)
  t173 = (v6974 + v6966)
  t174 = (v6988 - v6952)
  t175 = (v7023 * v6950)
  t176 = (v7029 + v7025)
  t177 = (v7045 + v7053)
  t178 = (v7082 + v7074)
  t179 = (v7126 * v3019)
  t180 = (v7160 * v7171)
  t181 = (v7169 + v7179)
  t182 = (v7191 - v7179)
  t183 = (v7171 - v7179)
  t184 = (v7258 - v6952)
  t185 = (v7335 + v7333)
  t186 = (v7345 - v7337)
  t187 = (v7355 + v7337)
  t188 = (v7416 + v5903)
  t189 = (v7443 * v4580)
  t190 = (v7457 + v7449)
  t191 = (v7053 + v7471)
  t192 = (v7499 + v7491)
  t193 = (v7445 + v3583)
  t194 = (v7569 + v7561)
  t195 = (v7571 + v6008)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2943)
  t281 = extract<55:48>(v2943)
  t282 = extract<47:40>(v2943)
  t283 = extract<39:32>(v2943)
  t284 = extract<31:24>(v2943)
  t285 = extract<23:16>(v2943)
  t286 = extract<15:8>(v2943)
  t287 = extract<63:56>(v2962)
  t288 = extract<55:48>(v2962)
  t289 = extract<47:40>(v2962)
  t290 = extract<39:32>(v2962)
  t291 = extract<31:24>(v2962)
  t292 = extract<23:16>(v2962)
  t293 = extract<15:8>(v2962)
  t294 = extract<63:56>(v3019)
  t295 = extract<55:48>(v3019)
  t296 = extract<47:40>(v3019)
  t297 = extract<39:32>(v3019)
  t298 = extract<31:24>(v3019)
  t299 = extract<23:16>(v3019)
  t300 = extract<15:8>(v3019)
  t301 = extract<63:56>(v3040)
  t302 = extract<55:48>(v3040)
  t303 = extract<47:40>(v3040)
  t304 = extract<39:32>(v3040)
  t305 = extract<31:24>(v3040)
  t306 = extract<23:16>(v3040)
  t307 = extract<15:8>(v3040)
  t308 = extract<63:56>(v3061)
  t309 = extract<55:48>(v3061)
  t310 = extract<47:40>(v3061)
  t311 = extract<39:32>(v3061)
  t312 = extract<31:24>(v3061)
  t313 = extract<23:16>(v3061)
  t314 = extract<15:8>(v3061)
  t315 = extract<63:56>(v3529)
  t316 = extract<55:48>(v3529)
  t317 = extract<47:40>(v3529)
  t318 = extract<39:32>(v3529)
  t319 = extract<31:24>(v3529)
  t320 = extract<23:16>(v3529)
  t321 = extract<15:8>(v3529)
  t322 = extract<63:56>(v3568)
  t323 = extract<55:48>(v3568)
  t324 = extract<47:40>(v3568)
  t325 = extract<39:32>(v3568)
  t326 = extract<31:24>(v3568)
  t327 = extract<23:16>(v3568)
  t328 = extract<15:8>(v3568)
  t329 = extract<63:56>(v3596)
  t330 = extract<55:48>(v3596)
  t331 = extract<47:40>(v3596)
  t332 = extract<39:32>(v3596)
  t333 = extract<31:24>(v3596)
  t334 = extract<23:16>(v3596)
  t335 = extract<15:8>(v3596)
  t336 = (v4558 - v4565)
  t337 = (extract<31:0>(v4577) & extract<31:0>(v4507))
  t338 = extract<63:56>(v4580)
  t339 = extract<55:48>(v4580)
  t340 = extract<47:40>(v4580)
  t341 = extract<39:32>(v4580)
  t342 = extract<31:24>(v4579)
  t343 = extract<23:16>(v4579)
  t344 = extract<15:8>(v4579)
  t345 = extract<63:56>(v5452)
  t346 = extract<55:48>(v5452)
  t347 = extract<47:40>(v5452)
  t348 = extract<39:32>(v5452)
  t349 = extract<31:24>(v5452)
  t350 = extract<23:16>(v5452)
  t351 = extract<15:8>(v5452)
  t352 = (v5815 - v5822)
  t353 = extract<63:56>(v5903)
  t354 = extract<55:48>(v5903)
  t355 = extract<47:40>(v5903)
  t356 = extract<39:32>(v5903)
  t357 = extract<31:24>(v5903)
  t358 = extract<23:16>(v5903)
  t359 = extract<15:8>(v5903)
  t360 = extract<63:56>(v6008)
  t361 = extract<55:48>(v6008)
  t362 = extract<47:40>(v6008)
  t363 = extract<39:32>(v6008)
  t364 = extract<31:24>(v6008)
  t365 = extract<23:16>(v6008)
  t366 = extract<15:8>(v6008)
  t367 = extract<63:56>(v6249)
  t368 = extract<55:48>(v6249)
  t369 = extract<47:40>(v6249)
  t370 = extract<39:32>(v6249)
  t371 = extract<31:24>(v6249)
  t372 = extract<23:16>(v6249)
  t373 = extract<15:8>(v6249)
  t374 = extract<63:56>(v6851)
  t375 = extract<55:48>(v6851)
  t376 = extract<47:40>(v6851)
  t377 = extract<39:32>(v6851)
  t378 = extract<31:24>(v6851)
  t379 = extract<23:16>(v6851)
  t380 = extract<15:8>(v6851)
  t381 = extract<63:56>(v6864)
  t382 = extract<55:48>(v6864)
  t383 = extract<47:40>(v6864)
  t384 = extract<39:32>(v6864)
  t385 = extract<31:24>(v6864)
  t386 = extract<23:16>(v6864)
  t387 = extract<15:8>(v6864)
  t388 = extract<63:56>(v6792)
  t389 = extract<55:48>(v6792)
  t390 = extract<47:40>(v6792)
  t391 = extract<39:32>(v6792)
  t392 = extract<31:24>(v6792)
  t393 = extract<23:16>(v6792)
  t394 = extract<15:8>(v6792)
  t395 = extract<63:56>(v6929)
  t396 = extract<55:48>(v6929)
  t397 = extract<47:40>(v6929)
  t398 = extract<39:32>(v6929)
  t399 = extract<31:24>(v6929)
  t400 = extract<23:16>(v6929)
  t401 = extract<15:8>(v6929)
  t402 = extract<63:56>(v7139)
  t403 = extract<55:48>(v7139)
  t404 = extract<47:40>(v7139)
  t405 = extract<39:32>(v7139)
  t406 = extract<31:24>(v7139)
  t407 = extract<23:16>(v7139)
  t408 = extract<15:8>(v7139)
  t409 = extract<63:56>(v7239)
  t410 = extract<55:48>(v7239)
  t411 = extract<47:40>(v7239)
  t412 = extract<39:32>(v7239)
  t413 = extract<31:24>(v7239)
  t414 = extract<23:16>(v7239)
  t415 = extract<15:8>(v7239)
  t416 = extract<63:56>(v7314)
  t417 = extract<55:48>(v7314)
  t418 = extract<47:40>(v7314)
  t419 = extract<39:32>(v7314)
  t420 = extract<31:24>(v7314)
  t421 = extract<23:16>(v7314)
  t422 = extract<15:8>(v7314)
  t423 = extract<63:56>(v7369)
  t424 = extract<55:48>(v7369)
  t425 = extract<47:40>(v7369)
  t426 = extract<39:32>(v7369)
  t427 = extract<31:24>(v7369)
  t428 = extract<23:16>(v7369)
  t429 = extract<15:8>(v7369)
  t430 = extract<63:56>(v7424)
  t431 = extract<55:48>(v7424)
  t432 = extract<47:40>(v7424)
  t433 = extract<39:32>(v7424)
  t434 = extract<31:24>(v7424)
  t435 = extract<23:16>(v7424)
  t436 = extract<15:8>(v7424)
  t437 = extract<7:0>(v7647)
  t438 = (0x2 * extract<7:0>(v7647))
  t439 = (0x3 * extract<7:0>(v7647))
  t440 = (0x4 * extract<7:0>(v7647))
  t441 = (0x5 * extract<7:0>(v7647))
  t442 = (0x6 * extract<7:0>(v7647))
  t443 = (0x7 * extract<7:0>(v7647))
  t444 = (0x8 * extract<7:0>(v7647))
  t445 = (0x9 * extract<7:0>(v7647))
  t446 = (0xa * extract<7:0>(v7647))
  t447 = (0xb * extract<7:0>(v7647))
  t448 = (0xc * extract<7:0>(v7647))
  t449 = (0xd * extract<7:0>(v7647))
  t450 = (0xe * extract<7:0>(v7647))
  t451 = (0xf * extract<7:0>(v7647))
  t452 = (0x10 * extract<7:0>(v7647))
  t453 = (0x11 * extract<7:0>(v7647))
  t454 = (0x12 * extract<7:0>(v7647))
  t455 = (0x13 * extract<7:0>(v7647))
  t456 = (0x14 * extract<7:0>(v7647))
  t457 = (0x15 * extract<7:0>(v7647))
  t458 = (0x16 * extract<7:0>(v7647))
  t459 = (0x17 * extract<7:0>(v7647))
  t460 = (0x18 * extract<7:0>(v7647))
  t461 = (0x19 * extract<7:0>(v7647))
  t462 = (0x1a * extract<7:0>(v7647))
  t463 = (0x1b * extract<7:0>(v7647))
  t464 = (0x1c * extract<7:0>(v7647))
  t465 = (0x1d * extract<7:0>(v7647))
  t466 = (0x1e * extract<7:0>(v7647))
  t467 = (0x1f * extract<7:0>(v7647))
  t468 = (0x20 * extract<7:0>(v7647))
  t469 = (0x21 * extract<7:0>(v7647))
  t470 = (0x22 * extract<7:0>(v7647))
  t471 = (0x23 * extract<7:0>(v7647))
  t472 = (0x24 * extract<7:0>(v7647))
  t473 = (0x25 * extract<7:0>(v7647))
  t474 = (0x26 * extract<7:0>(v7647))
  t475 = (0x27 * extract<7:0>(v7647))
  t476 = (0x28 * extract<7:0>(v7647))
  t477 = (0x29 * extract<7:0>(v7647))
  t478 = (0x2a * extract<7:0>(v7647))
  t479 = (0x2b * extract<7:0>(v7647))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401addbd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14171a314: mov rbp, rsp
    rbp = v2770;

    // 0x14171a31e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14171a326: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14171a37d: mov r10, rdi
    r10 = v2836;

    // 0x14171a384: add rcx, rdx
    rcx = v2838;

    // 0x14171a3af: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14171a3c1: add rdx, qword ptr [r12 + 0x120]
    rdx = t1;

    // 0x14171a3d0: add rsi, rdi
    rsi = v2932;

    // 0x14171a401: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14171a409: add rsi, rdi
    rsi = v3017;

    // 0x14171a413: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14171a41b: add rsi, rdi
    rsi = v3038;

    // 0x14171a425: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14171a42d: add rsi, rdi
    rsi = v3059;

    // 0x14171a453: add r9, rdx
    r9 = v2983;

    // 0x14171a48a: mov r10, rdi
    r10 = v3181;

    // 0x14171a4a1: sub rdx, rsi
    rdx = v3205;

    // 0x14171a4b4: add r9, rsi
    r9 = v3231;

    // 0x14171a4bb: add r9, rdi
    r9 = v3239;

    // 0x14171a4c5: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14171a4d2: mov r8, rbx
    r8 = v3270;

    // 0x14171a4d8: mov r14, rbx
    r14 = v3270;

    // 0x14171a4e9: mov rdx, r11
    rdx = v3299;

    // 0x14171a4f7: add rdx, rax
    rdx = v3312;

    // 0x14171a501: mov rdi, rsi
    rdi = v3324;

    // 0x14171a508: add rdi, rdx
    rdi = v3316;

    // 0x14171a528: add r15, r15
    r15 = v3363;

    // 0x14171a535: add rdi, r13
    rdi = v3378;

    // 0x14171a538: mov r10, rdi
    r10 = v3380;

    // 0x14171a53b: sub rdi, r15
    rdi = v3380;

    // 0x14171a556: mov r8, rbx
    r8 = v3270;

    // 0x14171a57b: mov r11, r9
    r11 = v3354;

    // 0x14171a592: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14171a59d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14171a5a6: mov rax, r12
    rax = v2673;

    // 0x14171a5b9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14171a5c2: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14171a5ca: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x14171a5d8: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x14171a637: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x14171a64b: mov rax, rdx
    rax = v3583;

    // 0x14171a669: sub rcx, r8
    rcx = v3779;

    // 0x14171a67e: mov r15, rbx
    r15 = v3270;

    // 0x14171a681: mov rdi, rbx
    rdi = v3270;

    // 0x14171a687: mov rcx, rbx
    rcx = v3270;

    // 0x14171a69c: mov rsi, rbx
    rsi = v3849;

    // 0x14171a6aa: add rsi, r13
    rsi = v3862;

    // 0x14171a6b4: mov r9, rdx
    r9 = v3874;

    // 0x14171a6bb: add r9, rsi
    r9 = v3866;

    // 0x14171a6db: add rax, rax
    rax = v3913;

    // 0x14171a6e8: add r9, r14
    r9 = v3928;

    // 0x14171a6eb: mov r14, r9
    r14 = v3930;

    // 0x14171a6ee: sub r9, rax
    r9 = v3930;

    // 0x14171a71d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3713;

    // 0x14171a724: lea rdx, [rdi + r8]
    rdx = v4017;

    // 0x14171a728: add rdx, r11
    rdx = v4019;

    // 0x14171a738: mov rax, r10
    rax = v3904;

    // 0x14171a790: sub rax, r8
    rax = v4180;

    // 0x14171a793: sub rax, r11
    rax = v4199;

    // 0x14171a796: mov r14, qword ptr [rbp - 0x48]
    r14 = v3181;

    // 0x14171a79e: add rax, rdx
    rax = v4021;

    // 0x14171a7b2: mov rsi, r12
    rsi = v3581;

    // 0x14171a7b5: xor rsi, rdx
    rsi = t2;

    // 0x14171a7b8: imul rsi, rdx
    rsi = t3;

    // 0x14171a7bc: mov rcx, rsi
    rcx = v4251;

    // 0x14171a7bf: shr rcx, 0x3c
    rcx = t4;

    // 0x14171a7c3: mov rax, rsi
    rax = v4251;

    // 0x14171a7c6: shr rax, 0x20
    rax = t5;

    // 0x14171a7ca: shr rax, cl
    rax = t6;

    // 0x14171a7d7: mov r8, r12
    r8 = v3581;

    // 0x14171a7da: xor r8, rdi
    r8 = t7;

    // 0x14171a7dd: imul r8, rdi
    r8 = t8;

    // 0x14171a7e1: mov rcx, r8
    rcx = v4291;

    // 0x14171a7e4: shr rcx, 0x3c
    rcx = t9;

    // 0x14171a7e8: mov r9, r8
    r9 = v4291;

    // 0x14171a7eb: shr r9, 0x20
    r9 = t10;

    // 0x14171a7ef: shr r9, cl
    r9 = t11;

    // 0x14171a7f2: xor rax, rsi
    rax = t12;

    // 0x14171a7f5: imul rax, rdx
    rax = t13;

    // 0x14171a7f9: xor r9, r8
    r9 = t14;

    // 0x14171a7fc: imul r9, rdi
    r9 = t15;

    // 0x14171a800: xor rax, r9
    rax = t16;

    // 0x14171a80d: add rdi, rax
    rdi = t17;

    // 0x14171a81a: mov rdx, r12
    rdx = v3581;

    // 0x14171a81d: xor rdx, rax
    rdx = t18;

    // 0x14171a820: imul rdx, rax
    rdx = t19;

    // 0x14171a824: mov rcx, rdx
    rcx = v4370;

    // 0x14171a827: shr rcx, 0x3c
    rcx = t20;

    // 0x14171a82b: mov rsi, rdx
    rsi = v4370;

    // 0x14171a82e: shr rsi, 0x20
    rsi = t21;

    // 0x14171a832: shr rsi, cl
    rsi = t22;

    // 0x14171a835: xor rsi, rdx
    rsi = t23;

    // 0x14171a838: imul rsi, rax
    rsi = t24;

    // 0x14171a83c: xor rsi, r9
    rsi = t25;

    // 0x14171a849: xor rdx, rsi
    rdx = t26;

    // 0x14171a856: mov rsi, r12
    rsi = v3581;

    // 0x14171a859: xor rsi, rax
    rsi = t27;

    // 0x14171a85c: imul rsi, rax
    rsi = t28;

    // 0x14171a860: mov rcx, rsi
    rcx = v4437;

    // 0x14171a863: shr rcx, 0x3c
    rcx = t29;

    // 0x14171a867: mov r8, rsi
    r8 = v4437;

    // 0x14171a86a: shr r8, 0x20
    r8 = t30;

    // 0x14171a86e: shr r8, cl
    r8 = t31;

    // 0x14171a871: xor r8, rsi
    r8 = t32;

    // 0x14171a874: imul r8, rax
    r8 = t33;

    // 0x14171a878: xor r8, r9
    r8 = t34;

    // 0x14171a885: xor rcx, r8
    rcx = t35;

    // 0x14171a88a: or rcx, rdx
    rcx = t36;

    // 0x14171a88d: sete al
    rax = t37;

    // 0x14171a89a: xor r12, rdx
    r12 = t38;

    // 0x14171a89d: imul r12, rdx
    r12 = t39;

    // 0x14171a8a1: mov rcx, r12
    rcx = v4518;

    // 0x14171a8a4: shr rcx, 0x3c
    rcx = t40;

    // 0x14171a8a8: mov rsi, r12
    rsi = v4518;

    // 0x14171a8ab: shr rsi, 0x20
    rsi = t41;

    // 0x14171a8af: shr rsi, cl
    rsi = t42;

    // 0x14171a8b2: xor rsi, r12
    rsi = t43;

    // 0x14171a8b5: imul rsi, rdx
    rsi = t44;

    // 0x14171a8b9: xor rsi, r9
    rsi = t45;

    // 0x14171a8ce: sete cl
    rcx = t46;

    // 0x14171a8d1: and ecx, eax
    rcx = t47;

    // 0x14171a8d3: mov r11, rcx
    r11 = v4580;

    // 0x14171a8e4: mov r15, qword ptr [rbp - 0x38]
    r15 = v3555;

    // 0x14171a8e8: mov rsi, r15
    rsi = v4602;

    // 0x14171a8f2: mov rcx, rsi
    rcx = v4613;

    // 0x14171a8f9: mov rax, rsi
    rax = v4613;

    // 0x14171a910: mov r9, r15
    r9 = v4602;

    // 0x14171a91a: mov rcx, r9
    rcx = v4660;

    // 0x14171a921: mov rsi, r9
    rsi = v4660;

    // 0x14171a943: mov r8, r15
    r8 = v4602;

    // 0x14171a94d: mov rcx, r8
    rcx = v4722;

    // 0x14171a954: mov r9, r8
    r9 = v4722;

    // 0x14171a96b: mov r10, rcx
    r10 = v4753;

    // 0x14171a98c: mov rbx, rcx
    rbx = v4793;

    // 0x14171a9a0: mov rsi, r15
    rsi = v4602;

    // 0x14171a9aa: mov rcx, rsi
    rcx = v4824;

    // 0x14171a9b1: mov r8, rsi
    r8 = v4824;

    // 0x14171a9d2: mov rdx, rcx
    rdx = v4873;

    // 0x14171a9dc: imul rdi, r11
    rdi = t48;

    // 0x14171a9e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2836;

    // 0x14171a9e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x14171a9f7: sub r9, rdi
    r9 = t49;

    // 0x14171aa05: mov rcx, rbx
    rcx = v4800;

    // 0x14171aa18: mov r8, rcx
    r8 = v4957;

    // 0x14171aa29: mov rsi, r15
    rsi = v4602;

    // 0x14171aa33: mov rcx, rsi
    rcx = v4988;

    // 0x14171aa36: mov r10, rsi
    r10 = v4988;

    // 0x14171aa4e: add r9, rdi
    r9 = v4893;

    // 0x14171aa51: sub rsi, r9
    rsi = t50;

    // 0x14171aa5e: add r15, rsi
    r15 = t51;

    // 0x14171aa6f: mov r13, qword ptr [rbp - 0x58]
    r13 = v3568;

    // 0x14171aa73: mov rsi, r13
    rsi = v5067;

    // 0x14171aa76: xor rsi, rdx
    rsi = t52;

    // 0x14171aa79: imul rsi, rdx
    rsi = t53;

    // 0x14171aa7d: mov rcx, rsi
    rcx = v5078;

    // 0x14171aa80: shr rcx, 0x3c
    rcx = t54;

    // 0x14171aa84: mov rax, rsi
    rax = v5078;

    // 0x14171aa87: shr rax, 0x20
    rax = t55;

    // 0x14171aa8b: shr rax, cl
    rax = t56;

    // 0x14171aa8e: add r15, r9
    r15 = v5035;

    // 0x14171aa91: xor rax, rsi
    rax = t57;

    // 0x14171aa94: imul rax, rdx
    rax = t58;

    // 0x14171aaa2: mov rsi, r13
    rsi = v5067;

    // 0x14171aaa5: xor rsi, rdx
    rsi = t59;

    // 0x14171aaa8: imul rsi, rdx
    rsi = t60;

    // 0x14171aaac: mov rcx, rsi
    rcx = v5137;

    // 0x14171aaaf: shr rcx, 0x3c
    rcx = t61;

    // 0x14171aab3: mov r8, rsi
    r8 = v5137;

    // 0x14171aab6: shr r8, 0x20
    r8 = t62;

    // 0x14171aaba: shr r8, cl
    r8 = t63;

    // 0x14171aabd: xor r8, rsi
    r8 = t64;

    // 0x14171aac0: imul r8, rdx
    r8 = t65;

    // 0x14171aac4: xor r8, rax
    r8 = t66;

    // 0x14171aad1: xor rdx, r8
    rdx = t67;

    // 0x14171aade: mov r9, r13
    r9 = v5067;

    // 0x14171aae1: xor r9, r8
    r9 = t68;

    // 0x14171aae4: imul r9, r8
    r9 = t69;

    // 0x14171aae8: mov rcx, r9
    rcx = v5204;

    // 0x14171aaeb: shr rcx, 0x3c
    rcx = t70;

    // 0x14171aaef: mov rsi, r9
    rsi = v5204;

    // 0x14171aaf2: shr rsi, 0x20
    rsi = t71;

    // 0x14171aaf6: shr rsi, cl
    rsi = t72;

    // 0x14171aaf9: xor rsi, r9
    rsi = t73;

    // 0x14171aafc: imul rsi, r8
    rsi = t74;

    // 0x14171ab00: xor rsi, rax
    rsi = t75;

    // 0x14171ab0d: mov r9, r13
    r9 = v5067;

    // 0x14171ab10: xor r9, r8
    r9 = t76;

    // 0x14171ab13: imul r9, r8
    r9 = t77;

    // 0x14171ab17: mov rcx, r9
    rcx = v5262;

    // 0x14171ab1a: shr rcx, 0x3c
    rcx = t78;

    // 0x14171ab1e: mov r10, r9
    r10 = v5262;

    // 0x14171ab21: shr r10, 0x20
    r10 = t79;

    // 0x14171ab25: shr r10, cl
    r10 = t80;

    // 0x14171ab32: xor rcx, rsi
    rcx = t81;

    // 0x14171ab35: or rcx, rdx
    rcx = t82;

    // 0x14171ab38: xor r10, r9
    r10 = t83;

    // 0x14171ab3b: imul r10, r8
    r10 = t84;

    // 0x14171ab3f: xor r10, rax
    r10 = t85;

    // 0x14171ab4c: xor rdx, r10
    rdx = t86;

    // 0x14171ab4f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3112;

    // 0x14171ab58: mov r12, r11
    r12 = v4901;

    // 0x14171ab65: sub rsi, r15
    rsi = t87;

    // 0x14171ab77: or rdx, rcx
    rdx = t88;

    // 0x14171ab7a: sete r8b
    r8 = t89;

    // 0x14171ab7e: mov r9, r8
    r9 = v5388;

    // 0x14171ab8b: mov r8, r13
    r8 = v5067;

    // 0x14171ab8e: xor r8, rdx
    r8 = t90;

    // 0x14171ab91: imul r8, rdx
    r8 = t91;

    // 0x14171ab95: mov rcx, r8
    rcx = v5403;

    // 0x14171ab98: shr rcx, 0x3c
    rcx = t92;

    // 0x14171ab9c: mov r10, r8
    r10 = v5403;

    // 0x14171ab9f: shr r10, 0x20
    r10 = t93;

    // 0x14171aba3: shr r10, cl
    r10 = t94;

    // 0x14171aba9: mov r13, r9
    r13 = v5432;

    // 0x14171abac: xor r10, r8
    r10 = t95;

    // 0x14171abaf: imul r10, rdx
    r10 = t96;

    // 0x14171abb3: xor r10, rax
    r10 = t97;

    // 0x14171abbd: mov r8, r10
    r8 = v5452;

    // 0x14171abc0: sub r8, r15
    r8 = t98;

    // 0x14171abc3: sub r8, rsi
    r8 = v5472;

    // 0x14171abd0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3596;

    // 0x14171abd4: mov r10, rdi
    r10 = v5490;

    // 0x14171abd7: xor r10, r9
    r10 = t99;

    // 0x14171abda: imul r10, r9
    r10 = t100;

    // 0x14171abde: mov rcx, r10
    rcx = v5501;

    // 0x14171abe1: shr rcx, 0x3c
    rcx = t101;

    // 0x14171abe5: mov rax, r10
    rax = v5501;

    // 0x14171abe8: shr rax, 0x20
    rax = t102;

    // 0x14171abec: shr rax, cl
    rax = t103;

    // 0x14171abf9: add rdx, r8
    rdx = t104;

    // 0x14171abfc: xor rax, r10
    rax = t105;

    // 0x14171abff: imul rax, r9
    rax = t106;

    // 0x14171ac0d: mov r9, rdi
    r9 = v5490;

    // 0x14171ac10: xor r9, r8
    r9 = t107;

    // 0x14171ac13: imul r9, r8
    r9 = t108;

    // 0x14171ac17: mov rcx, r9
    rcx = v5562;

    // 0x14171ac1a: shr rcx, 0x3c
    rcx = t109;

    // 0x14171ac1e: mov r10, r9
    r10 = v5562;

    // 0x14171ac21: shr r10, 0x20
    r10 = t110;

    // 0x14171ac25: shr r10, cl
    r10 = t111;

    // 0x14171ac28: xor r10, r9
    r10 = t112;

    // 0x14171ac2b: imul r10, r8
    r10 = t113;

    // 0x14171ac2f: xor r10, rax
    r10 = t114;

    // 0x14171ac3c: xor r8, r10
    r8 = t115;

    // 0x14171ac49: mov r10, rdi
    r10 = v5490;

    // 0x14171ac4c: xor r10, r9
    r10 = t116;

    // 0x14171ac4f: imul r10, r9
    r10 = t117;

    // 0x14171ac53: mov rcx, r10
    rcx = v5629;

    // 0x14171ac56: shr rcx, 0x3c
    rcx = t118;

    // 0x14171ac5a: mov r11, r10
    r11 = v5629;

    // 0x14171ac5d: shr r11, 0x20
    r11 = t119;

    // 0x14171ac61: shr r11, cl
    r11 = t120;

    // 0x14171ac64: xor r11, r10
    r11 = t121;

    // 0x14171ac67: imul r11, r9
    r11 = t122;

    // 0x14171ac6b: xor r11, rax
    r11 = t123;

    // 0x14171ac78: xor rcx, r11
    rcx = t124;

    // 0x14171ac86: mov rbx, r14
    rbx = v4215;

    // 0x14171ac90: add r9, r15
    r9 = v5107;

    // 0x14171ac9d: sub r14, r9
    r14 = t125;

    // 0x14171acac: or rcx, r8
    rcx = t126;

    // 0x14171acaf: sete r8b
    r8 = t127;

    // 0x14171acbd: mov r11, rdi
    r11 = v5490;

    // 0x14171acc0: xor r11, r10
    r11 = t128;

    // 0x14171acc3: imul r11, r10
    r11 = t129;

    // 0x14171acc7: mov rcx, r11
    rcx = v5768;

    // 0x14171acca: shr rcx, 0x3c
    rcx = t130;

    // 0x14171acce: mov r12, r11
    r12 = v5768;

    // 0x14171acd1: shr r12, 0x20
    r12 = t131;

    // 0x14171acd5: shr r12, cl
    r12 = t132;

    // 0x14171acd8: and r8b, bl
    r8 = t133;

    // 0x14171acdb: xor r12, r11
    r12 = t134;

    // 0x14171acde: imul r12, r10
    r12 = t135;

    // 0x14171ace2: xor r12, rax
    r12 = t136;

    // 0x14171acf5: sete r10b
    r10 = t137;

    // 0x14171acf9: mov rbx, r10
    rbx = v5839;

    // 0x14171ad06: mov r10, rdi
    r10 = v5490;

    // 0x14171ad09: xor r10, r11
    r10 = t138;

    // 0x14171ad0c: imul r10, r11
    r10 = t139;

    // 0x14171ad10: mov rcx, r10
    rcx = v5854;

    // 0x14171ad13: shr rcx, 0x3c
    rcx = t140;

    // 0x14171ad17: mov rdi, r10
    rdi = v5854;

    // 0x14171ad1a: shr rdi, 0x20
    rdi = t141;

    // 0x14171ad1e: shr rdi, cl
    rdi = t142;

    // 0x14171ad27: xor rdi, r10
    rdi = t143;

    // 0x14171ad2a: imul rdi, r11
    rdi = t144;

    // 0x14171ad2e: xor rdi, rax
    rdi = t145;

    // 0x14171ad35: mov rax, rdi
    rax = v5903;

    // 0x14171ad38: sub rax, r15
    rax = t146;

    // 0x14171ad3b: sub rax, rsi
    rax = v5923;

    // 0x14171ad3e: sub rax, rdx
    rax = v5931;

    // 0x14171ad41: sub rax, r14
    rax = v5939;

    // 0x14171ad4e: add rcx, rax
    rcx = t147;

    // 0x14171ad51: add r9, qword ptr [rbp - 0x90]
    r9 = t148;

    // 0x14171ad58: add r9, r14
    r9 = v5965;

    // 0x14171ad65: add rax, r9
    rax = t149;

    // 0x14171ad6c: mov r8, rbx
    r8 = v5885;

    // 0x14171ad73: add rax, rcx
    rax = v5983;

    // 0x14171ad7a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3568;

    // 0x14171ad7e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3529;

    // 0x14171ad82: sub rdi, r9
    rdi = t150;

    // 0x14171ad85: mov r14, qword ptr [rbp - 0x50]
    r14 = v4580;

    // 0x14171ad89: mov rcx, r14
    rcx = v6039;

    // 0x14171ad8c: imul rcx, rdi
    rcx = t151;

    // 0x14171ad9a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x14171ada1: lea rax, [rcx + r9]
    rax = t152;

    // 0x14171ada5: sub rsi, rax
    rsi = t153;

    // 0x14171adb2: add rdx, rsi
    rdx = t154;

    // 0x14171adb5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4957;

    // 0x14171adb9: or rsi, qword ptr [rbp - 0x80]
    rsi = v4920;

    // 0x14171adc8: add rax, rdx
    rax = v6058;

    // 0x14171adcb: add rdx, rcx
    rdx = v6043;

    // 0x14171ade8: neg rdx
    rdx = t155;

    // 0x14171adeb: mov rcx, rdx
    rcx = v6137;

    // 0x14171adee: sub rcx, r9
    rcx = t156;

    // 0x14171adf1: add rsi, rcx
    rsi = t157;

    // 0x14171adf9: add rax, rsi
    rax = v6102;

    // 0x14171adfc: sub rdx, rsi
    rdx = v6137;

    // 0x14171adff: mov rsi, rdi
    rsi = v6031;

    // 0x14171ae02: add rsi, rdx
    rsi = t158;

    // 0x14171ae05: mov rcx, rsi
    rcx = v6185;

    // 0x14171ae0c: add rax, rcx
    rax = v6167;

    // 0x14171ae0f: sub rdx, rcx
    rdx = v6175;

    // 0x14171ae12: sub rsi, rcx
    rsi = v6185;

    // 0x14171ae15: mov r10, qword ptr [rbp - 0x68]
    r10 = v5731;

    // 0x14171ae1d: add rax, rdx
    rax = v6199;

    // 0x14171ae20: sub rsi, rdx
    rsi = v6215;

    // 0x14171ae27: add rsi, rax
    rsi = v6229;

    // 0x14171ae2e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3270;

    // 0x14171ae32: mov rax, rdx
    rax = v6268;

    // 0x14171ae62: add rdx, rcx
    rdx = v6281;

    // 0x14171ae65: mov r11, qword ptr [rbp - 0x40]
    r11 = v2962;

    // 0x14171ae69: imul r11, r14
    r11 = t159;

    // 0x14171ae94: mov r9, rdx
    r9 = v6300;

    // 0x14171aea1: mov r13, rdx
    r13 = v6300;

    // 0x14171aeca: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3251;

    // 0x14171aed1: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4221;

    // 0x14171aef4: mov r8, rdx
    r8 = v6300;

    // 0x14171af1d: sete r12b
    r12 = t160;

    // 0x14171af3f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2913;

    // 0x14171af46: sub rdx, r11
    rdx = t161;

    // 0x14171af49: add rdx, rcx
    rdx = t162;

    // 0x14171af55: add rdx, rax
    rdx = t163;

    // 0x14171af58: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6080;

    // 0x14171af63: mov rax, qword ptr [rbp - 0x40]
    rax = v2962;

    // 0x14171af67: sub rax, r11
    rax = t164;

    // 0x14171af6a: sub rax, rdx
    rax = v6693;

    // 0x14171af6d: mov rcx, rax
    rcx = v6701;

    // 0x14171af7a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2893;

    // 0x14171af88: add r11, rax
    r11 = v6310;

    // 0x14171af8b: add r11, rdx
    r11 = v6734;

    // 0x14171af8e: mov r8, qword ptr [rbp - 0x70]
    r8 = v5439;

    // 0x14171af92: or r8, r10
    r8 = v6223;

    // 0x14171af95: mov rax, r8
    rax = v6752;

    // 0x14171af98: or rax, qword ptr [rbp - 0x30]
    rax = v5885;

    // 0x14171afa0: mov r13, qword ptr [rbp - 0x38]
    r13 = v5357;

    // 0x14171afa4: or rax, r13
    rax = v6779;

    // 0x14171afab: add r11, rcx
    r11 = v6742;

    // 0x14171afae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2943;

    // 0x14171afb5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3568;

    // 0x14171afb9: sub rdx, rbx
    rdx = t165;

    // 0x14171afc6: add rcx, rdx
    rcx = t166;

    // 0x14171afc9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4873;

    // 0x14171afda: mov r12b, byte ptr [rbp - 1]
    r12 = t160;

    // 0x14171afe8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x14171afef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6008;

    // 0x14171aff6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6249;

    // 0x14171b002: setne dl
    rdx = t167;

    // 0x14171b005: or dl, r12b
    rdx = t167;

    // 0x14171b008: and dl, sil
    rdx = t167;

    // 0x14171b00e: or rdx, rax
    rdx = v6904;

    // 0x14171b011: imul rdx, rcx
    rdx = v6814;

    // 0x14171b01f: add rax, rbx
    rax = t168;

    // 0x14171b022: mov rcx, rbx
    rcx = v6800;

    // 0x14171b025: add rax, rdx
    rax = t169;

    // 0x14171b02c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3040;

    // 0x14171b033: mov r9, qword ptr [rbp - 0x50]
    r9 = v4580;

    // 0x14171b037: imul rsi, r9
    rsi = t170;

    // 0x14171b03b: mov rax, rdi
    rax = v6713;

    // 0x14171b03e: add rax, rsi
    rax = t171;

    // 0x14171b041: sub rcx, rax
    rcx = t172;

    // 0x14171b04e: add r11, rcx
    r11 = t173;

    // 0x14171b055: mov rax, qword ptr [rbp - 0x60]
    rax = v3061;

    // 0x14171b059: sub rax, rsi
    rax = t174;

    // 0x14171b05c: sub rax, r11
    rax = v6990;

    // 0x14171b067: mov r12, r13
    r12 = v6779;

    // 0x14171b074: imul rcx, r9
    rcx = t175;

    // 0x14171b082: add r14, rcx
    r14 = t176;

    // 0x14171b085: mov rax, qword ptr [rbp - 0x80]
    rax = v4920;

    // 0x14171b08d: sub rcx, r14
    rcx = v7025;

    // 0x14171b09a: lea rdi, [rcx + r10]
    rdi = t177;

    // 0x14171b09e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4957;

    // 0x14171b0aa: sub rcx, rdi
    rcx = v7045;

    // 0x14171b0b7: add r13, rcx
    r13 = t178;

    // 0x14171b0be: or r12, rax
    r12 = v7039;

    // 0x14171b0c1: or r12, r9
    r12 = v6950;

    // 0x14171b0c4: or r12, rdx
    r12 = v7103;

    // 0x14171b0c7: or r8, r12
    r8 = v7110;

    // 0x14171b0ca: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5885;

    // 0x14171b0ce: or r8, rdi
    r8 = v7117;

    // 0x14171b0d1: imul r8, qword ptr [rbp - 0x108]
    r8 = t179;

    // 0x14171b0d9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6715;

    // 0x14171b0dd: add r8, r9
    r8 = v7133;

    // 0x14171b0e7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5439;

    // 0x14171b0eb: or r12, rbx
    r12 = v7110;

    // 0x14171b0ee: mov r8, qword ptr [rbp - 0x78]
    r8 = v3270;

    // 0x14171b0f2: mov rax, qword ptr [rbp - 0x88]
    rax = v3713;

    // 0x14171b0fc: imul r12, r8
    r12 = t180;

    // 0x14171b100: add rax, r12
    rax = t181;

    // 0x14171b103: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4180;

    // 0x14171b10a: sub rdx, r12
    rdx = t182;

    // 0x14171b10d: sub r8, r12
    r8 = t183;

    // 0x14171b110: mov r12, rdx
    r12 = v7193;

    // 0x14171b113: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5731;

    // 0x14171b11b: add rax, r12
    rax = v7183;

    // 0x14171b11e: sub r8, r12
    r8 = v7201;

    // 0x14171b121: mov r12, rdi
    r12 = v7124;

    // 0x14171b128: add r8, rax
    r8 = v7217;

    // 0x14171b132: mov r8, qword ptr [rbp - 0x98]
    r8 = v3040;

    // 0x14171b139: sub r8, rsi
    r8 = t184;

    // 0x14171b13c: sub r8, r11
    r8 = v7260;

    // 0x14171b13f: mov rax, qword ptr [rbp - 0x60]
    rax = v7006;

    // 0x14171b143: sub r8, rax
    r8 = v7268;

    // 0x14171b14b: add rsi, r9
    rsi = v6952;

    // 0x14171b14e: add rsi, r11
    rsi = v7290;

    // 0x14171b151: add rsi, rax
    rsi = v7298;

    // 0x14171b154: add rsi, r8
    rsi = v7306;

    // 0x14171b15e: mov r8, qword ptr [rbp - 0x90]
    r8 = v3516;

    // 0x14171b165: mov rax, qword ptr [rbp - 0xb0]
    rax = v5452;

    // 0x14171b16c: add rax, r8
    rax = t185;

    // 0x14171b179: sub rsi, rax
    rsi = t186;

    // 0x14171b186: add rdi, rax
    rdi = t187;

    // 0x14171b18d: add rdi, rsi
    rdi = v7357;

    // 0x14171b1c6: add rsi, qword ptr [rbp - 0x48]
    rsi = t188;

    // 0x14171b1db: imul rsi, qword ptr [rbp - 0x50]
    rsi = t189;

    // 0x14171b1e0: sub rcx, r13
    rcx = v7074;

    // 0x14171b1ed: add rdi, rcx
    rdi = t190;

    // 0x14171b1f4: sub rcx, rdi
    rcx = v7449;

    // 0x14171b1f7: add r10, rcx
    r10 = t191;

    // 0x14171b1fe: sub rcx, r10
    rcx = v7471;

    // 0x14171b20b: add r8, rcx
    r8 = t192;

    // 0x14171b212: add rsi, qword ptr [rbp - 0x100]
    rsi = t193;

    // 0x14171b219: add rsi, r14
    rsi = v7513;

    // 0x14171b21c: add rsi, qword ptr [rbp - 0x28]
    rsi = v7521;

    // 0x14171b220: add rsi, r13
    rsi = v7529;

    // 0x14171b223: add rsi, rdi
    rsi = v7537;

    // 0x14171b226: add rsi, r10
    rsi = v7545;

    // 0x14171b229: add rsi, r8
    rsi = v7553;

    // 0x14171b236: add rax, rsi
    rax = t194;

    // 0x14171b239: add rax, qword ptr [rbp - 0x10]
    rax = t195;

    // 0x14171b23d: mov r12, r15
    r12 = v6849;

    // 0x14171b247: pop rbp
    rbp = v2057;

    // 0x14042d705: mov rsp, r12
    rsp = v7587;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6864;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6792;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6929;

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
    r9 = v7139;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7239;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042d715: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403f886a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401addce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401adddf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14171a313: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14171a345: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6ebfd7ab654f97f;

    // 0x14171a348: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14171a358: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6ebfd7ab654f980;

    // 0x14171a380: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x14171a394: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x47;
    *(uint8_t*)0x7fff001fed46 = 0xbc;
    *(uint8_t*)0x7fff001fed45 = 0x76;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v2893;

    // 0x14171a3a8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2913;

    // 0x14171a3c9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t280;
    *(uint8_t*)0x7fff001fed3e = t281;
    *(uint8_t*)0x7fff001fed3d = t282;
    *(uint8_t*)0x7fff001fed3c = t283;
    *(uint8_t*)0x7fff001fed3b = t284;
    *(uint8_t*)0x7fff001fed3a = t285;
    *(uint8_t*)0x7fff001fed39 = t286;
    *(uint64_t*)0x7fff001fed38 = v2943;

    // 0x14171a3d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t287;
    *(uint8_t*)0x7fff001fedf6 = t288;
    *(uint8_t*)0x7fff001fedf5 = t289;
    *(uint8_t*)0x7fff001fedf4 = t290;
    *(uint8_t*)0x7fff001fedf3 = t291;
    *(uint8_t*)0x7fff001fedf2 = t292;
    *(uint8_t*)0x7fff001fedf1 = t293;
    *(uint64_t*)0x7fff001fedf0 = v2962;

    // 0x14171a40c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t294;
    *(uint8_t*)0x7fff001fed2e = t295;
    *(uint8_t*)0x7fff001fed2d = t296;
    *(uint8_t*)0x7fff001fed2c = t297;
    *(uint8_t*)0x7fff001fed2b = t298;
    *(uint8_t*)0x7fff001fed2a = t299;
    *(uint8_t*)0x7fff001fed29 = t300;
    *(uint64_t*)0x7fff001fed28 = v3019;

    // 0x14171a41e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t301;
    *(uint8_t*)0x7fff001fed9e = t302;
    *(uint8_t*)0x7fff001fed9d = t303;
    *(uint8_t*)0x7fff001fed9c = t304;
    *(uint8_t*)0x7fff001fed9b = t305;
    *(uint8_t*)0x7fff001fed9a = t306;
    *(uint8_t*)0x7fff001fed99 = t307;
    *(uint64_t*)0x7fff001fed98 = v3040;

    // 0x14171a430: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x14171a444: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14171a448: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x732b52e482dbe24e;

    // 0x14171a44f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3112;

    // 0x14171a483: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4b0cea90c8783004;

    // 0x14171a48d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3181;

    // 0x14171a4be: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0x7a;
    *(uint8_t*)0x7fff001fed64 = 0x7b;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3251;

    // 0x14171a585: cmp rax, rdx
    *(bytes<0>*)<sym> = v3312;

    // 0x14171a58c: cmp r9, rdx
    *(bytes<0>*)<sym> = v3354;

    // 0x14171a596: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x11;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x81;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xa9;
    *(uint8_t*)0x7fff001feda1 = 0x6d;
    *(uint64_t*)0x7fff001feda0 = v3516;

    // 0x14171a5a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t315;
    *(uint8_t*)0x7fff001fee0e = t316;
    *(uint8_t*)0x7fff001fee0d = t317;
    *(uint8_t*)0x7fff001fee0c = t318;
    *(uint8_t*)0x7fff001fee0b = t319;
    *(uint8_t*)0x7fff001fee0a = t320;
    *(uint8_t*)0x7fff001fee09 = t321;
    *(uint64_t*)0x7fff001fee08 = v3529;

    // 0x14171a5a9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14171a5b5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3555;

    // 0x14171a5be: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v3568;

    // 0x14171a5d1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3583;

    // 0x14171a5df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v3596;

    // 0x14171a5ed: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v3555;

    // 0x14171a609: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a612: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a626: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v3713;

    // 0x14171a68a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3270;

    // 0x14171a741: cmp r13, rsi
    *(bytes<0>*)<sym> = v3862;

    // 0x14171a747: cmp r10, rsi
    *(bytes<0>*)<sym> = v3904;

    // 0x14171a76c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a774: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171a789: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf9;
    *(uint8_t*)0x7fff001fed5e = 0x98;
    *(uint8_t*)0x7fff001fed5d = 0x75;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0x4b;
    *(uint8_t*)0x7fff001fed5a = 0xf2;
    *(uint8_t*)0x7fff001fed59 = 0xdc;
    *(uint64_t*)0x7fff001fed58 = v4180;

    // 0x14171a7a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v4221;

    // 0x14171a8c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x14171a8d1: and ecx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x14171a8d6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t338;
    *(uint8_t*)0x7fff001fede6 = t339;
    *(uint8_t*)0x7fff001fede5 = t340;
    *(uint8_t*)0x7fff001fede4 = t341;
    *(uint8_t*)0x7fff001fede3 = t342;
    *(uint8_t*)0x7fff001fede2 = t343;
    *(uint8_t*)0x7fff001fede1 = t344;
    *(uint64_t*)0x7fff001fede0 = v4580;

    // 0x14171a96e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0x20;
    *(uint8_t*)0x7fff001fed7b = 0xb3;
    *(uint8_t*)0x7fff001fed7a = 0x95;
    *(uint8_t*)0x7fff001fed79 = 0x8;
    *(uint64_t*)0x7fff001fed78 = v4753;

    // 0x14171a98f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x15;
    *(uint8_t*)0x7fff001fed76 = 0xa6;
    *(uint8_t*)0x7fff001fed75 = 0x79;
    *(uint8_t*)0x7fff001fed74 = 0x25;
    *(uint8_t*)0x7fff001fed73 = 0xf6;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0x5e;
    *(uint64_t*)0x7fff001fed70 = v4793;

    // 0x14171a9d5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x8d;
    *(uint8_t*)0x7fff001fed8e = 0x6d;
    *(uint8_t*)0x7fff001fed8d = 0x2f;
    *(uint8_t*)0x7fff001fed8c = 0x14;
    *(uint8_t*)0x7fff001fed8b = 0xea;
    *(uint8_t*)0x7fff001fed8a = 0xd8;
    *(uint8_t*)0x7fff001fed89 = 0x1d;
    *(uint64_t*)0x7fff001fed88 = v4873;

    // 0x14171a9fd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4920;

    // 0x14171aa1b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x14171ab6c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5357;

    // 0x14171abb6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t345;
    *(uint8_t*)0x7fff001fed86 = t346;
    *(uint8_t*)0x7fff001fed85 = t347;
    *(uint8_t*)0x7fff001fed84 = t348;
    *(uint8_t*)0x7fff001fed83 = t349;
    *(uint8_t*)0x7fff001fed82 = t350;
    *(uint8_t*)0x7fff001fed81 = t351;
    *(uint64_t*)0x7fff001fed80 = v5452;

    // 0x14171ac7f: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5439;

    // 0x14171aca4: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5731;

    // 0x14171acf2: cmp r12, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x14171ad31: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t353;
    *(uint8_t*)0x7fff001fedee = t354;
    *(uint8_t*)0x7fff001feded = t355;
    *(uint8_t*)0x7fff001fedec = t356;
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint64_t*)0x7fff001fede8 = v5903;

    // 0x14171ad6f: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5885;

    // 0x14171ad76: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v6008;

    // 0x14171adbd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6080;

    // 0x14171ae2a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v6249;

    // 0x14171aeb1: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171aeb6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x14171aed8: mov qword ptr [rax + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6455;

    // 0x14171af0a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af16: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af2c: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x6144b5f;

    // 0x14171af84: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6715;

    // 0x14171af9c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6761;

    // 0x14171aff3: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v6851;

    // 0x14171affa: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v6864;

    // 0x14171affe: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v6792;

    // 0x14171b028: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
    *(uint64_t*)0x7fff001fee90 = v6929;

    // 0x14171b063: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7006;

    // 0x14171b0a6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7059;

    // 0x14171b0e0: mov qword ptr [r15 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v7139;

    // 0x14171b12b: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t409;
    *(uint8_t*)0x7fff001fef36 = t410;
    *(uint8_t*)0x7fff001fef35 = t411;
    *(uint8_t*)0x7fff001fef34 = t412;
    *(uint8_t*)0x7fff001fef33 = t413;
    *(uint8_t*)0x7fff001fef32 = t414;
    *(uint8_t*)0x7fff001fef31 = t415;
    *(uint64_t*)0x7fff001fef30 = v7239;

    // 0x14171b157: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v7314;

    // 0x14171b190: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t423;
    *(uint8_t*)0x7fff001fefde = t424;
    *(uint8_t*)0x7fff001fefdd = t425;
    *(uint8_t*)0x7fff001fefdc = t426;
    *(uint8_t*)0x7fff001fefdb = t427;
    *(uint8_t*)0x7fff001fefda = t428;
    *(uint8_t*)0x7fff001fefd9 = t429;
    *(uint64_t*)0x7fff001fefd8 = v7369;

    // 0x14171b1a1: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x53;
    *(uint8_t*)0x7fff001fefe6 = 0x1d;
    *(uint8_t*)0x7fff001fefe5 = 0xd0;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0xad;
    *(uint8_t*)0x7fff001fefe2 = 0xc2;
    *(uint8_t*)0x7fff001fefe1 = 0x97;
    *(uint64_t*)0x7fff001fefe0 = v7388;

    // 0x14171b1b2: mov qword ptr [r15 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x15;
    *(uint8_t*)0x7fff001fefee = 0x9f;
    *(uint8_t*)0x7fff001fefed = 0x4f;
    *(uint8_t*)0x7fff001fefec = 0x50;
    *(uint8_t*)0x7fff001fefeb = 0xc;
    *(uint8_t*)0x7fff001fefea = 0x4;
    *(uint8_t*)0x7fff001fefe9 = 0xa1;
    *(uint64_t*)0x7fff001fefe8 = v7401;

    // 0x14171b1ca: mov qword ptr [r15 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = t430;
    *(uint8_t*)0x7fff001feff6 = t431;
    *(uint8_t*)0x7fff001feff5 = t432;
    *(uint8_t*)0x7fff001feff4 = t433;
    *(uint8_t*)0x7fff001feff3 = t434;
    *(uint8_t*)0x7fff001feff2 = t435;
    *(uint8_t*)0x7fff001feff1 = t436;
    *(uint64_t*)0x7fff001feff0 = v7424;

    // 0x14042d708: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14042d70d;

    // 0x14042d715: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x14042d719;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t437;
    *(uint8_t*)0x13d7551e38d2424a = t437;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t438;
    *(uint8_t*)0x13d7551e38d2424a = t438;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t439;
    *(uint8_t*)0x13d7551e38d2424a = t439;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t440;
    *(uint8_t*)0x13d7551e38d2424a = t440;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t441;
    *(uint8_t*)0x13d7551e38d2424a = t441;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t442;
    *(uint8_t*)0x13d7551e38d2424a = t442;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t443;
    *(uint8_t*)0x13d7551e38d2424a = t443;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t444;
    *(uint8_t*)0x13d7551e38d2424a = t444;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t445;
    *(uint8_t*)0x13d7551e38d2424a = t445;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t446;
    *(uint8_t*)0x13d7551e38d2424a = t446;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t447;
    *(uint8_t*)0x13d7551e38d2424a = t447;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t448;
    *(uint8_t*)0x13d7551e38d2424a = t448;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t449;
    *(uint8_t*)0x13d7551e38d2424a = t449;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t450;
    *(uint8_t*)0x13d7551e38d2424a = t450;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t451;
    *(uint8_t*)0x13d7551e38d2424a = t451;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t452;
    *(uint8_t*)0x13d7551e38d2424a = t452;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t453;
    *(uint8_t*)0x13d7551e38d2424a = t453;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t454;
    *(uint8_t*)0x13d7551e38d2424a = t454;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t455;
    *(uint8_t*)0x13d7551e38d2424a = t455;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t456;
    *(uint8_t*)0x13d7551e38d2424a = t456;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t457;
    *(uint8_t*)0x13d7551e38d2424a = t457;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t458;
    *(uint8_t*)0x13d7551e38d2424a = t458;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t459;
    *(uint8_t*)0x13d7551e38d2424a = t459;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t460;
    *(uint8_t*)0x13d7551e38d2424a = t460;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t461;
    *(uint8_t*)0x13d7551e38d2424a = t461;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t462;
    *(uint8_t*)0x13d7551e38d2424a = t462;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t463;
    *(uint8_t*)0x13d7551e38d2424a = t463;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t464;
    *(uint8_t*)0x13d7551e38d2424a = t464;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t465;
    *(uint8_t*)0x13d7551e38d2424a = t465;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t466;
    *(uint8_t*)0x13d7551e38d2424a = t466;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t467;
    *(uint8_t*)0x13d7551e38d2424a = t467;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t468;
    *(uint8_t*)0x13d7551e38d2424a = t468;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t469;
    *(uint8_t*)0x13d7551e38d2424a = t469;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t470;
    *(uint8_t*)0x13d7551e38d2424a = t470;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t471;
    *(uint8_t*)0x13d7551e38d2424a = t471;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t472;
    *(uint8_t*)0x13d7551e38d2424a = t472;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t473;
    *(uint8_t*)0x13d7551e38d2424a = t473;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t474;
    *(uint8_t*)0x13d7551e38d2424a = t474;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t475;
    *(uint8_t*)0x13d7551e38d2424a = t475;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t476;
    *(uint8_t*)0x13d7551e38d2424a = t476;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t477;
    *(uint8_t*)0x13d7551e38d2424a = t477;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t478;
    *(uint8_t*)0x13d7551e38d2424a = t478;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t479;
    *(uint8_t*)0x13d7551e38d2424a = t479;
```
