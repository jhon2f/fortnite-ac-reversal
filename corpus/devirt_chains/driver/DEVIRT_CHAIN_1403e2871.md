# Devirtualized pseudocode — chain driver_1403e2871

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2871` |
| seed | `0x62cf4bbe5bfc15fb` |
| insns_emulated | `3714` |
| expected_insns | `1124` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50fb5713555dbaae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6232 |
| stmts after lifting | 2414 |
| constant-only writes before fold | 1283 |
| constant-only writes after fold  | 1283 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 658 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x50fb5713555da72c
   rcx = 0x80e91a88cb5f3bc2
   rdx = 0x9b442d6b98245c3c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x50fb5713555dbab0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2808)
    t3 = (v2858 * v2809)
    t4 = (v2971 - v2866)
    t5 = (v2993 + v2866)
    t6 = (v3001 + v2989)
    t7 = (v3249 * v2870)
    t8 = (v3277 + v3285)
    t9 = (v3203 + v3413)
   t10 = (v3451 * v3190)
   t11 = (v3457 & v3453)
   t12 = (v3381 + v3453)
   t13 = (v3488 & v3490)
   t14 = (v3506 >> 0x21)
   t15 = zext<?>(v3523)
   t16 = (v3524 << 0x21)
   t17 = (v3492 - v3539)
   t18 = (v3541 + v3532)
   t19 = (v3576 * v3289)
   t20 = (v3594 + v3602)
   t21 = (v3453 + v3693)
   t22 = (v3706 & v3490)
   t23 = zext<?>(v3736)
   t24 = (v3737 << 0x21)
   t25 = (v3714 - v3539)
   t26 = (v3752 + v3745)
   t27 = zext<?>(v3798)
   t28 = zext<?>(v3803)
   t29 = zext<?>(v3808)
   t30 = zext<?>(v3817)
   t31 = zext<?>(v3828)
   t32 = zext<?>(v3836)
   t33 = zext<?>(v3839)
   t34 = zext<?>(v3850)
   t35 = zext<?>(v3868)
   t36 = zext<?>(v3876)
   t37 = zext<?>(v3887)
   t38 = zext<?>(v3909)
   t39 = zext<?>(v3917)
   t40 = zext<?>(v3934)
   t41 = zext<?>(v3942)
   t42 = zext<?>(v3972)
   t43 = concat(extract<63:16>(v3918), (extract<15:0>(v3917) + zext<?>(v3982)))
   t44 = concat(extract<63:16>(v3973), ((extract<15:0>(v3972) + 0x1f11) + zext<?>(v3998)))
   t45 = zext<?>(v4012)
   t46 = zext<?>(v4021)
   t47 = zext<?>(v4029)
   t48 = (v4108 * v3289)
   t49 = (v4120 + v4116)
   t50 = (v4122 + v4173)
   t51 = (v4228 * v3190)
   t52 = (v4236 ^ v4234)
   t53 = (v4240 * v4234)
   t54 = (v4251 >> 0x3c)
   t55 = (v4260 >> 0x20)
   t56 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t57 = (v4278 ^ v4276)
   t58 = (v4280 * v4276)
   t59 = (v4291 >> 0x3c)
   t60 = (v4300 >> 0x20)
   t61 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t62 = (v4269 ^ v4247)
   t63 = (v4316 * v4234)
   t64 = (v4309 ^ v4287)
   t65 = (v4327 * v4276)
   t66 = (v4323 ^ v4334)
   t67 = (v4345 ^ v4338)
   t68 = (v4358 ^ v4354)
   t69 = (v4360 * v4354)
   t70 = (v4371 >> 0x3c)
   t71 = (v4380 >> 0x20)
   t72 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t73 = (v4389 ^ v4367)
   t74 = (v4396 * v4354)
   t75 = (v4403 ^ v4334)
   t76 = (v4425 ^ v4407)
   t77 = (v4427 | v4347)
   t78 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
   t79 = (v4458 ^ v4456)
   t80 = (v4471 * v4456)
   t81 = (v4482 >> 0x3c)
   t82 = (v4491 >> 0x20)
   t83 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t84 = (v4500 ^ v4478)
   t85 = (v4507 * v4456)
   t86 = (v4514 ^ v4334)
   t87 = concat(0x0, ((v4533 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4539)
   t89 = (v4220 * v4540)
   t90 = (v4578 + v4574)
   t91 = (v5138 ^ v5134)
   t92 = (v5140 * v5134)
   t93 = (v5151 >> 0x3c)
   t94 = (v5160 >> 0x20)
   t95 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t96 = (v5169 ^ v5147)
   t97 = (v5196 * v5134)
   t98 = (v5209 ^ v5207)
   t99 = (v5213 * v5207)
  t100 = (v5224 >> 0x3c)
  t101 = (v5233 >> 0x20)
  t102 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
  t103 = (v5242 ^ v5220)
  t104 = (v5249 * v5207)
  t105 = (v5203 ^ v5256)
  t106 = (v5267 ^ v5260)
  t107 = (v5136 ^ v5276)
  t108 = (v5278 * v5276)
  t109 = (v5289 >> 0x3c)
  t110 = (v5298 >> 0x20)
  t111 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t112 = (v5307 ^ v5285)
  t113 = (v5314 * v5276)
  t114 = (v5321 ^ v5256)
  t115 = (v5334 ^ v5332)
  t116 = (v5338 * v5332)
  t117 = (v5349 >> 0x3c)
  t118 = (v5358 >> 0x20)
  t119 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
  t120 = (v5374 ^ v5325)
  t121 = (v5376 | v5269)
  t122 = (v5367 ^ v5345)
  t123 = (v5390 * v5332)
  t124 = (v5397 ^ v5256)
  t125 = (v5408 ^ v5401)
  t126 = (v5410 | v5383)
  t127 = concat(0x0, ((v5458 == 1) ? 0x1 : 0x0))
  t128 = (v5466 ^ v5464)
  t129 = (v5468 * v5464)
  t130 = (v5479 >> 0x3c)
  t131 = (v5488 >> 0x20)
  t132 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t133 = (v5497 ^ v5475)
  t134 = (v5522 * v5464)
  t135 = (v5529 ^ v5256)
  t136 = (v5569 + v5561)
  t137 = (v5595 ^ v5591)
  t138 = (v5597 * v5591)
  t139 = (v5608 >> 0x3c)
  t140 = (v5617 >> 0x20)
  t141 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t142 = (v5626 ^ v5604)
  t143 = (v5642 ^ v5640)
  t144 = (v5644 * v5640)
  t145 = (v5655 >> 0x3c)
  t146 = (v5664 >> 0x20)
  t147 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t148 = (v5633 * v5591)
  t149 = (v5673 ^ v5651)
  t150 = (v5684 * v5640)
  t151 = (v5691 ^ v5680)
  t152 = (v5704 ^ v5702)
  t153 = (v5706 * v5702)
  t154 = (v5717 >> 0x3c)
  t155 = (v5726 >> 0x20)
  t156 = (v5728 >> (zext<64>(extract<7:0>(v5719)) & 0x3f))
  t157 = (v5742 ^ v5695)
  t158 = (v5735 ^ v5713)
  t159 = (v5751 * v5702)
  t160 = (v5758 ^ v5680)
  t161 = (v5769 ^ v5762)
  t162 = (v5771 | v5744)
  t163 = (v5787 ^ v5785)
  t164 = (v5789 * v5785)
  t165 = (v5800 >> 0x3c)
  t166 = (v5809 >> 0x20)
  t167 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t168 = (v5818 ^ v5796)
  t169 = (v5825 * v5785)
  t170 = (v5832 ^ v5680)
  t171 = (v5843 ^ v5836)
  t172 = (v5845 | v5778)
  t173 = concat(0x0, ((v5908 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5918)
  t175 = (v4356 ^ v6277)
  t176 = (v6279 * v6277)
  t177 = (v6290 >> 0x3c)
  t178 = (v6299 >> 0x20)
  t179 = (v6301 >> (zext<64>(extract<7:0>(v6292)) & 0x3f))
  t180 = (v6308 ^ v6286)
  t181 = (v6335 * v6277)
  t182 = (v6342 ^ v4334)
  t183 = (v6402 + v6394)
  t184 = zext<?>(v6460)
  t185 = zext<?>(v6463)
  t186 = zext<?>(v6471)
  t187 = zext<?>(v6480)
  t188 = zext<?>(v6485)
  t189 = zext<?>(v6493)
  t190 = zext<?>(v6502)
  t191 = zext<?>(v6505)
  t192 = zext<?>(v6514)
  t193 = (v6522 >> 0x18)
  t194 = (v6531 >> 0x17)
  t195 = zext<?>(v6540)
  t196 = concat(0x0, ((v6557 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((~(v6574) & ~(v6578)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6582)
  t199 = zext<?>(v6593)
  t200 = zext<?>(v6598)
  t201 = zext<?>(v6607)
  t202 = (v6608 << 0x18)
  t203 = (v6618 | v6515)
  t204 = zext<?>(v6632)
  t205 = zext<?>(v6640)
  t206 = (v6648 >> 0x30)
  t207 = (v6458 >> 0x2f)
  t208 = zext<?>(v6664)
  t209 = concat(0x0, ((v6681 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((v6701 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6705)
  t212 = zext<?>(v6713)
  t213 = concat(0x0, (((~(v6730) & ~(v6734)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6755)
  t215 = zext<?>(v6763)
  t216 = concat(0x0, ((v6784 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6788)
  t218 = zext<?>(v6796)
  t219 = zext<?>(v6804)
  t220 = zext<?>(v6812)
  t221 = zext<?>(v6821)
  t222 = zext<?>(v6830)
  t223 = (v6831 << 0x30)
  t224 = (v6625 & v6846)
  t225 = (v6848 | v6839)
  t226 = (v6900 - v6855)
  t227 = (v6943 - v6916)
  t228 = (v6978 * v3851)
  t229 = (v6980 - v6916)
  t230 = (v6994 - v6916)
  t231 = (v7082 + v7074)
  t232 = (v7517 - v7510)
  t233 = (v7533 - v7510)
  t234 = (v7626 - v3019)
  t235 = (v7636 + v7628)
  t236 = concat(extract<63:8>(v7646), (extract<7:0>(v2808) ^ 0x1))
  t237 = concat(extract<63:8>(v7646), ((extract<7:0>(v2808) ^ 0x1) & ((v5908 == 0) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v7098), 0x1)
  t239 = concat(extract<63:8>(v7628), 0xd8)
  t240 = concat(extract<63:8>(v7628), 0xd9)
  t241 = concat(extract<63:8>(v7646), (((extract<7:0>(v2808) ^ 0x1) & ((v5908 == 0) ? 0x1 : 0x0)) | 0x1))
  t242 = concat(0x0, (0xd9 & (((extract<7:0>(v2808) ^ 0x1) & ((v5908 == 0) ? 0x1 : 0x0)) | 0x1)))
  t243 = zext<?>(v7694)
  t244 = (v7697 * v7638)
  t245 = (v7704 + v3039)
  t246 = (v7760 | v7762)
  t247 = (v7758 + v7762)
  t248 = (v7771 - v7764)
  t249 = (v7773 & v7792)
  t250 = (v7762 >> 0x25)
  t251 = zext<?>(v7824)
  t252 = zext<?>(v7840)
  t253 = (v7775 & v7792)
  t254 = zext<?>(v7864)
  t255 = (v7865 << 0x25)
  t256 = (v7873 | v7849)
  t257 = (v7894 - v7880)
  t258 = (v7904 + v7880)
  t259 = (v8036 - v8007)
  t260 = (v8038 + v8046)
  t261 = (v8046 + v8080)
  t262 = (v8114 + v8112)
  t263 = (v8124 + v8054)
  t264 = (v8228 + v5533)
  t265 = (v8294 + v6346)
  t266 = (v8334 + v8326)
  t267 = (v8778 * v8776)
  t268 = (v8784 >> 0x20)
  t269 = (v8793 >> 0x3c)
  t270 = (v8786 >> (zext<64>(extract<7:0>(v8795)) & 0x3f))
  t271 = (v8802 ^ v8780)
  t272 = (v8809 * v8776)
  t273 = (v8816 ^ v8772)
  t274 = (v8840 * v8820)
  t275 = (v8846 ^ v8772)
  t276 = (v8848 ^ v8842)
  t277 = (v8820 * v8774)
  t278 = (v8866 - v8862)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<31:0>(v2057)
  t364 = (v2794 >> 0x1f)
  t365 = extract<63:56>(v3073)
  t366 = extract<55:48>(v3073)
  t367 = extract<47:40>(v3073)
  t368 = extract<39:32>(v3073)
  t369 = extract<31:24>(v3073)
  t370 = extract<23:16>(v3073)
  t371 = extract<15:8>(v3073)
  t372 = extract<63:56>(v3086)
  t373 = extract<55:48>(v3086)
  t374 = extract<47:40>(v3086)
  t375 = extract<39:32>(v3086)
  t376 = extract<31:24>(v3086)
  t377 = extract<23:16>(v3086)
  t378 = extract<15:8>(v3086)
  t379 = extract<63:56>(v3099)
  t380 = extract<55:48>(v3099)
  t381 = extract<47:40>(v3099)
  t382 = extract<39:32>(v3099)
  t383 = extract<31:24>(v3099)
  t384 = extract<23:16>(v3099)
  t385 = extract<15:8>(v3099)
  t386 = extract<63:56>(v3112)
  t387 = extract<55:48>(v3112)
  t388 = extract<47:40>(v3112)
  t389 = extract<39:32>(v3112)
  t390 = extract<31:24>(v3112)
  t391 = extract<23:16>(v3112)
  t392 = extract<15:8>(v3112)
  t393 = extract<63:56>(v3138)
  t394 = extract<55:48>(v3138)
  t395 = extract<47:40>(v3138)
  t396 = extract<39:32>(v3138)
  t397 = extract<31:24>(v3138)
  t398 = extract<23:16>(v3138)
  t399 = extract<15:8>(v3138)
  t400 = extract<63:56>(v3164)
  t401 = extract<55:48>(v3164)
  t402 = extract<47:40>(v3164)
  t403 = extract<39:32>(v3164)
  t404 = extract<31:24>(v3164)
  t405 = extract<23:16>(v3164)
  t406 = extract<15:8>(v3164)
  t407 = extract<63:56>(v3177)
  t408 = extract<55:48>(v3177)
  t409 = extract<47:40>(v3177)
  t410 = extract<39:32>(v3177)
  t411 = extract<31:24>(v3177)
  t412 = extract<23:16>(v3177)
  t413 = extract<15:8>(v3177)
  t414 = extract<63:56>(v3190)
  t415 = extract<55:48>(v3190)
  t416 = extract<47:40>(v3190)
  t417 = extract<39:32>(v3190)
  t418 = extract<31:24>(v3190)
  t419 = extract<23:16>(v3190)
  t420 = extract<15:8>(v3190)
  t421 = extract<63:56>(v3432)
  t422 = extract<55:48>(v3432)
  t423 = extract<47:40>(v3432)
  t424 = extract<39:32>(v3432)
  t425 = extract<31:24>(v3432)
  t426 = extract<23:16>(v3432)
  t427 = extract<15:8>(v3432)
  t428 = (v3492 - v3459)
  t429 = ((0x419ec0c8 + extract<31:0>(v3508)) + zext<?>(v3517))
  t430 = extract<63:56>(v3289)
  t431 = extract<55:48>(v3289)
  t432 = extract<47:40>(v3289)
  t433 = extract<39:32>(v3289)
  t434 = extract<31:24>(v2808)
  t435 = extract<23:16>(v2808)
  t436 = extract<15:8>(v2808)
  t437 = (v3714 - v3459)
  t438 = ((0x419ec0c8 + extract<31:0>(v3508)) + zext<?>(v3730))
  t439 = (0xf51f6b0b * extract<31:0>(v3073))
  t440 = (v3798 * 0xc73adfa3)
  t441 = (0x74540a2a + v3803)
  t442 = (v3808 + 0x866e2b8b)
  t443 = (v3817 >> 0x1d)
  t444 = extract<31:0>((v3668 + (v3818 * 0x8)))
  t445 = (v3836 + v3828)
  t446 = extract<63:56>(v3851)
  t447 = extract<55:48>(v3851)
  t448 = extract<47:40>(v3851)
  t449 = extract<39:32>(v3851)
  t450 = extract<31:24>(v3850)
  t451 = extract<23:16>(v3850)
  t452 = extract<15:8>(v3850)
  t453 = (v3850 & 0xf88b1190)
  t454 = (v3868 + v3868)
  t455 = (v3839 - v3876)
  t456 = (v3817 >> 0xf)
  t457 = (v3909 & 0x3e22)
  t458 = (v3839 & 0x7ffff)
  t459 = (v3887 & 0x7ffff)
  t460 = (v3817 >> 0x10)
  t461 = (v3934 - v3942)
  t462 = (v3934 - 0x31190)
  t463 = (extract<31:0>(v4004) - extract<31:0>(v3988))
  t464 = (v4012 << 0x13)
  t465 = (v4021 | v3942)
  t466 = extract<63:56>(v4334)
  t467 = extract<55:48>(v4334)
  t468 = extract<47:40>(v4334)
  t469 = extract<39:32>(v4334)
  t470 = extract<31:24>(v4334)
  t471 = extract<23:16>(v4334)
  t472 = extract<15:8>(v4334)
  t473 = extract<63:56>(v4238)
  t474 = extract<55:48>(v4238)
  t475 = extract<47:40>(v4238)
  t476 = extract<39:32>(v4238)
  t477 = extract<31:24>(v4238)
  t478 = extract<23:16>(v4238)
  t479 = extract<15:8>(v4238)
  t480 = (v4518 - v4525)
  t481 = (extract<31:0>(v4537) & extract<31:0>(v4454))
  t482 = extract<63:56>(v4540)
  t483 = extract<55:48>(v4540)
  t484 = extract<47:40>(v4540)
  t485 = extract<39:32>(v4540)
  t486 = extract<31:24>(v4539)
  t487 = extract<23:16>(v4539)
  t488 = extract<15:8>(v4539)
  t489 = extract<31:24>(v4029)
  t490 = extract<23:16>(v4029)
  t491 = extract<15:8>(v4029)
  t492 = extract<63:56>(v5533)
  t493 = extract<55:48>(v5533)
  t494 = extract<47:40>(v5533)
  t495 = extract<39:32>(v5533)
  t496 = extract<31:24>(v5533)
  t497 = extract<23:16>(v5533)
  t498 = extract<15:8>(v5533)
  t499 = ((v5908 == 0) ? 0x1 : 0x0)
  t500 = (extract<31:0>(v5912) | v2808)
  t501 = extract<63:56>(v6346)
  t502 = extract<55:48>(v6346)
  t503 = extract<47:40>(v6346)
  t504 = extract<39:32>(v6346)
  t505 = extract<31:24>(v6346)
  t506 = extract<23:16>(v6346)
  t507 = extract<15:8>(v6346)
  t508 = extract<31:0>(v6458)
  t509 = (v6460 & 0x22726a)
  t510 = (v6463 + v6463)
  t511 = extract<31:0>((v5593 + v6456))
  t512 = (v6480 & 0xffffff)
  t513 = -(v6471)
  t514 = extract<31:0>((v5593 + v6494))
  t515 = (v6502 + 0x22726a)
  t516 = (v6505 & 0xffffff)
  t517 = (extract<31:0>(v6533) & 0x6ea0a0)
  t518 = (v6485 - 0x22726a)
  t519 = (v6514 - v6485)
  t520 = (extract<31:0>(v6524) + extract<31:0>(v6563))
  t521 = extract<31:0>((v6583 + v6591))
  t522 = (v6593 - v6540)
  t523 = (v6598 - extract<31:0>(v6580))
  t524 = (v6593 & 0xffffff)
  t525 = (v6607 & 0xffffff)
  t526 = (extract<31:0>(v6657) & 0x1f016)
  t527 = (v6632 - 0x375050)
  t528 = (v6582 & 0xffffff)
  t529 = (extract<31:0>(v6703) & extract<31:0>(v6563))
  t530 = (v6705 | extract<31:0>(v6687))
  t531 = (v6640 - v6632)
  t532 = (v6540 | extract<31:0>(v6580))
  t533 = -(v6755)
  t534 = (v6763 & 0xffffff)
  t535 = (extract<31:0>(v6786) & extract<31:0>(v6580))
  t536 = (v6788 | extract<31:0>(v6736))
  t537 = (v6796 | v6664)
  t538 = (v6713 + extract<31:0>(v6650))
  t539 = (v6812 - v6804)
  t540 = (v6821 + 0xfffff80b)
  t541 = extract<63:56>(v7098)
  t542 = extract<55:48>(v7098)
  t543 = extract<47:40>(v7098)
  t544 = extract<39:32>(v7098)
  t545 = extract<31:24>(v7098)
  t546 = extract<23:16>(v7098)
  t547 = extract<15:8>(v7098)
  t548 = (0xd9 & (((extract<7:0>(v2808) ^ 0x1) & ((v5908 == 0) ? 0x1 : 0x0)) | 0x1))
  t549 = zext<?>(v7693)
  t550 = extract<63:56>(v7708)
  t551 = extract<55:48>(v7708)
  t552 = extract<47:40>(v7708)
  t553 = extract<39:32>(v7708)
  t554 = extract<31:24>(v7708)
  t555 = extract<23:16>(v7708)
  t556 = extract<15:8>(v7708)
  t557 = (0x419ec0c | extract<31:0>(v7808))
  t558 = (v7801 - v7794)
  t559 = ((0x419ec0c + extract<31:0>(v7808)) + zext<?>(v7834))
  t560 = (v7801 - v7849)
  t561 = (v7840 - (v7824 + zext<?>(v7858)))
  t562 = extract<63:56>(v7908)
  t563 = extract<55:48>(v7908)
  t564 = extract<47:40>(v7908)
  t565 = extract<39:32>(v7908)
  t566 = extract<31:24>(v7908)
  t567 = extract<23:16>(v7908)
  t568 = extract<15:8>(v7908)
  t569 = extract<63:56>(v8648)
  t570 = extract<55:48>(v8648)
  t571 = extract<47:40>(v8648)
  t572 = extract<39:32>(v8648)
  t573 = extract<31:24>(v8648)
  t574 = extract<23:16>(v8648)
  t575 = extract<15:8>(v8648)
  t576 = extract<63:56>(v8656)
  t577 = extract<55:48>(v8656)
  t578 = extract<47:40>(v8656)
  t579 = extract<39:32>(v8656)
  t580 = extract<31:24>(v8656)
  t581 = extract<23:16>(v8656)
  t582 = extract<15:8>(v8656)
  t583 = extract<63:56>(v8688)
  t584 = extract<55:48>(v8688)
  t585 = extract<47:40>(v8688)
  t586 = extract<39:32>(v8688)
  t587 = extract<31:24>(v8688)
  t588 = extract<23:16>(v8688)
  t589 = extract<15:8>(v8688)
  t590 = extract<63:56>(v8686)
  t591 = extract<55:48>(v8686)
  t592 = extract<47:40>(v8686)
  t593 = extract<39:32>(v8686)
  t594 = extract<31:24>(v8686)
  t595 = extract<23:16>(v8686)
  t596 = extract<15:8>(v8686)
  t597 = extract<7:0>(v8868)
  t598 = (0x2 * extract<7:0>(v8868))
  t599 = (0x3 * extract<7:0>(v8868))
  t600 = (0x4 * extract<7:0>(v8868))
  t601 = (0x5 * extract<7:0>(v8868))
  t602 = (0x6 * extract<7:0>(v8868))
  t603 = (0x7 * extract<7:0>(v8868))
  t604 = (0x8 * extract<7:0>(v8868))
  t605 = (0x9 * extract<7:0>(v8868))
  t606 = (0xa * extract<7:0>(v8868))
  t607 = (0xb * extract<7:0>(v8868))
  t608 = (0xc * extract<7:0>(v8868))
  t609 = (0xd * extract<7:0>(v8868))
  t610 = (0xe * extract<7:0>(v8868))
  t611 = (0xf * extract<7:0>(v8868))
  t612 = (0x10 * extract<7:0>(v8868))
  t613 = (0x11 * extract<7:0>(v8868))
  t614 = (0x12 * extract<7:0>(v8868))
  t615 = (0x13 * extract<7:0>(v8868))
  t616 = (0x14 * extract<7:0>(v8868))
  t617 = (0x15 * extract<7:0>(v8868))
  t618 = (0x16 * extract<7:0>(v8868))
  t619 = (0x17 * extract<7:0>(v8868))
  t620 = (0x18 * extract<7:0>(v8868))
  t621 = (0x19 * extract<7:0>(v8868))
  t622 = (0x1a * extract<7:0>(v8868))
  t623 = (0x1b * extract<7:0>(v8868))
  t624 = (0x1c * extract<7:0>(v8868))
  t625 = (0x1d * extract<7:0>(v8868))
  t626 = (0x1e * extract<7:0>(v8868))
  t627 = (0x1f * extract<7:0>(v8868))
  t628 = (0x20 * extract<7:0>(v8868))
  t629 = (0x21 * extract<7:0>(v8868))
  t630 = (0x22 * extract<7:0>(v8868))
  t631 = (0x23 * extract<7:0>(v8868))
  t632 = (0x24 * extract<7:0>(v8868))
  t633 = (0x25 * extract<7:0>(v8868))
  t634 = (0x26 * extract<7:0>(v8868))
  t635 = (0x27 * extract<7:0>(v8868))
  t636 = (0x28 * extract<7:0>(v8868))
  t637 = (0x29 * extract<7:0>(v8868))
  t638 = (0x2a * extract<7:0>(v8868))
  t639 = (0x2b * extract<7:0>(v8868))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428b7e63: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141586490: mov rbp, rsp
    rbp = v2770;

    // 0x14158649a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415864a2: mov r8d, dword ptr [r12 + 0x120]
    r8 = t1;

    // 0x1415864aa: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1415864bf: shr r8d, 0x1f
    r8 = t2;

    // 0x1415864e5: imul rsi, r8
    rsi = t3;

    // 0x1415864e9: mov r10, r8
    r10 = v2809;

    // 0x141586513: mov r13, rdi
    r13 = v2908;

    // 0x14158653c: mov rdi, r11
    rdi = v2948;

    // 0x141586549: sub rdx, rsi
    rdx = t4;

    // 0x141586550: imul rdx, r8
    rdx = v2979;

    // 0x141586557: add rax, rsi
    rax = t5;

    // 0x14158655a: add rax, rdx
    rax = t6;

    // 0x14158657e: mov rsi, rdx
    rsi = v3039;

    // 0x141586588: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141586593: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14158659c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1415865a5: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1415865b1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1415865bd: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1415865cc: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1415865db: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1415865e7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1415865f6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141586605: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141586614: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x141586641: mov rdx, rax
    rdx = v3229;

    // 0x141586654: mov rsi, rdi
    rsi = v3125;

    // 0x14158666a: imul r9, r10
    r9 = t7;

    // 0x14158666e: mov r8, r10
    r8 = v2870;

    // 0x141586671: add rdx, r9
    rdx = t8;

    // 0x141586693: mov r13, qword ptr [rbp - 0x50]
    r13 = v2792;

    // 0x14158669f: mov rdi, r11
    rdi = v2948;

    // 0x1415866a8: sub r10, rdx
    r10 = v3343;

    // 0x1415866b8: add rdx, rdi
    rdx = v3333;

    // 0x1415866bf: mov r11, qword ptr [r11 + rdx]
    r11 = v3047;

    // 0x1415866ee: add r15, rdx
    r15 = t9;

    // 0x141586702: imul r15, rbx
    r15 = t10;

    // 0x141586710: and r10, r15
    r10 = t11;

    // 0x14158671e: lea r12, [r11 + r15]
    r12 = t12;

    // 0x14158672c: and r12, rbx
    r12 = t13;

    // 0x141586733: mov rdi, r15
    rdi = v3453;

    // 0x141586736: shr rdi, 0x21
    rdi = t14;

    // 0x14158673d: adc r11d, edi
    r11 = t15;

    // 0x141586740: shl r11, 0x21
    r11 = t16;

    // 0x14158674b: sub r12, rdx
    r12 = t17;

    // 0x14158674e: add r12, r11
    r12 = t18;

    // 0x14158677e: imul r13, r8
    r13 = t19;

    // 0x141586789: add rsi, r13
    rsi = t20;

    // 0x1415867a1: sub rax, rsi
    rax = v3634;

    // 0x1415867b9: add rsi, rdx
    rsi = v3539;

    // 0x1415867c4: mov rsi, qword ptr [r9 + rsi]
    rsi = v3047;

    // 0x1415867cf: add r15, rsi
    r15 = t21;

    // 0x1415867d2: and r15, rbx
    r15 = t22;

    // 0x1415867dc: adc esi, edi
    rsi = t23;

    // 0x1415867de: shl rsi, 0x21
    rsi = t24;

    // 0x1415867e2: sub r15, rdx
    r15 = t25;

    // 0x1415867e5: add r15, rsi
    r15 = t26;

    // 0x1415867e8: mov rdx, r15
    rdx = v3760;

    // 0x1415867f5: mov r12, rcx
    r12 = v2797;

    // 0x141586804: imul ebx, dword ptr [rbp - 0x48]
    rbx = t27;

    // 0x141586808: imul r9d, ebx, 0xc73adfa3
    r9 = t28;

    // 0x14158680f: add esi, r9d
    rsi = t29;

    // 0x141586812: add esi, 0x866e2b8b
    rsi = t30;

    // 0x141586818: mov r9d, esi
    r9 = t30;

    // 0x14158681b: shr r9d, 0x1d
    r9 = t31;

    // 0x14158681f: lea ebx, [rax + rsi*8]
    rbx = t32;

    // 0x141586822: add ebx, r9d
    rbx = t33;

    // 0x141586825: mov ecx, esi
    rcx = t30;

    // 0x141586827: rol ecx, 3
    rcx = t34;

    // 0x141586831: mov r10d, ecx
    r10 = t34;

    // 0x141586834: and r10d, eax
    r10 = t35;

    // 0x141586837: add r10d, r10d
    r10 = t36;

    // 0x14158683a: mov r9d, ebx
    r9 = t33;

    // 0x14158683d: sub ebx, r10d
    rbx = t37;

    // 0x141586849: mov r15d, esi
    r15 = t30;

    // 0x14158684c: shr esi, 0xf
    rsi = t38;

    // 0x14158684f: and esi, eax
    rsi = t39;

    // 0x141586859: and r9d, eax
    r9 = t40;

    // 0x14158685c: and ebx, eax
    rbx = t41;

    // 0x14158686a: shr r15d, 0x10
    r15 = t42;

    // 0x141586871: adc si, 0
    rsi = t43;

    // 0x141586878: adc r15w, r11w
    r15 = t44;

    // 0x14158687c: sub r15d, esi
    r15 = t45;

    // 0x14158687f: shl r15d, 0x13
    r15 = t46;

    // 0x141586883: or r15d, ebx
    r15 = t47;

    // 0x1415868ba: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x1415868ce: imul rsi, r8
    rsi = t48;

    // 0x1415868dc: add rax, rsi
    rax = t49;

    // 0x1415868ec: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2952;

    // 0x1415868fb: add rdi, rdx
    rdi = v4039;

    // 0x141586901: add rax, r10
    rax = t50;

    // 0x14158690b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3318;

    // 0x141586939: imul rcx, qword ptr [rbp - 0x98]
    rcx = t51;

    // 0x14158694b: mov r11, rcx
    r11 = v4230;

    // 0x14158694e: mov r14, rcx
    r14 = v4230;

    // 0x141586951: xor r11, r10
    r11 = t52;

    // 0x141586954: imul r11, r10
    r11 = t53;

    // 0x141586958: mov rcx, r11
    rcx = v4247;

    // 0x14158695b: shr rcx, 0x3c
    rcx = t54;

    // 0x14158695f: mov r8, r11
    r8 = v4247;

    // 0x141586962: shr r8, 0x20
    r8 = t55;

    // 0x141586966: shr r8, cl
    r8 = t56;

    // 0x141586973: mov r13, r14
    r13 = v4238;

    // 0x141586976: xor r13, r12
    r13 = t57;

    // 0x141586979: imul r13, r12
    r13 = t58;

    // 0x14158697d: mov rcx, r13
    rcx = v4287;

    // 0x141586980: shr rcx, 0x3c
    rcx = t59;

    // 0x141586984: mov rdx, r13
    rdx = v4287;

    // 0x141586987: shr rdx, 0x20
    rdx = t60;

    // 0x14158698b: shr rdx, cl
    rdx = t61;

    // 0x14158698e: xor r8, r11
    r8 = t62;

    // 0x141586991: imul r8, r10
    r8 = t63;

    // 0x141586995: xor rdx, r13
    rdx = t64;

    // 0x141586998: imul rdx, r12
    rdx = t65;

    // 0x14158699c: xor r8, rdx
    r8 = t66;

    // 0x1415869a9: xor r10, r8
    r10 = t67;

    // 0x1415869b6: mov r13, r14
    r13 = v4238;

    // 0x1415869b9: mov r11, r14
    r11 = v4238;

    // 0x1415869bc: xor r11, r8
    r11 = t68;

    // 0x1415869bf: imul r11, r8
    r11 = t69;

    // 0x1415869c3: mov rcx, r11
    rcx = v4367;

    // 0x1415869c6: shr rcx, 0x3c
    rcx = t70;

    // 0x1415869ca: mov r12, r11
    r12 = v4367;

    // 0x1415869cd: shr r12, 0x20
    r12 = t71;

    // 0x1415869d1: shr r12, cl
    r12 = t72;

    // 0x1415869d4: xor r12, r11
    r12 = t73;

    // 0x1415869d7: imul r12, r8
    r12 = t74;

    // 0x1415869db: xor r12, rdx
    r12 = t75;

    // 0x1415869ec: xor rcx, r12
    rcx = t76;

    // 0x1415869ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v2908;

    // 0x1415869fa: or rcx, r10
    rcx = t77;

    // 0x1415869fd: sete r8b
    r8 = t78;

    // 0x141586a0b: mov r11, r14
    r11 = v4238;

    // 0x141586a15: xor r11, r10
    r11 = t79;

    // 0x141586a18: imul r11, r10
    r11 = t80;

    // 0x141586a1c: mov rcx, r11
    rcx = v4478;

    // 0x141586a1f: shr rcx, 0x3c
    rcx = t81;

    // 0x141586a23: mov r12, r11
    r12 = v4478;

    // 0x141586a26: shr r12, 0x20
    r12 = t82;

    // 0x141586a2a: shr r12, cl
    r12 = t83;

    // 0x141586a2d: xor r12, r11
    r12 = t84;

    // 0x141586a30: imul r12, r10
    r12 = t85;

    // 0x141586a34: xor r12, rdx
    r12 = t86;

    // 0x141586a49: sete cl
    rcx = t87;

    // 0x141586a4c: and ecx, r8d
    rcx = t88;

    // 0x141586a57: sub rsi, qword ptr [rbp - 0x10]
    rsi = v4558;

    // 0x141586a5b: imul rbx, rcx
    rbx = t89;

    // 0x141586a5f: sub rsi, rax
    rsi = v4566;

    // 0x141586a62: add rsi, rbx
    rsi = t90;

    // 0x141586a69: add rdi, rax
    rdi = v4594;

    // 0x141586a6c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2889;

    // 0x141586a74: add rdi, rsi
    rdi = v4602;

    // 0x141586a88: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3781;

    // 0x141586abd: mov r8, qword ptr [rbp - 0x90]
    r8 = v3125;

    // 0x141586aca: sub rcx, rsi
    rcx = v4696;

    // 0x141586add: add rax, rsi
    rax = v4722;

    // 0x141586af1: add rcx, rdi
    rcx = v4740;

    // 0x141586b05: mov rax, qword ptr [rbp - 0x68]
    rax = v3151;

    // 0x141586b09: mov r8, rax
    r8 = v4773;

    // 0x141586b0c: xor r8, rdi
    r8 = v4771;

    // 0x141586b13: mov rcx, r8
    rcx = v4784;

    // 0x141586b1a: mov rsi, r8
    rsi = v4784;

    // 0x141586b2e: mov r11, rax
    r11 = v4773;

    // 0x141586b31: mov rdx, rax
    rdx = v4773;

    // 0x141586b34: xor r11, r10
    r11 = v4813;

    // 0x141586b3b: mov rcx, r11
    rcx = v4826;

    // 0x141586b42: mov rax, r11
    rax = v4826;

    // 0x141586b74: mov rdi, rdx
    rdi = v4817;

    // 0x141586b77: xor rdi, rsi
    rdi = v4894;

    // 0x141586b7e: mov rcx, rdi
    rcx = v4905;

    // 0x141586b85: mov r8, rdi
    r8 = v4905;

    // 0x141586bb0: mov r8, rdx
    r8 = v4817;

    // 0x141586bb3: xor r8, rsi
    r8 = v4961;

    // 0x141586bba: mov rcx, r8
    rcx = v4972;

    // 0x141586bc1: mov r10, r8
    r10 = v4972;

    // 0x141586bc8: shr r10, cl
    r10 = v4987;

    // 0x141586bf5: mov r8, rdx
    r8 = v4817;

    // 0x141586bf8: xor r8, rdi
    r8 = v5044;

    // 0x141586bff: mov rcx, r8
    rcx = v5055;

    // 0x141586c06: mov r10, r8
    r10 = v5055;

    // 0x141586c17: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3950;

    // 0x141586c3b: mov r10, rcx
    r10 = v5130;

    // 0x141586c48: mov r8, qword ptr [rbp - 0x80]
    r8 = v3086;

    // 0x141586c4c: mov rdx, r8
    rdx = v5136;

    // 0x141586c4f: xor rdx, rax
    rdx = t91;

    // 0x141586c52: imul rdx, rax
    rdx = t92;

    // 0x141586c56: mov rcx, rdx
    rcx = v5147;

    // 0x141586c59: shr rcx, 0x3c
    rcx = t93;

    // 0x141586c5d: mov rdi, rdx
    rdi = v5147;

    // 0x141586c60: shr rdi, 0x20
    rdi = t94;

    // 0x141586c64: shr rdi, cl
    rdi = t95;

    // 0x141586c6a: mov r11, r10
    r11 = v5176;

    // 0x141586c71: xor rdi, rdx
    rdi = t96;

    // 0x141586c74: imul rdi, rax
    rdi = t97;

    // 0x141586c82: mov rsi, r8
    rsi = v5136;

    // 0x141586c85: mov r10, r8
    r10 = v5136;

    // 0x141586c88: xor rsi, rdx
    rsi = t98;

    // 0x141586c8b: imul rsi, rdx
    rsi = t99;

    // 0x141586c8f: mov rcx, rsi
    rcx = v5220;

    // 0x141586c92: shr rcx, 0x3c
    rcx = t100;

    // 0x141586c96: mov rax, rsi
    rax = v5220;

    // 0x141586c99: shr rax, 0x20
    rax = t101;

    // 0x141586c9d: shr rax, cl
    rax = t102;

    // 0x141586ca0: xor rax, rsi
    rax = t103;

    // 0x141586ca3: imul rax, rdx
    rax = t104;

    // 0x141586ca7: xor rdi, rax
    rdi = t105;

    // 0x141586cb4: xor rdx, rdi
    rdx = t106;

    // 0x141586cc1: xor r8, rdi
    r8 = t107;

    // 0x141586cc4: imul r8, rdi
    r8 = t108;

    // 0x141586cc8: mov rcx, r8
    rcx = v5285;

    // 0x141586ccb: shr rcx, 0x3c
    rcx = t109;

    // 0x141586ccf: mov rsi, r8
    rsi = v5285;

    // 0x141586cd2: shr rsi, 0x20
    rsi = t110;

    // 0x141586cd6: shr rsi, cl
    rsi = t111;

    // 0x141586cd9: xor rsi, r8
    rsi = t112;

    // 0x141586cdc: imul rsi, rdi
    rsi = t113;

    // 0x141586ce0: xor rsi, rax
    rsi = t114;

    // 0x141586ced: mov r8, r10
    r8 = v5211;

    // 0x141586cf0: mov r15, r10
    r15 = v5211;

    // 0x141586cf3: xor r8, rdi
    r8 = t115;

    // 0x141586cf6: imul r8, rdi
    r8 = t116;

    // 0x141586cfa: mov rcx, r8
    rcx = v5345;

    // 0x141586cfd: shr rcx, 0x3c
    rcx = t117;

    // 0x141586d01: mov r10, r8
    r10 = v5345;

    // 0x141586d04: shr r10, 0x20
    r10 = t118;

    // 0x141586d08: shr r10, cl
    r10 = t119;

    // 0x141586d15: xor rcx, rsi
    rcx = t120;

    // 0x141586d18: or rcx, rdx
    rcx = t121;

    // 0x141586d1b: xor r10, r8
    r10 = t122;

    // 0x141586d1e: imul r10, rdi
    r10 = t123;

    // 0x141586d22: xor r10, rax
    r10 = t124;

    // 0x141586d2f: xor rsi, r10
    rsi = t125;

    // 0x141586d39: mov r9, qword ptr [rbp - 0x40]
    r9 = v4063;

    // 0x141586d4a: sub rdx, r14
    rdx = v5432;

    // 0x141586d53: or rsi, rcx
    rsi = t126;

    // 0x141586d56: sete dil
    rdi = t127;

    // 0x141586d5a: mov r8, rdi
    r8 = v5460;

    // 0x141586d67: mov rdi, r15
    rdi = v5336;

    // 0x141586d6a: xor rdi, rsi
    rdi = t128;

    // 0x141586d6d: imul rdi, rsi
    rdi = t129;

    // 0x141586d71: mov rcx, rdi
    rcx = v5475;

    // 0x141586d74: shr rcx, 0x3c
    rcx = t130;

    // 0x141586d78: mov r10, rdi
    r10 = v5475;

    // 0x141586d7b: shr r10, 0x20
    r10 = t131;

    // 0x141586d7f: shr r10, cl
    r10 = t132;

    // 0x141586d89: xor r10, rdi
    r10 = t133;

    // 0x141586d8c: imul r10, rsi
    r10 = t134;

    // 0x141586d90: xor r10, rax
    r10 = t135;

    // 0x141586d9a: add rdx, r14
    rdx = v5417;

    // 0x141586d9d: mov rax, r10
    rax = v5533;

    // 0x141586da0: sub rax, rdx
    rax = v5559;

    // 0x141586dad: add r15, rax
    r15 = t136;

    // 0x141586db4: add r15, rdx
    r15 = v5551;

    // 0x141586dc1: mov r10, qword ptr [rbp - 0x60]
    r10 = v3112;

    // 0x141586dc5: mov rsi, r10
    rsi = v5593;

    // 0x141586dc8: xor rsi, rdx
    rsi = t137;

    // 0x141586dcb: imul rsi, rdx
    rsi = t138;

    // 0x141586dcf: mov rcx, rsi
    rcx = v5604;

    // 0x141586dd2: shr rcx, 0x3c
    rcx = t139;

    // 0x141586dd6: mov rax, rsi
    rax = v5604;

    // 0x141586dd9: shr rax, 0x20
    rax = t140;

    // 0x141586ddd: shr rax, cl
    rax = t141;

    // 0x141586de0: xor rax, rsi
    rax = t142;

    // 0x141586ded: mov r8, r10
    r8 = v5593;

    // 0x141586df0: xor r8, rdi
    r8 = t143;

    // 0x141586df3: imul r8, rdi
    r8 = t144;

    // 0x141586df7: mov rcx, r8
    rcx = v5651;

    // 0x141586dfa: shr rcx, 0x3c
    rcx = t145;

    // 0x141586dfe: mov rsi, r8
    rsi = v5651;

    // 0x141586e01: shr rsi, 0x20
    rsi = t146;

    // 0x141586e05: shr rsi, cl
    rsi = t147;

    // 0x141586e08: imul rax, rdx
    rax = t148;

    // 0x141586e0c: xor rsi, r8
    rsi = t149;

    // 0x141586e0f: imul rsi, rdi
    rsi = t150;

    // 0x141586e13: xor rsi, rax
    rsi = t151;

    // 0x141586e20: mov rdi, r10
    rdi = v5593;

    // 0x141586e23: xor rdi, rdx
    rdi = t152;

    // 0x141586e26: imul rdi, rdx
    rdi = t153;

    // 0x141586e2a: mov rcx, rdi
    rcx = v5713;

    // 0x141586e2d: shr rcx, 0x3c
    rcx = t154;

    // 0x141586e31: mov r8, rdi
    r8 = v5713;

    // 0x141586e34: shr r8, 0x20
    r8 = t155;

    // 0x141586e38: shr r8, cl
    r8 = t156;

    // 0x141586e45: xor rcx, rsi
    rcx = t157;

    // 0x141586e48: xor r8, rdi
    r8 = t158;

    // 0x141586e4b: imul r8, rdx
    r8 = t159;

    // 0x141586e4f: xor r8, rax
    r8 = t160;

    // 0x141586e5c: xor rdx, r8
    rdx = t161;

    // 0x141586e5f: or rdx, rcx
    rdx = t162;

    // 0x141586e6c: mov rdi, r10
    rdi = v5593;

    // 0x141586e6f: xor rdi, rsi
    rdi = t163;

    // 0x141586e72: imul rdi, rsi
    rdi = t164;

    // 0x141586e76: mov rcx, rdi
    rcx = v5796;

    // 0x141586e79: shr rcx, 0x3c
    rcx = t165;

    // 0x141586e7d: mov r8, rdi
    r8 = v5796;

    // 0x141586e80: shr r8, 0x20
    r8 = t166;

    // 0x141586e84: shr r8, cl
    r8 = t167;

    // 0x141586e87: xor r8, rdi
    r8 = t168;

    // 0x141586e8a: imul r8, rsi
    r8 = t169;

    // 0x141586e8e: xor r8, rax
    r8 = t170;

    // 0x141586e9b: xor rcx, r8
    rcx = t171;

    // 0x141586e9e: mov rax, rbx
    rax = v4637;

    // 0x141586ea7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2908;

    // 0x141586eb9: sub rax, r15
    rax = v5876;

    // 0x141586ec7: or rcx, rdx
    rcx = t172;

    // 0x141586ecf: sete cl
    rcx = t173;

    // 0x141586ed6: or ecx, dword ptr [rbp - 0x88]
    rcx = t174;

    // 0x141586ede: mov rbx, rcx
    rbx = v5926;

    // 0x141586eef: mov r9, qword ptr [rbp - 0x78]
    r9 = v3381;

    // 0x141586ef3: mov rdx, r9
    rdx = v5948;

    // 0x141586efd: mov rcx, rdx
    rcx = v5959;

    // 0x141586f04: mov rsi, rdx
    rsi = v5959;

    // 0x141586f1b: mov r11, r9
    r11 = v5948;

    // 0x141586f25: mov rcx, r11
    rcx = v6006;

    // 0x141586f2c: mov rdx, r11
    rdx = v6006;

    // 0x141586f4e: mov r8, r9
    r8 = v5948;

    // 0x141586f58: mov rcx, r8
    rcx = v6068;

    // 0x141586f5f: mov r11, r8
    r11 = v6068;

    // 0x141586f9a: mov r8, r9
    r8 = v5948;

    // 0x141586fa4: mov rcx, r8
    rcx = v6151;

    // 0x141586fab: mov r11, r8
    r11 = v6151;

    // 0x141586fda: sub rdx, rdi
    rdx = v6209;

    // 0x141586feb: add rdi, rdx
    rdi = v6219;

    // 0x141586ff8: sub rsi, rdi
    rsi = v6247;

    // 0x141586ffb: mov r9, qword ptr [rbp - 0x20]
    r9 = v2889;

    // 0x141587010: xor r13, rdi
    r13 = t175;

    // 0x141587013: imul r13, rdi
    r13 = t176;

    // 0x141587017: mov rcx, r13
    rcx = v6286;

    // 0x14158701a: shr rcx, 0x3c
    rcx = t177;

    // 0x14158701e: mov rbx, r13
    rbx = v6286;

    // 0x141587021: shr rbx, 0x20
    rbx = t178;

    // 0x141587025: shr rbx, cl
    rbx = t179;

    // 0x141587028: mov r14, qword ptr [rbp - 0x30]
    r14 = v4540;

    // 0x141587033: xor rbx, r13
    rbx = t180;

    // 0x141587036: imul rbx, rdi
    rbx = t181;

    // 0x14158703a: xor rbx, qword ptr [rbp - 0x58]
    rbx = t182;

    // 0x141587046: mov rcx, rbx
    rcx = v6346;

    // 0x141587049: sub rcx, r15
    rcx = v6368;

    // 0x14158704c: sub rcx, rax
    rcx = v6370;

    // 0x14158704f: sub rcx, rdx
    rcx = v6378;

    // 0x141587052: sub rcx, rsi
    rcx = v6386;

    // 0x14158705f: add rdi, rcx
    rdi = t183;

    // 0x141587062: add r15, qword ptr [rbp - 0xa0]
    r15 = v3060;

    // 0x141587069: add r15, rax
    r15 = v6412;

    // 0x14158706c: add r15, rdx
    r15 = v6420;

    // 0x14158706f: add r15, rsi
    r15 = v6428;

    // 0x141587076: add r15, rdi
    r15 = v6436;

    // 0x14158707e: mov r9, r10
    r9 = v5593;

    // 0x141587081: mov ecx, r9d
    rcx = t184;

    // 0x141587084: and ecx, eax
    rcx = t185;

    // 0x141587086: add ecx, ecx
    rcx = t186;

    // 0x141587088: lea ebx, [r10 + rax]
    rbx = t187;

    // 0x141587092: and ebx, r11d
    rbx = t188;

    // 0x141587095: neg ecx
    rcx = t189;

    // 0x141587097: lea edi, [r10 + rcx]
    rdi = t190;

    // 0x14158709b: add edi, 0x22726a
    rdi = t191;

    // 0x1415870a1: and edi, r11d
    rdi = t192;

    // 0x1415870a4: mov rsi, r10
    rsi = v5593;

    // 0x1415870a7: shr rsi, 0x18
    rsi = t193;

    // 0x1415870ab: mov rcx, r10
    rcx = v5593;

    // 0x1415870ae: shr rcx, 0x17
    rcx = t194;

    // 0x1415870b2: and ecx, 0x6ea0a0
    rcx = t195;

    // 0x1415870bd: setb r14b
    r14 = t196;

    // 0x1415870c6: seta r10b
    r10 = t197;

    // 0x1415870ca: add esi, r14d
    rsi = t198;

    // 0x1415870d2: lea eax, [rsi + rbx]
    rax = t199;

    // 0x1415870d5: mov r13d, eax
    r13 = t199;

    // 0x1415870d8: sub eax, ecx
    rax = t200;

    // 0x1415870da: sub eax, r10d
    rax = t201;

    // 0x1415870dd: mov r8d, eax
    r8 = t201;

    // 0x1415870e0: shl rax, 0x18
    rax = t202;

    // 0x1415870e4: or rax, rdi
    rax = t203;

    // 0x1415870e7: and r13d, r11d
    r13 = t204;

    // 0x1415870ea: and r8d, r11d
    r8 = t205;

    // 0x1415870ed: mov rdi, r9
    rdi = v6458;

    // 0x1415870f0: shr rdi, 0x30
    rdi = t206;

    // 0x1415870f4: shr r9, 0x2f
    r9 = t207;

    // 0x1415870f8: and r9d, 0x1f016
    r9 = t208;

    // 0x141587104: setb dl
    rdx = t209;

    // 0x14158710f: sete bl
    rbx = t210;

    // 0x141587112: and ebx, r14d
    rbx = t211;

    // 0x141587115: or ebx, edx
    rbx = t212;

    // 0x14158711c: seta dl
    rdx = t213;

    // 0x141587129: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4616;

    // 0x141587130: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4752;

    // 0x14158713b: or ecx, r10d
    rcx = t214;

    // 0x14158713e: neg ecx
    rcx = t215;

    // 0x141587148: sete sil
    rsi = t216;

    // 0x14158714c: and esi, r10d
    rsi = t217;

    // 0x14158714f: or esi, edx
    rsi = t218;

    // 0x141587151: or esi, r9d
    rsi = t219;

    // 0x141587154: add ebx, edi
    rbx = t220;

    // 0x141587156: sub ebx, esi
    rbx = t221;

    // 0x141587158: add ebx, 0xfffff80b
    rbx = t222;

    // 0x14158715e: shl rbx, 0x30
    rbx = t223;

    // 0x14158716c: and rax, rcx
    rax = t224;

    // 0x14158716f: or rax, rbx
    rax = t225;

    // 0x141587172: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5504;

    // 0x141587176: or rcx, r12
    rcx = v5425;

    // 0x14158717d: or rcx, qword ptr [rbp - 0x28]
    rcx = v5176;

    // 0x141587185: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3073;

    // 0x141587189: sub rdi, rax
    rdi = t226;

    // 0x14158718c: mov rsi, rdi
    rsi = v6902;

    // 0x141587193: add rax, rsi
    rax = v6855;

    // 0x141587196: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3781;

    // 0x1415871a0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3381;

    // 0x1415871a4: shr rdx, cl
    rdx = v6941;

    // 0x1415871a7: sub rdx, rax
    rdx = t227;

    // 0x1415871af: add rsi, rdx
    rsi = v6958;

    // 0x1415871b2: sub rdi, rsi
    rdi = v6902;

    // 0x1415871bf: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t228;

    // 0x1415871c7: sub rcx, rax
    rcx = t229;

    // 0x1415871d9: sub rsi, rax
    rsi = t230;

    // 0x1415871dc: add rax, rdx
    rax = v6916;

    // 0x1415871df: sub rcx, rdx
    rcx = v6984;

    // 0x1415871e2: sub rsi, rdx
    rsi = v6998;

    // 0x1415871e5: mov rdx, rdi
    rdx = v6970;

    // 0x1415871ed: add rax, rdx
    rax = v7006;

    // 0x1415871f0: sub rcx, rdx
    rcx = v7014;

    // 0x1415871f3: sub rsi, rdx
    rsi = v7022;

    // 0x1415871f6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6259;

    // 0x1415871fe: add rax, rcx
    rax = v7036;

    // 0x141587201: sub rsi, rcx
    rsi = v7052;

    // 0x14158720e: add r8, rsi
    r8 = t231;

    // 0x141587211: mov r14, qword ptr [rbp - 0x30]
    r14 = v6317;

    // 0x141587219: add r8, rax
    r8 = v7066;

    // 0x14158721c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3151;

    // 0x141587220: mov rax, rcx
    rax = v7106;

    // 0x14158723f: mov rax, rcx
    rax = v7106;

    // 0x141587253: add rcx, rdx
    rcx = v7119;

    // 0x14158727c: mov r13, rcx
    r13 = v7140;

    // 0x141587289: mov rdx, rcx
    rdx = v7140;

    // 0x1415872c0: mov r11, rcx
    r11 = v7140;

    // 0x14158730d: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x14158733f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3086;

    // 0x141587343: sub rcx, rax
    rcx = t232;

    // 0x141587346: mov rdx, rcx
    rdx = v7519;

    // 0x14158734e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3164;

    // 0x141587355: sub rdi, rax
    rdi = t233;

    // 0x141587358: lea rsi, [rdx + rax]
    rsi = v7510;

    // 0x14158735c: sub rdi, rdx
    rdi = v7535;

    // 0x14158735f: mov rax, rcx
    rax = v7519;

    // 0x141587362: sub rax, rdx
    rax = v7553;

    // 0x14158736a: add rsi, rdi
    rsi = v7543;

    // 0x14158736d: sub rax, rdi
    rax = v7555;

    // 0x141587370: mov rcx, r10
    rcx = v7060;

    // 0x141587373: or rcx, r14
    rcx = v7092;

    // 0x141587376: mov rdx, rcx
    rdx = v7585;

    // 0x141587379: mov r15, qword ptr [rbp - 0x18]
    r15 = v5926;

    // 0x14158737d: or rdx, r15
    rdx = v7594;

    // 0x141587384: add rax, rsi
    rax = v7567;

    // 0x14158738b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3099;

    // 0x141587392: sub rax, qword ptr [rbp - 0x100]
    rax = t234;

    // 0x1415873a3: add rdi, rax
    rdi = t235;

    // 0x1415873a6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3289;

    // 0x1415873ad: xor sil, 1
    rsi = t236;

    // 0x1415873b1: and sil, byte ptr [rbp - 1]
    rsi = t237;

    // 0x1415873b5: mov r8b, byte ptr [rbp - 3]
    r8 = t238;

    // 0x1415873b9: mov al, byte ptr [rbp - 2]
    rax = t239;

    // 0x1415873bc: or al, r8b
    rax = t240;

    // 0x1415873bf: or sil, r8b
    rsi = t241;

    // 0x1415873c2: mov r9, rsi
    r9 = v7673;

    // 0x1415873cc: and r8b, r9b
    r8 = t242;

    // 0x1415873cf: movzx r8d, r8b
    r8 = t243;

    // 0x1415873d3: or r8, rcx
    r8 = v7695;

    // 0x1415873d6: imul r8, rdi
    r8 = t244;

    // 0x1415873da: add r8, qword ptr [rbp - 0x108]
    r8 = t245;

    // 0x1415873e5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x1415873fb: add rax, rdi
    rax = v7727;

    // 0x141587405: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3381;

    // 0x141587409: mov r10, rdi
    r10 = v7758;

    // 0x14158740c: mov r11, qword ptr [rbp - 0x120]
    r11 = v3177;

    // 0x141587413: or r10, r11
    r10 = t246;

    // 0x141587416: lea r8, [rdi + r11]
    r8 = t247;

    // 0x14158741a: mov r9, r8
    r9 = v7771;

    // 0x14158741d: sub r8, r10
    r8 = t248;

    // 0x141587423: mov rax, rdi
    rax = v7758;

    // 0x141587433: and r9, rbx
    r9 = t249;

    // 0x141587436: shr r11, 0x25
    r11 = t250;

    // 0x141587441: or r10d, r11d
    r10 = t251;

    // 0x141587447: adc edi, r11d
    rdi = t252;

    // 0x14158744a: and r8, rbx
    r8 = t253;

    // 0x141587450: sbb edi, r10d
    rdi = t254;

    // 0x141587453: shl rdi, 0x25
    rdi = t255;

    // 0x141587457: or rdi, r8
    rdi = t256;

    // 0x14158745a: or rsi, rdx
    rsi = v7783;

    // 0x14158745d: mov rax, qword ptr [rbp - 0x130]
    rax = v3138;

    // 0x141587464: sub rax, rdi
    rax = t257;

    // 0x141587467: imul rsi, rax
    rsi = v7896;

    // 0x14158746b: add rsi, rdi
    rsi = t258;

    // 0x14158747f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3151;

    // 0x14158748b: add rax, rdx
    rax = v7929;

    // 0x141587495: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5886;

    // 0x141587499: or r12, rbx
    r12 = v7958;

    // 0x14158749c: mov r9, r15
    r9 = v7594;

    // 0x14158749f: or r12, r15
    r12 = v7594;

    // 0x1415874a2: mov r11, qword ptr [rbp - 0x28]
    r11 = v5176;

    // 0x1415874a6: or r12, r11
    r12 = v7976;

    // 0x1415874a9: mov r15, qword ptr [rbp - 0x40]
    r15 = v5504;

    // 0x1415874ad: or r12, r15
    r12 = v7985;

    // 0x1415874b0: or r12, rcx
    r12 = v7585;

    // 0x1415874c5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3392;

    // 0x1415874cf: add r12, rax
    r12 = v8009;

    // 0x1415874d9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3190;

    // 0x1415874e0: sub rdi, rdx
    rdi = t259;

    // 0x1415874ed: lea rdx, [rdi + r8]
    rdx = t260;

    // 0x1415874f6: mov r10, qword ptr [rbp - 0x128]
    r10 = v3413;

    // 0x1415874fd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3693;

    // 0x141587507: sub rcx, rdx
    rcx = v8058;

    // 0x141587512: sub rdi, rsi
    rdi = v8038;

    // 0x141587515: add r8, rdi
    r8 = t261;

    // 0x14158751c: mov r12, r9
    r12 = v7967;

    // 0x14158751f: sub rdi, r8
    rdi = v8080;

    // 0x141587522: mov r9, r8
    r9 = v8096;

    // 0x141587525: mov r8, rdi
    r8 = v8102;

    // 0x141587532: add rdi, r8
    rdi = t262;

    // 0x141587535: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4238;

    // 0x14158753c: add r8, r10
    r8 = t263;

    // 0x14158753f: sub r8, rdx
    r8 = v8126;

    // 0x141587542: sub r8, rcx
    r8 = v8134;

    // 0x141587545: add rax, rsi
    rax = v8009;

    // 0x141587548: sub r8, r9
    r8 = v8142;

    // 0x14158754b: add rax, r9
    rax = v8150;

    // 0x14158754e: mov r10, qword ptr [rbp - 0x38]
    r10 = v6259;

    // 0x141587556: sub r8, rdi
    r8 = v8158;

    // 0x141587559: add rax, rdi
    rax = v8166;

    // 0x141587560: add rax, r8
    rax = v8188;

    // 0x141587582: add rdx, qword ptr [rbp - 0xd0]
    rdx = t264;

    // 0x14158759e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3125;

    // 0x1415875a5: add rdx, rcx
    rdx = v8256;

    // 0x1415875b5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3060;

    // 0x1415875c2: sub r8, rdi
    r8 = v8286;

    // 0x1415875d2: add r8, qword ptr [rbp - 0x58]
    r8 = t265;

    // 0x1415875da: mov r15, r10
    r15 = v8174;

    // 0x1415875dd: sub r8, r9
    r8 = v8312;

    // 0x1415875ea: add r10, r8
    r10 = t266;

    // 0x1415875ed: add rdi, rax
    rdi = v8221;

    // 0x1415875f0: add rdi, r9
    rdi = v8344;

    // 0x141587604: add rax, r10
    rax = v8362;

    // 0x14158761f: add rax, rsi
    rax = v8395;

    // 0x14158764f: add rdx, rsi
    rdx = v8438;

    // 0x141587657: sub rsi, rdx
    rsi = v8434;

    // 0x141587664: add rdi, rsi
    rdi = v8460;

    // 0x14158766b: sub rsi, rdi
    rsi = v8452;

    // 0x141587678: add r8, rsi
    r8 = v8482;

    // 0x14158767f: sub rsi, r8
    rsi = v8474;

    // 0x14158768c: add r9, rsi
    r9 = v8504;

    // 0x141587693: sub rsi, r9
    rsi = v8496;

    // 0x141587696: mov r10, r9
    r10 = v8514;

    // 0x1415876a3: add r9, rsi
    r9 = v8528;

    // 0x1415876aa: add rax, rcx
    rax = v8256;

    // 0x1415876ad: add rax, rdx
    rax = v8542;

    // 0x1415876b0: add rax, rdi
    rax = v8550;

    // 0x1415876b3: add rax, r8
    rax = v8558;

    // 0x1415876b6: add rax, r10
    rax = v8566;

    // 0x1415876b9: add rax, r9
    rax = v8574;

    // 0x1415876cd: mov r12, r13
    r12 = v7446;

    // 0x1415876d7: pop rbp
    rbp = v2057;

    // 0x140470c49: mov rsp, r12
    rsp = v8608;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7098;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7607;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7708;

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
    r9 = v7908;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7939;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8017;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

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
    rdx = v8200;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025bf3: mov rsi, rdx
    rsi = v8692;

    // 0x140025bf6: mov rax, rcx
    rax = v8636;

    // 0x140025bf9: movabs rdx, 0x9b442d6b98245c3c
    rdx = 0x9b442d6b98245c3c;

    // 0x140025c03: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025c0d: mov r10, rcx
    r10 = v8636;

    // 0x140025c10: imul r10, r9
    r10 = t267;

    // 0x140025c14: mov rbx, r10
    rbx = v8780;

    // 0x140025c17: shr rbx, 0x20
    rbx = t268;

    // 0x140025c1b: mov rcx, r10
    rcx = v8780;

    // 0x140025c1e: shr rcx, 0x3c
    rcx = t269;

    // 0x140025c22: shr rbx, cl
    rbx = t270;

    // 0x140025c25: xor rbx, r10
    rbx = t271;

    // 0x140025c28: imul rbx, r9
    rbx = t272;

    // 0x140025c2c: xor rbx, rax
    rbx = t273;

    // 0x140025c32: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025c45: imul rcx, rbx
    rcx = t274;

    // 0x140025c53: xor rdi, rax
    rdi = t275;

    // 0x140025c56: xor rdi, rcx
    rdi = t276;

    // 0x140025c59: imul rbx, rdx
    rbx = t277;

    // 0x140025c64: sub rax, rbx
    rax = t278;

    // 0x140025c67: mov rcx, rdi
    rcx = v8855;

    // 0x140025c6a: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x1403e2888: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428b7e74: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428b7e85: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14158648f: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415864a2: mov r8d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t363;

    // 0x1415864bf: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t364;

    // 0x1415864cd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1415864d1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1415864f9: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x407107d41697f82a;

    // 0x14158650c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x89d9d75d185eafe0;

    // 0x141586516: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x141586524: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x89d9d75d185eafdf;

    // 0x14158652b: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141586542: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x14158656a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x14;
    *(uint8_t*)0x7fff001fed36 = 0x8f;
    *(uint8_t*)0x7fff001fed35 = 0xda;
    *(uint8_t*)0x7fff001fed34 = 0xf1;
    *(uint8_t*)0x7fff001fed33 = 0xce;
    *(uint8_t*)0x7fff001fed32 = 0x67;
    *(uint8_t*)0x7fff001fed31 = 0x58;
    *(uint64_t*)0x7fff001fed30 = v3019;

    // 0x141586581: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x83;
    *(uint8_t*)0x7fff001fed2e = 0x3d;
    *(uint8_t*)0x7fff001fed2d = 0x81;
    *(uint8_t*)0x7fff001fed2c = 0x90;
    *(uint8_t*)0x7fff001fed2b = 0xf8;
    *(uint8_t*)0x7fff001fed2a = 0x8b;
    *(uint8_t*)0x7fff001fed29 = 0x11;
    *(uint64_t*)0x7fff001fed28 = v3039;

    // 0x14158658c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x77;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0xc7;
    *(uint8_t*)0x7fff001fed93 = 0x41;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0xb;
    *(uint64_t*)0x7fff001fed90 = v3060;

    // 0x141586598: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t365;
    *(uint8_t*)0x7fff001fedee = t366;
    *(uint8_t*)0x7fff001feded = t367;
    *(uint8_t*)0x7fff001fedec = t368;
    *(uint8_t*)0x7fff001fedeb = t369;
    *(uint8_t*)0x7fff001fedea = t370;
    *(uint8_t*)0x7fff001fede9 = t371;
    *(uint64_t*)0x7fff001fede8 = v3073;

    // 0x1415865a1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v3086;

    // 0x1415865aa: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t379;
    *(uint8_t*)0x7fff001fed3e = t380;
    *(uint8_t*)0x7fff001fed3d = t381;
    *(uint8_t*)0x7fff001fed3c = t382;
    *(uint8_t*)0x7fff001fed3b = t383;
    *(uint8_t*)0x7fff001fed3a = t384;
    *(uint8_t*)0x7fff001fed39 = t385;
    *(uint64_t*)0x7fff001fed38 = v3099;

    // 0x1415865b9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t386;
    *(uint8_t*)0x7fff001fedd6 = t387;
    *(uint8_t*)0x7fff001fedd5 = t388;
    *(uint8_t*)0x7fff001fedd4 = t389;
    *(uint8_t*)0x7fff001fedd3 = t390;
    *(uint8_t*)0x7fff001fedd2 = t391;
    *(uint8_t*)0x7fff001fedd1 = t392;
    *(uint64_t*)0x7fff001fedd0 = v3112;

    // 0x1415865c5: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3125;

    // 0x1415865d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x1415865e3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3151;

    // 0x1415865ef: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t400;
    *(uint8_t*)0x7fff001fed4e = t401;
    *(uint8_t*)0x7fff001fed4d = t402;
    *(uint8_t*)0x7fff001fed4c = t403;
    *(uint8_t*)0x7fff001fed4b = t404;
    *(uint8_t*)0x7fff001fed4a = t405;
    *(uint8_t*)0x7fff001fed49 = t406;
    *(uint64_t*)0x7fff001fed48 = v3164;

    // 0x1415865fe: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t407;
    *(uint8_t*)0x7fff001fed16 = t408;
    *(uint8_t*)0x7fff001fed15 = t409;
    *(uint8_t*)0x7fff001fed14 = t410;
    *(uint8_t*)0x7fff001fed13 = t411;
    *(uint8_t*)0x7fff001fed12 = t412;
    *(uint8_t*)0x7fff001fed11 = t413;
    *(uint64_t*)0x7fff001fed10 = v3177;

    // 0x14158660d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t414;
    *(uint8_t*)0x7fff001fed9e = t415;
    *(uint8_t*)0x7fff001fed9d = t416;
    *(uint8_t*)0x7fff001fed9c = t417;
    *(uint8_t*)0x7fff001fed9b = t418;
    *(uint8_t*)0x7fff001fed9a = t419;
    *(uint8_t*)0x7fff001fed99 = t420;
    *(uint64_t*)0x7fff001fed98 = v3190;

    // 0x141586626: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed87 = 0x83;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x81;
    *(uint8_t*)0x7fff001fed84 = 0x90;
    *(uint64_t*)0x7fff001fed80 = v3047;

    // 0x14158669b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3318;

    // 0x1415866d3: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0xab;
    *(uint8_t*)0x7fff001fed1e = 0xc;
    *(uint8_t*)0x7fff001fed1d = 0x3a;
    *(uint8_t*)0x7fff001fed1c = 0x92;
    *(uint8_t*)0x7fff001fed1b = 0x6a;
    *(uint8_t*)0x7fff001fed1a = 0xac;
    *(uint8_t*)0x7fff001fed19 = 0xd;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x1415866e7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0x80;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xe0;
    *(uint8_t*)0x7fff001fed09 = 0xf;
    *(uint64_t*)0x7fff001fed08 = v3413;

    // 0x1415866f1: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v3432;

    // 0x141586713: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14158671a: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x83;
    *(uint8_t*)0x7fff001fedbe = 0x3d;
    *(uint8_t*)0x7fff001fedbd = 0x81;
    *(uint8_t*)0x7fff001fedbc = 0x90;
    *(uint8_t*)0x7fff001fedbb = 0xf8;
    *(uint8_t*)0x7fff001fedba = 0x8b;
    *(uint8_t*)0x7fff001fedb9 = 0x11;
    *(uint64_t*)0x7fff001fedb8 = v3381;

    // 0x14158673a: cmp r12, r10
    *(bytes<0>*)<sym> = t428;

    // 0x14158673d: adc r11d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x141586782: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t430;
    *(uint8_t*)0x7fff001fedae = t431;
    *(uint8_t*)0x7fff001fedad = t432;
    *(uint8_t*)0x7fff001fedac = t433;
    *(uint8_t*)0x7fff001fedab = t434;
    *(uint8_t*)0x7fff001fedaa = t435;
    *(uint8_t*)0x7fff001feda9 = t436;
    *(uint64_t*)0x7fff001feda8 = v3289;

    // 0x1415867c0: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2889;

    // 0x1415867c8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x83;
    *(uint8_t*)0x7fff001fed46 = 0x3d;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0x90;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0x11;
    *(uint64_t*)0x7fff001fed40 = v3693;

    // 0x1415867d9: cmp r15, r10
    *(bytes<0>*)<sym> = t437;

    // 0x1415867dc: adc esi, edi
    *(bytes<0>*)<sym> = t438;

    // 0x141586804: imul ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t439;

    // 0x141586808: imul r9d, ebx, 0xc73adfa3
    *(bytes<0>*)<sym> = t440;

    // 0x14158680f: add esi, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x141586812: add esi, 0x866e2b8b
    *(bytes<0>*)<sym> = t442;

    // 0x14158681b: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t443;

    // 0x14158681f: lea ebx, [rax + rsi*8]
    *(bytes<0>*)<sym> = t444;

    // 0x141586822: add ebx, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x14158682a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v3851;

    // 0x141586834: and r10d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x141586837: add r10d, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x14158683d: sub ebx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x14158684c: shr esi, 0xf
    *(bytes<0>*)<sym> = t456;

    // 0x14158684f: and esi, eax
    *(bytes<0>*)<sym> = t457;

    // 0x141586859: and r9d, eax
    *(bytes<0>*)<sym> = t458;

    // 0x14158685c: and ebx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x141586862: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3950;

    // 0x14158686a: shr r15d, 0x10
    *(bytes<0>*)<sym> = t460;

    // 0x14158686e: cmp r9d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x141586875: cmp r9d, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x14158687c: sub r15d, esi
    *(bytes<0>*)<sym> = t463;

    // 0x14158687f: shl r15d, 0x13
    *(bytes<0>*)<sym> = t464;

    // 0x141586883: or r15d, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x14158689f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfb0f4edef1a52330;

    // 0x1415868a5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4063;

    // 0x1415868b6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x35;
    *(uint8_t*)0x7fff001fedc6 = 0x37;
    *(uint8_t*)0x7fff001fedc5 = 0x7e;
    *(uint8_t*)0x7fff001fedc4 = 0x9e;
    *(uint8_t*)0x7fff001fedc3 = 0xef;
    *(uint8_t*)0x7fff001fedc2 = 0x1a;
    *(uint8_t*)0x7fff001fedc1 = 0xf;
    *(uint64_t*)0x7fff001fedc0 = v3781;

    // 0x1415868f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4150;

    // 0x1415869de: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v4334;

    // 0x141586a0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v4238;

    // 0x141586a41: cmp r12, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141586a4c: and ecx, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x141586a4f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v4540;

    // 0x141586a77: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xaf;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x13;
    *(uint8_t*)0x7fff001fed6c = 0x1c;
    *(uint8_t*)0x7fff001fed6b = 0x9b;
    *(uint8_t*)0x7fff001fed6a = 0x73;
    *(uint8_t*)0x7fff001fed69 = 0xa4;
    *(uint64_t*)0x7fff001fed68 = v4616;

    // 0x141586af4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0x5b;
    *(uint64_t*)0x7fff001fed70 = v4752;

    // 0x141586c1b: mov dword ptr [rdx + rcx], r15d
    *(uint8_t*)0x7fff001fed83 = t489;
    *(uint8_t*)0x7fff001fed82 = t490;
    *(uint8_t*)0x7fff001fed81 = t491;
    *(uint32_t*)0x7fff001fed80 = v4029;

    // 0x141586c35: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb1463889e26b6a06;

    // 0x141586c6d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5176;

    // 0x141586d85: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5504;

    // 0x141586d93: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t492;
    *(uint8_t*)0x7fff001fed66 = t493;
    *(uint8_t*)0x7fff001fed65 = t494;
    *(uint8_t*)0x7fff001fed64 = t495;
    *(uint8_t*)0x7fff001fed63 = t496;
    *(uint8_t*)0x7fff001fed62 = t497;
    *(uint8_t*)0x7fff001fed61 = t498;
    *(uint64_t*)0x7fff001fed60 = v5533;

    // 0x141586ea4: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xd8;

    // 0x141586ebf: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5886;

    // 0x141586ed2: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2f = t499;

    // 0x141586ed6: or ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t500;

    // 0x141586ee1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5926;

    // 0x141587002: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6259;

    // 0x14158702f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6317;

    // 0x14158703e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t501;
    *(uint8_t*)0x7fff001fedde = t502;
    *(uint8_t*)0x7fff001feddd = t503;
    *(uint8_t*)0x7fff001feddc = t504;
    *(uint8_t*)0x7fff001feddb = t505;
    *(uint8_t*)0x7fff001fedda = t506;
    *(uint8_t*)0x7fff001fedd9 = t507;
    *(uint64_t*)0x7fff001fedd8 = v6346;

    // 0x141587081: mov ecx, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x141587084: and ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x141587086: add ecx, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x141587088: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t511;

    // 0x141587092: and ebx, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x141587095: neg ecx
    *(bytes<0>*)<sym> = t513;

    // 0x141587097: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t514;

    // 0x14158709b: add edi, 0x22726a
    *(bytes<0>*)<sym> = t515;

    // 0x1415870a1: and edi, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x1415870b2: and ecx, 0x6ea0a0
    *(bytes<0>*)<sym> = t517;

    // 0x1415870bb: cmp ebx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1415870c4: cmp edi, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1415870ca: add esi, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x1415870d2: lea eax, [rsi + rbx]
    *(bytes<0>*)<sym> = t521;

    // 0x1415870d8: sub eax, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1415870da: sub eax, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x1415870e7: and r13d, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x1415870ea: and r8d, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x1415870f8: and r9d, 0x1f016
    *(bytes<0>*)<sym> = t526;

    // 0x141587101: cmp r13d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141587109: test esi, 0xffffff
    *(bytes<0>*)<sym> = t528;

    // 0x141587112: and ebx, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x141587115: or ebx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x141587119: cmp r8d, r13d
    *(bytes<0>*)<sym> = t531;

    // 0x141587137: mov qword ptr [rsi + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5b;
    *(uint64_t*)0x7fff001ff008 = v6742;

    // 0x14158713b: or ecx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x14158713e: neg ecx
    *(bytes<0>*)<sym> = t533;

    // 0x141587142: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t534;

    // 0x14158714c: and esi, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x14158714f: or esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x141587151: or esi, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x141587154: add ebx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x141587156: sub ebx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x141587158: add ebx, 0xfffff80b
    *(bytes<0>*)<sym> = t540;

    // 0x141587179: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6864;

    // 0x141587181: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6882;

    // 0x141587298: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14158729f: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8fcbe;

    // 0x1415872d3: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415872e1: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415872f4: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x54db99;

    // 0x141587309: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0xd5;
    *(uint8_t*)0x7fff001feded = 0xf1;
    *(uint8_t*)0x7fff001fedec = 0xb9;
    *(uint8_t*)0x7fff001fedeb = 0x58;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v7433;

    // 0x141587314: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xd5;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xb9;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v7433;

    // 0x141587318: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v7098;

    // 0x141587387: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0xed;
    *(uint8_t*)0x7fff001fee76 = 0x4a;
    *(uint8_t*)0x7fff001fee75 = 0x54;
    *(uint8_t*)0x7fff001fee74 = 0xdb;
    *(uint8_t*)0x7fff001fee73 = 0x99;
    *(uint8_t*)0x7fff001fee72 = 0x8;
    *(uint8_t*)0x7fff001fee71 = 0xfc;
    *(uint64_t*)0x7fff001fee70 = v7607;

    // 0x1415873cf: movzx r8d, r8b
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x1415873e1: mov qword ptr [r13 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t550;
    *(uint8_t*)0x7fff001fee96 = t551;
    *(uint8_t*)0x7fff001fee95 = t552;
    *(uint8_t*)0x7fff001fee94 = t553;
    *(uint8_t*)0x7fff001fee93 = t554;
    *(uint8_t*)0x7fff001fee92 = t555;
    *(uint8_t*)0x7fff001fee91 = t556;
    *(uint64_t*)0x7fff001fee90 = v7708;

    // 0x1415873fe: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7739;

    // 0x141587441: or r10d, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x141587444: cmp r9, rax
    *(bytes<0>*)<sym> = t558;

    // 0x141587447: adc edi, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x14158744d: cmp r9, r8
    *(bytes<0>*)<sym> = t560;

    // 0x141587450: sbb edi, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x14158746e: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t562;
    *(uint8_t*)0x7fff001fef2e = t563;
    *(uint8_t*)0x7fff001fef2d = t564;
    *(uint8_t*)0x7fff001fef2c = t565;
    *(uint8_t*)0x7fff001fef2b = t566;
    *(uint8_t*)0x7fff001fef2a = t567;
    *(uint8_t*)0x7fff001fef29 = t568;
    *(uint64_t*)0x7fff001fef28 = v7908;

    // 0x14158748e: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7939;

    // 0x1415874d2: mov qword ptr [r13 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v8017;

    // 0x141587563: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8200;

    // 0x141587607: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8374;

    // 0x141587622: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8407;

    // 0x140470c4c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140470c51;

    // 0x140470c59: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x140470c5d;

    // 0x140025bea: push r14
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v8648;

    // 0x140025bec: push rsi
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v8656;

    // 0x140025bed: push rdi
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v8688;

    // 0x140025bee: push rbx
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v8686;

    // 0x140025c2f: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff03f = 0xed;
    *(uint8_t*)0x7fff001ff03e = 0x4a;
    *(uint8_t*)0x7fff001ff03d = 0x54;
    *(uint8_t*)0x7fff001ff03c = 0xdb;
    *(uint8_t*)0x7fff001ff03b = 0x99;
    *(uint8_t*)0x7fff001ff03a = 0x8;
    *(uint8_t*)0x7fff001ff039 = 0xfc;
    *(uint64_t*)0x7fff001ff038 = v8642;

    // 0x140025c6a: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x5c;
    *(uint64_t*)0x7fff001fefa8 = 0x140025c6c;

    // 0x50fb5713555da72c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t597;
    *(uint8_t*)0x50fb5713555da72c = t597;

    // 0x50fb5713555da72e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t598;
    *(uint8_t*)0x50fb5713555da72c = t598;

    // 0x50fb5713555da730: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t599;
    *(uint8_t*)0x50fb5713555da72c = t599;

    // 0x50fb5713555da732: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t600;
    *(uint8_t*)0x50fb5713555da72c = t600;

    // 0x50fb5713555da734: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t601;
    *(uint8_t*)0x50fb5713555da72c = t601;

    // 0x50fb5713555da736: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t602;
    *(uint8_t*)0x50fb5713555da72c = t602;

    // 0x50fb5713555da738: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t603;
    *(uint8_t*)0x50fb5713555da72c = t603;

    // 0x50fb5713555da73a: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t604;
    *(uint8_t*)0x50fb5713555da72c = t604;

    // 0x50fb5713555da73c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t605;
    *(uint8_t*)0x50fb5713555da72c = t605;

    // 0x50fb5713555da73e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t606;
    *(uint8_t*)0x50fb5713555da72c = t606;

    // 0x50fb5713555da740: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t607;
    *(uint8_t*)0x50fb5713555da72c = t607;

    // 0x50fb5713555da742: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t608;
    *(uint8_t*)0x50fb5713555da72c = t608;

    // 0x50fb5713555da744: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t609;
    *(uint8_t*)0x50fb5713555da72c = t609;

    // 0x50fb5713555da746: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t610;
    *(uint8_t*)0x50fb5713555da72c = t610;

    // 0x50fb5713555da748: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t611;
    *(uint8_t*)0x50fb5713555da72c = t611;

    // 0x50fb5713555da74a: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t612;
    *(uint8_t*)0x50fb5713555da72c = t612;

    // 0x50fb5713555da74c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t613;
    *(uint8_t*)0x50fb5713555da72c = t613;

    // 0x50fb5713555da74e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t614;
    *(uint8_t*)0x50fb5713555da72c = t614;

    // 0x50fb5713555da750: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t615;
    *(uint8_t*)0x50fb5713555da72c = t615;

    // 0x50fb5713555da752: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t616;
    *(uint8_t*)0x50fb5713555da72c = t616;

    // 0x50fb5713555da754: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t617;
    *(uint8_t*)0x50fb5713555da72c = t617;

    // 0x50fb5713555da756: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t618;
    *(uint8_t*)0x50fb5713555da72c = t618;

    // 0x50fb5713555da758: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t619;
    *(uint8_t*)0x50fb5713555da72c = t619;

    // 0x50fb5713555da75a: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t620;
    *(uint8_t*)0x50fb5713555da72c = t620;

    // 0x50fb5713555da75c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t621;
    *(uint8_t*)0x50fb5713555da72c = t621;

    // 0x50fb5713555da75e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t622;
    *(uint8_t*)0x50fb5713555da72c = t622;

    // 0x50fb5713555da760: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t623;
    *(uint8_t*)0x50fb5713555da72c = t623;

    // 0x50fb5713555da762: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t624;
    *(uint8_t*)0x50fb5713555da72c = t624;

    // 0x50fb5713555da764: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t625;
    *(uint8_t*)0x50fb5713555da72c = t625;

    // 0x50fb5713555da766: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t626;
    *(uint8_t*)0x50fb5713555da72c = t626;

    // 0x50fb5713555da768: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t627;
    *(uint8_t*)0x50fb5713555da72c = t627;

    // 0x50fb5713555da76a: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t628;
    *(uint8_t*)0x50fb5713555da72c = t628;

    // 0x50fb5713555da76c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t629;
    *(uint8_t*)0x50fb5713555da72c = t629;

    // 0x50fb5713555da76e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t630;
    *(uint8_t*)0x50fb5713555da72c = t630;

    // 0x50fb5713555da770: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t631;
    *(uint8_t*)0x50fb5713555da72c = t631;

    // 0x50fb5713555da772: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t632;
    *(uint8_t*)0x50fb5713555da72c = t632;

    // 0x50fb5713555da774: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t633;
    *(uint8_t*)0x50fb5713555da72c = t633;

    // 0x50fb5713555da776: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t634;
    *(uint8_t*)0x50fb5713555da72c = t634;

    // 0x50fb5713555da778: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t635;
    *(uint8_t*)0x50fb5713555da72c = t635;

    // 0x50fb5713555da77a: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t636;
    *(uint8_t*)0x50fb5713555da72c = t636;

    // 0x50fb5713555da77c: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t637;
    *(uint8_t*)0x50fb5713555da72c = t637;

    // 0x50fb5713555da77e: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t638;
    *(uint8_t*)0x50fb5713555da72c = t638;

    // 0x50fb5713555da780: add byte ptr [rax], al
    *(uint8_t*)0x50fb5713555da72c = t639;
    *(uint8_t*)0x50fb5713555da72c = t639;
```
