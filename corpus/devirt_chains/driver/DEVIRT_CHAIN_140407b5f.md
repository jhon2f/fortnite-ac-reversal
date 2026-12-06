# Devirtualized pseudocode — chain driver_140407b5f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140407b5f` |
| seed | `0x1a4fa2bfe8cf11b1` |
| insns_emulated | `1159` |
| expected_insns | `943` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 1279 |
| stmts after lifting | 2326 |
| constant-only writes before fold | 1247 |
| constant-only writes after fold  | 1247 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 734 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2936 + v2057)
    t2 = (v2932 + v2913)
    t3 = (v3017 + v2913)
    t4 = (v3038 + v2913)
    t5 = (v3059 + v2913)
    t6 = (v4242 ^ v4240)
    t7 = (v4244 * v4240)
    t8 = (v4255 >> 0x3c)
    t9 = (v4264 >> 0x20)
   t10 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t11 = (v4282 ^ v4280)
   t12 = (v4284 * v4280)
   t13 = (v4295 >> 0x3c)
   t14 = (v4304 >> 0x20)
   t15 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t16 = (v4273 ^ v4251)
   t17 = (v4320 * v4240)
   t18 = (v4313 ^ v4291)
   t19 = (v4331 * v4280)
   t20 = (v4327 ^ v4338)
   t21 = (v4349 + v4342)
   t22 = (v4361 ^ v4359)
   t23 = (v4363 * v4359)
   t24 = (v4374 >> 0x3c)
   t25 = (v4383 >> 0x20)
   t26 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t27 = (v4392 ^ v4370)
   t28 = (v4399 * v4359)
   t29 = (v4406 ^ v4338)
   t30 = (v4417 ^ v4410)
   t31 = (v4428 ^ v4426)
   t32 = (v4430 * v4426)
   t33 = (v4441 >> 0x3c)
   t34 = (v4450 >> 0x20)
   t35 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t36 = (v4459 ^ v4437)
   t37 = (v4466 * v4426)
   t38 = (v4473 ^ v4338)
   t39 = (v4484 ^ v4477)
   t40 = (v4486 | v4419)
   t41 = concat(0x0, ((v4505 == 1) ? 0x1 : 0x0))
   t42 = (v3581 ^ v4509)
   t43 = (v4511 * v4509)
   t44 = (v4522 >> 0x3c)
   t45 = (v4531 >> 0x20)
   t46 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t47 = (v4540 ^ v4518)
   t48 = (v4547 * v4509)
   t49 = (v4554 ^ v4338)
   t50 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4579)
   t52 = (v4351 * v4587)
   t53 = (v4910 - v4893)
   t54 = (v4933 + v4893)
   t55 = (v5028 - v5035)
   t56 = (v5051 + v5043)
   t57 = (v5069 ^ v5065)
   t58 = (v5071 * v5065)
   t59 = (v5082 >> 0x3c)
   t60 = (v5091 >> 0x20)
   t61 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t62 = (v5100 ^ v5078)
   t63 = (v5115 * v5065)
   t64 = (v5128 ^ v5126)
   t65 = (v5130 * v5126)
   t66 = (v5141 >> 0x3c)
   t67 = (v5150 >> 0x20)
   t68 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t69 = (v5159 ^ v5137)
   t70 = (v5166 * v5126)
   t71 = (v5173 ^ v5122)
   t72 = (v5184 ^ v5177)
   t73 = (v5195 ^ v5193)
   t74 = (v5197 * v5193)
   t75 = (v5208 >> 0x3c)
   t76 = (v5217 >> 0x20)
   t77 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t78 = (v5226 ^ v5204)
   t79 = (v5233 * v5193)
   t80 = (v5240 ^ v5122)
   t81 = (v5253 ^ v5251)
   t82 = (v5255 * v5251)
   t83 = (v5266 >> 0x3c)
   t84 = (v5275 >> 0x20)
   t85 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t86 = (v5291 ^ v5244)
   t87 = (v5293 | v5186)
   t88 = (v5284 ^ v5262)
   t89 = (v5307 * v5251)
   t90 = (v5314 ^ v5122)
   t91 = (v5325 ^ v5318)
   t92 = (v5347 - v5107)
   t93 = (v5327 | v5300)
   t94 = concat(0x0, ((v5386 == 1) ? 0x1 : 0x0))
   t95 = (v5394 ^ v5392)
   t96 = (v5396 * v5392)
   t97 = (v5407 >> 0x3c)
   t98 = (v5416 >> 0x20)
   t99 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
  t100 = (v5425 ^ v5403)
  t101 = (v5441 * v5392)
  t102 = (v5448 ^ v5122)
  t103 = (v5470 - v5107)
  t104 = (v5492 ^ v5488)
  t105 = (v5494 * v5488)
  t106 = (v5505 >> 0x3c)
  t107 = (v5514 >> 0x20)
  t108 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
  t109 = (v5530 + v5480)
  t110 = (v5523 ^ v5501)
  t111 = (v5540 * v5488)
  t112 = (v5553 ^ v5551)
  t113 = (v5555 * v5551)
  t114 = (v5566 >> 0x3c)
  t115 = (v5575 >> 0x20)
  t116 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
  t117 = (v5584 ^ v5562)
  t118 = (v5591 * v5551)
  t119 = (v5598 ^ v5547)
  t120 = (v5609 ^ v5602)
  t121 = (v5620 ^ v5618)
  t122 = (v5622 * v5618)
  t123 = (v5633 >> 0x3c)
  t124 = (v5642 >> 0x20)
  t125 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t126 = (v5651 ^ v5629)
  t127 = (v5658 * v5618)
  t128 = (v5665 ^ v5547)
  t129 = (v5676 ^ v5669)
  t130 = (v5721 - v5713)
  t131 = (v5678 | v5611)
  t132 = concat(extract<63:8>(v5611), ((v5753 == 1) ? 0x1 : 0x0))
  t133 = (v5759 ^ v5757)
  t134 = (v5761 * v5757)
  t135 = (v5772 >> 0x3c)
  t136 = (v5781 >> 0x20)
  t137 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t138 = concat(extract<63:8>(v5611), 0x0)
  t139 = (v5790 ^ v5768)
  t140 = (v5804 * v5757)
  t141 = (v5811 ^ v5547)
  t142 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
  t143 = (v5845 ^ v5843)
  t144 = (v5847 * v5843)
  t145 = (v5858 >> 0x3c)
  t146 = (v5867 >> 0x20)
  t147 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t148 = (v5876 ^ v5854)
  t149 = (v5892 * v5843)
  t150 = (v5899 ^ v5547)
  t151 = (v5921 - v5107)
  t152 = (v5955 + v5947)
  t153 = (v5713 + v3516)
  t154 = (v5981 + v5973)
  t155 = (v6029 - v6027)
  t156 = (v6041 * v6031)
  t157 = (v6043 + v6027)
  t158 = (v6051 - v6058)
  t159 = (v6068 + v6060)
  t160 = (v6058 + v6098)
  t161 = (v6098 + v6043)
  t162 = -(v6110)
  t163 = (v6145 - v6027)
  t164 = (v6129 + v6147)
  t165 = (v6183 + v6175)
  t166 = (v6308 * v6039)
  t167 = concat(extract<63:8>(v5815), 0x1)
  t168 = (v6642 - v6310)
  t169 = (v6644 + v6635)
  t170 = (v6652 + v6670)
  t171 = (v6691 - v6310)
  t172 = (v6693 - v6687)
  t173 = (v6310 + v6715)
  t174 = (v6734 + v6687)
  t175 = (v6802 - v6800)
  t176 = (v6812 + v6804)
  t177 = concat(extract<63:8>(v5815), 0x0)
  t178 = concat(extract<63:8>(v6864), 0x1)
  t179 = concat(extract<63:8>(v6864), 0x0)
  t180 = (v6917 + v6800)
  t181 = (v6948 * v6950)
  t182 = (v6956 + v6952)
  t183 = (v6927 - v6958)
  t184 = (v6974 + v6966)
  t185 = (v6988 - v6952)
  t186 = (v6990 - v6984)
  t187 = (v7023 * v6950)
  t188 = (v7029 + v7025)
  t189 = (v7025 - v7041)
  t190 = (v7045 + v7053)
  t191 = (v7082 + v7074)
  t192 = (v7096 | v6950)
  t193 = (v7126 * v3019)
  t194 = (v7133 + v7137)
  t195 = (v7160 * v7171)
  t196 = (v7169 + v7179)
  t197 = (v7191 - v7179)
  t198 = (v7171 - v7179)
  t199 = (v7258 - v6952)
  t200 = (v7260 - v6984)
  t201 = (v6952 + v7137)
  t202 = (v7290 + v6984)
  t203 = (v7335 + v7333)
  t204 = (v7345 - v7337)
  t205 = (v7355 + v7337)
  t206 = (v7416 + v5903)
  t207 = (v7443 * v4580)
  t208 = (v7457 + v7449)
  t209 = (v7053 + v7471)
  t210 = (v7499 + v7491)
  t211 = (v7445 + v3583)
  t212 = (v7513 + v7041)
  t213 = (v7569 + v7561)
  t214 = (v7571 + v6008)
  t215 = (v7757 * v7755)
  t216 = (v7763 >> 0x20)
  t217 = (v7772 >> 0x3c)
  t218 = (v7765 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t219 = (v7781 ^ v7759)
  t220 = (v7788 * v7755)
  t221 = (v7795 ^ v7751)
  t222 = (v7819 * v7799)
  t223 = (v7825 ^ v7751)
  t224 = (v7827 ^ v7821)
  t225 = (v7799 * v7753)
  t226 = (v7845 - v7841)
  t227 = (v7977 * v7975)
  t228 = (v7983 >> 0x20)
  t229 = (v7992 >> 0x3c)
  t230 = (v7985 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t231 = (v8001 ^ v7979)
  t232 = (v8010 * v7975)
  t233 = (v8017 ^ v7973)
  t234 = (v8008 * v8021)
  t235 = -(v8028)
  t236 = zext<?>(v8044)
  t237 = zext<?>(v8051)
  t238 = (v8068 * v8021)
  t239 = -(v8070)
  t240 = (v8086 * v8021)
  t241 = -(v8088)
  t242 = (v8104 * v8021)
  t243 = (v8110 ^ v7973)
  t244 = (v8112 ^ v8106)
  t245 = (v8142 * v8021)
  t246 = (v8148 - v8144)
  t247 = (v8232 * v8230)
  t248 = (v8238 >> 0x20)
  t249 = (v8247 >> 0x3c)
  t250 = (v8240 >> (zext<64>(extract<7:0>(v8249)) & 0x3f))
  t251 = (v8256 ^ v8234)
  t252 = (v8265 * v8230)
  t253 = (v8272 ^ v8226)
  t254 = (v8297 * v8276)
  t255 = -(v8299)
  t256 = (v8315 * v8276)
  t257 = (v8321 ^ v8226)
  t258 = (v8323 ^ v8317)
  t259 = (v8337 * v8276)
  t260 = (v8343 - v8339)
  t261 = (v8409 * v8407)
  t262 = (v8415 >> 0x20)
  t263 = (v8424 >> 0x3c)
  t264 = (v8417 >> (zext<64>(extract<7:0>(v8426)) & 0x3f))
  t265 = (v8433 ^ v8411)
  t266 = (v8440 * v8407)
  t267 = (v8447 ^ v8405)
  t268 = (v8458 * v8451)
  t269 = (v8464 ^ v8460)
  t270 = (v8473 * v8451)
  t271 = (v8479 ^ v8475)
  t272 = (v8488 * v8451)
  t273 = (v8494 ^ v8490)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2943)
  t359 = extract<55:48>(v2943)
  t360 = extract<47:40>(v2943)
  t361 = extract<39:32>(v2943)
  t362 = extract<31:24>(v2943)
  t363 = extract<23:16>(v2943)
  t364 = extract<15:8>(v2943)
  t365 = extract<63:56>(v2962)
  t366 = extract<55:48>(v2962)
  t367 = extract<47:40>(v2962)
  t368 = extract<39:32>(v2962)
  t369 = extract<31:24>(v2962)
  t370 = extract<23:16>(v2962)
  t371 = extract<15:8>(v2962)
  t372 = extract<63:56>(v3019)
  t373 = extract<55:48>(v3019)
  t374 = extract<47:40>(v3019)
  t375 = extract<39:32>(v3019)
  t376 = extract<31:24>(v3019)
  t377 = extract<23:16>(v3019)
  t378 = extract<15:8>(v3019)
  t379 = extract<63:56>(v3040)
  t380 = extract<55:48>(v3040)
  t381 = extract<47:40>(v3040)
  t382 = extract<39:32>(v3040)
  t383 = extract<31:24>(v3040)
  t384 = extract<23:16>(v3040)
  t385 = extract<15:8>(v3040)
  t386 = extract<63:56>(v3061)
  t387 = extract<55:48>(v3061)
  t388 = extract<47:40>(v3061)
  t389 = extract<39:32>(v3061)
  t390 = extract<31:24>(v3061)
  t391 = extract<23:16>(v3061)
  t392 = extract<15:8>(v3061)
  t393 = extract<63:56>(v3529)
  t394 = extract<55:48>(v3529)
  t395 = extract<47:40>(v3529)
  t396 = extract<39:32>(v3529)
  t397 = extract<31:24>(v3529)
  t398 = extract<23:16>(v3529)
  t399 = extract<15:8>(v3529)
  t400 = extract<63:56>(v3568)
  t401 = extract<55:48>(v3568)
  t402 = extract<47:40>(v3568)
  t403 = extract<39:32>(v3568)
  t404 = extract<31:24>(v3568)
  t405 = extract<23:16>(v3568)
  t406 = extract<15:8>(v3568)
  t407 = extract<63:56>(v3596)
  t408 = extract<55:48>(v3596)
  t409 = extract<47:40>(v3596)
  t410 = extract<39:32>(v3596)
  t411 = extract<31:24>(v3596)
  t412 = extract<23:16>(v3596)
  t413 = extract<15:8>(v3596)
  t414 = (v4558 - v4565)
  t415 = (extract<31:0>(v4577) & extract<31:0>(v4507))
  t416 = extract<63:56>(v4580)
  t417 = extract<55:48>(v4580)
  t418 = extract<47:40>(v4580)
  t419 = extract<39:32>(v4580)
  t420 = extract<31:24>(v4579)
  t421 = extract<23:16>(v4579)
  t422 = extract<15:8>(v4579)
  t423 = extract<63:56>(v5452)
  t424 = extract<55:48>(v5452)
  t425 = extract<47:40>(v5452)
  t426 = extract<39:32>(v5452)
  t427 = extract<31:24>(v5452)
  t428 = extract<23:16>(v5452)
  t429 = extract<15:8>(v5452)
  t430 = (v5815 - v5822)
  t431 = extract<63:56>(v5903)
  t432 = extract<55:48>(v5903)
  t433 = extract<47:40>(v5903)
  t434 = extract<39:32>(v5903)
  t435 = extract<31:24>(v5903)
  t436 = extract<23:16>(v5903)
  t437 = extract<15:8>(v5903)
  t438 = extract<63:56>(v6008)
  t439 = extract<55:48>(v6008)
  t440 = extract<47:40>(v6008)
  t441 = extract<39:32>(v6008)
  t442 = extract<31:24>(v6008)
  t443 = extract<23:16>(v6008)
  t444 = extract<15:8>(v6008)
  t445 = extract<63:56>(v6249)
  t446 = extract<55:48>(v6249)
  t447 = extract<47:40>(v6249)
  t448 = extract<39:32>(v6249)
  t449 = extract<31:24>(v6249)
  t450 = extract<23:16>(v6249)
  t451 = extract<15:8>(v6249)
  t452 = extract<63:56>(v6851)
  t453 = extract<55:48>(v6851)
  t454 = extract<47:40>(v6851)
  t455 = extract<39:32>(v6851)
  t456 = extract<31:24>(v6851)
  t457 = extract<23:16>(v6851)
  t458 = extract<15:8>(v6851)
  t459 = extract<63:56>(v6864)
  t460 = extract<55:48>(v6864)
  t461 = extract<47:40>(v6864)
  t462 = extract<39:32>(v6864)
  t463 = extract<31:24>(v6864)
  t464 = extract<23:16>(v6864)
  t465 = extract<15:8>(v6864)
  t466 = extract<63:56>(v6792)
  t467 = extract<55:48>(v6792)
  t468 = extract<47:40>(v6792)
  t469 = extract<39:32>(v6792)
  t470 = extract<31:24>(v6792)
  t471 = extract<23:16>(v6792)
  t472 = extract<15:8>(v6792)
  t473 = extract<63:56>(v6929)
  t474 = extract<55:48>(v6929)
  t475 = extract<47:40>(v6929)
  t476 = extract<39:32>(v6929)
  t477 = extract<31:24>(v6929)
  t478 = extract<23:16>(v6929)
  t479 = extract<15:8>(v6929)
  t480 = extract<63:56>(v7139)
  t481 = extract<55:48>(v7139)
  t482 = extract<47:40>(v7139)
  t483 = extract<39:32>(v7139)
  t484 = extract<31:24>(v7139)
  t485 = extract<23:16>(v7139)
  t486 = extract<15:8>(v7139)
  t487 = extract<63:56>(v7239)
  t488 = extract<55:48>(v7239)
  t489 = extract<47:40>(v7239)
  t490 = extract<39:32>(v7239)
  t491 = extract<31:24>(v7239)
  t492 = extract<23:16>(v7239)
  t493 = extract<15:8>(v7239)
  t494 = extract<63:56>(v7314)
  t495 = extract<55:48>(v7314)
  t496 = extract<47:40>(v7314)
  t497 = extract<39:32>(v7314)
  t498 = extract<31:24>(v7314)
  t499 = extract<23:16>(v7314)
  t500 = extract<15:8>(v7314)
  t501 = extract<63:56>(v7369)
  t502 = extract<55:48>(v7369)
  t503 = extract<47:40>(v7369)
  t504 = extract<39:32>(v7369)
  t505 = extract<31:24>(v7369)
  t506 = extract<23:16>(v7369)
  t507 = extract<15:8>(v7369)
  t508 = extract<63:56>(v7424)
  t509 = extract<55:48>(v7424)
  t510 = extract<47:40>(v7424)
  t511 = extract<39:32>(v7424)
  t512 = extract<31:24>(v7424)
  t513 = extract<23:16>(v7424)
  t514 = extract<15:8>(v7424)
  t515 = extract<63:56>(v7627)
  t516 = extract<55:48>(v7627)
  t517 = extract<47:40>(v7627)
  t518 = extract<39:32>(v7627)
  t519 = extract<31:24>(v7627)
  t520 = extract<23:16>(v7627)
  t521 = extract<15:8>(v7627)
  t522 = extract<63:56>(v7635)
  t523 = extract<55:48>(v7635)
  t524 = extract<47:40>(v7635)
  t525 = extract<39:32>(v7635)
  t526 = extract<31:24>(v7635)
  t527 = extract<23:16>(v7635)
  t528 = extract<15:8>(v7635)
  t529 = extract<63:56>(v7667)
  t530 = extract<55:48>(v7667)
  t531 = extract<47:40>(v7667)
  t532 = extract<39:32>(v7667)
  t533 = extract<31:24>(v7667)
  t534 = extract<23:16>(v7667)
  t535 = extract<15:8>(v7667)
  t536 = extract<63:56>(v7665)
  t537 = extract<55:48>(v7665)
  t538 = extract<47:40>(v7665)
  t539 = extract<39:32>(v7665)
  t540 = extract<31:24>(v7665)
  t541 = extract<23:16>(v7665)
  t542 = extract<15:8>(v7665)
  t543 = extract<63:56>(v7621)
  t544 = extract<55:48>(v7621)
  t545 = extract<47:40>(v7621)
  t546 = extract<39:32>(v7621)
  t547 = extract<31:24>(v7621)
  t548 = extract<23:16>(v7621)
  t549 = extract<15:8>(v7621)
  t550 = extract<63:56>(v7651)
  t551 = extract<55:48>(v7651)
  t552 = extract<47:40>(v7651)
  t553 = extract<39:32>(v7651)
  t554 = extract<31:24>(v7651)
  t555 = extract<23:16>(v7651)
  t556 = extract<15:8>(v7651)
  t557 = extract<63:56>(v7649)
  t558 = extract<55:48>(v7649)
  t559 = extract<47:40>(v7649)
  t560 = extract<39:32>(v7649)
  t561 = extract<31:24>(v7649)
  t562 = extract<23:16>(v7649)
  t563 = extract<15:8>(v7649)
  t564 = extract<63:56>(v7749)
  t565 = extract<55:48>(v7749)
  t566 = extract<47:40>(v7749)
  t567 = extract<39:32>(v7749)
  t568 = extract<31:24>(v7749)
  t569 = extract<23:16>(v7749)
  t570 = extract<15:8>(v7749)
  t571 = extract<63:56>(v7834)
  t572 = extract<55:48>(v7834)
  t573 = extract<47:40>(v7834)
  t574 = extract<39:32>(v7834)
  t575 = extract<31:24>(v7834)
  t576 = extract<23:16>(v7834)
  t577 = extract<15:8>(v7834)
  t578 = extract<63:56>(v7657)
  t579 = extract<55:48>(v7657)
  t580 = extract<47:40>(v7657)
  t581 = extract<39:32>(v7657)
  t582 = extract<31:24>(v7657)
  t583 = extract<23:16>(v7657)
  t584 = extract<15:8>(v7657)
  t585 = extract<63:56>(v7841)
  t586 = extract<55:48>(v7841)
  t587 = extract<47:40>(v7841)
  t588 = extract<39:32>(v7841)
  t589 = extract<31:24>(v7841)
  t590 = extract<23:16>(v7841)
  t591 = extract<15:8>(v7841)
  t592 = (extract<31:0>(v8021) * 0xcdddc476)
  t593 = (v8044 ^ 0xffffffff)
  t594 = (v8051 - 0xe2eaae55)
  t595 = extract<63:56>(v8034)
  t596 = extract<55:48>(v8034)
  t597 = extract<47:40>(v8034)
  t598 = extract<39:32>(v8034)
  t599 = extract<31:24>(v8034)
  t600 = extract<23:16>(v8034)
  t601 = extract<15:8>(v8034)
  t602 = extract<63:56>(v7973)
  t603 = extract<55:48>(v7973)
  t604 = extract<47:40>(v7973)
  t605 = extract<39:32>(v7973)
  t606 = extract<31:24>(v7973)
  t607 = extract<23:16>(v7973)
  t608 = extract<15:8>(v7973)
  t609 = extract<63:56>(v8045)
  t610 = extract<55:48>(v8045)
  t611 = extract<47:40>(v8045)
  t612 = extract<39:32>(v8045)
  t613 = extract<31:24>(v8044)
  t614 = extract<23:16>(v8044)
  t615 = extract<15:8>(v8044)
  t616 = extract<63:56>(v8226)
  t617 = extract<55:48>(v8226)
  t618 = extract<47:40>(v8226)
  t619 = extract<39:32>(v8226)
  t620 = extract<31:24>(v8226)
  t621 = extract<23:16>(v8226)
  t622 = extract<15:8>(v8226)
  t623 = extract<63:56>(v8276)
  t624 = extract<55:48>(v8276)
  t625 = extract<47:40>(v8276)
  t626 = extract<39:32>(v8276)
  t627 = extract<31:24>(v8276)
  t628 = extract<23:16>(v8276)
  t629 = extract<15:8>(v8276)
  t630 = (v8481 & v8466)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d6c51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14171a314: mov rbp, rsp
    rbp = v2770;

    // 0x14171a31e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14171a326: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14171a379: imul rcx, rdi
    rcx = v2858;

    // 0x14171a37d: mov r10, rdi
    r10 = v2836;

    // 0x14171a3af: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14171a3c1: add rdx, qword ptr [r12 + 0x120]
    rdx = t1;

    // 0x14171a3d0: add rsi, rdi
    rsi = t2;

    // 0x14171a401: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14171a409: add rsi, rdi
    rsi = t3;

    // 0x14171a413: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14171a41b: add rsi, rdi
    rsi = t4;

    // 0x14171a425: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14171a42d: add rsi, rdi
    rsi = t5;

    // 0x14171a434: imul r9, r10
    r9 = v3009;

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

    // 0x14171a664: imul r8, qword ptr [rbp - 0x18]
    r8 = v3762;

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

    // 0x14171a728: add rdx, r11
    rdx = v4019;

    // 0x14171a738: mov rax, r10
    rax = v3904;

    // 0x14171a793: sub rax, r11
    rax = v4199;

    // 0x14171a796: mov r14, qword ptr [rbp - 0x48]
    r14 = v3181;

    // 0x14171a79e: add rax, rdx
    rax = v4021;

    // 0x14171a7b2: mov rsi, r12
    rsi = v3581;

    // 0x14171a7b5: xor rsi, rdx
    rsi = t6;

    // 0x14171a7b8: imul rsi, rdx
    rsi = t7;

    // 0x14171a7bc: mov rcx, rsi
    rcx = v4251;

    // 0x14171a7bf: shr rcx, 0x3c
    rcx = t8;

    // 0x14171a7c3: mov rax, rsi
    rax = v4251;

    // 0x14171a7c6: shr rax, 0x20
    rax = t9;

    // 0x14171a7ca: shr rax, cl
    rax = t10;

    // 0x14171a7d7: mov r8, r12
    r8 = v3581;

    // 0x14171a7da: xor r8, rdi
    r8 = t11;

    // 0x14171a7dd: imul r8, rdi
    r8 = t12;

    // 0x14171a7e1: mov rcx, r8
    rcx = v4291;

    // 0x14171a7e4: shr rcx, 0x3c
    rcx = t13;

    // 0x14171a7e8: mov r9, r8
    r9 = v4291;

    // 0x14171a7eb: shr r9, 0x20
    r9 = t14;

    // 0x14171a7ef: shr r9, cl
    r9 = t15;

    // 0x14171a7f2: xor rax, rsi
    rax = t16;

    // 0x14171a7f5: imul rax, rdx
    rax = t17;

    // 0x14171a7f9: xor r9, r8
    r9 = t18;

    // 0x14171a7fc: imul r9, rdi
    r9 = t19;

    // 0x14171a800: xor rax, r9
    rax = t20;

    // 0x14171a80d: add rdi, rax
    rdi = t21;

    // 0x14171a81a: mov rdx, r12
    rdx = v3581;

    // 0x14171a81d: xor rdx, rax
    rdx = t22;

    // 0x14171a820: imul rdx, rax
    rdx = t23;

    // 0x14171a824: mov rcx, rdx
    rcx = v4370;

    // 0x14171a827: shr rcx, 0x3c
    rcx = t24;

    // 0x14171a82b: mov rsi, rdx
    rsi = v4370;

    // 0x14171a82e: shr rsi, 0x20
    rsi = t25;

    // 0x14171a832: shr rsi, cl
    rsi = t26;

    // 0x14171a835: xor rsi, rdx
    rsi = t27;

    // 0x14171a838: imul rsi, rax
    rsi = t28;

    // 0x14171a83c: xor rsi, r9
    rsi = t29;

    // 0x14171a849: xor rdx, rsi
    rdx = t30;

    // 0x14171a856: mov rsi, r12
    rsi = v3581;

    // 0x14171a859: xor rsi, rax
    rsi = t31;

    // 0x14171a85c: imul rsi, rax
    rsi = t32;

    // 0x14171a860: mov rcx, rsi
    rcx = v4437;

    // 0x14171a863: shr rcx, 0x3c
    rcx = t33;

    // 0x14171a867: mov r8, rsi
    r8 = v4437;

    // 0x14171a86a: shr r8, 0x20
    r8 = t34;

    // 0x14171a86e: shr r8, cl
    r8 = t35;

    // 0x14171a871: xor r8, rsi
    r8 = t36;

    // 0x14171a874: imul r8, rax
    r8 = t37;

    // 0x14171a878: xor r8, r9
    r8 = t38;

    // 0x14171a885: xor rcx, r8
    rcx = t39;

    // 0x14171a88a: or rcx, rdx
    rcx = t40;

    // 0x14171a88d: sete al
    rax = t41;

    // 0x14171a89a: xor r12, rdx
    r12 = t42;

    // 0x14171a89d: imul r12, rdx
    r12 = t43;

    // 0x14171a8a1: mov rcx, r12
    rcx = v4518;

    // 0x14171a8a4: shr rcx, 0x3c
    rcx = t44;

    // 0x14171a8a8: mov rsi, r12
    rsi = v4518;

    // 0x14171a8ab: shr rsi, 0x20
    rsi = t45;

    // 0x14171a8af: shr rsi, cl
    rsi = t46;

    // 0x14171a8b2: xor rsi, r12
    rsi = t47;

    // 0x14171a8b5: imul rsi, rdx
    rsi = t48;

    // 0x14171a8b9: xor rsi, r9
    rsi = t49;

    // 0x14171a8ce: sete cl
    rcx = t50;

    // 0x14171a8d1: and ecx, eax
    rcx = t51;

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
    rdi = t52;

    // 0x14171a9e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2836;

    // 0x14171a9e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x14171a9f7: sub r9, rdi
    r9 = t53;

    // 0x14171aa01: imul r9, rcx
    r9 = v4912;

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
    r9 = t54;

    // 0x14171aa51: sub rsi, r9
    rsi = t55;

    // 0x14171aa5e: add r15, rsi
    r15 = t56;

    // 0x14171aa6f: mov r13, qword ptr [rbp - 0x58]
    r13 = v3568;

    // 0x14171aa73: mov rsi, r13
    rsi = v5067;

    // 0x14171aa76: xor rsi, rdx
    rsi = t57;

    // 0x14171aa79: imul rsi, rdx
    rsi = t58;

    // 0x14171aa7d: mov rcx, rsi
    rcx = v5078;

    // 0x14171aa80: shr rcx, 0x3c
    rcx = t59;

    // 0x14171aa84: mov rax, rsi
    rax = v5078;

    // 0x14171aa87: shr rax, 0x20
    rax = t60;

    // 0x14171aa8b: shr rax, cl
    rax = t61;

    // 0x14171aa8e: add r15, r9
    r15 = v5035;

    // 0x14171aa91: xor rax, rsi
    rax = t62;

    // 0x14171aa94: imul rax, rdx
    rax = t63;

    // 0x14171aaa2: mov rsi, r13
    rsi = v5067;

    // 0x14171aaa5: xor rsi, rdx
    rsi = t64;

    // 0x14171aaa8: imul rsi, rdx
    rsi = t65;

    // 0x14171aaac: mov rcx, rsi
    rcx = v5137;

    // 0x14171aaaf: shr rcx, 0x3c
    rcx = t66;

    // 0x14171aab3: mov r8, rsi
    r8 = v5137;

    // 0x14171aab6: shr r8, 0x20
    r8 = t67;

    // 0x14171aaba: shr r8, cl
    r8 = t68;

    // 0x14171aabd: xor r8, rsi
    r8 = t69;

    // 0x14171aac0: imul r8, rdx
    r8 = t70;

    // 0x14171aac4: xor r8, rax
    r8 = t71;

    // 0x14171aad1: xor rdx, r8
    rdx = t72;

    // 0x14171aade: mov r9, r13
    r9 = v5067;

    // 0x14171aae1: xor r9, r8
    r9 = t73;

    // 0x14171aae4: imul r9, r8
    r9 = t74;

    // 0x14171aae8: mov rcx, r9
    rcx = v5204;

    // 0x14171aaeb: shr rcx, 0x3c
    rcx = t75;

    // 0x14171aaef: mov rsi, r9
    rsi = v5204;

    // 0x14171aaf2: shr rsi, 0x20
    rsi = t76;

    // 0x14171aaf6: shr rsi, cl
    rsi = t77;

    // 0x14171aaf9: xor rsi, r9
    rsi = t78;

    // 0x14171aafc: imul rsi, r8
    rsi = t79;

    // 0x14171ab00: xor rsi, rax
    rsi = t80;

    // 0x14171ab0d: mov r9, r13
    r9 = v5067;

    // 0x14171ab10: xor r9, r8
    r9 = t81;

    // 0x14171ab13: imul r9, r8
    r9 = t82;

    // 0x14171ab17: mov rcx, r9
    rcx = v5262;

    // 0x14171ab1a: shr rcx, 0x3c
    rcx = t83;

    // 0x14171ab1e: mov r10, r9
    r10 = v5262;

    // 0x14171ab21: shr r10, 0x20
    r10 = t84;

    // 0x14171ab25: shr r10, cl
    r10 = t85;

    // 0x14171ab32: xor rcx, rsi
    rcx = t86;

    // 0x14171ab35: or rcx, rdx
    rcx = t87;

    // 0x14171ab38: xor r10, r9
    r10 = t88;

    // 0x14171ab3b: imul r10, r8
    r10 = t89;

    // 0x14171ab3f: xor r10, rax
    r10 = t90;

    // 0x14171ab4c: xor rdx, r10
    rdx = t91;

    // 0x14171ab4f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3112;

    // 0x14171ab58: mov r12, r11
    r12 = v4901;

    // 0x14171ab65: sub rsi, r15
    rsi = t92;

    // 0x14171ab77: or rdx, rcx
    rdx = t93;

    // 0x14171ab7a: sete r8b
    r8 = t94;

    // 0x14171ab7e: mov r9, r8
    r9 = v5388;

    // 0x14171ab8b: mov r8, r13
    r8 = v5067;

    // 0x14171ab8e: xor r8, rdx
    r8 = t95;

    // 0x14171ab91: imul r8, rdx
    r8 = t96;

    // 0x14171ab95: mov rcx, r8
    rcx = v5403;

    // 0x14171ab98: shr rcx, 0x3c
    rcx = t97;

    // 0x14171ab9c: mov r10, r8
    r10 = v5403;

    // 0x14171ab9f: shr r10, 0x20
    r10 = t98;

    // 0x14171aba3: shr r10, cl
    r10 = t99;

    // 0x14171aba9: mov r13, r9
    r13 = v5432;

    // 0x14171abac: xor r10, r8
    r10 = t100;

    // 0x14171abaf: imul r10, rdx
    r10 = t101;

    // 0x14171abb3: xor r10, rax
    r10 = t102;

    // 0x14171abbd: mov r8, r10
    r8 = v5452;

    // 0x14171abc0: sub r8, r15
    r8 = t103;

    // 0x14171abc3: sub r8, rsi
    r8 = v5472;

    // 0x14171abd0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3596;

    // 0x14171abd4: mov r10, rdi
    r10 = v5490;

    // 0x14171abd7: xor r10, r9
    r10 = t104;

    // 0x14171abda: imul r10, r9
    r10 = t105;

    // 0x14171abde: mov rcx, r10
    rcx = v5501;

    // 0x14171abe1: shr rcx, 0x3c
    rcx = t106;

    // 0x14171abe5: mov rax, r10
    rax = v5501;

    // 0x14171abe8: shr rax, 0x20
    rax = t107;

    // 0x14171abec: shr rax, cl
    rax = t108;

    // 0x14171abf9: add rdx, r8
    rdx = t109;

    // 0x14171abfc: xor rax, r10
    rax = t110;

    // 0x14171abff: imul rax, r9
    rax = t111;

    // 0x14171ac0d: mov r9, rdi
    r9 = v5490;

    // 0x14171ac10: xor r9, r8
    r9 = t112;

    // 0x14171ac13: imul r9, r8
    r9 = t113;

    // 0x14171ac17: mov rcx, r9
    rcx = v5562;

    // 0x14171ac1a: shr rcx, 0x3c
    rcx = t114;

    // 0x14171ac1e: mov r10, r9
    r10 = v5562;

    // 0x14171ac21: shr r10, 0x20
    r10 = t115;

    // 0x14171ac25: shr r10, cl
    r10 = t116;

    // 0x14171ac28: xor r10, r9
    r10 = t117;

    // 0x14171ac2b: imul r10, r8
    r10 = t118;

    // 0x14171ac2f: xor r10, rax
    r10 = t119;

    // 0x14171ac3c: xor r8, r10
    r8 = t120;

    // 0x14171ac49: mov r10, rdi
    r10 = v5490;

    // 0x14171ac4c: xor r10, r9
    r10 = t121;

    // 0x14171ac4f: imul r10, r9
    r10 = t122;

    // 0x14171ac53: mov rcx, r10
    rcx = v5629;

    // 0x14171ac56: shr rcx, 0x3c
    rcx = t123;

    // 0x14171ac5a: mov r11, r10
    r11 = v5629;

    // 0x14171ac5d: shr r11, 0x20
    r11 = t124;

    // 0x14171ac61: shr r11, cl
    r11 = t125;

    // 0x14171ac64: xor r11, r10
    r11 = t126;

    // 0x14171ac67: imul r11, r9
    r11 = t127;

    // 0x14171ac6b: xor r11, rax
    r11 = t128;

    // 0x14171ac78: xor rcx, r11
    rcx = t129;

    // 0x14171ac86: mov rbx, r14
    rbx = v4215;

    // 0x14171ac90: add r9, r15
    r9 = v5107;

    // 0x14171ac9d: sub r14, r9
    r14 = t130;

    // 0x14171acac: or rcx, r8
    rcx = t131;

    // 0x14171acaf: sete r8b
    r8 = t132;

    // 0x14171acbd: mov r11, rdi
    r11 = v5490;

    // 0x14171acc0: xor r11, r10
    r11 = t133;

    // 0x14171acc3: imul r11, r10
    r11 = t134;

    // 0x14171acc7: mov rcx, r11
    rcx = v5768;

    // 0x14171acca: shr rcx, 0x3c
    rcx = t135;

    // 0x14171acce: mov r12, r11
    r12 = v5768;

    // 0x14171acd1: shr r12, 0x20
    r12 = t136;

    // 0x14171acd5: shr r12, cl
    r12 = t137;

    // 0x14171acd8: and r8b, bl
    r8 = t138;

    // 0x14171acdb: xor r12, r11
    r12 = t139;

    // 0x14171acde: imul r12, r10
    r12 = t140;

    // 0x14171ace2: xor r12, rax
    r12 = t141;

    // 0x14171acf5: sete r10b
    r10 = t142;

    // 0x14171acf9: mov rbx, r10
    rbx = v5839;

    // 0x14171ad06: mov r10, rdi
    r10 = v5490;

    // 0x14171ad09: xor r10, r11
    r10 = t143;

    // 0x14171ad0c: imul r10, r11
    r10 = t144;

    // 0x14171ad10: mov rcx, r10
    rcx = v5854;

    // 0x14171ad13: shr rcx, 0x3c
    rcx = t145;

    // 0x14171ad17: mov rdi, r10
    rdi = v5854;

    // 0x14171ad1a: shr rdi, 0x20
    rdi = t146;

    // 0x14171ad1e: shr rdi, cl
    rdi = t147;

    // 0x14171ad27: xor rdi, r10
    rdi = t148;

    // 0x14171ad2a: imul rdi, r11
    rdi = t149;

    // 0x14171ad2e: xor rdi, rax
    rdi = t150;

    // 0x14171ad35: mov rax, rdi
    rax = v5903;

    // 0x14171ad38: sub rax, r15
    rax = t151;

    // 0x14171ad3b: sub rax, rsi
    rax = v5923;

    // 0x14171ad3e: sub rax, rdx
    rax = v5931;

    // 0x14171ad41: sub rax, r14
    rax = v5939;

    // 0x14171ad4e: add rcx, rax
    rcx = t152;

    // 0x14171ad51: add r9, qword ptr [rbp - 0x90]
    r9 = t153;

    // 0x14171ad58: add r9, r14
    r9 = v5965;

    // 0x14171ad65: add rax, r9
    rax = t154;

    // 0x14171ad6c: mov r8, rbx
    r8 = v5885;

    // 0x14171ad73: add rax, rcx
    rax = v5983;

    // 0x14171ad7a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3568;

    // 0x14171ad7e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3529;

    // 0x14171ad82: sub rdi, r9
    rdi = t155;

    // 0x14171ad85: mov r14, qword ptr [rbp - 0x50]
    r14 = v4580;

    // 0x14171ad89: mov rcx, r14
    rcx = v6039;

    // 0x14171ad8c: imul rcx, rdi
    rcx = t156;

    // 0x14171ad9a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x14171ada1: lea rax, [rcx + r9]
    rax = t157;

    // 0x14171ada5: sub rsi, rax
    rsi = t158;

    // 0x14171adb2: add rdx, rsi
    rdx = t159;

    // 0x14171adb5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4957;

    // 0x14171adb9: or rsi, qword ptr [rbp - 0x80]
    rsi = v4920;

    // 0x14171adc4: imul rdx, rsi
    rdx = v6070;

    // 0x14171adc8: add rax, rdx
    rax = t160;

    // 0x14171adcb: add rdx, rcx
    rdx = t161;

    // 0x14171ade8: neg rdx
    rdx = t162;

    // 0x14171adeb: mov rcx, rdx
    rcx = v6137;

    // 0x14171adee: sub rcx, r9
    rcx = t163;

    // 0x14171adf1: add rsi, rcx
    rsi = t164;

    // 0x14171adf9: add rax, rsi
    rax = v6102;

    // 0x14171adfc: sub rdx, rsi
    rdx = v6137;

    // 0x14171adff: mov rsi, rdi
    rsi = v6031;

    // 0x14171ae02: add rsi, rdx
    rsi = t165;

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
    r11 = t166;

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
    r12 = t167;

    // 0x14171af3f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2913;

    // 0x14171af46: sub rdx, r11
    rdx = t168;

    // 0x14171af49: add rdx, rcx
    rdx = t169;

    // 0x14171af55: add rdx, rax
    rdx = t170;

    // 0x14171af58: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6080;

    // 0x14171af5f: imul rdx, r14
    rdx = v6677;

    // 0x14171af63: mov rax, qword ptr [rbp - 0x40]
    rax = v2962;

    // 0x14171af67: sub rax, r11
    rax = t171;

    // 0x14171af6a: sub rax, rdx
    rax = t172;

    // 0x14171af6d: mov rcx, rax
    rcx = v6701;

    // 0x14171af7a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2893;

    // 0x14171af88: add r11, rax
    r11 = t173;

    // 0x14171af8b: add r11, rdx
    r11 = t174;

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
    rdx = t175;

    // 0x14171afc6: add rcx, rdx
    rcx = t176;

    // 0x14171afc9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4873;

    // 0x14171afda: mov r12b, byte ptr [rbp - 1]
    r12 = t177;

    // 0x14171afe8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x14171afef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6008;

    // 0x14171aff6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6249;

    // 0x14171b002: setne dl
    rdx = t178;

    // 0x14171b005: or dl, r12b
    rdx = t178;

    // 0x14171b008: and dl, sil
    rdx = t179;

    // 0x14171b00e: or rdx, rax
    rdx = v6781;

    // 0x14171b01f: add rax, rbx
    rax = t180;

    // 0x14171b022: mov rcx, rbx
    rcx = v6800;

    // 0x14171b025: add rax, rdx
    rax = v6919;

    // 0x14171b02c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3040;

    // 0x14171b033: mov r9, qword ptr [rbp - 0x50]
    r9 = v4580;

    // 0x14171b037: imul rsi, r9
    rsi = t181;

    // 0x14171b03b: mov rax, rdi
    rax = v6713;

    // 0x14171b03e: add rax, rsi
    rax = t182;

    // 0x14171b041: sub rcx, rax
    rcx = t183;

    // 0x14171b04e: add r11, rcx
    r11 = t184;

    // 0x14171b051: imul r11, r14
    r11 = v6976;

    // 0x14171b055: mov rax, qword ptr [rbp - 0x60]
    rax = v3061;

    // 0x14171b059: sub rax, rsi
    rax = t185;

    // 0x14171b05c: sub rax, r11
    rax = t186;

    // 0x14171b067: mov r12, r13
    r12 = v6779;

    // 0x14171b074: imul rcx, r9
    rcx = t187;

    // 0x14171b082: add r14, rcx
    r14 = t188;

    // 0x14171b085: mov rax, qword ptr [rbp - 0x80]
    rax = v4920;

    // 0x14171b089: imul r14, rax
    r14 = v7031;

    // 0x14171b08d: sub rcx, r14
    rcx = t189;

    // 0x14171b09a: lea rdi, [rcx + r10]
    rdi = t190;

    // 0x14171b09e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4957;

    // 0x14171b0aa: sub rcx, rdi
    rcx = v7045;

    // 0x14171b0b7: add r13, rcx
    r13 = t191;

    // 0x14171b0be: or r12, rax
    r12 = v7039;

    // 0x14171b0c1: or r12, r9
    r12 = t192;

    // 0x14171b0c4: or r12, rdx
    r12 = v7103;

    // 0x14171b0c7: or r8, r12
    r8 = v7110;

    // 0x14171b0ca: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5885;

    // 0x14171b0ce: or r8, rdi
    r8 = v7117;

    // 0x14171b0d1: imul r8, qword ptr [rbp - 0x108]
    r8 = t193;

    // 0x14171b0d9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6715;

    // 0x14171b0dd: add r8, r9
    r8 = t194;

    // 0x14171b0e7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5439;

    // 0x14171b0eb: or r12, rbx
    r12 = v7110;

    // 0x14171b0ee: mov r8, qword ptr [rbp - 0x78]
    r8 = v3270;

    // 0x14171b0f2: mov rax, qword ptr [rbp - 0x88]
    rax = v3713;

    // 0x14171b0fc: imul r12, r8
    r12 = t195;

    // 0x14171b100: add rax, r12
    rax = t196;

    // 0x14171b103: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4180;

    // 0x14171b10a: sub rdx, r12
    rdx = t197;

    // 0x14171b10d: sub r8, r12
    r8 = t198;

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
    r8 = t199;

    // 0x14171b13c: sub r8, r11
    r8 = t200;

    // 0x14171b13f: mov rax, qword ptr [rbp - 0x60]
    rax = v7006;

    // 0x14171b143: sub r8, rax
    r8 = v7268;

    // 0x14171b14b: add rsi, r9
    rsi = t201;

    // 0x14171b14e: add rsi, r11
    rsi = t202;

    // 0x14171b151: add rsi, rax
    rsi = v7298;

    // 0x14171b154: add rsi, r8
    rsi = v7306;

    // 0x14171b15e: mov r8, qword ptr [rbp - 0x90]
    r8 = v3516;

    // 0x14171b165: mov rax, qword ptr [rbp - 0xb0]
    rax = v5452;

    // 0x14171b16c: add rax, r8
    rax = t203;

    // 0x14171b179: sub rsi, rax
    rsi = t204;

    // 0x14171b186: add rdi, rax
    rdi = t205;

    // 0x14171b18d: add rdi, rsi
    rdi = v7357;

    // 0x14171b1c6: add rsi, qword ptr [rbp - 0x48]
    rsi = t206;

    // 0x14171b1db: imul rsi, qword ptr [rbp - 0x50]
    rsi = t207;

    // 0x14171b1e0: sub rcx, r13
    rcx = v7074;

    // 0x14171b1ed: add rdi, rcx
    rdi = t208;

    // 0x14171b1f4: sub rcx, rdi
    rcx = v7449;

    // 0x14171b1f7: add r10, rcx
    r10 = t209;

    // 0x14171b1fe: sub rcx, r10
    rcx = v7471;

    // 0x14171b20b: add r8, rcx
    r8 = t210;

    // 0x14171b212: add rsi, qword ptr [rbp - 0x100]
    rsi = t211;

    // 0x14171b219: add rsi, r14
    rsi = t212;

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
    rax = t213;

    // 0x14171b239: add rax, qword ptr [rbp - 0x10]
    rax = t214;

    // 0x14171b23d: mov r12, r15
    r12 = v6849;

    // 0x14171b247: pop rbp
    rbp = v2057;

    // 0x14049709b: mov rsp, r12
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

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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

    // 0x140016039: mov rsi, rdx
    rsi = v7671;

    // 0x14001603c: mov rax, rcx
    rax = v7615;

    // 0x140016053: mov r10, rcx
    r10 = v7615;

    // 0x140016056: imul r10, r9
    r10 = t215;

    // 0x14001605a: mov rbx, r10
    rbx = v7759;

    // 0x14001605d: shr rbx, 0x20
    rbx = t216;

    // 0x140016061: mov rcx, r10
    rcx = v7759;

    // 0x140016064: shr rcx, 0x3c
    rcx = t217;

    // 0x140016068: shr rbx, cl
    rbx = t218;

    // 0x14001606b: xor rbx, r10
    rbx = t219;

    // 0x14001606e: imul rbx, r9
    rbx = t220;

    // 0x140016072: xor rbx, rax
    rbx = t221;

    // 0x14001608b: imul rcx, rbx
    rcx = t222;

    // 0x140016099: xor rdi, rax
    rdi = t223;

    // 0x14001609c: xor rdi, rcx
    rdi = t224;

    // 0x14001609f: imul rbx, rdx
    rbx = t225;

    // 0x1400160aa: sub rax, rbx
    rax = t226;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7834;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7855;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7855;

    // 0x1400bd978: imul rdx, rax
    rdx = t227;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7979;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t228;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7979;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t229;

    // 0x1400bd98a: shr r15, cl
    r15 = t230;

    // 0x1400bd997: xor r15, rdx
    r15 = t231;

    // 0x1400bd99a: imul r15, rax
    r15 = t232;

    // 0x1400bd99e: xor r15, rsi
    r15 = t233;

    // 0x1400bd9a1: imul r14, r15
    r14 = t234;

    // 0x1400bd9ac: neg r14
    r14 = t235;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t236;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t236;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t237;

    // 0x1400bd9d4: imul rax, r15
    rax = t238;

    // 0x1400bd9df: neg rax
    rax = t239;

    // 0x1400bd9f0: imul rax, r15
    rax = t240;

    // 0x1400bd9fb: neg rax
    rax = t241;

    // 0x1400bda0c: imul rax, r15
    rax = t242;

    // 0x1400bda1a: xor r8, rsi
    r8 = t243;

    // 0x1400bda1d: xor r8, rax
    r8 = t244;

    // 0x1400bda3b: imul rax, r15
    rax = t245;

    // 0x1400bda46: sub r10, rax
    r10 = t246;

    // 0x14014ff78: mov rsi, r8
    rsi = v8119;

    // 0x14014ff7b: mov rax, rcx
    rax = v8135;

    // 0x14014ff88: mov r10, rsi
    r10 = v8226;

    // 0x14014ff8b: imul r10, r8
    r10 = t247;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8234;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t248;

    // 0x14014ff96: mov rcx, r10
    rcx = v8234;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t249;

    // 0x14014ff9d: shr rbx, cl
    rbx = t250;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8102;

    // 0x14014ffa3: xor rbx, r10
    rbx = t251;

    // 0x14014ffa6: imul rbx, r8
    rbx = t252;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t253;

    // 0x14014ffb1: or rax, r9
    rax = v8128;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t254;

    // 0x14014ffc9: neg rcx
    rcx = t255;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t256;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t257;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t258;

    // 0x14014fff8: imul rdx, rbx
    rdx = t259;

    // 0x140150003: sub r9, rdx
    r9 = t260;

    // 0x140150006: mov rdx, rax
    rdx = v8290;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8353;

    // 0x140097d94: mov rax, rcx
    rax = v8330;

    // 0x140097da1: mov r10, rcx
    r10 = v8330;

    // 0x140097da4: imul r10, rdx
    r10 = t261;

    // 0x140097da8: mov rsi, r10
    rsi = v8411;

    // 0x140097dab: shr rsi, 0x20
    rsi = t262;

    // 0x140097daf: mov rcx, r10
    rcx = v8411;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t263;

    // 0x140097db6: shr rsi, cl
    rsi = t264;

    // 0x140097db9: xor rsi, r10
    rsi = t265;

    // 0x140097dbc: imul rsi, rdx
    rsi = t266;

    // 0x140097dc0: xor rsi, rax
    rsi = t267;

    // 0x140097dcd: imul rax, rsi
    rax = t268;

    // 0x140097ddb: xor rcx, rax
    rcx = t269;

    // 0x140097de8: imul rax, rsi
    rax = t270;

    // 0x140097df6: xor r11, rax
    r11 = t271;

    // 0x140097e03: imul rax, rsi
    rax = t272;

    // 0x140097e11: xor rsi, rax
    rsi = t273;

    // 0x140097e14: mov r10, rcx
    r10 = v8466;

    // 0x140097e1c: mov rax, r10
    rax = v8503;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x140407b76: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d6c62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d6c73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14171a313: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14171a345: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3c9c002aa0ce7d49;

    // 0x14171a348: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14171a358: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3c9c002aa0ce7d4a;

    // 0x14171a380: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x14171a394: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x79;
    *(uint8_t*)0x7fff001fed44 = 0x65;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xb4;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v2893;

    // 0x14171a3a8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x3a;
    *(uint8_t*)0x7fff001fed4e = 0xaf;
    *(uint8_t*)0x7fff001fed4d = 0xfc;
    *(uint8_t*)0x7fff001fed4c = 0xd0;
    *(uint8_t*)0x7fff001fed4b = 0xa;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0x7b;
    *(uint64_t*)0x7fff001fed48 = v2913;

    // 0x14171a3c9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t358;
    *(uint8_t*)0x7fff001fed3e = t359;
    *(uint8_t*)0x7fff001fed3d = t360;
    *(uint8_t*)0x7fff001fed3c = t361;
    *(uint8_t*)0x7fff001fed3b = t362;
    *(uint8_t*)0x7fff001fed3a = t363;
    *(uint8_t*)0x7fff001fed39 = t364;
    *(uint64_t*)0x7fff001fed38 = v2943;

    // 0x14171a3d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v2962;

    // 0x14171a40c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t372;
    *(uint8_t*)0x7fff001fed2e = t373;
    *(uint8_t*)0x7fff001fed2d = t374;
    *(uint8_t*)0x7fff001fed2c = t375;
    *(uint8_t*)0x7fff001fed2b = t376;
    *(uint8_t*)0x7fff001fed2a = t377;
    *(uint8_t*)0x7fff001fed29 = t378;
    *(uint64_t*)0x7fff001fed28 = v3019;

    // 0x14171a41e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t379;
    *(uint8_t*)0x7fff001fed9e = t380;
    *(uint8_t*)0x7fff001fed9d = t381;
    *(uint8_t*)0x7fff001fed9c = t382;
    *(uint8_t*)0x7fff001fed9b = t383;
    *(uint8_t*)0x7fff001fed9a = t384;
    *(uint8_t*)0x7fff001fed99 = t385;
    *(uint64_t*)0x7fff001fed98 = v3040;

    // 0x14171a430: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t386;
    *(uint8_t*)0x7fff001fedd6 = t387;
    *(uint8_t*)0x7fff001fedd5 = t388;
    *(uint8_t*)0x7fff001fedd4 = t389;
    *(uint8_t*)0x7fff001fedd3 = t390;
    *(uint8_t*)0x7fff001fedd2 = t391;
    *(uint8_t*)0x7fff001fedd1 = t392;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x14171a444: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14171a448: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xb8db55946d556618;

    // 0x14171a44f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3112;

    // 0x14171a483: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x90bced40b2f1b3ce;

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
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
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
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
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
    *(uint8_t*)0x7fff001fee07 = t407;
    *(uint8_t*)0x7fff001fee06 = t408;
    *(uint8_t*)0x7fff001fee05 = t409;
    *(uint8_t*)0x7fff001fee04 = t410;
    *(uint8_t*)0x7fff001fee03 = t411;
    *(uint8_t*)0x7fff001fee02 = t412;
    *(uint8_t*)0x7fff001fee01 = t413;
    *(uint64_t*)0x7fff001fee00 = v3596;

    // 0x14171a5ed: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3555;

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
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v4221;

    // 0x14171a8c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x14171a8d1: and ecx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x14171a8d6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t416;
    *(uint8_t*)0x7fff001fede6 = t417;
    *(uint8_t*)0x7fff001fede5 = t418;
    *(uint8_t*)0x7fff001fede4 = t419;
    *(uint8_t*)0x7fff001fede3 = t420;
    *(uint8_t*)0x7fff001fede2 = t421;
    *(uint8_t*)0x7fff001fede1 = t422;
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
    *(uint8_t*)0x7fff001fed87 = t423;
    *(uint8_t*)0x7fff001fed86 = t424;
    *(uint8_t*)0x7fff001fed85 = t425;
    *(uint8_t*)0x7fff001fed84 = t426;
    *(uint8_t*)0x7fff001fed83 = t427;
    *(uint8_t*)0x7fff001fed82 = t428;
    *(uint8_t*)0x7fff001fed81 = t429;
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
    *(bytes<0>*)<sym> = t430;

    // 0x14171ad31: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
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
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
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
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v6249;

    // 0x14171aeb1: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171aeb6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x14171aed8: mov qword ptr [rax + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6455;

    // 0x14171af0a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af16: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171af2c: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x6144b5f;

    // 0x14171af84: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xc5;
    *(uint8_t*)0x7fff001fedf6 = 0x50;
    *(uint8_t*)0x7fff001fedf5 = 0x3;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0xf5;
    *(uint8_t*)0x7fff001fedf2 = 0xe4;
    *(uint8_t*)0x7fff001fedf1 = 0x84;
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
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v6851;

    // 0x14171affa: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v6864;

    // 0x14171affe: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v6792;

    // 0x14171b028: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t473;
    *(uint8_t*)0x7fff001fee96 = t474;
    *(uint8_t*)0x7fff001fee95 = t475;
    *(uint8_t*)0x7fff001fee94 = t476;
    *(uint8_t*)0x7fff001fee93 = t477;
    *(uint8_t*)0x7fff001fee92 = t478;
    *(uint8_t*)0x7fff001fee91 = t479;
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
    *(uint8_t*)0x7fff001fef2f = t480;
    *(uint8_t*)0x7fff001fef2e = t481;
    *(uint8_t*)0x7fff001fef2d = t482;
    *(uint8_t*)0x7fff001fef2c = t483;
    *(uint8_t*)0x7fff001fef2b = t484;
    *(uint8_t*)0x7fff001fef2a = t485;
    *(uint8_t*)0x7fff001fef29 = t486;
    *(uint64_t*)0x7fff001fef28 = v7139;

    // 0x14171b12b: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7239;

    // 0x14171b157: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v7314;

    // 0x14171b190: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v7369;

    // 0x14171b1a1: mov qword ptr [r15 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7388;

    // 0x14171b1b2: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7401;

    // 0x14171b1ca: mov qword ptr [r15 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = t508;
    *(uint8_t*)0x7fff001feff6 = t509;
    *(uint8_t*)0x7fff001feff5 = t510;
    *(uint8_t*)0x7fff001feff4 = t511;
    *(uint8_t*)0x7fff001feff3 = t512;
    *(uint8_t*)0x7fff001feff2 = t513;
    *(uint8_t*)0x7fff001feff1 = t514;
    *(uint64_t*)0x7fff001feff0 = v7424;

    // 0x14049709e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1404970a3;

    // 0x1404970ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1404970af;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t515;
    *(uint8_t*)0x7fff001feff6 = t516;
    *(uint8_t*)0x7fff001feff5 = t517;
    *(uint8_t*)0x7fff001feff4 = t518;
    *(uint8_t*)0x7fff001feff3 = t519;
    *(uint8_t*)0x7fff001feff2 = t520;
    *(uint8_t*)0x7fff001feff1 = t521;
    *(uint64_t*)0x7fff001feff0 = v7627;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t522;
    *(uint8_t*)0x7fff001fefee = t523;
    *(uint8_t*)0x7fff001fefed = t524;
    *(uint8_t*)0x7fff001fefec = t525;
    *(uint8_t*)0x7fff001fefeb = t526;
    *(uint8_t*)0x7fff001fefea = t527;
    *(uint8_t*)0x7fff001fefe9 = t528;
    *(uint64_t*)0x7fff001fefe8 = v7635;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t529;
    *(uint8_t*)0x7fff001fefe6 = t530;
    *(uint8_t*)0x7fff001fefe5 = t531;
    *(uint8_t*)0x7fff001fefe4 = t532;
    *(uint8_t*)0x7fff001fefe3 = t533;
    *(uint8_t*)0x7fff001fefe2 = t534;
    *(uint8_t*)0x7fff001fefe1 = t535;
    *(uint64_t*)0x7fff001fefe0 = v7667;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v7665;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x1f = t543;
    *(uint8_t*)0x1e = t544;
    *(uint8_t*)0x1d = t545;
    *(uint8_t*)0x1c = t546;
    *(uint8_t*)0x1b = t547;
    *(uint8_t*)0x1a = t548;
    *(uint8_t*)0x19 = t549;
    *(uint64_t*)0x18 = v7621;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t550;
    *(uint8_t*)0x7fff001fefa6 = t551;
    *(uint8_t*)0x7fff001fefa5 = t552;
    *(uint8_t*)0x7fff001fefa4 = t553;
    *(uint8_t*)0x7fff001fefa3 = t554;
    *(uint8_t*)0x7fff001fefa2 = t555;
    *(uint8_t*)0x7fff001fefa1 = t556;
    *(uint64_t*)0x7fff001fefa0 = v7651;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7817;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v7649;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v7625;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t564;
    *(uint8_t*)0x7fff001fef86 = t565;
    *(uint8_t*)0x7fff001fef85 = t566;
    *(uint8_t*)0x7fff001fef84 = t567;
    *(uint8_t*)0x7fff001fef83 = t568;
    *(uint8_t*)0x7fff001fef82 = t569;
    *(uint8_t*)0x7fff001fef81 = t570;
    *(uint64_t*)0x7fff001fef80 = v7749;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t571;
    *(uint8_t*)0x7fff001fef7e = t572;
    *(uint8_t*)0x7fff001fef7d = t573;
    *(uint8_t*)0x7fff001fef7c = t574;
    *(uint8_t*)0x7fff001fef7b = t575;
    *(uint8_t*)0x7fff001fef7a = t576;
    *(uint8_t*)0x7fff001fef79 = t577;
    *(uint64_t*)0x7fff001fef78 = v7834;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t578;
    *(uint8_t*)0x7fff001fef76 = t579;
    *(uint8_t*)0x7fff001fef75 = t580;
    *(uint8_t*)0x7fff001fef74 = t581;
    *(uint8_t*)0x7fff001fef73 = t582;
    *(uint8_t*)0x7fff001fef72 = t583;
    *(uint8_t*)0x7fff001fef71 = t584;
    *(uint64_t*)0x7fff001fef70 = v7657;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t585;
    *(uint8_t*)0x7fff001fef6e = t586;
    *(uint8_t*)0x7fff001fef6d = t587;
    *(uint8_t*)0x7fff001fef6c = t588;
    *(uint8_t*)0x7fff001fef6b = t589;
    *(uint8_t*)0x7fff001fef6a = t590;
    *(uint8_t*)0x7fff001fef69 = t591;
    *(uint64_t*)0x7fff001fef68 = v7841;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t592;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t594;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t595;
    *(uint8_t*)0x7fff001fef06 = t596;
    *(uint8_t*)0x7fff001fef05 = t597;
    *(uint8_t*)0x7fff001fef04 = t598;
    *(uint8_t*)0x7fff001fef03 = t599;
    *(uint8_t*)0x7fff001fef02 = t600;
    *(uint8_t*)0x7fff001fef01 = t601;
    *(uint64_t*)0x7fff001fef00 = v8034;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t602;
    *(uint8_t*)0x7fff001feefe = t603;
    *(uint8_t*)0x7fff001feefd = t604;
    *(uint8_t*)0x7fff001feefc = t605;
    *(uint8_t*)0x7fff001feefb = t606;
    *(uint8_t*)0x7fff001feefa = t607;
    *(uint8_t*)0x7fff001feef9 = t608;
    *(uint64_t*)0x7fff001feef8 = v7973;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t571;
    *(uint8_t*)0x7fff001feef6 = t572;
    *(uint8_t*)0x7fff001feef5 = t573;
    *(uint8_t*)0x7fff001feef4 = t574;
    *(uint8_t*)0x7fff001feef3 = t575;
    *(uint8_t*)0x7fff001feef2 = t576;
    *(uint8_t*)0x7fff001feef1 = t577;
    *(uint64_t*)0x7fff001feef0 = v7834;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t609;
    *(uint8_t*)0x7fff001feeee = t610;
    *(uint8_t*)0x7fff001feeed = t611;
    *(uint8_t*)0x7fff001feeec = t612;
    *(uint8_t*)0x7fff001feeeb = t613;
    *(uint8_t*)0x7fff001feeea = t614;
    *(uint8_t*)0x7fff001feee9 = t615;
    *(uint64_t*)0x7fff001feee8 = v8045;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t616;
    *(uint8_t*)0x7fff001feeb6 = t617;
    *(uint8_t*)0x7fff001feeb5 = t618;
    *(uint8_t*)0x7fff001feeb4 = t619;
    *(uint8_t*)0x7fff001feeb3 = t620;
    *(uint8_t*)0x7fff001feeb2 = t621;
    *(uint8_t*)0x7fff001feeb1 = t622;
    *(uint64_t*)0x7fff001feeb0 = v8226;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8263;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t623;
    *(uint8_t*)0x7fff001feea6 = t624;
    *(uint8_t*)0x7fff001feea5 = t625;
    *(uint8_t*)0x7fff001feea4 = t626;
    *(uint8_t*)0x7fff001feea3 = t627;
    *(uint8_t*)0x7fff001feea2 = t628;
    *(uint8_t*)0x7fff001feea1 = t629;
    *(uint64_t*)0x7fff001feea0 = v8276;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t630;
```
