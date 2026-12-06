# Devirtualized pseudocode — chain driver_140402b69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402b69` |
| seed | `0x5b94cb6a7082e305` |
| insns_emulated | `3604` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32d9e8de9b3353f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 6287 |
| stmts after lifting | 2153 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 581 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x32d9e8de9b333fe2
   rcx = 0xa20f45fab90c68d8
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff0e0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x32d9e8de9b3353f8
```

## CSE common sub-expressions

```
    t1 = (v3183 >> 0x34)
    t2 = (v4103 ^ v4099)
    t3 = (v4105 * v4099)
    t4 = (v4116 >> 0x3c)
    t5 = (v4125 >> 0x20)
    t6 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
    t7 = (v4134 ^ v4112)
    t8 = (v4150 ^ v4148)
    t9 = (v4154 * v4148)
   t10 = (v4165 >> 0x3c)
   t11 = (v4174 >> 0x20)
   t12 = (v4176 >> (zext<64>(extract<7:0>(v4167)) & 0x3f))
   t13 = (v4141 * v4099)
   t14 = (v4183 ^ v4161)
   t15 = (v4194 * v4148)
   t16 = (v4201 ^ v4190)
   t17 = (v4214 ^ v4212)
   t18 = (v4216 * v4212)
   t19 = (v4227 >> 0x3c)
   t20 = (v4236 >> 0x20)
   t21 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t22 = (v4252 ^ v4205)
   t23 = (v4245 ^ v4223)
   t24 = (v4261 * v4212)
   t25 = (v4268 ^ v4190)
   t26 = (v4279 ^ v4272)
   t27 = (v4281 | v4254)
   t28 = (v4297 ^ v4295)
   t29 = (v4299 * v4295)
   t30 = (v4310 >> 0x3c)
   t31 = (v4319 >> 0x20)
   t32 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t33 = (v4328 ^ v4306)
   t34 = (v4335 * v4295)
   t35 = (v4342 ^ v4190)
   t36 = (v4353 ^ v4346)
   t37 = (v4355 | v4288)
   t38 = concat(0x0, ((v4410 == 1) ? 0x1 : 0x0))
   t39 = (v4433 ^ v4431)
   t40 = (v4435 * v4431)
   t41 = (v4446 >> 0x3c)
   t42 = (v4455 >> 0x20)
   t43 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t44 = zext<?>(v4484)
   t45 = (v4464 ^ v4442)
   t46 = (v4503 * v4431)
   t47 = (v4510 ^ v4190)
   t48 = (v4540 - v4532)
   t49 = (v4550 + v4542)
   t50 = (v4552 * v4485)
   t51 = (v4560 + v4532)
   t52 = (v4576 ^ v4572)
   t53 = (v4578 * v4572)
   t54 = (v4589 >> 0x3c)
   t55 = (v4598 >> 0x20)
   t56 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t57 = (v4616 ^ v4614)
   t58 = (v4618 * v4614)
   t59 = (v4629 >> 0x3c)
   t60 = (v4638 >> 0x20)
   t61 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t62 = (v4607 ^ v4585)
   t63 = (v4654 * v4572)
   t64 = (v4647 ^ v4625)
   t65 = (v4665 * v4614)
   t66 = (v4661 ^ v4672)
   t67 = (v4683 ^ v4676)
   t68 = (v4694 ^ v4692)
   t69 = (v4696 * v4692)
   t70 = (v4707 >> 0x3c)
   t71 = (v4716 >> 0x20)
   t72 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t73 = (v4725 ^ v4703)
   t74 = (v4732 * v4692)
   t75 = (v4739 ^ v4672)
   t76 = (v4750 ^ v4743)
   t77 = (v4761 ^ v4759)
   t78 = (v4765 * v4759)
   t79 = (v4776 >> 0x3c)
   t80 = (v4785 >> 0x20)
   t81 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t82 = (v4752 | v4685)
   t83 = (v4794 ^ v4772)
   t84 = (v4808 * v4759)
   t85 = (v4815 ^ v4672)
   t86 = (v4826 ^ v4819)
   t87 = (v4848 - v4564)
   t88 = (v4828 | v4801)
   t89 = concat(0x0, ((v4880 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4886)
   t91 = (v4909 ^ v4907)
   t92 = (v4911 * v4907)
   t93 = (v4922 >> 0x3c)
   t94 = (v4931 >> 0x20)
   t95 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t96 = (v4940 ^ v4918)
   t97 = (v4947 * v4907)
   t98 = (v4954 ^ v4672)
   t99 = (v4976 - v4564)
  t100 = (v4978 - v4871)
  t101 = (v4994 + v4986)
  t102 = (v4996 * v4894)
  t103 = (v4871 + v5191)
  t104 = (v5206 + v4564)
  t105 = (v5216 - v5208)
  t106 = (v5436 - v4564)
  t107 = (v5438 - v4871)
  t108 = (v5446 - v5191)
  t109 = (v5454 - v5239)
  t110 = (v5470 + v5462)
  t111 = (v5208 + v2792)
  t112 = (v5480 + v5239)
  t113 = (v5496 + v5488)
  t114 = (v5553 - v5546)
  t115 = (v5555 + v5563)
  t116 = (v5602 * v5565)
  t117 = zext<?>(v5626)
  t118 = zext<?>(v5629)
  t119 = zext<?>(v5637)
  t120 = zext<?>(v5648)
  t121 = zext<?>(v5653)
  t122 = zext<?>(v5661)
  t123 = zext<?>(v5670)
  t124 = zext<?>(v5673)
  t125 = zext<?>(v5682)
  t126 = (v5690 >> 0x17)
  t127 = (v5699 >> 0x16)
  t128 = zext<?>(v5710)
  t129 = concat(0x0, ((v5727 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v5744) & ~(v5748)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5752)
  t132 = zext<?>(v5763)
  t133 = zext<?>(v5768)
  t134 = zext<?>(v5777)
  t135 = (v5778 << 0x17)
  t136 = (v5683 | v5788)
  t137 = zext<?>(v5804)
  t138 = zext<?>(v5812)
  t139 = (v5822 >> 0x2e)
  t140 = (v5820 >> 0x2d)
  t141 = zext<?>(v5838)
  t142 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5862)
  t144 = concat(0x0, ((v5879 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5887)
  t146 = concat(0x0, (((~(v5904) & ~(v5908)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5912)
  t148 = zext<?>(v5921)
  t149 = concat(0x0, ((v5942 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5946)
  t151 = zext<?>(v5954)
  t152 = zext<?>(v5962)
  t153 = zext<?>(v5971)
  t154 = zext<?>(v5980)
  t155 = zext<?>(v5989)
  t156 = (v5990 << 0x2e)
  t157 = (v5998 + v6005)
  t158 = (v5795 & v6015)
  t159 = (v5546 + v5620)
  t160 = (v6017 - v6024)
  t161 = (v6007 + v6032)
  t162 = (v5565 - v5620)
  t163 = (v6048 - v6056)
  t164 = (v6056 + v6024)
  t165 = (v6076 + v6068)
  t166 = (v6120 & v3076)
  t167 = (v6221 - v6128)
  t168 = (v6242 * v6223)
  t169 = (v6128 + v6244)
  t170 = (v6734 - v6259)
  t171 = (v6756 + v6749)
  t172 = (v6772 - v6244)
  t173 = (v6259 + v6784)
  t174 = (v6774 - v6784)
  t175 = (v6933 | v6940)
  t176 = (v6949 - v6951)
  t177 = (v6953 * v6942)
  t178 = (v6961 + v6951)
  t179 = (v6975 - v6977)
  t180 = (v6979 * v6942)
  t181 = (v6987 + v6977)
  t182 = -(v7023)
  t183 = (v7025 * v6942)
  t184 = (v7033 + v7023)
  t185 = (v7084 - v7077)
  t186 = (v7094 * v7086)
  t187 = (v7096 + v7077)
  t188 = (v7100 - v7096)
  t189 = (v7118 - v7096)
  t190 = (v7108 + v7128)
  t191 = (v7120 - v7128)
  t192 = (v7200 | v7202)
  t193 = (v7192 * v7204)
  t194 = (v7215 - v7211)
  t195 = (v7225 + v7217)
  t196 = (v7227 * v7235)
  t197 = (v7241 - v7211)
  t198 = (v7243 - v7237)
  t199 = (v7261 + v7259)
  t200 = (v7211 + v7180)
  t201 = (v7271 + v7237)
  t202 = (v7287 + v7279)
  t203 = (v7320 + v4514)
  t204 = (v7322 * v7202)
  t205 = (v7348 + v7330)
  t206 = (v7391 * v7204)
  t207 = -(v7399)
  t208 = (v7411 + v7403)
  t209 = (v7403 - v7421)
  t210 = (v7433 + v7425)
  t211 = (v7435 * v7235)
  t212 = (v7425 - v7443)
  t213 = (v7455 + v7447)
  t214 = (v7447 - v7465)
  t215 = (v7477 + v7469)
  t216 = (v7491 + v7399)
  t217 = (v7499 + v7421)
  t218 = (v7507 + v7443)
  t219 = (v7515 + v7465)
  t220 = (v7539 + v7531)
  t221 = (v7541 + v6655)
  t222 = (v7727 * v7725)
  t223 = (v7733 >> 0x20)
  t224 = (v7742 >> 0x3c)
  t225 = (v7735 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
  t226 = (v7751 ^ v7729)
  t227 = (v7758 * v7725)
  t228 = (v7765 ^ v7721)
  t229 = (v7789 * v7769)
  t230 = (v7795 ^ v7721)
  t231 = (v7797 ^ v7791)
  t232 = (v7769 * v7723)
  t233 = (v7815 - v7811)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2050)
  t242 = extract<55:48>(v2050)
  t243 = extract<47:40>(v2050)
  t244 = extract<39:32>(v2050)
  t245 = extract<31:24>(v2050)
  t246 = extract<23:16>(v2050)
  t247 = extract<15:8>(v2050)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2058)
  t256 = extract<55:48>(v2058)
  t257 = extract<47:40>(v2058)
  t258 = extract<39:32>(v2058)
  t259 = extract<31:24>(v2058)
  t260 = extract<23:16>(v2058)
  t261 = extract<15:8>(v2058)
  t262 = extract<63:56>(v2056)
  t263 = extract<55:48>(v2056)
  t264 = extract<47:40>(v2056)
  t265 = extract<39:32>(v2056)
  t266 = extract<31:24>(v2056)
  t267 = extract<23:16>(v2056)
  t268 = extract<15:8>(v2056)
  t269 = extract<63:56>(v2051)
  t270 = extract<55:48>(v2051)
  t271 = extract<47:40>(v2051)
  t272 = extract<39:32>(v2051)
  t273 = extract<31:24>(v2051)
  t274 = extract<23:16>(v2051)
  t275 = extract<15:8>(v2051)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2055)
  t284 = extract<55:48>(v2055)
  t285 = extract<47:40>(v2055)
  t286 = extract<39:32>(v2055)
  t287 = extract<31:24>(v2055)
  t288 = extract<23:16>(v2055)
  t289 = extract<15:8>(v2055)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2403)
  t298 = extract<55:48>(v2403)
  t299 = extract<47:40>(v2403)
  t300 = extract<39:32>(v2403)
  t301 = extract<31:24>(v2403)
  t302 = extract<23:16>(v2403)
  t303 = extract<15:8>(v2403)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v3007)
  t319 = extract<55:48>(v3007)
  t320 = extract<47:40>(v3007)
  t321 = extract<39:32>(v3007)
  t322 = extract<31:24>(v3007)
  t323 = extract<23:16>(v3007)
  t324 = extract<15:8>(v3007)
  t325 = extract<63:56>(v3020)
  t326 = extract<55:48>(v3020)
  t327 = extract<47:40>(v3020)
  t328 = extract<39:32>(v3020)
  t329 = extract<31:24>(v3020)
  t330 = extract<23:16>(v3020)
  t331 = extract<15:8>(v3020)
  t332 = extract<63:56>(v3046)
  t333 = extract<55:48>(v3046)
  t334 = extract<47:40>(v3046)
  t335 = extract<39:32>(v3046)
  t336 = extract<31:24>(v3046)
  t337 = extract<23:16>(v3046)
  t338 = extract<15:8>(v3046)
  t339 = extract<63:56>(v3061)
  t340 = extract<55:48>(v3061)
  t341 = extract<47:40>(v3061)
  t342 = extract<39:32>(v3061)
  t343 = extract<31:24>(v3061)
  t344 = extract<23:16>(v3061)
  t345 = extract<15:8>(v3061)
  t346 = extract<63:56>(v3076)
  t347 = extract<55:48>(v3076)
  t348 = extract<47:40>(v3076)
  t349 = extract<39:32>(v3076)
  t350 = extract<31:24>(v3076)
  t351 = extract<23:16>(v3076)
  t352 = extract<15:8>(v3076)
  t353 = extract<63:56>(v3091)
  t354 = extract<55:48>(v3091)
  t355 = extract<47:40>(v3091)
  t356 = extract<39:32>(v3091)
  t357 = extract<31:24>(v3091)
  t358 = extract<23:16>(v3091)
  t359 = extract<15:8>(v3091)
  t360 = extract<63:56>(v3089)
  t361 = extract<55:48>(v3089)
  t362 = extract<47:40>(v3089)
  t363 = extract<39:32>(v3089)
  t364 = extract<31:24>(v3089)
  t365 = extract<23:16>(v3089)
  t366 = extract<15:8>(v3089)
  t367 = extract<63:56>(v3185)
  t368 = extract<55:48>(v3185)
  t369 = extract<47:40>(v3185)
  t370 = extract<39:32>(v3185)
  t371 = extract<31:24>(v3185)
  t372 = extract<23:16>(v3185)
  t373 = extract<15:8>(v3185)
  t374 = (extract<31:0>(v4429) & 0x1)
  t375 = extract<63:56>(v4485)
  t376 = extract<55:48>(v4485)
  t377 = extract<47:40>(v4485)
  t378 = extract<39:32>(v4485)
  t379 = extract<31:24>(v4484)
  t380 = extract<23:16>(v4484)
  t381 = extract<15:8>(v4484)
  t382 = extract<63:56>(v4514)
  t383 = extract<55:48>(v4514)
  t384 = extract<47:40>(v4514)
  t385 = extract<39:32>(v4514)
  t386 = extract<31:24>(v4514)
  t387 = extract<23:16>(v4514)
  t388 = extract<15:8>(v4514)
  t389 = (extract<31:0>(v4884) & 0x1)
  t390 = extract<63:56>(v4887)
  t391 = extract<55:48>(v4887)
  t392 = extract<47:40>(v4887)
  t393 = extract<39:32>(v4887)
  t394 = extract<31:24>(v4886)
  t395 = extract<23:16>(v4886)
  t396 = extract<15:8>(v4886)
  t397 = extract<63:56>(v4958)
  t398 = extract<55:48>(v4958)
  t399 = extract<47:40>(v4958)
  t400 = extract<39:32>(v4958)
  t401 = extract<31:24>(v4958)
  t402 = extract<23:16>(v4958)
  t403 = extract<15:8>(v4958)
  t404 = extract<63:56>(v5510)
  t405 = extract<55:48>(v5510)
  t406 = extract<47:40>(v5510)
  t407 = extract<39:32>(v5510)
  t408 = extract<31:24>(v5510)
  t409 = extract<23:16>(v5510)
  t410 = extract<15:8>(v5510)
  t411 = extract<63:56>(v5602)
  t412 = extract<55:48>(v5602)
  t413 = extract<47:40>(v5602)
  t414 = extract<39:32>(v5602)
  t415 = extract<31:0>(v5624)
  t416 = (v5626 & 0x27a238)
  t417 = (v5629 + v5629)
  t418 = extract<31:0>((v5624 + v5646))
  t419 = (v5648 & 0x7fffff)
  t420 = -(v5637)
  t421 = extract<31:0>((v5624 + v5662))
  t422 = (v5670 + 0x67a238)
  t423 = (v5673 & 0x7fffff)
  t424 = (extract<31:0>(v5703) & 0x3947ed)
  t425 = (v5653 - 0x67a238)
  t426 = (v5682 - v5653)
  t427 = (extract<31:0>(v5692) + extract<31:0>(v5733))
  t428 = extract<31:0>((v5753 + v5761))
  t429 = (v5763 - v5710)
  t430 = (v5768 - extract<31:0>(v5750))
  t431 = (v5763 & 0x7fffff)
  t432 = (v5777 & 0x7fffff)
  t433 = (extract<31:0>(v5831) & 0x2797b)
  t434 = (v5752 & 0x7fffff)
  t435 = (extract<31:0>(v5860) & extract<31:0>(v5733))
  t436 = (v5804 - 0x5ca3f6)
  t437 = (extract<31:0>(v5885) | v5862)
  t438 = (v5812 - v5804)
  t439 = (v5710 + extract<31:0>(v5750))
  t440 = -(v5912)
  t441 = (v5921 & 0x7fffff)
  t442 = (extract<31:0>(v5944) & extract<31:0>(v5750))
  t443 = (v5946 | extract<31:0>(v5910))
  t444 = (v5954 + v5838)
  t445 = (v5887 + extract<31:0>(v5824))
  t446 = (v5971 - v5962)
  t447 = (v5980 + 0x33cbd)
  t448 = extract<63:56>(v6090)
  t449 = extract<55:48>(v6090)
  t450 = extract<47:40>(v6090)
  t451 = extract<39:32>(v6090)
  t452 = extract<31:24>(v6090)
  t453 = extract<23:16>(v6090)
  t454 = extract<15:8>(v6090)
  t455 = extract<63:56>(v6223)
  t456 = extract<55:48>(v6223)
  t457 = extract<47:40>(v6223)
  t458 = extract<39:32>(v6223)
  t459 = extract<31:24>(v6223)
  t460 = extract<23:16>(v6223)
  t461 = extract<15:8>(v6223)
  t462 = extract<63:56>(v6244)
  t463 = extract<55:48>(v6244)
  t464 = extract<47:40>(v6244)
  t465 = extract<39:32>(v6244)
  t466 = extract<31:24>(v6244)
  t467 = extract<23:16>(v6244)
  t468 = extract<15:8>(v6244)
  t469 = extract<63:56>(v6655)
  t470 = extract<55:48>(v6655)
  t471 = extract<47:40>(v6655)
  t472 = extract<39:32>(v6655)
  t473 = extract<31:24>(v6655)
  t474 = extract<23:16>(v6655)
  t475 = extract<15:8>(v6655)
  t476 = extract<63:56>(v6668)
  t477 = extract<55:48>(v6668)
  t478 = extract<47:40>(v6668)
  t479 = extract<39:32>(v6668)
  t480 = extract<31:24>(v6668)
  t481 = extract<23:16>(v6668)
  t482 = extract<15:8>(v6668)
  t483 = extract<63:56>(v6810)
  t484 = extract<55:48>(v6810)
  t485 = extract<47:40>(v6810)
  t486 = extract<39:32>(v6810)
  t487 = extract<31:24>(v6810)
  t488 = extract<23:16>(v6810)
  t489 = extract<15:8>(v6810)
  t490 = extract<63:56>(v6991)
  t491 = extract<55:48>(v6991)
  t492 = extract<47:40>(v6991)
  t493 = extract<39:32>(v6991)
  t494 = extract<31:24>(v6991)
  t495 = extract<23:16>(v6991)
  t496 = extract<15:8>(v6991)
  t497 = extract<63:56>(v6973)
  t498 = extract<55:48>(v6973)
  t499 = extract<47:40>(v6973)
  t500 = extract<39:32>(v6973)
  t501 = extract<31:24>(v6973)
  t502 = extract<23:16>(v6973)
  t503 = extract<15:8>(v6973)
  t504 = extract<63:56>(v7037)
  t505 = extract<55:48>(v7037)
  t506 = extract<47:40>(v7037)
  t507 = extract<39:32>(v7037)
  t508 = extract<31:24>(v7037)
  t509 = extract<23:16>(v7037)
  t510 = extract<15:8>(v7037)
  t511 = extract<63:56>(v7152)
  t512 = extract<55:48>(v7152)
  t513 = extract<47:40>(v7152)
  t514 = extract<39:32>(v7152)
  t515 = extract<31:24>(v7152)
  t516 = extract<23:16>(v7152)
  t517 = extract<15:8>(v7152)
  t518 = extract<63:56>(v7301)
  t519 = extract<55:48>(v7301)
  t520 = extract<47:40>(v7301)
  t521 = extract<39:32>(v7301)
  t522 = extract<31:24>(v7301)
  t523 = extract<23:16>(v7301)
  t524 = extract<15:8>(v7301)
  t525 = extract<63:56>(v7356)
  t526 = extract<55:48>(v7356)
  t527 = extract<47:40>(v7356)
  t528 = extract<39:32>(v7356)
  t529 = extract<31:24>(v7356)
  t530 = extract<23:16>(v7356)
  t531 = extract<15:8>(v7356)
  t532 = extract<63:56>(v7597)
  t533 = extract<55:48>(v7597)
  t534 = extract<47:40>(v7597)
  t535 = extract<39:32>(v7597)
  t536 = extract<31:24>(v7597)
  t537 = extract<23:16>(v7597)
  t538 = extract<15:8>(v7597)
  t539 = extract<63:56>(v7605)
  t540 = extract<55:48>(v7605)
  t541 = extract<47:40>(v7605)
  t542 = extract<39:32>(v7605)
  t543 = extract<31:24>(v7605)
  t544 = extract<23:16>(v7605)
  t545 = extract<15:8>(v7605)
  t546 = extract<63:56>(v7637)
  t547 = extract<55:48>(v7637)
  t548 = extract<47:40>(v7637)
  t549 = extract<39:32>(v7637)
  t550 = extract<31:24>(v7637)
  t551 = extract<23:16>(v7637)
  t552 = extract<15:8>(v7637)
  t553 = extract<63:56>(v7635)
  t554 = extract<55:48>(v7635)
  t555 = extract<47:40>(v7635)
  t556 = extract<39:32>(v7635)
  t557 = extract<31:24>(v7635)
  t558 = extract<23:16>(v7635)
  t559 = extract<15:8>(v7635)
  t560 = extract<63:56>(v7591)
  t561 = extract<55:48>(v7591)
  t562 = extract<47:40>(v7591)
  t563 = extract<39:32>(v7591)
  t564 = extract<31:24>(v7591)
  t565 = extract<23:16>(v7591)
  t566 = extract<15:8>(v7591)
  t567 = extract<7:0>(v7817)
  t568 = (0x2 * extract<7:0>(v7817))
  t569 = (0x3 * extract<7:0>(v7817))
  t570 = (0x4 * extract<7:0>(v7817))
  t571 = (0x5 * extract<7:0>(v7817))
  t572 = (0x6 * extract<7:0>(v7817))
  t573 = (0x7 * extract<7:0>(v7817))
  t574 = (0x8 * extract<7:0>(v7817))
  t575 = (0x9 * extract<7:0>(v7817))
  t576 = (0xa * extract<7:0>(v7817))
  t577 = (0xb * extract<7:0>(v7817))
  t578 = (0xc * extract<7:0>(v7817))
  t579 = (0xd * extract<7:0>(v7817))
  t580 = (0xe * extract<7:0>(v7817))
  t581 = (0xf * extract<7:0>(v7817))
  t582 = (0x10 * extract<7:0>(v7817))
  t583 = (0x11 * extract<7:0>(v7817))
  t584 = (0x12 * extract<7:0>(v7817))
  t585 = (0x13 * extract<7:0>(v7817))
  t586 = (0x14 * extract<7:0>(v7817))
  t587 = (0x15 * extract<7:0>(v7817))
  t588 = (0x16 * extract<7:0>(v7817))
  t589 = (0x17 * extract<7:0>(v7817))
  t590 = (0x18 * extract<7:0>(v7817))
  t591 = (0x19 * extract<7:0>(v7817))
  t592 = (0x1a * extract<7:0>(v7817))
  t593 = (0x1b * extract<7:0>(v7817))
  t594 = (0x1c * extract<7:0>(v7817))
  t595 = (0x1d * extract<7:0>(v7817))
  t596 = (0x1e * extract<7:0>(v7817))
  t597 = (0x1f * extract<7:0>(v7817))
  t598 = (0x20 * extract<7:0>(v7817))
  t599 = (0x21 * extract<7:0>(v7817))
  t600 = (0x22 * extract<7:0>(v7817))
  t601 = (0x23 * extract<7:0>(v7817))
  t602 = (0x24 * extract<7:0>(v7817))
  t603 = (0x25 * extract<7:0>(v7817))
  t604 = (0x26 * extract<7:0>(v7817))
  t605 = (0x27 * extract<7:0>(v7817))
  t606 = (0x28 * extract<7:0>(v7817))
  t607 = (0x29 * extract<7:0>(v7817))
  t608 = (0x2a * extract<7:0>(v7817))
  t609 = (0x2b * extract<7:0>(v7817))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422d2cbe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412485da: mov rbp, rsp
    rbp = v2770;

    // 0x1412485e4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412485ec: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1412485f4: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141248636: mov r10, rsi
    r10 = v2865;

    // 0x141248650: mov r11, rsi
    r11 = v2897;

    // 0x14124866a: mov r9, rsi
    r9 = v2929;

    // 0x141248678: mov rdx, rdi
    rdx = v2805;

    // 0x14124867e: mov rcx, rsi
    rcx = v2948;

    // 0x141248691: mov rdi, r9
    rdi = v2931;

    // 0x141248694: or rdi, r10
    rdi = v2867;

    // 0x141248697: imul r8, rdi
    r8 = v2968;

    // 0x14124869e: mov r15, rdx
    r15 = v2946;

    // 0x1412486a4: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1412486ad: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1412486c2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1412486ce: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1412486d6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1412486e5: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1412486ed: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1412486f9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141248701: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14124872b: mov rcx, rsi
    rcx = v2948;

    // 0x14124873e: imul r8, rdi
    r8 = v3138;

    // 0x141248750: mov r8, r10
    r8 = v3076;

    // 0x141248753: shr r8, cl
    r8 = t1;

    // 0x141248778: mov rcx, rsi
    rcx = v2948;

    // 0x1412487b6: imul r8, rdi
    r8 = v3237;

    // 0x1412487e1: mov rcx, rsi
    rcx = v2948;

    // 0x1412487f4: imul r8, rdi
    r8 = v3357;

    // 0x141248819: mov rcx, rsi
    rcx = v2948;

    // 0x14124882c: imul r8, rdi
    r8 = v3419;

    // 0x141248853: imul rcx, rdi
    rcx = v3466;

    // 0x141248857: mov rsi, r15
    rsi = v2997;

    // 0x14124889e: imul rdi, r11
    rdi = v3536;

    // 0x1412488c3: mov r11, rbx
    r11 = v2807;

    // 0x1412488f6: mov rax, qword ptr [rbp - 8]
    rax = v2865;

    // 0x1412488fa: imul rdi, rax
    rdi = v3632;

    // 0x14124890b: mov rdi, r13
    rdi = v3074;

    // 0x14124890e: xor rdi, rbx
    rdi = v3672;

    // 0x141248915: mov rcx, rdi
    rcx = v3683;

    // 0x14124891c: mov r14, rdi
    r14 = v3683;

    // 0x14124893a: mov r12, r13
    r12 = v3074;

    // 0x14124893d: mov r9, r13
    r9 = v3074;

    // 0x141248940: xor r12, r15
    r12 = v3719;

    // 0x141248947: mov rcx, r12
    rcx = v3743;

    // 0x14124894e: mov rdi, r12
    rdi = v3743;

    // 0x141248970: mov r12, r13
    r12 = v3074;

    // 0x141248973: xor r12, r15
    r12 = v3794;

    // 0x14124897a: mov rcx, r12
    rcx = v3805;

    // 0x141248981: mov r13, r12
    r13 = v3805;

    // 0x1412489b9: mov r12, r9
    r12 = v3734;

    // 0x1412489bc: xor r12, r14
    r12 = v3871;

    // 0x1412489c3: mov rcx, r12
    rcx = v3882;

    // 0x1412489ca: mov r13, r12
    r13 = v3882;

    // 0x1412489fc: imul r10, rax
    r10 = v3594;

    // 0x141248a14: mov rax, r9
    rax = v3734;

    // 0x141248a17: xor rax, r15
    rax = v3975;

    // 0x141248a1e: mov rcx, rax
    rcx = v3986;

    // 0x141248a25: mov r13, rax
    r13 = v3986;

    // 0x141248a79: mov r13, r11
    r13 = v3604;

    // 0x141248a89: mov r15, qword ptr [rbp - 0x10]
    r15 = v3007;

    // 0x141248a8d: mov rdx, r15
    rdx = v4101;

    // 0x141248a90: xor rdx, r14
    rdx = t2;

    // 0x141248a93: imul rdx, r14
    rdx = t3;

    // 0x141248a97: mov rcx, rdx
    rcx = v4112;

    // 0x141248a9a: shr rcx, 0x3c
    rcx = t4;

    // 0x141248a9e: mov rdi, rdx
    rdi = v4112;

    // 0x141248aa1: shr rdi, 0x20
    rdi = t5;

    // 0x141248aa5: shr rdi, cl
    rdi = t6;

    // 0x141248aa8: xor rdi, rdx
    rdi = t7;

    // 0x141248ab5: mov r12, r15
    r12 = v4101;

    // 0x141248ab8: mov r11, r15
    r11 = v4101;

    // 0x141248abb: xor r12, rdx
    r12 = t8;

    // 0x141248abe: imul r12, rdx
    r12 = t9;

    // 0x141248ac2: mov rcx, r12
    rcx = v4161;

    // 0x141248ac5: shr rcx, 0x3c
    rcx = t10;

    // 0x141248ac9: mov r15, r12
    r15 = v4161;

    // 0x141248acc: shr r15, 0x20
    r15 = t11;

    // 0x141248ad0: shr r15, cl
    r15 = t12;

    // 0x141248ad3: imul rdi, r14
    rdi = t13;

    // 0x141248ad7: xor r15, r12
    r15 = t14;

    // 0x141248ada: imul r15, rdx
    r15 = t15;

    // 0x141248ade: xor r15, rdi
    r15 = t16;

    // 0x141248aeb: mov r14, r11
    r14 = v4152;

    // 0x141248aee: xor r14, rdx
    r14 = t17;

    // 0x141248af1: imul r14, rdx
    r14 = t18;

    // 0x141248af5: mov rcx, r14
    rcx = v4223;

    // 0x141248af8: shr rcx, 0x3c
    rcx = t19;

    // 0x141248afc: mov r12, r14
    r12 = v4223;

    // 0x141248aff: shr r12, 0x20
    r12 = t20;

    // 0x141248b03: shr r12, cl
    r12 = t21;

    // 0x141248b10: xor rcx, r15
    rcx = t22;

    // 0x141248b13: xor r12, r14
    r12 = t23;

    // 0x141248b16: imul r12, rdx
    r12 = t24;

    // 0x141248b1a: xor r12, rdi
    r12 = t25;

    // 0x141248b27: xor r15, r12
    r15 = t26;

    // 0x141248b2a: or r15, rcx
    r15 = t27;

    // 0x141248b37: mov r14, r11
    r14 = v4152;

    // 0x141248b3a: xor r14, rdx
    r14 = t28;

    // 0x141248b3d: imul r14, rdx
    r14 = t29;

    // 0x141248b41: mov rcx, r14
    rcx = v4306;

    // 0x141248b44: shr rcx, 0x3c
    rcx = t30;

    // 0x141248b48: mov r12, r14
    r12 = v4306;

    // 0x141248b4b: shr r12, 0x20
    r12 = t31;

    // 0x141248b4f: shr r12, cl
    r12 = t32;

    // 0x141248b52: xor r12, r14
    r12 = t33;

    // 0x141248b55: imul r12, rdx
    r12 = t34;

    // 0x141248b59: xor r12, rdi
    r12 = t35;

    // 0x141248b66: xor rcx, r12
    rcx = t36;

    // 0x141248b82: sub r14, rbx
    r14 = v4384;

    // 0x141248b85: imul r14, rdx
    r14 = v4386;

    // 0x141248b8b: or rcx, r15
    rcx = t37;

    // 0x141248ba3: sete dl
    rdx = t38;

    // 0x141248ba6: mov r15, rdx
    r15 = v4427;

    // 0x141248bb3: mov r8, r11
    r8 = v4152;

    // 0x141248bb6: xor r8, rdx
    r8 = t39;

    // 0x141248bb9: imul r8, rdx
    r8 = t40;

    // 0x141248bbd: mov rcx, r8
    rcx = v4442;

    // 0x141248bc0: shr rcx, 0x3c
    rcx = t41;

    // 0x141248bc4: mov r12, r8
    r12 = v4442;

    // 0x141248bc7: shr r12, 0x20
    r12 = t42;

    // 0x141248bcb: shr r12, cl
    r12 = t43;

    // 0x141248bce: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3565;

    // 0x141248bd6: and r15d, eax
    r15 = t44;

    // 0x141248be0: xor r12, r8
    r12 = t45;

    // 0x141248be3: imul r12, rdx
    r12 = t46;

    // 0x141248be7: xor r12, rdi
    r12 = t47;

    // 0x141248bf1: add r14, rbx
    r14 = v4394;

    // 0x141248bf4: mov rax, r12
    rax = v4514;

    // 0x141248bf7: sub rax, r14
    rax = t48;

    // 0x141248c04: add rbx, rax
    rbx = t49;

    // 0x141248c07: imul rbx, r15
    rbx = t50;

    // 0x141248c0b: add rbx, r14
    rbx = t51;

    // 0x141248c18: mov r12, qword ptr [rbp - 0x40]
    r12 = v3046;

    // 0x141248c1c: mov rdi, r12
    rdi = v4574;

    // 0x141248c1f: xor rdi, rax
    rdi = t52;

    // 0x141248c22: imul rdi, rax
    rdi = t53;

    // 0x141248c26: mov rcx, rdi
    rcx = v4585;

    // 0x141248c29: shr rcx, 0x3c
    rcx = t54;

    // 0x141248c2d: mov rsi, rdi
    rsi = v4585;

    // 0x141248c30: shr rsi, 0x20
    rsi = t55;

    // 0x141248c34: shr rsi, cl
    rsi = t56;

    // 0x141248c41: mov r10, r12
    r10 = v4574;

    // 0x141248c44: xor r10, r8
    r10 = t57;

    // 0x141248c47: imul r10, r8
    r10 = t58;

    // 0x141248c4b: mov rcx, r10
    rcx = v4625;

    // 0x141248c4e: shr rcx, 0x3c
    rcx = t59;

    // 0x141248c52: mov rdx, r10
    rdx = v4625;

    // 0x141248c55: shr rdx, 0x20
    rdx = t60;

    // 0x141248c59: shr rdx, cl
    rdx = t61;

    // 0x141248c5c: xor rsi, rdi
    rsi = t62;

    // 0x141248c5f: imul rsi, rax
    rsi = t63;

    // 0x141248c63: xor rdx, r10
    rdx = t64;

    // 0x141248c66: imul rdx, r8
    rdx = t65;

    // 0x141248c6a: xor rsi, rdx
    rsi = t66;

    // 0x141248c77: xor rax, rsi
    rax = t67;

    // 0x141248c84: mov rdi, r12
    rdi = v4574;

    // 0x141248c87: xor rdi, rsi
    rdi = t68;

    // 0x141248c8a: imul rdi, rsi
    rdi = t69;

    // 0x141248c8e: mov rcx, rdi
    rcx = v4703;

    // 0x141248c91: shr rcx, 0x3c
    rcx = t70;

    // 0x141248c95: mov r8, rdi
    r8 = v4703;

    // 0x141248c98: shr r8, 0x20
    r8 = t71;

    // 0x141248c9c: shr r8, cl
    r8 = t72;

    // 0x141248c9f: xor r8, rdi
    r8 = t73;

    // 0x141248ca2: imul r8, rsi
    r8 = t74;

    // 0x141248ca6: xor r8, rdx
    r8 = t75;

    // 0x141248cb3: xor rsi, r8
    rsi = t76;

    // 0x141248cc0: mov r8, r12
    r8 = v4574;

    // 0x141248cc3: mov r11, r12
    r11 = v4574;

    // 0x141248cc6: xor r8, rdi
    r8 = t77;

    // 0x141248cc9: imul r8, rdi
    r8 = t78;

    // 0x141248ccd: mov rcx, r8
    rcx = v4772;

    // 0x141248cd0: shr rcx, 0x3c
    rcx = t79;

    // 0x141248cd4: mov r10, r8
    r10 = v4772;

    // 0x141248cd7: shr r10, 0x20
    r10 = t80;

    // 0x141248cdb: shr r10, cl
    r10 = t81;

    // 0x141248cde: or rsi, rax
    rsi = t82;

    // 0x141248ce1: xor r10, r8
    r10 = t83;

    // 0x141248ce4: imul r10, rdi
    r10 = t84;

    // 0x141248ce8: xor r10, rdx
    r10 = t85;

    // 0x141248cf5: xor rcx, r10
    rcx = t86;

    // 0x141248cf8: mov r8, qword ptr [rbp - 0x20]
    r8 = v2897;

    // 0x141248cff: mov r12, r13
    r12 = v4095;

    // 0x141248d0f: sub rax, rbx
    rax = t87;

    // 0x141248d1d: imul rax, rdi
    rax = v4850;

    // 0x141248d21: or rcx, rsi
    rcx = t88;

    // 0x141248d29: sete cl
    rcx = t89;

    // 0x141248d2c: and ecx, r8d
    rcx = t90;

    // 0x141248d2f: mov r15, rcx
    r15 = v4887;

    // 0x141248d40: mov rdi, r11
    rdi = v4763;

    // 0x141248d43: xor rdi, rsi
    rdi = t91;

    // 0x141248d46: imul rdi, rsi
    rdi = t92;

    // 0x141248d4a: mov rcx, rdi
    rcx = v4918;

    // 0x141248d4d: shr rcx, 0x3c
    rcx = t93;

    // 0x141248d51: mov r8, rdi
    r8 = v4918;

    // 0x141248d54: shr r8, 0x20
    r8 = t94;

    // 0x141248d58: shr r8, cl
    r8 = t95;

    // 0x141248d5b: xor r8, rdi
    r8 = t96;

    // 0x141248d5e: imul r8, rsi
    r8 = t97;

    // 0x141248d62: xor r8, rdx
    r8 = t98;

    // 0x141248d6c: mov rcx, r8
    rcx = v4958;

    // 0x141248d6f: sub rcx, rbx
    rcx = t99;

    // 0x141248d72: sub rcx, rax
    rcx = t100;

    // 0x141248d7f: add r10, rcx
    r10 = t101;

    // 0x141248d8c: mov r13, r9
    r13 = v3734;

    // 0x141248d8f: mov rdi, r9
    rdi = v3734;

    // 0x141248d92: xor rdi, rsi
    rdi = v5004;

    // 0x141248d99: mov rcx, rdi
    rcx = v5017;

    // 0x141248da0: mov rdx, rdi
    rdx = v5017;

    // 0x141248db4: mov r11, r9
    r11 = v3734;

    // 0x141248db7: xor r11, r8
    r11 = v5046;

    // 0x141248dbe: mov rcx, r11
    rcx = v5057;

    // 0x141248dc5: mov r14, r11
    r14 = v5057;

    // 0x141248df7: mov rdi, r9
    rdi = v3734;

    // 0x141248dfa: xor rdi, rsi
    rdi = v5124;

    // 0x141248e01: mov rcx, rdi
    rcx = v5135;

    // 0x141248e08: mov r11, rdi
    r11 = v5135;

    // 0x141248e29: imul r10, r15
    r10 = t102;

    // 0x141248e30: mov r14, qword ptr [rbp - 8]
    r14 = v2865;

    // 0x141248e37: lea rsi, [rax + r10]
    rsi = t103;

    // 0x141248e3b: add rsi, rbx
    rsi = t104;

    // 0x141248e48: sub rdi, rsi
    rdi = t105;

    // 0x141248e53: imul rdi, r9
    rdi = v5218;

    // 0x141248e6b: mov r14, r13
    r14 = v5006;

    // 0x141248e72: xor r14, r11
    r14 = v5259;

    // 0x141248e79: mov rcx, r14
    rcx = v5281;

    // 0x141248e80: mov r15, r14
    r15 = v5281;

    // 0x141248ea8: mov r15, r9
    r15 = v5345;

    // 0x141248eb5: xor r13, r11
    r13 = v5349;

    // 0x141248ebc: mov rcx, r13
    rcx = v5358;

    // 0x141248ec3: mov r9, r13
    r9 = v5358;

    // 0x141248ee6: mov rcx, r9
    rcx = v5418;

    // 0x141248ee9: sub rcx, rbx
    rcx = t106;

    // 0x141248eec: sub rcx, rax
    rcx = t107;

    // 0x141248eef: sub rcx, r10
    rcx = t108;

    // 0x141248ef2: sub rcx, rdi
    rcx = t109;

    // 0x141248eff: add rax, rcx
    rax = t110;

    // 0x141248f02: add rsi, qword ptr [rbp - 0x58]
    rsi = t111;

    // 0x141248f06: add rsi, rdi
    rsi = t112;

    // 0x141248f13: add rcx, rsi
    rcx = t113;

    // 0x141248f1a: add rcx, rax
    rcx = v5498;

    // 0x141248f37: mov r13, qword ptr [rbp - 0x10]
    r13 = v3007;

    // 0x141248f3b: sub r13, r9
    r13 = t114;

    // 0x141248f48: add r13, rcx
    r13 = t115;

    // 0x141248f55: mov r10, qword ptr [rbp - 0x28]
    r10 = v2929;

    // 0x141248f59: or r10, rax
    r10 = v5575;

    // 0x141248f5c: or r10, qword ptr [rbp - 0x20]
    r10 = v4887;

    // 0x141248f64: imul r10, r13
    r10 = t116;

    // 0x141248f68: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3046;

    // 0x141248f6c: mov eax, ecx
    rax = t117;

    // 0x141248f6e: and eax, 0x27a238
    rax = t118;

    // 0x141248f73: add eax, eax
    rax = t119;

    // 0x141248f7a: lea r11d, [rcx + rdi]
    r11 = t120;

    // 0x141248f83: and r11d, edx
    r11 = t121;

    // 0x141248f86: neg eax
    rax = t122;

    // 0x141248f88: lea esi, [rcx + rax]
    rsi = t123;

    // 0x141248f8b: add esi, 0x67a238
    rsi = t124;

    // 0x141248f91: and esi, edx
    rsi = t125;

    // 0x141248f93: mov r8, rcx
    r8 = v5624;

    // 0x141248f96: shr r8, 0x17
    r8 = t126;

    // 0x141248f9a: mov rdx, rcx
    rdx = v5624;

    // 0x141248f9d: mov rax, rcx
    rax = v5624;

    // 0x141248fa0: shr rdx, 0x16
    rdx = t127;

    // 0x141248fa4: and edx, 0x3947ed
    rdx = t128;

    // 0x141248faf: setb bl
    rbx = t129;

    // 0x141248fb7: seta dil
    rdi = t130;

    // 0x141248fbb: add r8d, ebx
    r8 = t131;

    // 0x141248fc4: lea r11d, [r8 + r12]
    r11 = t132;

    // 0x141248fc8: mov r14d, r11d
    r14 = t132;

    // 0x141248fcb: sub r11d, edx
    r11 = t133;

    // 0x141248fce: sub r11d, edi
    r11 = t134;

    // 0x141248fd1: mov ecx, r11d
    rcx = t134;

    // 0x141248fd4: shl r11, 0x17
    r11 = t135;

    // 0x141248fd8: or rsi, r11
    rsi = t136;

    // 0x141248fe1: and r14d, r11d
    r14 = t137;

    // 0x141248fe4: and ecx, r11d
    rcx = t138;

    // 0x141248fe7: mov r15, rax
    r15 = v5701;

    // 0x141248fea: mov r11, rax
    r11 = v5701;

    // 0x141248fed: shr r11, 0x2e
    r11 = t139;

    // 0x141248ff1: shr r15, 0x2d
    r15 = t140;

    // 0x141248ff5: and r15d, 0x2797b
    r15 = t141;

    // 0x141249005: sete al
    rax = t142;

    // 0x141249008: and eax, ebx
    rax = t143;

    // 0x141249010: setb r8b
    r8 = t144;

    // 0x141249014: or r8d, eax
    r8 = t145;

    // 0x14124901c: seta al
    rax = t146;

    // 0x14124901f: add edx, edi
    rdx = t147;

    // 0x141249021: neg edx
    rdx = t148;

    // 0x14124902b: sete cl
    rcx = t149;

    // 0x14124902e: and ecx, edi
    rcx = t150;

    // 0x141249030: or ecx, eax
    rcx = t151;

    // 0x141249032: add ecx, r15d
    rcx = t152;

    // 0x141249035: add r8d, r11d
    r8 = t153;

    // 0x141249038: sub r8d, ecx
    r8 = t154;

    // 0x14124903b: add r8d, 0x33cbd
    r8 = t155;

    // 0x141249042: shl r8, 0x2e
    r8 = t156;

    // 0x141249050: add r8, rax
    r8 = t157;

    // 0x14124905d: and rsi, rdi
    rsi = t158;

    // 0x141249060: add r9, r10
    r9 = t159;

    // 0x141249063: sub rsi, r9
    rsi = t160;

    // 0x141249066: add r8, rsi
    r8 = t161;

    // 0x141249069: sub r13, r10
    r13 = t162;

    // 0x14124906c: imul r8, qword ptr [rbp - 0x18]
    r8 = v6040;

    // 0x141249071: sub r13, r8
    r13 = t163;

    // 0x141249074: add r8, r9
    r8 = t164;

    // 0x141249081: add rcx, r8
    rcx = t165;

    // 0x141249089: add rcx, r13
    rcx = v6078;

    // 0x1412490ab: and r9, qword ptr [rbp - 0x30]
    r9 = t166;

    // 0x1412490b4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5006;

    // 0x1412490b8: mov r8, rdx
    r8 = v6137;

    // 0x1412490cc: mov rcx, r11
    rcx = v6162;

    // 0x1412490da: mov r12, rsi
    r12 = v6175;

    // 0x1412490ec: add r12, rax
    r12 = v6188;

    // 0x1412490ef: mov r10, r12
    r10 = v6203;

    // 0x1412490f2: add r12, rcx
    r12 = v6168;

    // 0x1412490f5: mov rax, qword ptr [rbp - 0x48]
    rax = v3020;

    // 0x1412490f9: sub rax, r9
    rax = t167;

    // 0x141249100: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5602;

    // 0x141249104: imul rcx, rax
    rcx = t168;

    // 0x14124910c: add r9, rcx
    r9 = t169;

    // 0x141249116: mov r15, r12
    r15 = v6213;

    // 0x14124914a: mov r10, r15
    r10 = v6287;

    // 0x141249192: mov r8, qword ptr [rbp - 0x38]
    r8 = v5006;

    // 0x1412491bd: mov rax, qword ptr [rbp - 0x60]
    rax = v6267;

    // 0x1412491f9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x141249200: mov r15, qword ptr [rbp - 0x78]
    r15 = v5510;

    // 0x141249207: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6090;

    // 0x14124923f: sub rcx, r9
    rcx = t170;

    // 0x141249242: add rcx, rdx
    rcx = t171;

    // 0x141249245: mov rax, qword ptr [rbp - 0x48]
    rax = v6223;

    // 0x141249249: sub rax, qword ptr [rbp - 0x30]
    rax = t172;

    // 0x14124924d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5226;

    // 0x141249251: imul rcx, rdi
    rcx = v6764;

    // 0x141249255: add r9, rcx
    r9 = t173;

    // 0x141249258: sub rax, rcx
    rax = t174;

    // 0x14124925b: mov r14, qword ptr [rbp - 8]
    r14 = v5389;

    // 0x141249263: add rax, r9
    rax = v6788;

    // 0x141249274: mov r8, qword ptr [rbp - 0x50]
    r8 = v4839;

    // 0x14124927b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3033;

    // 0x141249282: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2997;

    // 0x14124928f: mov rdx, rax
    rdx = v6852;

    // 0x14124929f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2835;

    // 0x1412492a6: or rdx, qword ptr [rbp - 0x10]
    rdx = v5575;

    // 0x1412492aa: or rdx, r14
    rdx = v6804;

    // 0x1412492c1: add rdx, rax
    rdx = v6902;

    // 0x1412492c8: mov rcx, rdi
    rcx = v6782;

    // 0x1412492cb: mov rbx, rdi
    rbx = v6782;

    // 0x1412492ce: or rcx, r14
    rcx = v6929;

    // 0x1412492d1: mov r9, qword ptr [rbp - 0x28]
    r9 = v5602;

    // 0x1412492d5: or rcx, r9
    rcx = t175;

    // 0x1412492d8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3061;

    // 0x1412492df: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3046;

    // 0x1412492e3: sub rdx, rdi
    rdx = t176;

    // 0x1412492e6: imul rdx, rcx
    rdx = t177;

    // 0x1412492ea: add rdx, rdi
    rdx = t178;

    // 0x1412492ed: mov rsi, rdx
    rsi = v6965;

    // 0x1412492f0: mov rdx, rdi
    rdx = v6951;

    // 0x1412492f3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4414;

    // 0x1412492fa: sub rdx, rdi
    rdx = t179;

    // 0x1412492fd: imul rdx, rcx
    rdx = t180;

    // 0x141249301: add rdx, rdi
    rdx = t181;

    // 0x141249312: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5006;

    // 0x141249316: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3185;

    // 0x14124931d: sub rdx, rsi
    rdx = t182;

    // 0x141249320: imul rdx, rcx
    rdx = t183;

    // 0x141249324: add rdx, rsi
    rdx = t184;

    // 0x141249338: mov rdi, r8
    rdi = v6831;

    // 0x141249352: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3091;

    // 0x141249359: sub rsi, rdx
    rsi = t185;

    // 0x14124935c: mov r8, r9
    r8 = v6940;

    // 0x14124935f: imul r8, rsi
    r8 = t186;

    // 0x141249366: lea rcx, [r8 + rdx]
    rcx = t187;

    // 0x14124936a: sub rax, r8
    rax = t188;

    // 0x14124936d: mov rdx, rsi
    rdx = v7086;

    // 0x141249370: sub rdx, r8
    rdx = t189;

    // 0x141249373: imul rax, rbx
    rax = v7110;

    // 0x141249377: add rcx, rax
    rcx = t190;

    // 0x14124937a: sub rdx, rax
    rdx = t191;

    // 0x141249381: add rdx, rcx
    rdx = v7132;

    // 0x141249398: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x1412493ac: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4371;

    // 0x1412493b3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4485;

    // 0x1412493ba: or rdi, r8
    rdi = t192;

    // 0x1412493bd: imul rax, rdi
    rax = t193;

    // 0x1412493c1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4958;

    // 0x1412493c8: sub rdx, rax
    rdx = t194;

    // 0x1412493d5: add rcx, rdx
    rcx = t195;

    // 0x1412493d8: mov r9, qword ptr [rbp - 0x20]
    r9 = v4887;

    // 0x1412493dc: imul rcx, r9
    rcx = t196;

    // 0x1412493e0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5418;

    // 0x1412493e4: sub rdx, rax
    rdx = t197;

    // 0x1412493e7: sub rdx, rcx
    rdx = t198;

    // 0x1412493ea: mov r10, rdx
    r10 = v7251;

    // 0x1412493f7: add rdx, r10
    rdx = t199;

    // 0x1412493fa: add rax, rsi
    rax = t200;

    // 0x1412493fd: add rax, rcx
    rax = t201;

    // 0x14124940a: add rcx, rax
    rcx = t202;

    // 0x141249411: add rcx, rdx
    rcx = v7289;

    // 0x141249425: add rax, qword ptr [rbp - 0xa8]
    rax = t203;

    // 0x14124942c: imul rax, r8
    rax = t204;

    // 0x141249430: mov rdx, rsi
    rdx = v7180;

    // 0x141249433: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3059;

    // 0x14124944a: add rcx, rax
    rcx = t205;

    // 0x14124945e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4056;

    // 0x141249481: add rcx, rdx
    rcx = v7389;

    // 0x141249484: imul rcx, rdi
    rcx = t206;

    // 0x141249488: sub rdx, rcx
    rdx = t207;

    // 0x141249495: add rsi, rdx
    rsi = t208;

    // 0x141249498: imul rsi, qword ptr [rbp - 0x90]
    rsi = v7413;

    // 0x1412494a0: sub rdx, rsi
    rdx = t209;

    // 0x1412494ad: add rdi, rdx
    rdi = t210;

    // 0x1412494b0: imul rdi, r9
    rdi = t211;

    // 0x1412494b4: sub rdx, rdi
    rdx = t212;

    // 0x1412494c1: add r8, rdx
    r8 = t213;

    // 0x1412494c4: imul r8, rbx
    r8 = v7457;

    // 0x1412494c8: sub rdx, r8
    rdx = t214;

    // 0x1412494d5: add r9, rdx
    r9 = t215;

    // 0x1412494dc: add rax, r10
    rax = v7336;

    // 0x1412494df: add rax, rcx
    rax = t216;

    // 0x1412494e2: add rax, rsi
    rax = t217;

    // 0x1412494e5: add rax, rdi
    rax = t218;

    // 0x1412494e8: add rax, r8
    rax = t219;

    // 0x1412494eb: add rax, r9
    rax = v7523;

    // 0x1412494f8: add rcx, rax
    rcx = t220;

    // 0x1412494fb: add rcx, r15
    rcx = t221;

    // 0x1412494fe: mov r12, r11
    r12 = v6653;

    // 0x141249508: pop rbp
    rbp = v2057;

    // 0x1403fef25: mov rsp, r12
    rsp = v7557;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6668;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6810;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6910;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6991;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6973;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7037;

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
    rdx = v7152;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7641;

    // 0x14001603c: mov rax, rcx
    rax = v7585;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7585;

    // 0x140016056: imul r10, r9
    r10 = t222;

    // 0x14001605a: mov rbx, r10
    rbx = v7729;

    // 0x14001605d: shr rbx, 0x20
    rbx = t223;

    // 0x140016061: mov rcx, r10
    rcx = v7729;

    // 0x140016064: shr rcx, 0x3c
    rcx = t224;

    // 0x140016068: shr rbx, cl
    rbx = t225;

    // 0x14001606b: xor rbx, r10
    rbx = t226;

    // 0x14001606e: imul rbx, r9
    rbx = t227;

    // 0x140016072: xor rbx, rax
    rbx = t228;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t229;

    // 0x140016099: xor rdi, rax
    rdi = t230;

    // 0x14001609c: xor rdi, rcx
    rdi = t231;

    // 0x14001609f: imul rbx, rdx
    rbx = t232;

    // 0x1400160aa: sub rax, rbx
    rax = t233;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7804;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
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
    *(uint8_t*)0x7fff001fee77 = t241;
    *(uint8_t*)0x7fff001fee76 = t242;
    *(uint8_t*)0x7fff001fee75 = t243;
    *(uint8_t*)0x7fff001fee74 = t244;
    *(uint8_t*)0x7fff001fee73 = t245;
    *(uint8_t*)0x7fff001fee72 = t246;
    *(uint8_t*)0x7fff001fee71 = t247;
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
    *(uint8_t*)0x7fff001fee97 = t248;
    *(uint8_t*)0x7fff001fee96 = t249;
    *(uint8_t*)0x7fff001fee95 = t250;
    *(uint8_t*)0x7fff001fee94 = t251;
    *(uint8_t*)0x7fff001fee93 = t252;
    *(uint8_t*)0x7fff001fee92 = t253;
    *(uint8_t*)0x7fff001fee91 = t254;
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
    *(uint8_t*)0x7fff001feecf = t255;
    *(uint8_t*)0x7fff001feece = t256;
    *(uint8_t*)0x7fff001feecd = t257;
    *(uint8_t*)0x7fff001feecc = t258;
    *(uint8_t*)0x7fff001feecb = t259;
    *(uint8_t*)0x7fff001feeca = t260;
    *(uint8_t*)0x7fff001feec9 = t261;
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
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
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
    *(uint8_t*)0x7fff001fef2f = t269;
    *(uint8_t*)0x7fff001fef2e = t270;
    *(uint8_t*)0x7fff001fef2d = t271;
    *(uint8_t*)0x7fff001fef2c = t272;
    *(uint8_t*)0x7fff001fef2b = t273;
    *(uint8_t*)0x7fff001fef2a = t274;
    *(uint8_t*)0x7fff001fef29 = t275;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t276;
    *(uint8_t*)0x7fff001fef3e = t277;
    *(uint8_t*)0x7fff001fef3d = t278;
    *(uint8_t*)0x7fff001fef3c = t279;
    *(uint8_t*)0x7fff001fef3b = t280;
    *(uint8_t*)0x7fff001fef3a = t281;
    *(uint8_t*)0x7fff001fef39 = t282;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t283;
    *(uint8_t*)0x7fff001fef46 = t284;
    *(uint8_t*)0x7fff001fef45 = t285;
    *(uint8_t*)0x7fff001fef44 = t286;
    *(uint8_t*)0x7fff001fef43 = t287;
    *(uint8_t*)0x7fff001fef42 = t288;
    *(uint8_t*)0x7fff001fef41 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef97 = t297;
    *(uint8_t*)0x7fff001fef96 = t298;
    *(uint8_t*)0x7fff001fef95 = t299;
    *(uint8_t*)0x7fff001fef94 = t300;
    *(uint8_t*)0x7fff001fef93 = t301;
    *(uint8_t*)0x7fff001fef92 = t302;
    *(uint8_t*)0x7fff001fef91 = t303;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t304;
    *(uint8_t*)0x7fff001fef9e = t305;
    *(uint8_t*)0x7fff001fef9d = t306;
    *(uint8_t*)0x7fff001fef9c = t307;
    *(uint8_t*)0x7fff001fef9b = t308;
    *(uint8_t*)0x7fff001fef9a = t309;
    *(uint8_t*)0x7fff001fef99 = t310;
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
    *(uint8_t*)0x7fff001fefb7 = t311;
    *(uint8_t*)0x7fff001fefb6 = t312;
    *(uint8_t*)0x7fff001fefb5 = t313;
    *(uint8_t*)0x7fff001fefb4 = t314;
    *(uint8_t*)0x7fff001fefb3 = t315;
    *(uint8_t*)0x7fff001fefb2 = t316;
    *(uint8_t*)0x7fff001fefb1 = t317;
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

    // 0x140402b80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422d2ccf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422d2ce0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412485d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412485e8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0x61;
    *(uint8_t*)0x7fff001feddd = 0x94;
    *(uint8_t*)0x7fff001feddc = 0x7e;
    *(uint8_t*)0x7fff001feddb = 0xc4;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0x9b;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141248615: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x45caa9b37adcd23b;

    // 0x14124861c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2835;

    // 0x14124862f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x45caa9b37adcd23c;

    // 0x141248639: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2865;

    // 0x141248649: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5d3c4ff8500bba80;

    // 0x141248653: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x141248663: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5d3c4ff8500bba7f;

    // 0x14124866d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2929;

    // 0x1412486a9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
    *(uint64_t*)0x7fff001fee20 = v3007;

    // 0x1412486b2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t325;
    *(uint8_t*)0x7fff001fedee = t326;
    *(uint8_t*)0x7fff001feded = t327;
    *(uint8_t*)0x7fff001fedec = t328;
    *(uint8_t*)0x7fff001fedeb = t329;
    *(uint8_t*)0x7fff001fedea = t330;
    *(uint8_t*)0x7fff001fede9 = t331;
    *(uint64_t*)0x7fff001fede8 = v3020;

    // 0x1412486bb: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x1412486ca: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t332;
    *(uint8_t*)0x7fff001fedf6 = t333;
    *(uint8_t*)0x7fff001fedf5 = t334;
    *(uint8_t*)0x7fff001fedf4 = t335;
    *(uint8_t*)0x7fff001fedf3 = t336;
    *(uint8_t*)0x7fff001fedf2 = t337;
    *(uint8_t*)0x7fff001fedf1 = t338;
    *(uint64_t*)0x7fff001fedf0 = v3046;

    // 0x1412486de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t339;
    *(uint8_t*)0x7fff001fed46 = t340;
    *(uint8_t*)0x7fff001fed45 = t341;
    *(uint8_t*)0x7fff001fed44 = t342;
    *(uint8_t*)0x7fff001fed43 = t343;
    *(uint8_t*)0x7fff001fed42 = t344;
    *(uint8_t*)0x7fff001fed41 = t345;
    *(uint64_t*)0x7fff001fed40 = v3061;

    // 0x1412486f5: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v3076;

    // 0x141248709: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t353;
    *(uint8_t*)0x7fff001fed36 = t354;
    *(uint8_t*)0x7fff001fed35 = t355;
    *(uint8_t*)0x7fff001fed34 = t356;
    *(uint8_t*)0x7fff001fed33 = t357;
    *(uint8_t*)0x7fff001fed32 = t358;
    *(uint8_t*)0x7fff001fed31 = t359;
    *(uint64_t*)0x7fff001fed30 = v3091;

    // 0x14124871a: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fed2f = t360;
    *(uint8_t*)0x7fff001fed2e = t361;
    *(uint8_t*)0x7fff001fed2d = t362;
    *(uint8_t*)0x7fff001fed2c = t363;
    *(uint8_t*)0x7fff001fed2b = t364;
    *(uint8_t*)0x7fff001fed2a = t365;
    *(uint8_t*)0x7fff001fed29 = t366;
    *(uint64_t*)0x7fff001fed28 = v3089;

    // 0x141248756: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t367;
    *(uint8_t*)0x7fff001fed4e = t368;
    *(uint8_t*)0x7fff001fed4d = t369;
    *(uint8_t*)0x7fff001fed4c = t370;
    *(uint8_t*)0x7fff001fed4b = t371;
    *(uint8_t*)0x7fff001fed4a = t372;
    *(uint8_t*)0x7fff001fed49 = t373;
    *(uint64_t*)0x7fff001fed48 = v3185;

    // 0x141248767: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed2f = t367;
    *(uint8_t*)0x7fff001fed2e = t368;
    *(uint8_t*)0x7fff001fed2d = t369;
    *(uint8_t*)0x7fff001fed2c = t370;
    *(uint8_t*)0x7fff001fed2b = t371;
    *(uint8_t*)0x7fff001fed2a = t372;
    *(uint8_t*)0x7fff001fed29 = t373;
    *(uint64_t*)0x7fff001fed28 = v3185;

    // 0x1412487a5: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3059;

    // 0x1412487af: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x59;
    *(uint8_t*)0x7fff001fed56 = 0x33;
    *(uint8_t*)0x7fff001fed55 = 0x36;
    *(uint8_t*)0x7fff001fed54 = 0xb8;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xbe;
    *(uint8_t*)0x7fff001fed51 = 0xc5;
    *(uint64_t*)0x7fff001fed50 = v3275;

    // 0x1412487d0: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fed28 = v3300;

    // 0x141248808: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3033;

    // 0x14124885a: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2997;

    // 0x1412488a5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3565;

    // 0x141248933: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141248a39: mov dword ptr [rcx + rdx], r12d
    *(uint8_t*)0x7fff001fed2b = 0xf;
    *(uint8_t*)0x7fff001fed2a = 0x6a;
    *(uint8_t*)0x7fff001fed29 = 0xda;
    *(uint32_t*)0x7fff001fed28 = 0xf6ada7b;

    // 0x141248a51: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55f9c489e0511d2;

    // 0x141248a5f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4056;

    // 0x141248a76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x949ac31f8c17d89c;

    // 0x141248b71: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4371;

    // 0x141248b9c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xf;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0xda;
    *(uint64_t*)0x7fff001fed98 = v4414;

    // 0x141248bd2: mov qword ptr [r10 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3664;

    // 0x141248bd6: and r15d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x141248bd9: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t375;
    *(uint8_t*)0x7fff001fed96 = t376;
    *(uint8_t*)0x7fff001fed95 = t377;
    *(uint8_t*)0x7fff001fed94 = t378;
    *(uint8_t*)0x7fff001fed93 = t379;
    *(uint8_t*)0x7fff001fed92 = t380;
    *(uint8_t*)0x7fff001fed91 = t381;
    *(uint64_t*)0x7fff001fed90 = v4485;

    // 0x141248bea: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t382;
    *(uint8_t*)0x7fff001fed8e = t383;
    *(uint8_t*)0x7fff001fed8d = t384;
    *(uint8_t*)0x7fff001fed8c = t385;
    *(uint8_t*)0x7fff001fed8b = t386;
    *(uint8_t*)0x7fff001fed8a = t387;
    *(uint8_t*)0x7fff001fed89 = t388;
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x141248d16: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4858;

    // 0x141248d2c: and ecx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x141248d32: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t390;
    *(uint8_t*)0x7fff001fee16 = t391;
    *(uint8_t*)0x7fff001fee15 = t392;
    *(uint8_t*)0x7fff001fee14 = t393;
    *(uint8_t*)0x7fff001fee13 = t394;
    *(uint8_t*)0x7fff001fee12 = t395;
    *(uint8_t*)0x7fff001fee11 = t396;
    *(uint64_t*)0x7fff001fee10 = v4887;

    // 0x141248d65: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t397;
    *(uint8_t*)0x7fff001fedae = t398;
    *(uint8_t*)0x7fff001fedad = t399;
    *(uint8_t*)0x7fff001fedac = t400;
    *(uint8_t*)0x7fff001fedab = t401;
    *(uint8_t*)0x7fff001fedaa = t402;
    *(uint8_t*)0x7fff001feda9 = t403;
    *(uint64_t*)0x7fff001feda8 = v4958;

    // 0x141248e4f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5226;

    // 0x141248e6e: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5006;

    // 0x141248ea1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdea7d373172003ba;

    // 0x141248ed4: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5389;

    // 0x141248ee2: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xd2;
    *(uint8_t*)0x7fff001fedb6 = 0x34;
    *(uint8_t*)0x7fff001fedb5 = 0xa9;
    *(uint8_t*)0x7fff001fedb4 = 0x7d;
    *(uint8_t*)0x7fff001fedb3 = 0x5c;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v5418;

    // 0x141248f1d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t404;
    *(uint8_t*)0x7fff001fedbe = t405;
    *(uint8_t*)0x7fff001fedbd = t406;
    *(uint8_t*)0x7fff001fedbc = t407;
    *(uint8_t*)0x7fff001fedbb = t408;
    *(uint8_t*)0x7fff001fedba = t409;
    *(uint8_t*)0x7fff001fedb9 = t410;
    *(uint64_t*)0x7fff001fedb8 = v5510;

    // 0x141248f21: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xf2;
    *(uint8_t*)0x7fff001fede6 = 0x14;
    *(uint8_t*)0x7fff001fede5 = 0x2;
    *(uint8_t*)0x7fff001fede4 = 0x89;
    *(uint8_t*)0x7fff001fede3 = 0x84;
    *(uint8_t*)0x7fff001fede2 = 0x54;
    *(uint8_t*)0x7fff001fede1 = 0x95;
    *(uint64_t*)0x7fff001fede0 = v4839;

    // 0x141248f51: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5575;

    // 0x141248f60: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v5602;

    // 0x141248f6c: mov eax, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x141248f6e: and eax, 0x27a238
    *(bytes<0>*)<sym> = t416;

    // 0x141248f73: add eax, eax
    *(bytes<0>*)<sym> = t417;

    // 0x141248f7a: lea r11d, [rcx + rdi]
    *(bytes<0>*)<sym> = t418;

    // 0x141248f83: and r11d, edx
    *(bytes<0>*)<sym> = t419;

    // 0x141248f86: neg eax
    *(bytes<0>*)<sym> = t420;

    // 0x141248f88: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t421;

    // 0x141248f8b: add esi, 0x67a238
    *(bytes<0>*)<sym> = t422;

    // 0x141248f91: and esi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141248fa4: and edx, 0x3947ed
    *(bytes<0>*)<sym> = t424;

    // 0x141248fac: cmp r11d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141248fb4: cmp esi, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141248fbb: add r8d, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x141248fc4: lea r11d, [r8 + r12]
    *(bytes<0>*)<sym> = t428;

    // 0x141248fcb: sub r11d, edx
    *(bytes<0>*)<sym> = t429;

    // 0x141248fce: sub r11d, edi
    *(bytes<0>*)<sym> = t430;

    // 0x141248fe1: and r14d, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x141248fe4: and ecx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x141248ff5: and r15d, 0x2797b
    *(bytes<0>*)<sym> = t433;

    // 0x141248ffe: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t434;

    // 0x141249008: and eax, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x14124900d: cmp r14d, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x141249014: or r8d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x141249019: cmp ecx, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x14124901f: add edx, edi
    *(bytes<0>*)<sym> = t439;

    // 0x141249021: neg edx
    *(bytes<0>*)<sym> = t440;

    // 0x141249025: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t441;

    // 0x14124902e: and ecx, edi
    *(bytes<0>*)<sym> = t442;

    // 0x141249030: or ecx, eax
    *(bytes<0>*)<sym> = t443;

    // 0x141249032: add ecx, r15d
    *(bytes<0>*)<sym> = t444;

    // 0x141249035: add r8d, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x141249038: sub r8d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x14124903b: add r8d, 0x33cbd
    *(bytes<0>*)<sym> = t447;

    // 0x14124908c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t448;
    *(uint8_t*)0x7fff001fedc6 = t449;
    *(uint8_t*)0x7fff001fedc5 = t450;
    *(uint8_t*)0x7fff001fedc4 = t451;
    *(uint8_t*)0x7fff001fedc3 = t452;
    *(uint8_t*)0x7fff001fedc2 = t453;
    *(uint8_t*)0x7fff001fedc1 = t454;
    *(uint64_t*)0x7fff001fedc0 = v6090;

    // 0x1412490e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6188;

    // 0x1412490fc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t455;
    *(uint8_t*)0x7fff001fedee = t456;
    *(uint8_t*)0x7fff001feded = t457;
    *(uint8_t*)0x7fff001fedec = t458;
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint64_t*)0x7fff001fede8 = v6223;

    // 0x141249108: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t462;
    *(uint8_t*)0x7fff001fee06 = t463;
    *(uint8_t*)0x7fff001fee05 = t464;
    *(uint8_t*)0x7fff001fee04 = t465;
    *(uint8_t*)0x7fff001fee03 = t466;
    *(uint8_t*)0x7fff001fee02 = t467;
    *(uint8_t*)0x7fff001fee01 = t468;
    *(uint64_t*)0x7fff001fee00 = v6244;

    // 0x141249112: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6267;

    // 0x14124915f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141249167: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412491c1: cmp qword ptr [rbp - 0x68], rax
    *(bytes<0>*)<sym> = v6188;

    // 0x1412491c9: cmp r15, rax
    *(bytes<0>*)<sym> = v6287;

    // 0x1412491d6: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412491dd: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412491f6: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141249204: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t469;
    *(uint8_t*)0x7fff001fee46 = t470;
    *(uint8_t*)0x7fff001fee45 = t471;
    *(uint8_t*)0x7fff001fee44 = t472;
    *(uint8_t*)0x7fff001fee43 = t473;
    *(uint8_t*)0x7fff001fee42 = t474;
    *(uint8_t*)0x7fff001fee41 = t475;
    *(uint64_t*)0x7fff001fee40 = v6655;

    // 0x14124920b: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
    *(uint64_t*)0x7fff001fee48 = v6668;

    // 0x141249266: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
    *(uint64_t*)0x7fff001fee70 = v6810;

    // 0x1412492c4: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6910;

    // 0x141249304: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t490;
    *(uint8_t*)0x7fff001feece = t491;
    *(uint8_t*)0x7fff001feecd = t492;
    *(uint8_t*)0x7fff001feecc = t493;
    *(uint8_t*)0x7fff001feecb = t494;
    *(uint8_t*)0x7fff001feeca = t495;
    *(uint8_t*)0x7fff001feec9 = t496;
    *(uint64_t*)0x7fff001feec8 = v6991;

    // 0x14124930b: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v6973;

    // 0x141249327: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
    *(uint64_t*)0x7fff001fef30 = v7037;

    // 0x141249384: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v7152;

    // 0x141249414: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v7301;

    // 0x14124944d: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint8_t*)0x7fff001fefe3 = t529;
    *(uint8_t*)0x7fff001fefe2 = t530;
    *(uint8_t*)0x7fff001fefe1 = t531;
    *(uint64_t*)0x7fff001fefe0 = v7356;

    // 0x1403fef28: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1403fef2d;

    // 0x1403fef35: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1403fef39;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t532;
    *(uint8_t*)0x7fff001feff6 = t533;
    *(uint8_t*)0x7fff001feff5 = t534;
    *(uint8_t*)0x7fff001feff4 = t535;
    *(uint8_t*)0x7fff001feff3 = t536;
    *(uint8_t*)0x7fff001feff2 = t537;
    *(uint8_t*)0x7fff001feff1 = t538;
    *(uint64_t*)0x7fff001feff0 = v7597;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t539;
    *(uint8_t*)0x7fff001fefee = t540;
    *(uint8_t*)0x7fff001fefed = t541;
    *(uint8_t*)0x7fff001fefec = t542;
    *(uint8_t*)0x7fff001fefeb = t543;
    *(uint8_t*)0x7fff001fefea = t544;
    *(uint8_t*)0x7fff001fefe9 = t545;
    *(uint64_t*)0x7fff001fefe8 = v7605;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v7637;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v7635;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0e7 = t560;
    *(uint8_t*)0x7fff001ff0e6 = t561;
    *(uint8_t*)0x7fff001ff0e5 = t562;
    *(uint8_t*)0x7fff001ff0e4 = t563;
    *(uint8_t*)0x7fff001ff0e3 = t564;
    *(uint8_t*)0x7fff001ff0e2 = t565;
    *(uint8_t*)0x7fff001ff0e1 = t566;
    *(uint64_t*)0x7fff001ff0e0 = v7591;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x32d9e8de9b333fe2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t567;
    *(uint8_t*)0x32d9e8de9b333fe2 = t567;

    // 0x32d9e8de9b333fe4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t568;
    *(uint8_t*)0x32d9e8de9b333fe2 = t568;

    // 0x32d9e8de9b333fe6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t569;
    *(uint8_t*)0x32d9e8de9b333fe2 = t569;

    // 0x32d9e8de9b333fe8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t570;
    *(uint8_t*)0x32d9e8de9b333fe2 = t570;

    // 0x32d9e8de9b333fea: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t571;
    *(uint8_t*)0x32d9e8de9b333fe2 = t571;

    // 0x32d9e8de9b333fec: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t572;
    *(uint8_t*)0x32d9e8de9b333fe2 = t572;

    // 0x32d9e8de9b333fee: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t573;
    *(uint8_t*)0x32d9e8de9b333fe2 = t573;

    // 0x32d9e8de9b333ff0: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t574;
    *(uint8_t*)0x32d9e8de9b333fe2 = t574;

    // 0x32d9e8de9b333ff2: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t575;
    *(uint8_t*)0x32d9e8de9b333fe2 = t575;

    // 0x32d9e8de9b333ff4: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t576;
    *(uint8_t*)0x32d9e8de9b333fe2 = t576;

    // 0x32d9e8de9b333ff6: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t577;
    *(uint8_t*)0x32d9e8de9b333fe2 = t577;

    // 0x32d9e8de9b333ff8: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t578;
    *(uint8_t*)0x32d9e8de9b333fe2 = t578;

    // 0x32d9e8de9b333ffa: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t579;
    *(uint8_t*)0x32d9e8de9b333fe2 = t579;

    // 0x32d9e8de9b333ffc: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t580;
    *(uint8_t*)0x32d9e8de9b333fe2 = t580;

    // 0x32d9e8de9b333ffe: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t581;
    *(uint8_t*)0x32d9e8de9b333fe2 = t581;

    // 0x32d9e8de9b334000: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t582;
    *(uint8_t*)0x32d9e8de9b333fe2 = t582;

    // 0x32d9e8de9b334002: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t583;
    *(uint8_t*)0x32d9e8de9b333fe2 = t583;

    // 0x32d9e8de9b334004: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t584;
    *(uint8_t*)0x32d9e8de9b333fe2 = t584;

    // 0x32d9e8de9b334006: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t585;
    *(uint8_t*)0x32d9e8de9b333fe2 = t585;

    // 0x32d9e8de9b334008: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t586;
    *(uint8_t*)0x32d9e8de9b333fe2 = t586;

    // 0x32d9e8de9b33400a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t587;
    *(uint8_t*)0x32d9e8de9b333fe2 = t587;

    // 0x32d9e8de9b33400c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t588;
    *(uint8_t*)0x32d9e8de9b333fe2 = t588;

    // 0x32d9e8de9b33400e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t589;
    *(uint8_t*)0x32d9e8de9b333fe2 = t589;

    // 0x32d9e8de9b334010: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t590;
    *(uint8_t*)0x32d9e8de9b333fe2 = t590;

    // 0x32d9e8de9b334012: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t591;
    *(uint8_t*)0x32d9e8de9b333fe2 = t591;

    // 0x32d9e8de9b334014: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t592;
    *(uint8_t*)0x32d9e8de9b333fe2 = t592;

    // 0x32d9e8de9b334016: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t593;
    *(uint8_t*)0x32d9e8de9b333fe2 = t593;

    // 0x32d9e8de9b334018: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t594;
    *(uint8_t*)0x32d9e8de9b333fe2 = t594;

    // 0x32d9e8de9b33401a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t595;
    *(uint8_t*)0x32d9e8de9b333fe2 = t595;

    // 0x32d9e8de9b33401c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t596;
    *(uint8_t*)0x32d9e8de9b333fe2 = t596;

    // 0x32d9e8de9b33401e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t597;
    *(uint8_t*)0x32d9e8de9b333fe2 = t597;

    // 0x32d9e8de9b334020: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t598;
    *(uint8_t*)0x32d9e8de9b333fe2 = t598;

    // 0x32d9e8de9b334022: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t599;
    *(uint8_t*)0x32d9e8de9b333fe2 = t599;

    // 0x32d9e8de9b334024: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t600;
    *(uint8_t*)0x32d9e8de9b333fe2 = t600;

    // 0x32d9e8de9b334026: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t601;
    *(uint8_t*)0x32d9e8de9b333fe2 = t601;

    // 0x32d9e8de9b334028: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t602;
    *(uint8_t*)0x32d9e8de9b333fe2 = t602;

    // 0x32d9e8de9b33402a: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t603;
    *(uint8_t*)0x32d9e8de9b333fe2 = t603;

    // 0x32d9e8de9b33402c: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t604;
    *(uint8_t*)0x32d9e8de9b333fe2 = t604;

    // 0x32d9e8de9b33402e: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t605;
    *(uint8_t*)0x32d9e8de9b333fe2 = t605;

    // 0x32d9e8de9b334030: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t606;
    *(uint8_t*)0x32d9e8de9b333fe2 = t606;

    // 0x32d9e8de9b334032: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t607;
    *(uint8_t*)0x32d9e8de9b333fe2 = t607;

    // 0x32d9e8de9b334034: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t608;
    *(uint8_t*)0x32d9e8de9b333fe2 = t608;

    // 0x32d9e8de9b334036: add byte ptr [rax], al
    *(uint8_t*)0x32d9e8de9b333fe2 = t609;
    *(uint8_t*)0x32d9e8de9b333fe2 = t609;
```
