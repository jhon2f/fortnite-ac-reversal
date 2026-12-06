# Devirtualized pseudocode — chain driver_14044fe51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044fe51` |
| seed | `0x835853a2de3efa5d` |
| insns_emulated | `1041` |
| expected_insns | `896` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 909 |
| raw mem_writes | 1475 |
| stmts after lifting | 2384 |
| constant-only writes before fold | 1234 |
| constant-only writes after fold  | 1234 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 665 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2824 & v2822)
    t2 = (0x8 + v2805)
    t3 = (v2833 & v2822)
    t4 = (v2805 >> 0x2a)
    t5 = zext<?>(v2857)
    t6 = (v2858 << 0x2a)
    t7 = (v2866 | v2835)
    t8 = (v2910 - v2873)
    t9 = (v3251 & 0xffffffffffffff00)
   t10 = (v3271 | v3264)
   t11 = (v3313 - v3273)
   t12 = (v3329 + v3321)
   t13 = (v3339 + v3273)
   t14 = (v3366 ^ v3364)
   t15 = (v3368 * v3364)
   t16 = (v3379 >> 0x3c)
   t17 = (v3405 >> 0x16)
   t18 = zext<?>(v3416)
   t19 = (v3409 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t20 = (v3419 ^ v3375)
   t21 = (v3435 ^ v3437)
   t22 = (v3439 * v3437)
   t23 = (v3450 >> 0x3c)
   t24 = (v3459 >> 0x16)
   t25 = zext<?>(v3470)
   t26 = (v3463 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t27 = (v3426 * v3364)
   t28 = (v3473 ^ v3446)
   t29 = (v3484 * v3437)
   t30 = (v3491 ^ v3480)
   t31 = (v3502 ^ v3504)
   t32 = (v3506 * v3504)
   t33 = (v3517 >> 0x3c)
   t34 = (v3526 >> 0x16)
   t35 = zext<?>(v3537)
   t36 = (v3530 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t37 = (v3547 ^ v3495)
   t38 = (v3540 ^ v3513)
   t39 = (v3556 * v3504)
   t40 = (v3563 ^ v3480)
   t41 = (v3574 ^ v3567)
   t42 = (v3576 | v3549)
   t43 = concat(0x0, ((v3595 == 1) ? 0x1 : 0x0))
   t44 = (v3599 ^ v3612)
   t45 = (v3614 * v3612)
   t46 = (v3625 >> 0x3c)
   t47 = (v3634 >> 0x16)
   t48 = zext<?>(v3645)
   t49 = (v3638 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t50 = (v3648 ^ v3621)
   t51 = (v3655 * v3612)
   t52 = (v3662 ^ v3480)
   t53 = concat(0x0, ((v3681 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3828)
   t55 = (v3847 * v3862)
   t56 = (v3879 * v3862)
   t57 = (v3887 * v3885)
   t58 = (v3881 + v3889)
   t59 = (v3889 - v3903)
   t60 = (v3950 * v3862)
   t61 = (v3957 + v3929)
   t62 = (v3362 ^ v3971)
   t63 = (v3973 * v3971)
   t64 = (v3984 >> 0x3c)
   t65 = (v3993 >> 0x16)
   t66 = zext<?>(v4004)
   t67 = (v3997 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t68 = (v4007 ^ v3980)
   t69 = (v4035 * v3971)
   t70 = (v4042 ^ v3480)
   t71 = (v4057 ^ v4053)
   t72 = (v4059 * v4053)
   t73 = (v4070 >> 0x3c)
   t74 = (v4095 >> 0x2a)
   t75 = zext<?>(v4106)
   t76 = (v4099 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t77 = (v4116 + v4046)
   t78 = (v4128 ^ v4126)
   t79 = (v4130 * v4126)
   t80 = (v4141 >> 0x3c)
   t81 = (v4150 >> 0x2a)
   t82 = zext<?>(v4161)
   t83 = (v4154 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t84 = (v4109 ^ v4066)
   t85 = (v4171 * v4053)
   t86 = (v4164 ^ v4137)
   t87 = (v4182 * v4126)
   t88 = (v4178 ^ v4189)
   t89 = (v4202 ^ v4200)
   t90 = (v4204 * v4200)
   t91 = (v4215 >> 0x3c)
   t92 = (v4224 >> 0x2a)
   t93 = zext<?>(v4235)
   t94 = (v4228 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t95 = (v4245 ^ v4193)
   t96 = (v4238 ^ v4211)
   t97 = (v4254 * v4200)
   t98 = (v4261 ^ v4189)
   t99 = (v4272 ^ v4265)
  t100 = (v4118 * v3849)
  t101 = (v4285 - v4281)
  t102 = (v4274 | v4247)
  t103 = concat(0xb975a446e596ab, ((v4304 == 1) ? 0x1 : 0x0))
  t104 = (v4310 ^ v4308)
  t105 = (v4312 * v4308)
  t106 = (v4323 >> 0x3c)
  t107 = (v4332 >> 0x2a)
  t108 = zext<?>(v4343)
  t109 = (v4336 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
  t110 = concat(0xb975a446e596ab, (((v4304 == 1) ? 0x1 : 0x0) & v2934))
  t111 = (v4346 ^ v4319)
  t112 = (v4360 * v4308)
  t113 = (v4367 ^ v4189)
  t114 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
  t115 = (v4401 ^ v4399)
  t116 = (v4403 * v4399)
  t117 = (v4414 >> 0x3c)
  t118 = (v4423 >> 0x2a)
  t119 = zext<?>(v4434)
  t120 = (v4427 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
  t121 = zext<?>(v4445)
  t122 = zext<?>(v4448)
  t123 = (v4437 ^ v4410)
  t124 = (v4469 * v4399)
  t125 = (v4476 ^ v4189)
  t126 = (v4295 + v4281)
  t127 = (v4506 - v4498)
  t128 = (v4516 + v4508)
  t129 = (v4518 * v4456)
  t130 = (v4591 + v4498)
  t131 = (v4682 - v4595)
  t132 = (v5058 - v4595)
  t133 = (v5060 - v4705)
  t134 = (v5080 ^ v5076)
  t135 = (v5082 * v5076)
  t136 = (v5093 >> 0x3c)
  t137 = (v5119 >> 0x28)
  t138 = zext<?>(v5130)
  t139 = (v5123 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
  t140 = (v5140 + v5068)
  t141 = (v5133 ^ v5089)
  t142 = (v5150 * v5076)
  t143 = (v5163 ^ v5161)
  t144 = (v5165 * v5161)
  t145 = (v5176 >> 0x3c)
  t146 = (v5185 >> 0x28)
  t147 = zext<?>(v5196)
  t148 = (v5189 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
  t149 = (v5199 ^ v5172)
  t150 = (v5206 * v5161)
  t151 = (v5213 ^ v5157)
  t152 = (v5224 ^ v5217)
  t153 = (v5235 ^ v5233)
  t154 = (v5237 * v5233)
  t155 = (v5248 >> 0x3c)
  t156 = (v5257 >> 0x28)
  t157 = zext<?>(v5268)
  t158 = (v5261 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t159 = (v5271 ^ v5244)
  t160 = (v5278 * v5233)
  t161 = (v5285 ^ v5157)
  t162 = (v5296 ^ v5289)
  t163 = (v5320 + v4595)
  t164 = (v5330 - v5322)
  t165 = (v5298 | v5226)
  t166 = concat(extract<63:8>(v5226), ((v5362 == 1) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v5226), 0x0)
  t168 = (v5375 ^ v5373)
  t169 = (v5377 * v5373)
  t170 = (v5388 >> 0x3c)
  t171 = (v5397 >> 0x28)
  t172 = zext<?>(v5408)
  t173 = (v5401 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t174 = (v5411 ^ v5384)
  t175 = (v5418 * v5373)
  t176 = (v5425 ^ v5157)
  t177 = concat(0x0, ((v5451 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5464)
  t179 = (v5469 * v5465)
  t180 = (v5491 * v5465)
  t181 = (v5465 * v5508)
  t182 = (v5510 + v5078)
  t183 = (v5514 ^ v5535)
  t184 = (v5537 * v5535)
  t185 = (v5548 >> 0x3c)
  t186 = (v5557 >> 0x28)
  t187 = zext<?>(v5568)
  t188 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t189 = (v5571 ^ v5544)
  t190 = (v5578 * v5535)
  t191 = (v5585 ^ v5157)
  t192 = (v5589 - v4595)
  t193 = (v5596 - v4705)
  t194 = (v5628 + v5620)
  t195 = (v5322 + v3694)
  t196 = (v5654 + v5646)
  t197 = (v5691 * v5698)
  t198 = (v5704 * v5706)
  t199 = (v5708 + v5700)
  t200 = (v5712 + v3903)
  t201 = (v5698 * v5706)
  t202 = (v5728 + v3929)
  t203 = (v5747 * v5749)
  t204 = (v5720 + v5751)
  t205 = (v5763 - v5751)
  t206 = (v5732 - v5751)
  t207 = (v5755 + v5783)
  t208 = (v5773 - v5783)
  t209 = (v5828 * v5830)
  t210 = (v5836 + v5832)
  t211 = (v5832 - v5848)
  t212 = (v5871 + v5863)
  t213 = (v5873 * v5749)
  t214 = (v5863 - v5881)
  t215 = (v5904 + v5896)
  t216 = (v5896 - v5914)
  t217 = (v5937 + v5929)
  t218 = (v5972 + v5964)
  t219 = (v5982 | v5749)
  t220 = (v5998 - v3759)
  t221 = (v6133 + v4480)
  t222 = (v6186 * v6188)
  t223 = (v6203 * v6205)
  t224 = (v6211 * v6205)
  t225 = (v6207 * v6217)
  t226 = (v6213 + v6221)
  t227 = (v6205 * v6248)
  t228 = (v6221 - v6233)
  t229 = (v6250 + v6254)
  t230 = (v6270 * v5749)
  t231 = (v6149 * v5749)
  t232 = (v6302 * v6188)
  t233 = (v6315 * v6313)
  t234 = (v6317 + v6190)
  t235 = (v6309 * v6329)
  t236 = (v6335 * v6188)
  t237 = (v6188 * v6313)
  t238 = (v6337 + v3772)
  t239 = (v6345 + v6331)
  t240 = (v6341 + v6331)
  t241 = (v6321 + v6369)
  t242 = (v6361 - v6369)
  t243 = (v6416 * v6418)
  t244 = (v6420 + v5476)
  t245 = (v6418 * v6432)
  t246 = (v6434 + v5516)
  t247 = (v6448 * v6450)
  t248 = (v6452 * v6456)
  t249 = (v6464 * v6450)
  t250 = (v6486 * v6450)
  t251 = (v6488 + v6460)
  t252 = (v6450 * v6500)
  t253 = (v6502 + v6460)
  t254 = (v6506 - v6530)
  t255 = (v6534 * v6514)
  t256 = (v6546 | v6528)
  t257 = (v6446 * v6548)
  t258 = (v6555 + v6424)
  t259 = (v6580 * v6521)
  t260 = (v6586 + v6582)
  t261 = (v6588 * v2805)
  t262 = (v6611 * v6613)
  t263 = (v6458 * v6700)
  t264 = (v6702 + v6471)
  t265 = (v6706 + v6530)
  t266 = (v6542 + v6714)
  t267 = (v6797 * v6804)
  t268 = (v6219 * v6248)
  t269 = (v6810 + v6806)
  t270 = (v6814 + v6233)
  t271 = (v6830 * v6804)
  t272 = (v6837 + v2818)
  t273 = (v6841 + v6155)
  t274 = (v6849 + v6254)
  t275 = (v6857 - v6865)
  t276 = (v6875 + v6867)
  t277 = (v6822 + v6865)
  t278 = (v6262 - v6865)
  t279 = (v6889 + v6885)
  t280 = (v6897 - v6885)
  t281 = (v6952 - v6960)
  t282 = (v6972 + v6970)
  t283 = (v6986 + v6960)
  t284 = (v7002 + v6994)
  t285 = (v6615 + v3300)
  t286 = (v7031 + v5848)
  t287 = (v7039 + v5881)
  t288 = (v7047 + v5914)
  t289 = (v7079 + v7071)
  t290 = (v7081 + v5668)
  t291 = (v7398 * v7396)
  t292 = (v7404 >> 0x20)
  t293 = (v7413 >> 0x3c)
  t294 = (v7406 >> (zext<64>(extract<7:0>(v7415)) & 0x3f))
  t295 = (v7422 ^ v7400)
  t296 = (v7431 * v7396)
  t297 = (v7438 ^ v7394)
  t298 = (v7449 * v7442)
  t299 = (v7455 ^ v7451)
  t300 = concat(extract<63:8>(v7457), 0x0)
  t301 = concat(extract<63:8>(v7457), 0x8)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2805)
  t387 = extract<55:48>(v2805)
  t388 = extract<47:40>(v2805)
  t389 = extract<39:32>(v2805)
  t390 = extract<31:24>(v2805)
  t391 = extract<23:16>(v2805)
  t392 = extract<15:8>(v2805)
  t393 = (v2835 - v2826)
  t394 = (extract<31:0>(v2842) + zext<?>(v2851))
  t395 = extract<63:56>(v3251)
  t396 = extract<55:48>(v3251)
  t397 = extract<47:40>(v3251)
  t398 = extract<39:32>(v3251)
  t399 = extract<31:24>(v3251)
  t400 = extract<23:16>(v3251)
  t401 = extract<15:8>(v3251)
  t402 = extract<63:56>(v3343)
  t403 = extract<55:48>(v3343)
  t404 = extract<47:40>(v3343)
  t405 = extract<39:32>(v3343)
  t406 = extract<31:24>(v3343)
  t407 = extract<23:16>(v3343)
  t408 = extract<15:8>(v3343)
  t409 = extract<31:0>(v3381)
  t410 = extract<31:0>(v3452)
  t411 = extract<31:0>(v3519)
  t412 = extract<63:56>(v3362)
  t413 = extract<55:48>(v3362)
  t414 = extract<47:40>(v3362)
  t415 = extract<39:32>(v3362)
  t416 = extract<31:24>(v3362)
  t417 = extract<23:16>(v3362)
  t418 = extract<15:8>(v3362)
  t419 = extract<31:0>(v3627)
  t420 = (v3666 - v3673)
  t421 = extract<63:56>(v3707)
  t422 = extract<55:48>(v3707)
  t423 = extract<47:40>(v3707)
  t424 = extract<39:32>(v3707)
  t425 = extract<31:24>(v3707)
  t426 = extract<23:16>(v3707)
  t427 = extract<15:8>(v3707)
  t428 = extract<63:56>(v3720)
  t429 = extract<55:48>(v3720)
  t430 = extract<47:40>(v3720)
  t431 = extract<39:32>(v3720)
  t432 = extract<31:24>(v3720)
  t433 = extract<23:16>(v3720)
  t434 = extract<15:8>(v3720)
  t435 = extract<63:56>(v3746)
  t436 = extract<55:48>(v3746)
  t437 = extract<47:40>(v3746)
  t438 = extract<39:32>(v3746)
  t439 = extract<31:24>(v3746)
  t440 = extract<23:16>(v3746)
  t441 = extract<15:8>(v3746)
  t442 = extract<63:56>(v3759)
  t443 = extract<55:48>(v3759)
  t444 = extract<47:40>(v3759)
  t445 = extract<39:32>(v3759)
  t446 = extract<31:24>(v3759)
  t447 = extract<23:16>(v3759)
  t448 = extract<15:8>(v3759)
  t449 = extract<63:56>(v3772)
  t450 = extract<55:48>(v3772)
  t451 = extract<47:40>(v3772)
  t452 = extract<39:32>(v3772)
  t453 = extract<31:24>(v3772)
  t454 = extract<23:16>(v3772)
  t455 = extract<15:8>(v3772)
  t456 = extract<63:56>(v3785)
  t457 = extract<55:48>(v3785)
  t458 = extract<47:40>(v3785)
  t459 = extract<39:32>(v3785)
  t460 = extract<31:24>(v3785)
  t461 = extract<23:16>(v3785)
  t462 = extract<15:8>(v3785)
  t463 = (extract<31:0>(v3826) & extract<31:0>(v3597))
  t464 = extract<63:56>(v3829)
  t465 = extract<55:48>(v3829)
  t466 = extract<47:40>(v3829)
  t467 = extract<39:32>(v3829)
  t468 = extract<31:24>(v3828)
  t469 = extract<23:16>(v3828)
  t470 = extract<15:8>(v3828)
  t471 = extract<63:56>(v3864)
  t472 = extract<55:48>(v3864)
  t473 = extract<47:40>(v3864)
  t474 = extract<39:32>(v3864)
  t475 = extract<31:24>(v3864)
  t476 = extract<23:16>(v3864)
  t477 = extract<15:8>(v3864)
  t478 = extract<63:56>(v3903)
  t479 = extract<55:48>(v3903)
  t480 = extract<47:40>(v3903)
  t481 = extract<39:32>(v3903)
  t482 = extract<31:24>(v3903)
  t483 = extract<23:16>(v3903)
  t484 = extract<15:8>(v3903)
  t485 = extract<63:56>(v3929)
  t486 = extract<55:48>(v3929)
  t487 = extract<47:40>(v3929)
  t488 = extract<39:32>(v3929)
  t489 = extract<31:24>(v3929)
  t490 = extract<23:16>(v3929)
  t491 = extract<15:8>(v3929)
  t492 = extract<31:0>(v3986)
  t493 = extract<63:56>(v4016)
  t494 = extract<55:48>(v4016)
  t495 = extract<47:40>(v4016)
  t496 = extract<39:32>(v4016)
  t497 = extract<31:24>(v4016)
  t498 = extract<23:16>(v4016)
  t499 = extract<15:8>(v4016)
  t500 = extract<31:0>(v4072)
  t501 = extract<31:0>(v4143)
  t502 = extract<31:0>(v4217)
  t503 = extract<31:0>(v4325)
  t504 = (v4371 - v4378)
  t505 = extract<31:0>(v4416)
  t506 = (((v4304 == 1) ? 0x1 : 0x0) & v2934)
  t507 = zext<?>(v4444)
  t508 = (extract<31:0>(v4397) & v4445)
  t509 = extract<63:56>(v4449)
  t510 = extract<55:48>(v4449)
  t511 = extract<47:40>(v4449)
  t512 = extract<39:32>(v4449)
  t513 = extract<31:24>(v4448)
  t514 = extract<23:16>(v4448)
  t515 = extract<15:8>(v4448)
  t516 = extract<63:56>(v4480)
  t517 = extract<55:48>(v4480)
  t518 = extract<47:40>(v4480)
  t519 = extract<39:32>(v4480)
  t520 = extract<31:24>(v4480)
  t521 = extract<23:16>(v4480)
  t522 = extract<15:8>(v4480)
  t523 = extract<63:56>(v4893)
  t524 = extract<55:48>(v4893)
  t525 = extract<47:40>(v4893)
  t526 = extract<39:32>(v4893)
  t527 = extract<31:24>(v4893)
  t528 = extract<23:16>(v4893)
  t529 = extract<15:8>(v4893)
  t530 = extract<31:0>(v5095)
  t531 = extract<31:0>(v5178)
  t532 = extract<31:0>(v5250)
  t533 = extract<31:0>(v5390)
  t534 = (v5429 - v5436)
  t535 = extract<31:0>(v3362)
  t536 = extract<63:56>(v5476)
  t537 = extract<55:48>(v5476)
  t538 = extract<47:40>(v5476)
  t539 = extract<39:32>(v5476)
  t540 = extract<31:24>(v5476)
  t541 = extract<23:16>(v5476)
  t542 = extract<15:8>(v5476)
  t543 = extract<63:56>(v5493)
  t544 = extract<55:48>(v5493)
  t545 = extract<47:40>(v5493)
  t546 = extract<39:32>(v5493)
  t547 = extract<31:24>(v5493)
  t548 = extract<23:16>(v5493)
  t549 = extract<15:8>(v5493)
  t550 = extract<63:56>(v5516)
  t551 = extract<55:48>(v5516)
  t552 = extract<47:40>(v5516)
  t553 = extract<39:32>(v5516)
  t554 = extract<31:24>(v5516)
  t555 = extract<23:16>(v5516)
  t556 = extract<15:8>(v5516)
  t557 = extract<31:0>(v5550)
  t558 = extract<63:56>(v5668)
  t559 = extract<55:48>(v5668)
  t560 = extract<47:40>(v5668)
  t561 = extract<39:32>(v5668)
  t562 = extract<31:24>(v5668)
  t563 = extract<23:16>(v5668)
  t564 = extract<15:8>(v5668)
  t565 = extract<63:56>(v5848)
  t566 = extract<55:48>(v5848)
  t567 = extract<47:40>(v5848)
  t568 = extract<39:32>(v5848)
  t569 = extract<31:24>(v5848)
  t570 = extract<23:16>(v5848)
  t571 = extract<15:8>(v5848)
  t572 = extract<63:56>(v5881)
  t573 = extract<55:48>(v5881)
  t574 = extract<47:40>(v5881)
  t575 = extract<39:32>(v5881)
  t576 = extract<31:24>(v5881)
  t577 = extract<23:16>(v5881)
  t578 = extract<15:8>(v5881)
  t579 = extract<63:56>(v5914)
  t580 = extract<55:48>(v5914)
  t581 = extract<47:40>(v5914)
  t582 = extract<39:32>(v5914)
  t583 = extract<31:24>(v5914)
  t584 = extract<23:16>(v5914)
  t585 = extract<15:8>(v5914)
  t586 = extract<63:56>(v5676)
  t587 = extract<55:48>(v5676)
  t588 = extract<47:40>(v5676)
  t589 = extract<39:32>(v5676)
  t590 = extract<31:24>(v5676)
  t591 = extract<23:16>(v5676)
  t592 = extract<15:8>(v5676)
  t593 = extract<63:56>(v6080)
  t594 = extract<55:48>(v6080)
  t595 = extract<47:40>(v6080)
  t596 = extract<39:32>(v6080)
  t597 = extract<31:24>(v6080)
  t598 = extract<23:16>(v6080)
  t599 = extract<15:8>(v6080)
  t600 = extract<63:56>(v6233)
  t601 = extract<55:48>(v6233)
  t602 = extract<47:40>(v6233)
  t603 = extract<39:32>(v6233)
  t604 = extract<31:24>(v6233)
  t605 = extract<23:16>(v6233)
  t606 = extract<15:8>(v6233)
  t607 = extract<63:56>(v6272)
  t608 = extract<55:48>(v6272)
  t609 = extract<47:40>(v6272)
  t610 = extract<39:32>(v6272)
  t611 = extract<31:24>(v6272)
  t612 = extract<23:16>(v6272)
  t613 = extract<15:8>(v6272)
  t614 = extract<63:56>(v6287)
  t615 = extract<55:48>(v6287)
  t616 = extract<47:40>(v6287)
  t617 = extract<39:32>(v6287)
  t618 = extract<31:24>(v6287)
  t619 = extract<23:16>(v6287)
  t620 = extract<15:8>(v6287)
  t621 = extract<63:56>(v6393)
  t622 = extract<55:48>(v6393)
  t623 = extract<47:40>(v6393)
  t624 = extract<39:32>(v6393)
  t625 = extract<31:24>(v6393)
  t626 = extract<23:16>(v6393)
  t627 = extract<15:8>(v6393)
  t628 = extract<63:56>(v6471)
  t629 = extract<55:48>(v6471)
  t630 = extract<47:40>(v6471)
  t631 = extract<39:32>(v6471)
  t632 = extract<31:24>(v6471)
  t633 = extract<23:16>(v6471)
  t634 = extract<15:8>(v6471)
  t635 = extract<63:56>(v6559)
  t636 = extract<55:48>(v6559)
  t637 = extract<47:40>(v6559)
  t638 = extract<39:32>(v6559)
  t639 = extract<31:24>(v6559)
  t640 = extract<23:16>(v6559)
  t641 = extract<15:8>(v6559)
  t642 = extract<63:56>(v6596)
  t643 = extract<55:48>(v6596)
  t644 = extract<47:40>(v6596)
  t645 = extract<39:32>(v6596)
  t646 = extract<31:24>(v6596)
  t647 = extract<23:16>(v6596)
  t648 = extract<15:8>(v6596)
  t649 = extract<63:56>(v6722)
  t650 = extract<55:48>(v6722)
  t651 = extract<47:40>(v6722)
  t652 = extract<39:32>(v6722)
  t653 = extract<31:24>(v6722)
  t654 = extract<23:16>(v6722)
  t655 = extract<15:8>(v6722)
  t656 = extract<63:56>(v6743)
  t657 = extract<55:48>(v6743)
  t658 = extract<47:40>(v6743)
  t659 = extract<39:32>(v6743)
  t660 = extract<31:24>(v6743)
  t661 = extract<23:16>(v6743)
  t662 = extract<15:8>(v6743)
  t663 = extract<63:56>(v6778)
  t664 = extract<55:48>(v6778)
  t665 = extract<47:40>(v6778)
  t666 = extract<39:32>(v6778)
  t667 = extract<31:24>(v6778)
  t668 = extract<23:16>(v6778)
  t669 = extract<15:8>(v6778)
  t670 = extract<63:56>(v6925)
  t671 = extract<55:48>(v6925)
  t672 = extract<47:40>(v6925)
  t673 = extract<39:32>(v6925)
  t674 = extract<31:24>(v6925)
  t675 = extract<23:16>(v6925)
  t676 = extract<15:8>(v6925)
  t677 = extract<63:56>(v7012)
  t678 = extract<55:48>(v7012)
  t679 = extract<47:40>(v7012)
  t680 = extract<39:32>(v7012)
  t681 = extract<31:24>(v7012)
  t682 = extract<23:16>(v7012)
  t683 = extract<15:8>(v7012)
  t684 = extract<63:56>(v7161)
  t685 = extract<55:48>(v7161)
  t686 = extract<47:40>(v7161)
  t687 = extract<39:32>(v7161)
  t688 = extract<31:24>(v7161)
  t689 = extract<23:16>(v7161)
  t690 = extract<15:8>(v7161)
  t691 = extract<63:56>(v7137)
  t692 = extract<55:48>(v7137)
  t693 = extract<47:40>(v7137)
  t694 = extract<39:32>(v7137)
  t695 = extract<31:24>(v7137)
  t696 = extract<23:16>(v7137)
  t697 = extract<15:8>(v7137)
  t698 = extract<63:56>(v7159)
  t699 = extract<55:48>(v7159)
  t700 = extract<47:40>(v7159)
  t701 = extract<39:32>(v7159)
  t702 = extract<31:24>(v7159)
  t703 = extract<23:16>(v7159)
  t704 = extract<15:8>(v7159)
  t705 = extract<63:56>(v7145)
  t706 = extract<55:48>(v7145)
  t707 = extract<47:40>(v7145)
  t708 = extract<39:32>(v7145)
  t709 = extract<31:24>(v7145)
  t710 = extract<23:16>(v7145)
  t711 = extract<15:8>(v7145)
  t712 = extract<63:56>(v7177)
  t713 = extract<55:48>(v7177)
  t714 = extract<47:40>(v7177)
  t715 = extract<39:32>(v7177)
  t716 = extract<31:24>(v7177)
  t717 = extract<23:16>(v7177)
  t718 = extract<15:8>(v7177)
  t719 = extract<63:56>(v7175)
  t720 = extract<55:48>(v7175)
  t721 = extract<47:40>(v7175)
  t722 = extract<39:32>(v7175)
  t723 = extract<31:24>(v7175)
  t724 = extract<23:16>(v7175)
  t725 = extract<15:8>(v7175)
  t726 = (v7457 - 0x40)
  t727 = (v7457 - 0x320)
  t728 = extract<63:56>(v7392)
  t729 = extract<55:48>(v7392)
  t730 = extract<47:40>(v7392)
  t731 = extract<39:32>(v7392)
  t732 = extract<31:24>(v7392)
  t733 = extract<23:16>(v7392)
  t734 = extract<15:8>(v7392)
  t735 = extract<63:56>(v7457)
  t736 = extract<55:48>(v7457)
  t737 = extract<47:40>(v7457)
  t738 = extract<39:32>(v7457)
  t739 = extract<31:24>(v7457)
  t740 = extract<23:16>(v7457)
  t741 = extract<15:8>(v7457)
  t742 = extract<63:56>(v7394)
  t743 = extract<55:48>(v7394)
  t744 = extract<47:40>(v7394)
  t745 = extract<39:32>(v7394)
  t746 = extract<31:24>(v7394)
  t747 = extract<23:16>(v7394)
  t748 = extract<15:8>(v7394)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140221dd7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a57244: mov rbp, rsp
    rbp = v2783;

    // 0x141a5724e: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141a5725d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141a57265: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x141a57277: mov rcx, r9
    rcx = v2805;

    // 0x141a5727a: and rcx, rax
    rcx = t1;

    // 0x141a5727d: lea rdx, [r9 + 8]
    rdx = t2;

    // 0x141a57281: and rdx, rax
    rdx = t3;

    // 0x141a57284: shr r9, 0x2a
    r9 = t4;

    // 0x141a5728b: adc r9d, 0
    r9 = t5;

    // 0x141a5728f: shl r9, 0x2a
    r9 = t6;

    // 0x141a57293: or r9, rdx
    r9 = t7;

    // 0x141a572c6: mov r10, rax
    r10 = v2908;

    // 0x141a572c9: sub r10, r9
    r10 = t8;

    // 0x141a572cc: imul r10, rcx
    r10 = v2912;

    // 0x141a572d0: mov r13, rcx
    r13 = v2906;

    // 0x141a572e7: mov rcx, rax
    rcx = v2946;

    // 0x141a5730e: mov rbx, r11
    rbx = v2991;

    // 0x141a57325: mov r14, r11
    r14 = v3012;

    // 0x141a57343: mov rcx, r11
    rcx = v3033;

    // 0x141a57346: or rcx, rbx
    rcx = v2993;

    // 0x141a57354: mov r11, r8
    r11 = v2818;

    // 0x141a5735e: add rsi, rcx
    rsi = v3070;

    // 0x141a5737e: mov rax, rcx
    rax = v3118;

    // 0x141a57381: imul rax, r13
    rax = v3126;

    // 0x141a573b2: imul r8, r14
    r8 = v3159;

    // 0x141a573c0: add r15, rcx
    r15 = v3214;

    // 0x141a573c9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141a573d2: and rcx, 0xffffffffffffff00
    rcx = t9;

    // 0x141a573dc: or rax, rcx
    rax = t10;

    // 0x141a573f0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a57402: sub rcx, rax
    rcx = t11;

    // 0x141a5740f: add rdx, rcx
    rdx = t12;

    // 0x141a57412: imul rdx, r14
    rdx = v3331;

    // 0x141a57416: add rdx, rax
    rdx = t13;

    // 0x141a5741d: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141a5742f: mov r14, r8
    r14 = v3362;

    // 0x141a57432: xor r14, rbx
    r14 = t14;

    // 0x141a57435: imul r14, rbx
    r14 = t15;

    // 0x141a57439: mov rdx, r14
    rdx = v3375;

    // 0x141a5743c: shr rdx, 0x3c
    rdx = t16;

    // 0x141a57446: mov r11, r14
    r11 = v3375;

    // 0x141a5744b: shr r11, cl
    r11 = t17;

    // 0x141a5744e: mov ecx, edx
    rcx = t18;

    // 0x141a57450: shr r11, cl
    r11 = t19;

    // 0x141a57453: xor r11, r14
    r11 = t20;

    // 0x141a57456: mov rdi, r12
    rdi = v2673;

    // 0x141a57459: mov r12, r8
    r12 = v3362;

    // 0x141a57466: xor r12, r13
    r12 = t21;

    // 0x141a57469: imul r12, r13
    r12 = t22;

    // 0x141a5746d: mov rdx, r12
    rdx = v3446;

    // 0x141a57470: shr rdx, 0x3c
    rdx = t23;

    // 0x141a57474: mov r14, r12
    r14 = v3446;

    // 0x141a57479: shr r14, cl
    r14 = t24;

    // 0x141a5747c: mov ecx, edx
    rcx = t25;

    // 0x141a5747e: shr r14, cl
    r14 = t26;

    // 0x141a57481: imul r11, rbx
    r11 = t27;

    // 0x141a57485: xor r14, r12
    r14 = t28;

    // 0x141a57488: imul r14, r13
    r14 = t29;

    // 0x141a5748c: xor r14, r11
    r14 = t30;

    // 0x141a5748f: mov rbx, r8
    rbx = v3362;

    // 0x141a5749c: xor rbx, r12
    rbx = t31;

    // 0x141a5749f: imul rbx, r12
    rbx = t32;

    // 0x141a574a3: mov rdx, rbx
    rdx = v3513;

    // 0x141a574a6: shr rdx, 0x3c
    rdx = t33;

    // 0x141a574aa: mov r13, rbx
    r13 = v3513;

    // 0x141a574af: shr r13, cl
    r13 = t34;

    // 0x141a574b2: mov ecx, edx
    rcx = t35;

    // 0x141a574b4: shr r13, cl
    r13 = t36;

    // 0x141a574c1: xor rcx, r14
    rcx = t37;

    // 0x141a574c4: xor r13, rbx
    r13 = t38;

    // 0x141a574c7: imul r13, r12
    r13 = t39;

    // 0x141a574cb: xor r13, r11
    r13 = t40;

    // 0x141a574d8: xor rdx, r13
    rdx = t41;

    // 0x141a574dd: or rdx, rcx
    rdx = t42;

    // 0x141a574e0: sete bl
    rbx = t43;

    // 0x141a574e3: mov r14, r8
    r14 = v3362;

    // 0x141a574f4: xor r14, r12
    r14 = t44;

    // 0x141a574f7: imul r14, r12
    r14 = t45;

    // 0x141a574fb: mov rdx, r14
    rdx = v3621;

    // 0x141a574fe: shr rdx, 0x3c
    rdx = t46;

    // 0x141a57502: mov r13, r14
    r13 = v3621;

    // 0x141a57507: shr r13, cl
    r13 = t47;

    // 0x141a5750a: mov ecx, edx
    rcx = t48;

    // 0x141a5750c: shr r13, cl
    r13 = t49;

    // 0x141a5750f: xor r13, r14
    r13 = t50;

    // 0x141a57512: imul r13, r12
    r13 = t51;

    // 0x141a57516: xor r13, r11
    r13 = t52;

    // 0x141a5752a: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x141a57534: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x141a5753f: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2054;

    // 0x141a57547: mov rcx, qword ptr [rdi + 0xf0]
    rcx = v2406;

    // 0x141a57555: mov rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x141a57563: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x141a57571: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x141a5757f: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x141a5758d: mov rcx, qword ptr [rdi + 0x198]
    rcx = v2729;

    // 0x141a575ab: sete dl
    rdx = t53;

    // 0x141a575ae: and edx, ebx
    rdx = t54;

    // 0x141a575b0: mov rcx, qword ptr [rbp - 8]
    rcx = v2906;

    // 0x141a575b4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2820;

    // 0x141a575bb: mov rdi, rdx
    rdi = v3829;

    // 0x141a575be: mov rbx, rdx
    rbx = v3829;

    // 0x141a575c8: mov r10, qword ptr [rbp - 0x20]
    r10 = v3251;

    // 0x141a575cc: imul rdi, r10
    rdi = t55;

    // 0x141a575de: imul r9, r10
    r9 = t56;

    // 0x141a575ec: mov rdx, rdi
    rdx = v3864;

    // 0x141a575ef: imul rdx, r14
    rdx = t57;

    // 0x141a575f3: add r9, rdx
    r9 = t58;

    // 0x141a575f9: imul r9, rdi
    r9 = v3893;

    // 0x141a57608: sub rdx, r9
    rdx = t59;

    // 0x141a5761c: imul rcx, r10
    rcx = t60;

    // 0x141a57620: add rcx, rdx
    rcx = t61;

    // 0x141a57623: mov r12, rcx
    r12 = v3961;

    // 0x141a57630: xor r8, r14
    r8 = t62;

    // 0x141a57633: imul r8, r14
    r8 = t63;

    // 0x141a57637: mov rdx, r8
    rdx = v3980;

    // 0x141a5763a: shr rdx, 0x3c
    rdx = t64;

    // 0x141a5763e: mov r9, r8
    r9 = v3980;

    // 0x141a57643: shr r9, cl
    r9 = t65;

    // 0x141a57646: mov ecx, edx
    rcx = t66;

    // 0x141a57648: shr r9, cl
    r9 = t67;

    // 0x141a57655: add r12, qword ptr [rax + rsi]
    r12 = v3969;

    // 0x141a5765d: xor r9, r8
    r9 = t68;

    // 0x141a57660: imul r9, r14
    r9 = t69;

    // 0x141a57664: xor r9, r11
    r9 = t70;

    // 0x141a57671: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2805;

    // 0x141a57678: mov r14, r8
    r14 = v4055;

    // 0x141a5767b: xor r14, r11
    r14 = t71;

    // 0x141a5767e: imul r14, r11
    r14 = t72;

    // 0x141a57682: mov rdx, r14
    rdx = v4066;

    // 0x141a57685: shr rdx, 0x3c
    rdx = t73;

    // 0x141a57690: mov r10, r14
    r10 = v4066;

    // 0x141a57695: shr r10, cl
    r10 = t74;

    // 0x141a57698: mov ecx, edx
    rcx = t75;

    // 0x141a5769a: shr r10, cl
    r10 = t76;

    // 0x141a576a7: add rsi, r9
    rsi = t77;

    // 0x141a576b4: mov r13, r8
    r13 = v4055;

    // 0x141a576b7: xor r13, r12
    r13 = t78;

    // 0x141a576ba: imul r13, r12
    r13 = t79;

    // 0x141a576be: mov rdx, r13
    rdx = v4137;

    // 0x141a576c1: shr rdx, 0x3c
    rdx = t80;

    // 0x141a576c5: mov r9, r13
    r9 = v4137;

    // 0x141a576ca: shr r9, cl
    r9 = t81;

    // 0x141a576cd: mov ecx, edx
    rcx = t82;

    // 0x141a576cf: shr r9, cl
    r9 = t83;

    // 0x141a576d2: xor r10, r14
    r10 = t84;

    // 0x141a576d5: imul r10, r11
    r10 = t85;

    // 0x141a576d9: xor r9, r13
    r9 = t86;

    // 0x141a576dc: imul r9, r12
    r9 = t87;

    // 0x141a576e0: xor r10, r9
    r10 = t88;

    // 0x141a576ed: mov r14, r8
    r14 = v4055;

    // 0x141a576f0: xor r14, r11
    r14 = t89;

    // 0x141a576f3: imul r14, r11
    r14 = t90;

    // 0x141a576f7: mov rdx, r14
    rdx = v4211;

    // 0x141a576fa: shr rdx, 0x3c
    rdx = t91;

    // 0x141a576fe: mov r12, r14
    r12 = v4211;

    // 0x141a57703: shr r12, cl
    r12 = t92;

    // 0x141a57706: mov ecx, edx
    rcx = t93;

    // 0x141a57708: shr r12, cl
    r12 = t94;

    // 0x141a57715: xor rcx, r10
    rcx = t95;

    // 0x141a57718: xor r12, r14
    r12 = t96;

    // 0x141a5771b: imul r12, r11
    r12 = t97;

    // 0x141a5771f: xor r12, r9
    r12 = t98;

    // 0x141a5772c: xor rdx, r12
    rdx = t99;

    // 0x141a5772f: imul rsi, rbx
    rsi = t100;

    // 0x141a5773d: sub r10, rsi
    r10 = t101;

    // 0x141a57740: imul r10, rdi
    r10 = v4287;

    // 0x141a57744: or rdx, rcx
    rdx = t102;

    // 0x141a57747: sete r11b
    r11 = t103;

    // 0x141a57755: mov r12, r8
    r12 = v4055;

    // 0x141a57758: xor r12, r14
    r12 = t104;

    // 0x141a5775b: imul r12, r14
    r12 = t105;

    // 0x141a5775f: mov rdx, r12
    rdx = v4319;

    // 0x141a57762: shr rdx, 0x3c
    rdx = t106;

    // 0x141a57766: mov r13, r12
    r13 = v4319;

    // 0x141a5776b: shr r13, cl
    r13 = t107;

    // 0x141a5776e: mov ecx, edx
    rcx = t108;

    // 0x141a57770: shr r13, cl
    r13 = t109;

    // 0x141a57773: and r11b, byte ptr [rbp - 8]
    r11 = t110;

    // 0x141a57777: xor r13, r12
    r13 = t111;

    // 0x141a5777a: imul r13, r14
    r13 = t112;

    // 0x141a5777e: xor r13, r9
    r13 = t113;

    // 0x141a57790: sete dl
    rdx = t114;

    // 0x141a57793: mov r12, rdx
    r12 = v4395;

    // 0x141a577a0: mov r14, r8
    r14 = v4055;

    // 0x141a577a3: xor r14, rdi
    r14 = t115;

    // 0x141a577a6: imul r14, rdi
    r14 = t116;

    // 0x141a577aa: mov rdx, r14
    rdx = v4410;

    // 0x141a577ad: shr rdx, 0x3c
    rdx = t117;

    // 0x141a577b1: mov r8, r14
    r8 = v4410;

    // 0x141a577b6: shr r8, cl
    r8 = t118;

    // 0x141a577b9: mov ecx, edx
    rcx = t119;

    // 0x141a577bb: shr r8, cl
    r8 = t120;

    // 0x141a577be: movzx eax, r11b
    rax = t121;

    // 0x141a577c2: and r12d, eax
    r12 = t122;

    // 0x141a577c5: mov rbx, r12
    rbx = v4449;

    // 0x141a577cf: xor r8, r14
    r8 = t123;

    // 0x141a577d2: imul r8, rdi
    r8 = t124;

    // 0x141a577d6: xor r8, r9
    r8 = t125;

    // 0x141a577dd: add r10, rsi
    r10 = t126;

    // 0x141a577e0: mov rax, r8
    rax = v4480;

    // 0x141a577e3: sub rax, r10
    rax = t127;

    // 0x141a577f0: add r14, rax
    r14 = t128;

    // 0x141a577fd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3733;

    // 0x141a57804: mov r9, r12
    r9 = v4528;

    // 0x141a57807: xor r9, rsi
    r9 = v4526;

    // 0x141a5780e: mov rdx, r9
    rdx = v4539;

    // 0x141a57815: mov r11, qword ptr [rbp - 0x18]
    r11 = v2820;

    // 0x141a57820: mov rdi, r9
    rdi = v4539;

    // 0x141a5782d: imul r14, rbx
    r14 = t129;

    // 0x141a57831: add r14, r10
    r14 = t130;

    // 0x141a57845: mov r10, r12
    r10 = v4528;

    // 0x141a57848: xor r10, r9
    r10 = v4614;

    // 0x141a5784f: mov rdx, r10
    rdx = v4625;

    // 0x141a57856: mov rsi, r10
    rsi = v4625;

    // 0x141a5786d: mov r13, r11
    r13 = v4552;

    // 0x141a57870: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3014;

    // 0x141a57880: sub r10, r14
    r10 = t131;

    // 0x141a5788d: imul r10, rcx
    r10 = v4684;

    // 0x141a578b4: mov r11, r12
    r11 = v4528;

    // 0x141a578b7: mov r8, r12
    r8 = v4528;

    // 0x141a578ba: xor r11, rdi
    r11 = v4745;

    // 0x141a578c1: mov rdx, r11
    rdx = v4758;

    // 0x141a578c8: mov r12, r11
    r12 = v4758;

    // 0x141a57906: mov r11, r8
    r11 = v4749;

    // 0x141a57909: xor r11, r9
    r11 = v4847;

    // 0x141a57910: mov rdx, r11
    rdx = v4858;

    // 0x141a57917: mov r12, r11
    r12 = v4858;

    // 0x141a5792e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3343;

    // 0x141a57967: mov r12, rdx
    r12 = v4967;

    // 0x141a57978: xor r8, rdi
    r8 = v4987;

    // 0x141a5797f: mov rdx, r8
    rdx = v4996;

    // 0x141a57986: mov r9, r8
    r9 = v4996;

    // 0x141a579a1: mov rsi, r9
    rsi = v5040;

    // 0x141a579a4: sub rsi, r14
    rsi = t132;

    // 0x141a579a7: sub rsi, r10
    rsi = t133;

    // 0x141a579b4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3720;

    // 0x141a579b8: mov r11, rbx
    r11 = v5078;

    // 0x141a579bb: xor r11, r8
    r11 = t134;

    // 0x141a579be: imul r11, r8
    r11 = t135;

    // 0x141a579c2: mov rdx, r11
    rdx = v5089;

    // 0x141a579c5: shr rdx, 0x3c
    rdx = t136;

    // 0x141a579d0: mov r9, r11
    r9 = v5089;

    // 0x141a579d5: shr r9, cl
    r9 = t137;

    // 0x141a579d8: mov ecx, edx
    rcx = t138;

    // 0x141a579da: shr r9, cl
    r9 = t139;

    // 0x141a579e7: add rdi, rsi
    rdi = t140;

    // 0x141a579ea: xor r9, r11
    r9 = t141;

    // 0x141a579ed: imul r9, r8
    r9 = t142;

    // 0x141a579fb: mov r8, rbx
    r8 = v5078;

    // 0x141a579fe: xor r8, rsi
    r8 = t143;

    // 0x141a57a01: imul r8, rsi
    r8 = t144;

    // 0x141a57a05: mov rdx, r8
    rdx = v5172;

    // 0x141a57a08: shr rdx, 0x3c
    rdx = t145;

    // 0x141a57a0c: mov r11, r8
    r11 = v5172;

    // 0x141a57a11: shr r11, cl
    r11 = t146;

    // 0x141a57a14: mov ecx, edx
    rcx = t147;

    // 0x141a57a16: shr r11, cl
    r11 = t148;

    // 0x141a57a19: xor r11, r8
    r11 = t149;

    // 0x141a57a1c: imul r11, rsi
    r11 = t150;

    // 0x141a57a20: xor r11, r9
    r11 = t151;

    // 0x141a57a2d: xor rsi, r11
    rsi = t152;

    // 0x141a57a3a: mov r11, rbx
    r11 = v5078;

    // 0x141a57a3d: xor r11, r8
    r11 = t153;

    // 0x141a57a40: imul r11, r8
    r11 = t154;

    // 0x141a57a44: mov rdx, r11
    rdx = v5244;

    // 0x141a57a47: shr rdx, 0x3c
    rdx = t155;

    // 0x141a57a4b: mov r15, r11
    r15 = v5244;

    // 0x141a57a50: shr r15, cl
    r15 = t156;

    // 0x141a57a53: mov ecx, edx
    rcx = t157;

    // 0x141a57a55: shr r15, cl
    r15 = t158;

    // 0x141a57a58: xor r15, r11
    r15 = t159;

    // 0x141a57a5b: imul r15, r8
    r15 = t160;

    // 0x141a57a5f: xor r15, r9
    r15 = t161;

    // 0x141a57a6c: xor rcx, r15
    rcx = t162;

    // 0x141a57a76: mov r8, qword ptr [rbp - 0x50]
    r8 = v2993;

    // 0x141a57a7d: lea r15, [r10 + rdi]
    r15 = v4705;

    // 0x141a57a81: add r15, r14
    r15 = t163;

    // 0x141a57a8e: sub r11, r15
    r11 = t164;

    // 0x141a57a9f: or rcx, rsi
    rcx = t165;

    // 0x141a57aa2: sete sil
    rsi = t166;

    // 0x141a57aa6: and sil, r8b
    rsi = t167;

    // 0x141a57ab3: mov r12, rbx
    r12 = v5078;

    // 0x141a57ab6: xor r12, r8
    r12 = t168;

    // 0x141a57ab9: imul r12, r8
    r12 = t169;

    // 0x141a57abd: mov rdx, r12
    rdx = v5384;

    // 0x141a57ac0: shr rdx, 0x3c
    rdx = t170;

    // 0x141a57ac4: mov r13, r12
    r13 = v5384;

    // 0x141a57ac9: shr r13, cl
    r13 = t171;

    // 0x141a57acc: mov ecx, edx
    rcx = t172;

    // 0x141a57ace: shr r13, cl
    r13 = t173;

    // 0x141a57ad1: xor r13, r12
    r13 = t174;

    // 0x141a57ad4: imul r13, r8
    r13 = t175;

    // 0x141a57ad8: xor r13, r9
    r13 = t176;

    // 0x141a57aeb: sete r8b
    r8 = t177;

    // 0x141a57af6: mov ecx, dword ptr [rbp - 0x48]
    rcx = t178;

    // 0x141a57b06: imul rdx, rcx
    rdx = t179;

    // 0x141a57b0e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3829;

    // 0x141a57b15: imul rdx, rcx
    rdx = t180;

    // 0x141a57b27: imul rcx, rdx
    rcx = t181;

    // 0x141a57b2b: mov rsi, rbx
    rsi = v5078;

    // 0x141a57b2e: add rcx, rbx
    rcx = t182;

    // 0x141a57b42: xor rsi, r12
    rsi = t183;

    // 0x141a57b45: imul rsi, r12
    rsi = t184;

    // 0x141a57b49: mov rdx, rsi
    rdx = v5544;

    // 0x141a57b4c: shr rdx, 0x3c
    rdx = t185;

    // 0x141a57b50: mov r13, rsi
    r13 = v5544;

    // 0x141a57b55: shr r13, cl
    r13 = t186;

    // 0x141a57b58: mov ecx, edx
    rcx = t187;

    // 0x141a57b5a: shr r13, cl
    r13 = t188;

    // 0x141a57b5d: xor r13, rsi
    r13 = t189;

    // 0x141a57b60: imul r13, r12
    r13 = t190;

    // 0x141a57b64: xor r13, r9
    r13 = t191;

    // 0x141a57b67: sub r13, r14
    r13 = t192;

    // 0x141a57b6a: sub r13, r10
    r13 = t193;

    // 0x141a57b6d: sub r13, rdi
    r13 = v5604;

    // 0x141a57b70: sub r13, r11
    r13 = v5612;

    // 0x141a57b7d: add rax, r13
    rax = t194;

    // 0x141a57b80: add r15, qword ptr [rbp - 0xe8]
    r15 = t195;

    // 0x141a57b87: add r15, r11
    r15 = v5638;

    // 0x141a57b94: add rcx, r15
    rcx = t196;

    // 0x141a57b9b: add rcx, rax
    rcx = v5656;

    // 0x141a57b9e: mov r14, rcx
    r14 = v5668;

    // 0x141a57bb2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3251;

    // 0x141a57bb6: imul rax, rcx
    rax = t197;

    // 0x141a57bba: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3864;

    // 0x141a57bc8: imul rdi, rdx
    rdi = t198;

    // 0x141a57bcc: add rdi, rax
    rdi = t199;

    // 0x141a57bcf: add rdi, qword ptr [rbp - 0x68]
    rdi = t200;

    // 0x141a57bd3: imul rcx, rdx
    rcx = t201;

    // 0x141a57bd7: add rcx, qword ptr [rbp - 0x60]
    rcx = t202;

    // 0x141a57bdb: or r8, qword ptr [rbp - 0xf0]
    r8 = v5340;

    // 0x141a57be2: mov rax, rcx
    rax = v5732;

    // 0x141a57be5: mov r11, qword ptr [rbp - 0x100]
    r11 = v4449;

    // 0x141a57bec: imul rax, r11
    rax = t203;

    // 0x141a57bf0: add rdi, rax
    rdi = t204;

    // 0x141a57bf3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4016;

    // 0x141a57bf7: sub rdx, rax
    rdx = t205;

    // 0x141a57bfa: sub rcx, rax
    rcx = t206;

    // 0x141a57bfd: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4692;

    // 0x141a57c04: imul rdx, r9
    rdx = v5765;

    // 0x141a57c08: add rdi, rdx
    rdi = t207;

    // 0x141a57c0b: sub rcx, rdx
    rcx = t208;

    // 0x141a57c0e: mov rax, qword ptr [rbp - 8]
    rax = v4825;

    // 0x141a57c12: or rax, qword ptr [rbp - 0x90]
    rax = v5803;

    // 0x141a57c1d: or rax, qword ptr [rbp - 0x38]
    rax = v5812;

    // 0x141a57c21: mov r15, rax
    r15 = v5819;

    // 0x141a57c2e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3829;

    // 0x141a57c35: imul rax, r10
    rax = t209;

    // 0x141a57c43: add rdx, rax
    rdx = t210;

    // 0x141a57c46: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3901;

    // 0x141a57c4d: imul rdx, rsi
    rdx = v5838;

    // 0x141a57c55: sub rax, rdx
    rax = t211;

    // 0x141a57c62: add rdx, rax
    rdx = t212;

    // 0x141a57c65: imul rdx, r11
    rdx = t213;

    // 0x141a57c70: sub rax, rdx
    rax = t214;

    // 0x141a57c7d: add rdx, rax
    rdx = t215;

    // 0x141a57c80: imul rdx, r9
    rdx = v5906;

    // 0x141a57c88: sub rax, rdx
    rax = t216;

    // 0x141a57c95: add rdx, rax
    rdx = t217;

    // 0x141a57c98: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4967;

    // 0x141a57ca4: sub rax, rdx
    rax = v5929;

    // 0x141a57cb1: add r12, rax
    r12 = t218;

    // 0x141a57cb4: mov rdx, r9
    rdx = v5781;

    // 0x141a57cb7: or rdx, r11
    rdx = t219;

    // 0x141a57cba: or rdx, r8
    rdx = v5984;

    // 0x141a57cbd: mov rax, qword ptr [rbp - 0xb8]
    rax = v3798;

    // 0x141a57cc4: sub rax, qword ptr [rbp - 0xd8]
    rax = t220;

    // 0x141a57cd6: or r15, r8
    r15 = v5826;

    // 0x141a57ce5: mov r13, r8
    r13 = v5740;

    // 0x141a57ce8: or r13, rbx
    r13 = v5947;

    // 0x141a57cf3: add rcx, rdi
    rcx = v5787;

    // 0x141a57cf6: mov rax, qword ptr [rbp - 0x28]
    rax = v3433;

    // 0x141a57d0b: imul rcx, rsi
    rcx = v6112;

    // 0x141a57d13: mov r8, rsi
    r8 = v5846;

    // 0x141a57d23: add rax, qword ptr [rbp - 0x80]
    rax = t221;

    // 0x141a57d27: mov rbx, rax
    rbx = v6141;

    // 0x141a57d34: mov rax, qword ptr [rbp - 0x18]
    rax = v2820;

    // 0x141a57d57: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3707;

    // 0x141a57d5e: imul rsi, rdi
    rsi = t222;

    // 0x141a57d6a: mov r12, r10
    r12 = v5830;

    // 0x141a57d6d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3785;

    // 0x141a57d74: imul r12, r14
    r12 = t223;

    // 0x141a57d82: imul rcx, r14
    rcx = t224;

    // 0x141a57d90: mov r15, r12
    r15 = v6207;

    // 0x141a57d93: imul r12, rax
    r12 = t225;

    // 0x141a57d97: add rcx, r12
    rcx = t226;

    // 0x141a57d9a: imul rcx, r8
    rcx = v6225;

    // 0x141a57dac: imul r14, r8
    r14 = t227;

    // 0x141a57db0: sub r12, rcx
    r12 = t228;

    // 0x141a57db3: add r14, r12
    r14 = t229;

    // 0x141a57db6: mov rax, r14
    rax = v6262;

    // 0x141a57db9: imul rax, r11
    rax = t230;

    // 0x141a57dc4: imul rbx, r11
    rbx = t231;

    // 0x141a57dcc: or r11, r9
    r11 = v5749;

    // 0x141a57dcf: imul r11, rdi
    r11 = t232;

    // 0x141a57ddd: mov rax, r11
    rax = v6309;

    // 0x141a57de0: imul rax, rbx
    rax = t233;

    // 0x141a57de4: add rax, rsi
    rax = t234;

    // 0x141a57df1: imul r11, rcx
    r11 = t235;

    // 0x141a57df9: imul rsi, rdi
    rsi = t236;

    // 0x141a57dfd: imul rdi, rbx
    rdi = t237;

    // 0x141a57e01: add rsi, qword ptr [rbp - 0xe0]
    rsi = t238;

    // 0x141a57e08: add rsi, r11
    rsi = t239;

    // 0x141a57e0b: add rdi, r11
    rdi = t240;

    // 0x141a57e0e: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v6353;

    // 0x141a57e16: add rax, rsi
    rax = t241;

    // 0x141a57e19: sub rdi, rsi
    rdi = t242;

    // 0x141a57e20: add rdi, rax
    rdi = v6373;

    // 0x141a57e23: mov rax, qword ptr [rbp - 0x28]
    rax = v3433;

    // 0x141a57e39: mov rax, qword ptr [rbp - 0x48]
    rax = v5493;

    // 0x141a57e3d: imul rbx, rax
    rbx = t243;

    // 0x141a57e41: add rbx, qword ptr [rbp - 0x50]
    rbx = t244;

    // 0x141a57e4f: imul rax, rcx
    rax = t245;

    // 0x141a57e53: add rax, qword ptr [rbp - 0xf8]
    rax = t246;

    // 0x141a57e5a: mov rcx, rax
    rcx = v6438;

    // 0x141a57e5d: mov rsi, r10
    rsi = v5830;

    // 0x141a57e60: mov r13, qword ptr [rbp - 0x108]
    r13 = v3746;

    // 0x141a57e67: imul rsi, r13
    rsi = t247;

    // 0x141a57e75: mov r10, rsi
    r10 = v6452;

    // 0x141a57e78: imul rsi, rax
    rsi = t248;

    // 0x141a57e7f: imul rax, r13
    rax = t249;

    // 0x141a57e94: imul rdi, r13
    rdi = t250;

    // 0x141a57e98: add rdi, rsi
    rdi = t251;

    // 0x141a57ea5: imul r13, rax
    r13 = t252;

    // 0x141a57ea9: add r13, rsi
    r13 = t253;

    // 0x141a57eac: or rdx, qword ptr [rbp - 0x10]
    rdx = v5991;

    // 0x141a57eb0: or r9, rdx
    r9 = v6514;

    // 0x141a57eb3: mov rax, qword ptr [rbp - 0xb0]
    rax = v3901;

    // 0x141a57eba: imul rdi, rax
    rdi = v6492;

    // 0x141a57ebe: sub r13, rdi
    r13 = t254;

    // 0x141a57ec1: imul r13, rdx
    r13 = t255;

    // 0x141a57ec5: mov r11, rdx
    r11 = v6514;

    // 0x141a57ec8: or r11, rax
    r11 = t256;

    // 0x141a57ecb: imul rcx, r11
    rcx = t257;

    // 0x141a57ecf: add rcx, rbx
    rcx = t258;

    // 0x141a57ed2: mov rax, qword ptr [rbp - 0x28]
    rax = v3433;

    // 0x141a57ee4: imul rdx, r9
    rdx = t259;

    // 0x141a57ef2: add r9, rdx
    r9 = t260;

    // 0x141a57ef5: imul r9, qword ptr [rbp - 0xc8]
    r9 = t261;

    // 0x141a57f0e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3829;

    // 0x141a57f15: imul rdx, r9
    rdx = t262;

    // 0x141a57f27: mov rax, qword ptr [rbp - 0x110]
    rax = v3811;

    // 0x141a57f48: add rcx, rsi
    rcx = v6625;

    // 0x141a57f4f: add rax, qword ptr [rbp - 0xc0]
    rax = v3733;

    // 0x141a57f64: add r9, rax
    r9 = v6653;

    // 0x141a57f6b: add r9, rcx
    r9 = v6641;

    // 0x141a57f6e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3433;

    // 0x141a57f83: imul r10, rax
    r10 = t263;

    // 0x141a57f87: add r10, qword ptr [rbp - 0x88]
    r10 = t264;

    // 0x141a57f8e: add r10, rdi
    r10 = t265;

    // 0x141a57f91: add r13, r10
    r13 = t266;

    // 0x141a57f9b: mov rax, qword ptr [rbp - 0xb8]
    rax = v6008;

    // 0x141a57fa2: add rax, qword ptr [rbp - 0xd8]
    rax = v3759;

    // 0x141a57fba: imul rax, qword ptr [rbp - 8]
    rax = v6762;

    // 0x141a57fcc: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v3772;

    // 0x141a57fdb: mov rdi, rsi
    rdi = v6687;

    // 0x141a57feb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3785;

    // 0x141a57ff2: imul rax, rcx
    rax = t267;

    // 0x141a57ff6: imul r15, r8
    r15 = t268;

    // 0x141a57ffa: add r15, rax
    r15 = t269;

    // 0x141a57ffd: add r15, qword ptr [rbp - 0x40]
    r15 = t270;

    // 0x141a58004: imul r8, rcx
    r8 = t271;

    // 0x141a58008: add r8, qword ptr [rbp - 0x118]
    r8 = t272;

    // 0x141a5800f: add r8, qword ptr [rbp - 0x80]
    r8 = t273;

    // 0x141a58013: add r8, r12
    r8 = t274;

    // 0x141a58016: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6272;

    // 0x141a5801d: sub r8, rcx
    r8 = t275;

    // 0x141a5802a: add rax, r8
    rax = t276;

    // 0x141a5802d: imul rax, qword ptr [rbp - 0xa0]
    rax = v6877;

    // 0x141a58035: add r15, rcx
    r15 = t277;

    // 0x141a58038: sub r14, rcx
    r14 = t278;

    // 0x141a5803b: add r15, rax
    r15 = t279;

    // 0x141a5803e: sub r14, rax
    r14 = t280;

    // 0x141a58046: add r14, r15
    r14 = v6905;

    // 0x141a5805a: imul rax, qword ptr [rbp - 0xb0]
    rax = v6944;

    // 0x141a58062: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6114;

    // 0x141a5806a: mov r8, qword ptr [rbp - 0x18]
    r8 = v6287;

    // 0x141a5806e: sub rcx, r8
    rcx = t281;

    // 0x141a58071: mov rsi, rcx
    rsi = v6962;

    // 0x141a5807e: add rcx, rsi
    rcx = t282;

    // 0x141a5808d: add rax, r8
    rax = t283;

    // 0x141a5809a: add rsi, rax
    rsi = t284;

    // 0x141a5809d: add rsi, rcx
    rsi = v7004;

    // 0x141a580a7: add rdx, qword ptr [rbp - 0x120]
    rdx = t285;

    // 0x141a580ae: add rdx, qword ptr [rbp - 0x20]
    rdx = t286;

    // 0x141a580b2: add rdx, qword ptr [rbp - 0x90]
    rdx = t287;

    // 0x141a580b9: add rdx, qword ptr [rbp - 0x70]
    rdx = t288;

    // 0x141a580bd: add rdx, qword ptr [rbp - 0x68]
    rdx = v7055;

    // 0x141a580c1: add rdx, qword ptr [rbp - 0x60]
    rdx = v7063;

    // 0x141a580cf: add rax, rdx
    rax = t289;

    // 0x141a580d2: add rax, qword ptr [rbp - 0x30]
    rax = t290;

    // 0x141a580d6: mov r12, rdi
    r12 = v6793;

    // 0x141a580e0: pop rbp
    rbp = v2057;

    // 0x140481c3d: mov rsp, r12
    rsp = v7097;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6080;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6393;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6559;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6596;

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
    rax = v6679;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6722;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6743;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6778;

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
    rdx = v6925;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v7131;

    // 0x140043b5b: mov rdi, rdx
    rdi = v7181;

    // 0x140043b5e: mov rbx, rcx
    rbx = v7125;

    // 0x140043b6b: mov rdx, rcx
    rdx = v7125;

    // 0x140043b6e: imul rdx, rax
    rdx = t291;

    // 0x140043b72: mov r15, rdx
    r15 = v7400;

    // 0x140043b75: shr r15, 0x20
    r15 = t292;

    // 0x140043b79: mov rcx, rdx
    rcx = v7400;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t293;

    // 0x140043b80: shr r15, cl
    r15 = t294;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t295;

    // 0x140043b90: imul r15, rax
    r15 = t296;

    // 0x140043b94: xor r15, rbx
    r15 = t297;

    // 0x140043ba1: imul rax, r15
    rax = t298;

    // 0x140043baf: xor r8, rax
    r8 = t299;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v7471;

    // 0x14027c200: mov rax, rcx
    rax = v7473;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t300;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t301;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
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
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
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
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044fe68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140221de8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140221df6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140221e0b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a57243: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a57256: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t386;
    *(uint8_t*)0x7fff001fed6e = t387;
    *(uint8_t*)0x7fff001fed6d = t388;
    *(uint8_t*)0x7fff001fed6c = t389;
    *(uint8_t*)0x7fff001fed6b = t390;
    *(uint8_t*)0x7fff001fed6a = t391;
    *(uint8_t*)0x7fff001fed69 = t392;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x141a57288: cmp rdx, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x141a5728b: adc r9d, 0
    *(bytes<0>*)<sym> = t394;

    // 0x141a572a0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7dbdad1246eaf41d;

    // 0x141a572b4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7dbdad1246eaf41e;

    // 0x141a572d3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2906;

    // 0x141a57307: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd79d783c177a4b3c;

    // 0x141a5731e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58fe61e12b4b0d0;

    // 0x141a57335: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58fe61e12b4b0cf;

    // 0x141a5733c: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3033;

    // 0x141a57349: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2993;

    // 0x141a57357: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x141a573ae: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3014;

    // 0x141a573ce: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t395;
    *(uint8_t*)0x7fff001fee16 = t396;
    *(uint8_t*)0x7fff001fee15 = t397;
    *(uint8_t*)0x7fff001fee14 = t398;
    *(uint8_t*)0x7fff001fee13 = t399;
    *(uint8_t*)0x7fff001fee12 = t400;
    *(uint8_t*)0x7fff001fee11 = t401;
    *(uint64_t*)0x7fff001fee10 = v3251;

    // 0x141a573ec: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x141a573f8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3300;

    // 0x141a57419: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x141a5744e: mov ecx, edx
    *(bytes<0>*)<sym> = t409;

    // 0x141a5747c: mov ecx, edx
    *(bytes<0>*)<sym> = t410;

    // 0x141a574b2: mov ecx, edx
    *(bytes<0>*)<sym> = t411;

    // 0x141a574e6: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t412;
    *(uint8_t*)0x7fff001fedee = t413;
    *(uint8_t*)0x7fff001feded = t414;
    *(uint8_t*)0x7fff001fedec = t415;
    *(uint8_t*)0x7fff001fedeb = t416;
    *(uint8_t*)0x7fff001fedea = t417;
    *(uint8_t*)0x7fff001fede9 = t418;
    *(uint64_t*)0x7fff001fede8 = v3362;

    // 0x141a5750a: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x141a57523: cmp r13, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x141a57526: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3433;

    // 0x141a5752d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x85;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x71;
    *(uint8_t*)0x7fff001fed4c = 0xb9;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x40;
    *(uint8_t*)0x7fff001fed49 = 0x67;
    *(uint64_t*)0x7fff001fed48 = v3694;

    // 0x141a57538: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v3707;

    // 0x141a57543: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t428;
    *(uint8_t*)0x7fff001fee06 = t429;
    *(uint8_t*)0x7fff001fee05 = t430;
    *(uint8_t*)0x7fff001fee04 = t431;
    *(uint8_t*)0x7fff001fee03 = t432;
    *(uint8_t*)0x7fff001fee02 = t433;
    *(uint8_t*)0x7fff001fee01 = t434;
    *(uint64_t*)0x7fff001fee00 = v3720;

    // 0x141a5754e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3733;

    // 0x141a5755c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t435;
    *(uint8_t*)0x7fff001fed2e = t436;
    *(uint8_t*)0x7fff001fed2d = t437;
    *(uint8_t*)0x7fff001fed2c = t438;
    *(uint8_t*)0x7fff001fed2b = t439;
    *(uint8_t*)0x7fff001fed2a = t440;
    *(uint8_t*)0x7fff001fed29 = t441;
    *(uint64_t*)0x7fff001fed28 = v3746;

    // 0x141a5756a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t442;
    *(uint8_t*)0x7fff001fed5e = t443;
    *(uint8_t*)0x7fff001fed5d = t444;
    *(uint8_t*)0x7fff001fed5c = t445;
    *(uint8_t*)0x7fff001fed5b = t446;
    *(uint8_t*)0x7fff001fed5a = t447;
    *(uint8_t*)0x7fff001fed59 = t448;
    *(uint64_t*)0x7fff001fed58 = v3759;

    // 0x141a57578: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t449;
    *(uint8_t*)0x7fff001fed56 = t450;
    *(uint8_t*)0x7fff001fed55 = t451;
    *(uint8_t*)0x7fff001fed54 = t452;
    *(uint8_t*)0x7fff001fed53 = t453;
    *(uint8_t*)0x7fff001fed52 = t454;
    *(uint8_t*)0x7fff001fed51 = t455;
    *(uint64_t*)0x7fff001fed50 = v3772;

    // 0x141a57586: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t456;
    *(uint8_t*)0x7fff001fed66 = t457;
    *(uint8_t*)0x7fff001fed65 = t458;
    *(uint8_t*)0x7fff001fed64 = t459;
    *(uint8_t*)0x7fff001fed63 = t460;
    *(uint8_t*)0x7fff001fed62 = t461;
    *(uint8_t*)0x7fff001fed61 = t462;
    *(uint64_t*)0x7fff001fed60 = v3785;

    // 0x141a57594: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3798;

    // 0x141a5759f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3811;

    // 0x141a575ae: and edx, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x141a575c1: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v3829;

    // 0x141a575d0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t471;
    *(uint8_t*)0x7fff001fedc6 = t472;
    *(uint8_t*)0x7fff001fedc5 = t473;
    *(uint8_t*)0x7fff001fedc4 = t474;
    *(uint8_t*)0x7fff001fedc3 = t475;
    *(uint8_t*)0x7fff001fedc2 = t476;
    *(uint8_t*)0x7fff001fedc1 = t477;
    *(uint64_t*)0x7fff001fedc0 = v3864;

    // 0x141a575fd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t478;
    *(uint8_t*)0x7fff001fedce = t479;
    *(uint8_t*)0x7fff001fedcd = t480;
    *(uint8_t*)0x7fff001fedcc = t481;
    *(uint8_t*)0x7fff001fedcb = t482;
    *(uint8_t*)0x7fff001fedca = t483;
    *(uint8_t*)0x7fff001fedc9 = t484;
    *(uint64_t*)0x7fff001fedc8 = v3903;

    // 0x141a57601: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3901;

    // 0x141a5760b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t485;
    *(uint8_t*)0x7fff001fedd6 = t486;
    *(uint8_t*)0x7fff001fedd5 = t487;
    *(uint8_t*)0x7fff001fedd4 = t488;
    *(uint8_t*)0x7fff001fedd3 = t489;
    *(uint8_t*)0x7fff001fedd2 = t490;
    *(uint8_t*)0x7fff001fedd1 = t491;
    *(uint64_t*)0x7fff001fedd0 = v3929;

    // 0x141a57646: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x141a57659: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t493;
    *(uint8_t*)0x7fff001fedde = t494;
    *(uint8_t*)0x7fff001feddd = t495;
    *(uint8_t*)0x7fff001feddc = t496;
    *(uint8_t*)0x7fff001feddb = t497;
    *(uint8_t*)0x7fff001fedda = t498;
    *(uint8_t*)0x7fff001fedd9 = t499;
    *(uint64_t*)0x7fff001fedd8 = v4016;

    // 0x141a57698: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x141a576cd: mov ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141a57706: mov ecx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141a5776e: mov ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x141a5778d: cmp r13, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x141a577b9: mov ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x141a577be: movzx eax, r11b
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x141a577c2: and r12d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x141a577c8: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t509;
    *(uint8_t*)0x7fff001fed36 = t510;
    *(uint8_t*)0x7fff001fed35 = t511;
    *(uint8_t*)0x7fff001fed34 = t512;
    *(uint8_t*)0x7fff001fed33 = t513;
    *(uint8_t*)0x7fff001fed32 = t514;
    *(uint8_t*)0x7fff001fed31 = t515;
    *(uint64_t*)0x7fff001fed30 = v4449;

    // 0x141a577d9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t516;
    *(uint8_t*)0x7fff001fedb6 = t517;
    *(uint8_t*)0x7fff001fedb5 = t518;
    *(uint8_t*)0x7fff001fedb4 = t519;
    *(uint8_t*)0x7fff001fedb3 = t520;
    *(uint8_t*)0x7fff001fedb2 = t521;
    *(uint8_t*)0x7fff001fedb1 = t522;
    *(uint64_t*)0x7fff001fedb0 = v4480;

    // 0x141a57886: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4692;

    // 0x141a578a6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4732;

    // 0x141a578f1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4825;

    // 0x141a57932: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff00f = t523;
    *(uint8_t*)0x7fff001ff00e = t524;
    *(uint8_t*)0x7fff001ff00d = t525;
    *(uint8_t*)0x7fff001ff00c = t526;
    *(uint8_t*)0x7fff001ff00b = t527;
    *(uint8_t*)0x7fff001ff00a = t528;
    *(uint8_t*)0x7fff001ff009 = t529;
    *(uint64_t*)0x7fff001ff008 = v4893;

    // 0x141a5794f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3fedb838c3dee68e;

    // 0x141a57955: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4948;

    // 0x141a5796a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4967;

    // 0x141a5799d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xef;
    *(uint8_t*)0x7fff001fedbe = 0x99;
    *(uint8_t*)0x7fff001fedbd = 0x3;
    *(uint8_t*)0x7fff001fedbc = 0x68;
    *(uint8_t*)0x7fff001fedbb = 0xfd;
    *(uint8_t*)0x7fff001fedba = 0xf8;
    *(uint8_t*)0x7fff001fedb9 = 0xb1;
    *(uint64_t*)0x7fff001fedb8 = v5040;

    // 0x141a579d8: mov ecx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x141a57a14: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141a57a53: mov ecx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x141a57a94: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5340;

    // 0x141a57acc: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x141a57ae8: cmp r13, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141a57af6: mov ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t535;

    // 0x141a57b0a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v5476;

    // 0x141a57b19: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t543;
    *(uint8_t*)0x7fff001fedee = t544;
    *(uint8_t*)0x7fff001feded = t545;
    *(uint8_t*)0x7fff001fedec = t546;
    *(uint8_t*)0x7fff001fedeb = t547;
    *(uint8_t*)0x7fff001fedea = t548;
    *(uint8_t*)0x7fff001fede9 = t549;
    *(uint64_t*)0x7fff001fede8 = v5493;

    // 0x141a57b31: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t554;
    *(uint8_t*)0x7fff001fed3a = t555;
    *(uint8_t*)0x7fff001fed39 = t556;
    *(uint64_t*)0x7fff001fed38 = v5516;

    // 0x141a57b58: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x141a57ba1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t558;
    *(uint8_t*)0x7fff001fee06 = t559;
    *(uint8_t*)0x7fff001fee05 = t560;
    *(uint8_t*)0x7fff001fee04 = t561;
    *(uint8_t*)0x7fff001fee03 = t562;
    *(uint8_t*)0x7fff001fee02 = t563;
    *(uint8_t*)0x7fff001fee01 = t564;
    *(uint64_t*)0x7fff001fee00 = v5668;

    // 0x141a57c51: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint64_t*)0x7fff001fee10 = v5848;

    // 0x141a57c69: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t572;
    *(uint8_t*)0x7fff001feda6 = t573;
    *(uint8_t*)0x7fff001feda5 = t574;
    *(uint8_t*)0x7fff001feda4 = t575;
    *(uint8_t*)0x7fff001feda3 = t576;
    *(uint8_t*)0x7fff001feda2 = t577;
    *(uint8_t*)0x7fff001feda1 = t578;
    *(uint64_t*)0x7fff001feda0 = v5881;

    // 0x141a57c84: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t579;
    *(uint8_t*)0x7fff001fedc6 = t580;
    *(uint8_t*)0x7fff001fedc5 = t581;
    *(uint8_t*)0x7fff001fedc4 = t582;
    *(uint8_t*)0x7fff001fedc3 = t583;
    *(uint8_t*)0x7fff001fedc2 = t584;
    *(uint8_t*)0x7fff001fedc1 = t585;
    *(uint64_t*)0x7fff001fedc0 = v5914;

    // 0x141a57ca0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5949;

    // 0x141a57ccf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6008;

    // 0x141a57cd9: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6023;

    // 0x141a57ce1: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6041;

    // 0x141a57cef: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6058;

    // 0x141a57cfa: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v5676;

    // 0x141a57cfd: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v6080;

    // 0x141a57d0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xdc;
    *(uint8_t*)0x7fff001fedde = 0x2a;
    *(uint8_t*)0x7fff001feddd = 0x4a;
    *(uint8_t*)0x7fff001feddc = 0xc1;
    *(uint8_t*)0x7fff001feddb = 0x78;
    *(uint8_t*)0x7fff001fedda = 0x51;
    *(uint8_t*)0x7fff001fedd9 = 0x7a;
    *(uint64_t*)0x7fff001fedd8 = v6114;

    // 0x141a57d3b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xcf;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0xef;
    *(uint8_t*)0x7fff001fedb4 = 0x7d;
    *(uint8_t*)0x7fff001fedb3 = 0x4d;
    *(uint8_t*)0x7fff001fedb2 = 0x25;
    *(uint8_t*)0x7fff001fedb1 = 0x23;
    *(uint64_t*)0x7fff001fedb0 = v6155;

    // 0x141a57d9e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t600;
    *(uint8_t*)0x7fff001fedf6 = t601;
    *(uint8_t*)0x7fff001fedf5 = t602;
    *(uint8_t*)0x7fff001fedf4 = t603;
    *(uint8_t*)0x7fff001fedf3 = t604;
    *(uint8_t*)0x7fff001fedf2 = t605;
    *(uint8_t*)0x7fff001fedf1 = t606;
    *(uint64_t*)0x7fff001fedf0 = v6233;

    // 0x141a57dbd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t607;
    *(uint8_t*)0x7fff001fed9e = t608;
    *(uint8_t*)0x7fff001fed9d = t609;
    *(uint8_t*)0x7fff001fed9c = t610;
    *(uint8_t*)0x7fff001fed9b = t611;
    *(uint8_t*)0x7fff001fed9a = t612;
    *(uint8_t*)0x7fff001fed99 = t613;
    *(uint64_t*)0x7fff001fed98 = v6272;

    // 0x141a57dc8: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x141a57e27: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t621;
    *(uint8_t*)0x7fff001fee76 = t622;
    *(uint8_t*)0x7fff001fee75 = t623;
    *(uint8_t*)0x7fff001fee74 = t624;
    *(uint8_t*)0x7fff001fee73 = t625;
    *(uint8_t*)0x7fff001fee72 = t626;
    *(uint8_t*)0x7fff001fee71 = t627;
    *(uint64_t*)0x7fff001fee70 = v6393;

    // 0x141a57e83: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v6471;

    // 0x141a57ed6: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v6559;

    // 0x141a57efd: mov qword ptr [rax + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t642;
    *(uint8_t*)0x7fff001feece = t643;
    *(uint8_t*)0x7fff001feecd = t644;
    *(uint8_t*)0x7fff001feecc = t645;
    *(uint8_t*)0x7fff001feecb = t646;
    *(uint8_t*)0x7fff001feeca = t647;
    *(uint8_t*)0x7fff001feec9 = t648;
    *(uint64_t*)0x7fff001feec8 = v6596;

    // 0x141a57f72: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6679;

    // 0x141a57f94: mov qword ptr [rsi + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t649;
    *(uint8_t*)0x7fff001fef3e = t650;
    *(uint8_t*)0x7fff001fef3d = t651;
    *(uint8_t*)0x7fff001fef3c = t652;
    *(uint8_t*)0x7fff001fef3b = t653;
    *(uint8_t*)0x7fff001fef3a = t654;
    *(uint8_t*)0x7fff001fef39 = t655;
    *(uint64_t*)0x7fff001fef38 = v6722;

    // 0x141a57fa9: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t656;
    *(uint8_t*)0x7fff001fef46 = t657;
    *(uint8_t*)0x7fff001fef45 = t658;
    *(uint8_t*)0x7fff001fef44 = t659;
    *(uint8_t*)0x7fff001fef43 = t660;
    *(uint8_t*)0x7fff001fef42 = t661;
    *(uint8_t*)0x7fff001fef41 = t662;
    *(uint64_t*)0x7fff001fef40 = v6743;

    // 0x141a57fd4: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t663;
    *(uint8_t*)0x7fff001fef66 = t664;
    *(uint8_t*)0x7fff001fef65 = t665;
    *(uint8_t*)0x7fff001fef64 = t666;
    *(uint8_t*)0x7fff001fef63 = t667;
    *(uint8_t*)0x7fff001fef62 = t668;
    *(uint8_t*)0x7fff001fef61 = t669;
    *(uint64_t*)0x7fff001fef60 = v6778;

    // 0x141a58049: mov qword ptr [rsi + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v6925;

    // 0x141a580a0: mov qword ptr [rdi + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v7012;

    // 0x140481c40: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140481c45;

    // 0x140481c4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140481c51;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t684;
    *(uint8_t*)0x7fff001feff6 = t685;
    *(uint8_t*)0x7fff001feff5 = t686;
    *(uint8_t*)0x7fff001feff4 = t687;
    *(uint8_t*)0x7fff001feff3 = t688;
    *(uint8_t*)0x7fff001feff2 = t689;
    *(uint8_t*)0x7fff001feff1 = t690;
    *(uint64_t*)0x7fff001feff0 = v7161;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v7137;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v7159;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7135;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t705;
    *(uint8_t*)0x7fff001fefd6 = t706;
    *(uint8_t*)0x7fff001fefd5 = t707;
    *(uint8_t*)0x7fff001fefd4 = t708;
    *(uint8_t*)0x7fff001fefd3 = t709;
    *(uint8_t*)0x7fff001fefd2 = t710;
    *(uint8_t*)0x7fff001fefd1 = t711;
    *(uint64_t*)0x7fff001fefd0 = v7145;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t712;
    *(uint8_t*)0x7fff001fefce = t713;
    *(uint8_t*)0x7fff001fefcd = t714;
    *(uint8_t*)0x7fff001fefcc = t715;
    *(uint8_t*)0x7fff001fefcb = t716;
    *(uint8_t*)0x7fff001fefca = t717;
    *(uint8_t*)0x7fff001fefc9 = t718;
    *(uint64_t*)0x7fff001fefc8 = v7177;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t719;
    *(uint8_t*)0x7fff001fefc6 = t720;
    *(uint8_t*)0x7fff001fefc5 = t721;
    *(uint8_t*)0x7fff001fefc4 = t722;
    *(uint8_t*)0x7fff001fefc3 = t723;
    *(uint8_t*)0x7fff001fefc2 = t724;
    *(uint8_t*)0x7fff001fefc1 = t725;
    *(uint64_t*)0x7fff001fefc0 = v7175;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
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

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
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

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t726;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t727;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t728;
    *(uint8_t*)0x7fff001fee86 = t729;
    *(uint8_t*)0x7fff001fee85 = t730;
    *(uint8_t*)0x7fff001fee84 = t731;
    *(uint8_t*)0x7fff001fee83 = t732;
    *(uint8_t*)0x7fff001fee82 = t733;
    *(uint8_t*)0x7fff001fee81 = t734;
    *(uint64_t*)0x7fff001fee80 = v7392;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v7498;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t735;
    *(uint8_t*)0x7fff001fee6e = t736;
    *(uint8_t*)0x7fff001fee6d = t737;
    *(uint8_t*)0x7fff001fee6c = t738;
    *(uint8_t*)0x7fff001fee6b = t739;
    *(uint8_t*)0x7fff001fee6a = t740;
    *(uint8_t*)0x7fff001fee69 = t741;
    *(uint64_t*)0x7fff001fee68 = v7457;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7500;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v7473;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v7494;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t742;
    *(uint8_t*)0x7fff001fee16 = t743;
    *(uint8_t*)0x7fff001fee15 = t744;
    *(uint8_t*)0x7fff001fee14 = t745;
    *(uint8_t*)0x7fff001fee13 = t746;
    *(uint8_t*)0x7fff001fee12 = t747;
    *(uint8_t*)0x7fff001fee11 = t748;
    *(uint64_t*)0x7fff001fee10 = v7394;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
