# Devirtualized pseudocode — chain driver_1403de97e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de97e` |
| seed | `0xf0d93ed7f9a46899` |
| insns_emulated | `3480` |
| expected_insns | `891` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 830 |
| raw mem_writes | 6216 |
| stmts after lifting | 2076 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 487 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c0
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2807)
    t2 = (v2848 - v2899)
    t3 = (v2914 + v2906)
    t4 = (v2899 + v2807)
    t5 = (v2928 + v2924)
    t6 = (v2964 - v2805)
    t7 = (v2976 - v2957)
    t8 = (v2986 + v2978)
    t9 = (v2957 + v2966)
   t10 = (v3000 + v2996)
   t11 = (v2968 - v3051)
   t12 = (v3066 + v3058)
   t13 = (v3051 + v2966)
   t14 = (v3097 + v3093)
   t15 = (v3165 + v3146)
   t16 = (v3207 + v3146)
   t17 = (v3426 & v3503)
   t18 = (v3519 >> 0x26)
   t19 = (v3593 >> 0x25)
   t20 = zext<?>(v3624)
   t21 = (v3428 & v3503)
   t22 = (v3656 << 0x26)
   t23 = (v3664 | v3641)
   t24 = (v4076 ^ v4074)
   t25 = (v4078 * v4074)
   t26 = (v4089 >> 0x3c)
   t27 = (v4098 >> 0x20)
   t28 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t29 = (v4107 ^ v4085)
   t30 = (v4123 ^ v4121)
   t31 = (v4125 * v4121)
   t32 = (v4136 >> 0x3c)
   t33 = (v4145 >> 0x20)
   t34 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
   t35 = (v4114 * v4074)
   t36 = (v4154 ^ v4132)
   t37 = (v4165 * v4121)
   t38 = (v4161 ^ v4172)
   t39 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t40 = (v4265 ^ v4263)
   t41 = (v4267 * v4263)
   t42 = (v4278 >> 0x3c)
   t43 = (v4287 >> 0x20)
   t44 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t45 = (v4296 ^ v4274)
   t46 = (v4303 * v4263)
   t47 = (v4310 ^ v4172)
   t48 = concat(extract<63:8>(v3671), ((v4329 == 1) ? 0x1 : 0x0))
   t49 = (v4339 ^ v4337)
   t50 = (v4341 * v4337)
   t51 = (v4352 >> 0x3c)
   t52 = (v4361 >> 0x20)
   t53 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t54 = (v4370 ^ v4348)
   t55 = (v4377 * v4337)
   t56 = (v4384 ^ v4172)
   t57 = concat(extract<63:8>(v4388), ((v4403 == 1) ? 0x1 : 0x0))
   t58 = (v4072 ^ v4411)
   t59 = (v4413 * v4411)
   t60 = (v4424 >> 0x3c)
   t61 = (v4433 >> 0x20)
   t62 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t63 = (v4442 ^ v4420)
   t64 = (v4449 * v4411)
   t65 = (v4456 ^ v4172)
   t66 = (v4486 - v4478)
   t67 = (v4496 + v4488)
   t68 = zext<?>(v4506)
   t69 = concat(extract<63:8>(v4507), (((v4329 == 1) ? 0x1 : 0x0) & ((v4255 == 1) ? 0x1 : 0x0)))
   t70 = concat(extract<63:8>(v4507), ((((v4329 == 1) ? 0x1 : 0x0) & ((v4255 == 1) ? 0x1 : 0x0)) & ((v4403 == 1) ? 0x1 : 0x0)))
   t71 = zext<?>(v4524)
   t72 = zext<?>(v4527)
   t73 = (v4550 ^ v4548)
   t74 = (v4552 * v4548)
   t75 = (v4563 >> 0x3c)
   t76 = (v4572 >> 0x20)
   t77 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t78 = (v4498 * v4535)
   t79 = (v4588 + v4478)
   t80 = (v4581 ^ v4559)
   t81 = (v4600 * v4548)
   t82 = (v4613 ^ v4611)
   t83 = (v4615 * v4611)
   t84 = (v4626 >> 0x3c)
   t85 = (v4635 >> 0x20)
   t86 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t87 = (v4644 ^ v4622)
   t88 = (v4651 * v4611)
   t89 = (v4675 - v4592)
   t90 = (v4607 ^ v4658)
   t91 = (v4711 ^ v4704)
   t92 = concat(extract<63:8>(v4388), ((v4718 == 1) ? 0x1 : 0x0))
   t93 = (v4739 ^ v4737)
   t94 = (v4741 * v4737)
   t95 = (v4752 >> 0x3c)
   t96 = (v4761 >> 0x20)
   t97 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t98 = (v4770 ^ v4748)
   t99 = (v4777 * v4737)
  t100 = (v4784 ^ v4658)
  t101 = (v4795 ^ v4788)
  t102 = concat(0x0, ((v4809 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4824)
  t104 = (v4836 ^ v4834)
  t105 = (v4838 * v4834)
  t106 = (v4849 >> 0x3c)
  t107 = (v4858 >> 0x20)
  t108 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
  t109 = (v4867 ^ v4845)
  t110 = (v4874 * v4834)
  t111 = zext<?>(v4885)
  t112 = concat(extract<63:8>(v4886), (((v4718 == 1) ? 0x1 : 0x0) & ((v4809 == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v4886), 0x0)
  t114 = (v4881 ^ v4658)
  t115 = (v4909 ^ v4902)
  t116 = concat(0x0, ((v4923 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4938)
  t118 = (v3405 ^ v4948)
  t119 = (v4950 * v4948)
  t120 = (v4961 >> 0x3c)
  t121 = (v4970 >> 0x20)
  t122 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
  t123 = (v4979 ^ v4957)
  t124 = (v5094 * v4948)
  t125 = (v5101 ^ v4658)
  t126 = (v5105 - v4592)
  t127 = (v5141 + v5133)
  t128 = (v5198 ^ v5196)
  t129 = (v5200 * v5196)
  t130 = (v5211 >> 0x3c)
  t131 = (v5220 >> 0x20)
  t132 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
  t133 = (v5229 ^ v5207)
  t134 = (v5242 * v5196)
  t135 = (v5255 ^ v5253)
  t136 = (v5257 * v5253)
  t137 = (v5268 >> 0x3c)
  t138 = (v5277 >> 0x20)
  t139 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
  t140 = (v5286 ^ v5264)
  t141 = (v5293 * v5253)
  t142 = (v5345 - v5337)
  t143 = (v5249 ^ v5300)
  t144 = concat(0x0, ((v5381 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5385)
  t146 = (v5397 ^ v5395)
  t147 = (v5399 * v5395)
  t148 = (v5410 >> 0x3c)
  t149 = (v5419 >> 0x20)
  t150 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t151 = (v5428 ^ v5406)
  t152 = (v5458 * v5395)
  t153 = (v5465 ^ v5300)
  t154 = concat(0x7fff001fee, ((v5484 == 1) ? 0x1 : 0x0))
  t155 = (v5494 ^ v5492)
  t156 = (v5496 * v5492)
  t157 = (v5507 >> 0x3c)
  t158 = (v5516 >> 0x20)
  t159 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
  t160 = (v5525 ^ v5503)
  t161 = (v5555 * v5492)
  t162 = concat(extract<63:8>(v5566), (((v5381 == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)))
  t163 = concat(extract<63:8>(v5566), 0x0)
  t164 = (v5562 ^ v5300)
  t165 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5608)
  t167 = (v5620 ^ v5618)
  t168 = (v5622 * v5618)
  t169 = (v5633 >> 0x3c)
  t170 = (v5642 >> 0x20)
  t171 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t172 = (v5651 ^ v5629)
  t173 = (v5675 * v5618)
  t174 = (v5682 ^ v5300)
  t175 = (v5704 - v4592)
  t176 = (v5738 + v5730)
  t177 = (v5337 + v4997)
  t178 = (v5764 + v5756)
  t179 = (v5088 + v5880)
  t180 = (v5908 - v5902)
  t181 = (v5870 - v5916)
  t182 = (v5961 * v5946)
  t183 = (v5924 - v5963)
  t184 = (v5953 - v5963)
  t185 = (v5916 + v5934)
  t186 = (v5983 + v5963)
  t187 = (v6055 + v3671)
  t188 = (v6039 - v6077)
  t189 = (v5946 * v6085)
  t190 = (v6099 - v6093)
  t191 = (v6107 - v6075)
  t192 = (v6123 + v6075)
  t193 = (v6085 - v6093)
  t194 = (v6142 + v6093)
  t195 = (v6200 | v4804)
  t196 = (v6213 - v6215)
  t197 = concat(extract<63:8>(v6075), 0x1)
  t198 = (v6202 | v4713)
  t199 = concat(extract<63:8>(v6027), ((v6239 == 0) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v6027), (((v6239 == 0) ? 0x1 : 0x0) | 0x1))
  t201 = concat(extract<63:8>(v6027), ((((v6239 == 0) ? 0x1 : 0x0) | 0x1) & 0x17))
  t202 = zext<?>(v6304)
  t203 = (v6307 * v6217)
  t204 = (v6314 + v6215)
  t205 = (v6339 | v4528)
  t206 = (v6360 * v5882)
  t207 = (v6366 - v6362)
  t208 = (v5882 - v6362)
  t209 = (v6362 + v5934)
  t210 = concat(0x0, (((v4255 == 1) ? 0x1 : 0x0) & ((v4403 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v4255 == 1) ? 0x1 : 0x0) & ((v4403 == 1) ? 0x1 : 0x0)) & ((v4329 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v6498)
  t213 = zext<?>(v6503)
  t214 = zext<?>(v6547)
  t215 = concat(extract<63:8>(v6548), 0x0)
  t216 = zext<?>(v6566)
  t217 = zext<?>(v6576)
  t218 = concat(extract<63:8>(v6577), (((v4923 == 1) ? 0x1 : 0x0) & ((v4718 == 1) ? 0x1 : 0x0)))
  t219 = concat(extract<63:8>(v6577), 0x0)
  t220 = zext<?>(v6595)
  t221 = zext<?>(v6619)
  t222 = (v6353 * v6684)
  t223 = (v5862 - v6686)
  t224 = (v6684 - v6686)
  t225 = (v6686 + v5934)
  t226 = (v6877 + v4460)
  t227 = (v6885 * v6902)
  t228 = (v6908 - v6904)
  t229 = (v6924 + v6916)
  t230 = (v6867 + v5686)
  t231 = (v6934 - v6904)
  t232 = (v6962 + v6954)
  t233 = (v6972 + v6904)
  t234 = (v6996 + v6988)
  t235 = (v7110 * v6902)
  t236 = (v7100 - v7112)
  t237 = (v7124 + v7116)
  t238 = (v7146 + v7138)
  t239 = (v7160 + v7108)
  t240 = (v7188 + v7112)
  t241 = (v7228 + v7220)
  t242 = (v7230 + v5800)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2807)
  t328 = extract<55:48>(v2807)
  t329 = extract<47:40>(v2807)
  t330 = extract<39:32>(v2807)
  t331 = extract<31:24>(v2807)
  t332 = extract<23:16>(v2807)
  t333 = extract<15:8>(v2807)
  t334 = extract<63:56>(v2882)
  t335 = extract<55:48>(v2882)
  t336 = extract<47:40>(v2882)
  t337 = extract<39:32>(v2882)
  t338 = extract<31:24>(v2882)
  t339 = extract<23:16>(v2882)
  t340 = extract<15:8>(v2882)
  t341 = extract<63:56>(v2936)
  t342 = extract<55:48>(v2936)
  t343 = extract<47:40>(v2936)
  t344 = extract<39:32>(v2936)
  t345 = extract<31:24>(v2936)
  t346 = extract<23:16>(v2936)
  t347 = extract<15:8>(v2936)
  t348 = extract<63:56>(v2966)
  t349 = extract<55:48>(v2966)
  t350 = extract<47:40>(v2966)
  t351 = extract<39:32>(v2966)
  t352 = extract<31:24>(v2966)
  t353 = extract<23:16>(v2966)
  t354 = extract<15:8>(v2966)
  t355 = extract<63:56>(v3019)
  t356 = extract<55:48>(v3019)
  t357 = extract<47:40>(v3019)
  t358 = extract<39:32>(v3019)
  t359 = extract<31:24>(v3019)
  t360 = extract<23:16>(v3019)
  t361 = extract<15:8>(v3019)
  t362 = extract<63:56>(v3105)
  t363 = extract<55:48>(v3105)
  t364 = extract<47:40>(v3105)
  t365 = extract<39:32>(v3105)
  t366 = extract<31:24>(v3105)
  t367 = extract<23:16>(v3105)
  t368 = extract<15:8>(v3105)
  t369 = extract<63:56>(v3167)
  t370 = extract<55:48>(v3167)
  t371 = extract<47:40>(v3167)
  t372 = extract<39:32>(v3167)
  t373 = extract<31:24>(v3167)
  t374 = extract<23:16>(v3167)
  t375 = extract<15:8>(v3167)
  t376 = extract<63:56>(v3209)
  t377 = extract<55:48>(v3209)
  t378 = extract<47:40>(v3209)
  t379 = extract<39:32>(v3209)
  t380 = extract<31:24>(v3209)
  t381 = extract<23:16>(v3209)
  t382 = extract<15:8>(v3209)
  t383 = (extract<31:0>(v3521) + zext<?>(v3618))
  t384 = extract<63:56>(v3671)
  t385 = extract<55:48>(v3671)
  t386 = extract<47:40>(v3671)
  t387 = extract<39:32>(v3671)
  t388 = extract<31:24>(v3671)
  t389 = extract<23:16>(v3671)
  t390 = extract<15:8>(v3671)
  t391 = (v4240 - v4247)
  t392 = ((v4255 == 1) ? 0x1 : 0x0)
  t393 = (v4314 - v4321)
  t394 = ((v4329 == 1) ? 0x1 : 0x0)
  t395 = (v4388 - v4395)
  t396 = ((v4403 == 1) ? 0x1 : 0x0)
  t397 = extract<63:56>(v4460)
  t398 = extract<55:48>(v4460)
  t399 = extract<47:40>(v4460)
  t400 = extract<39:32>(v4460)
  t401 = extract<31:24>(v4460)
  t402 = extract<23:16>(v4460)
  t403 = extract<15:8>(v4460)
  t404 = extract<31:0>(v4331)
  t405 = ((((v4329 == 1) ? 0x1 : 0x0) & ((v4255 == 1) ? 0x1 : 0x0)) & ((v4403 == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v4523)
  t407 = (v4524 & 0x1)
  t408 = extract<63:56>(v4528)
  t409 = extract<55:48>(v4528)
  t410 = extract<47:40>(v4528)
  t411 = extract<39:32>(v4528)
  t412 = extract<31:24>(v4527)
  t413 = extract<23:16>(v4527)
  t414 = extract<15:8>(v4527)
  t415 = extract<63:56>(v4713)
  t416 = extract<55:48>(v4713)
  t417 = extract<47:40>(v4713)
  t418 = extract<39:32>(v4713)
  t419 = extract<31:24>(v4713)
  t420 = extract<23:16>(v4713)
  t421 = extract<15:8>(v4713)
  t422 = ((v4718 == 1) ? 0x1 : 0x0)
  t423 = extract<63:56>(v4804)
  t424 = extract<55:48>(v4804)
  t425 = extract<47:40>(v4804)
  t426 = extract<39:32>(v4804)
  t427 = extract<31:24>(v4804)
  t428 = extract<23:16>(v4804)
  t429 = extract<15:8>(v4804)
  t430 = extract<31:0>(v4822)
  t431 = ((v4809 == 1) ? 0x1 : 0x0)
  t432 = extract<31:0>(v4731)
  t433 = extract<63:56>(v4918)
  t434 = extract<55:48>(v4918)
  t435 = extract<47:40>(v4918)
  t436 = extract<39:32>(v4918)
  t437 = extract<31:24>(v4918)
  t438 = extract<23:16>(v4918)
  t439 = extract<15:8>(v4918)
  t440 = extract<31:0>(v4936)
  t441 = ((v4923 == 1) ? 0x1 : 0x0)
  t442 = (v5359 - v5366)
  t443 = extract<31:0>(v5383)
  t444 = ((v5381 == 1) ? 0x1 : 0x0)
  t445 = (v5469 - v5476)
  t446 = ((v5484 == 1) ? 0x1 : 0x0)
  t447 = (v5582 - v5589)
  t448 = extract<31:0>(v5606)
  t449 = ((v5604 == 1) ? 0x1 : 0x0)
  t450 = extract<63:56>(v5662)
  t451 = extract<55:48>(v5662)
  t452 = extract<47:40>(v5662)
  t453 = extract<39:32>(v5662)
  t454 = extract<31:24>(v5662)
  t455 = extract<23:16>(v5662)
  t456 = extract<15:8>(v5662)
  t457 = extract<63:56>(v5686)
  t458 = extract<55:48>(v5686)
  t459 = extract<47:40>(v5686)
  t460 = extract<39:32>(v5686)
  t461 = extract<31:24>(v5686)
  t462 = extract<23:16>(v5686)
  t463 = extract<15:8>(v5686)
  t464 = extract<63:56>(v5800)
  t465 = extract<55:48>(v5800)
  t466 = extract<47:40>(v5800)
  t467 = extract<39:32>(v5800)
  t468 = extract<31:24>(v5800)
  t469 = extract<23:16>(v5800)
  t470 = extract<15:8>(v5800)
  t471 = extract<63:56>(v6243)
  t472 = extract<55:48>(v6243)
  t473 = extract<47:40>(v6243)
  t474 = extract<39:32>(v6243)
  t475 = extract<31:24>(v6243)
  t476 = extract<23:16>(v6243)
  t477 = extract<15:8>(v6243)
  t478 = extract<63:56>(v6027)
  t479 = extract<55:48>(v6027)
  t480 = extract<47:40>(v6027)
  t481 = extract<39:32>(v6027)
  t482 = extract<31:24>(v6027)
  t483 = extract<23:16>(v6027)
  t484 = extract<15:8>(v6027)
  t485 = extract<63:56>(v6192)
  t486 = extract<55:48>(v6192)
  t487 = extract<47:40>(v6192)
  t488 = extract<39:32>(v6192)
  t489 = extract<31:24>(v6192)
  t490 = extract<23:16>(v6192)
  t491 = extract<15:8>(v6192)
  t492 = ((((v6239 == 0) ? 0x1 : 0x0) | 0x1) & 0x17)
  t493 = zext<?>(v6303)
  t494 = extract<63:56>(v6318)
  t495 = extract<55:48>(v6318)
  t496 = extract<47:40>(v6318)
  t497 = extract<39:32>(v6318)
  t498 = extract<31:24>(v6318)
  t499 = extract<23:16>(v6318)
  t500 = extract<15:8>(v6318)
  t501 = extract<63:56>(v6416)
  t502 = extract<55:48>(v6416)
  t503 = extract<47:40>(v6416)
  t504 = extract<39:32>(v6416)
  t505 = extract<31:24>(v6416)
  t506 = extract<23:16>(v6416)
  t507 = extract<15:8>(v6416)
  t508 = ((((v4255 == 1) ? 0x1 : 0x0) & ((v4403 == 1) ? 0x1 : 0x0)) & ((v4329 == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v6497)
  t510 = (v6498 & 0x1)
  t511 = (v6503 | 0x1)
  t512 = extract<63:56>(v6742)
  t513 = extract<55:48>(v6742)
  t514 = extract<47:40>(v6742)
  t515 = extract<39:32>(v6742)
  t516 = extract<31:24>(v6742)
  t517 = extract<23:16>(v6742)
  t518 = extract<15:8>(v6742)
  t519 = extract<63:56>(v7010)
  t520 = extract<55:48>(v7010)
  t521 = extract<47:40>(v7010)
  t522 = extract<39:32>(v7010)
  t523 = extract<31:24>(v7010)
  t524 = extract<23:16>(v7010)
  t525 = extract<15:8>(v7010)
  t526 = extract<7:0>(v7304)
  t527 = (0x2 * extract<7:0>(v7304))
  t528 = (0x3 * extract<7:0>(v7304))
  t529 = (0x4 * extract<7:0>(v7304))
  t530 = (0x5 * extract<7:0>(v7304))
  t531 = (0x6 * extract<7:0>(v7304))
  t532 = (0x7 * extract<7:0>(v7304))
  t533 = (0x8 * extract<7:0>(v7304))
  t534 = (0x9 * extract<7:0>(v7304))
  t535 = (0xa * extract<7:0>(v7304))
  t536 = (0xb * extract<7:0>(v7304))
  t537 = (0xc * extract<7:0>(v7304))
  t538 = (0xd * extract<7:0>(v7304))
  t539 = (0xe * extract<7:0>(v7304))
  t540 = (0xf * extract<7:0>(v7304))
  t541 = (0x10 * extract<7:0>(v7304))
  t542 = (0x11 * extract<7:0>(v7304))
  t543 = (0x12 * extract<7:0>(v7304))
  t544 = (0x13 * extract<7:0>(v7304))
  t545 = (0x14 * extract<7:0>(v7304))
  t546 = (0x15 * extract<7:0>(v7304))
  t547 = (0x16 * extract<7:0>(v7304))
  t548 = (0x17 * extract<7:0>(v7304))
  t549 = (0x18 * extract<7:0>(v7304))
  t550 = (0x19 * extract<7:0>(v7304))
  t551 = (0x1a * extract<7:0>(v7304))
  t552 = (0x1b * extract<7:0>(v7304))
  t553 = (0x1c * extract<7:0>(v7304))
  t554 = (0x1d * extract<7:0>(v7304))
  t555 = (0x1e * extract<7:0>(v7304))
  t556 = (0x1f * extract<7:0>(v7304))
  t557 = (0x20 * extract<7:0>(v7304))
  t558 = (0x21 * extract<7:0>(v7304))
  t559 = (0x22 * extract<7:0>(v7304))
  t560 = (0x23 * extract<7:0>(v7304))
  t561 = (0x24 * extract<7:0>(v7304))
  t562 = (0x25 * extract<7:0>(v7304))
  t563 = (0x26 * extract<7:0>(v7304))
  t564 = (0x27 * extract<7:0>(v7304))
  t565 = (0x28 * extract<7:0>(v7304))
  t566 = (0x29 * extract<7:0>(v7304))
  t567 = (0x2a * extract<7:0>(v7304))
  t568 = (0x2b * extract<7:0>(v7304))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014d3de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f64cdb: mov rbp, rsp
    rbp = v2783;

    // 0x140f64ce5: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140f64ced: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x140f64cf5: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x140f64d1c: mov rax, rdx
    rax = v2809;

    // 0x140f64d2a: mov rsi, rdx
    rsi = v2844;

    // 0x140f64d2d: sub rsi, r11
    rsi = t1;

    // 0x140f64d37: mov r10, rdi
    r10 = v2842;

    // 0x140f64d3a: mov r9, rdi
    r9 = v2842;

    // 0x140f64d44: imul r10, rsi
    r10 = v2848;

    // 0x140f64d59: sub rsi, r10
    rsi = t2;

    // 0x140f64d66: add rdi, rsi
    rdi = t3;

    // 0x140f64d69: imul rdi, r9
    rdi = v2916;

    // 0x140f64d6d: add r10, r11
    r10 = t4;

    // 0x140f64d70: add r10, rdi
    r10 = t5;

    // 0x140f64d84: mov rsi, rdx
    rsi = v2844;

    // 0x140f64d87: mov r10, r8
    r10 = v2805;

    // 0x140f64d8a: sub rsi, r8
    rsi = t6;

    // 0x140f64d8d: mov rdi, rsi
    rdi = v2968;

    // 0x140f64d90: sub rdi, r11
    rdi = t7;

    // 0x140f64d9d: add r8, rdi
    r8 = t8;

    // 0x140f64da0: imul r8, r9
    r8 = v2988;

    // 0x140f64da4: add r11, r10
    r11 = t9;

    // 0x140f64dae: add r11, r8
    r11 = t10;

    // 0x140f64dc6: sub rsi, r8
    rsi = t11;

    // 0x140f64dd3: add rdi, rsi
    rdi = t12;

    // 0x140f64deb: imul rdi, r9
    rdi = v3068;

    // 0x140f64def: add r8, r10
    r8 = t13;

    // 0x140f64df2: add r8, rdi
    r8 = t14;

    // 0x140f64e1e: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140f64e23: add rdi, r8
    rdi = t15;

    // 0x140f64e3c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f64e44: add rdi, r8
    rdi = t16;

    // 0x140f64e8b: add rdi, rsi
    rdi = v3085;

    // 0x140f64e92: mov r13, r12
    r13 = v2673;

    // 0x140f64e95: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f64ea2: mov r15, rax
    r15 = v3310;

    // 0x140f64ea8: mov r14, rax
    r14 = v3310;

    // 0x140f64eab: mov r12, rax
    r12 = v3310;

    // 0x140f64ebc: mov rcx, r11
    rcx = v3341;

    // 0x140f64eca: mov r10, rbx
    r10 = v3354;

    // 0x140f64ed8: add r10, r9
    r10 = v3367;

    // 0x140f64edb: mov rax, r10
    rax = v3371;

    // 0x140f64ede: add r10, rcx
    r10 = v3347;

    // 0x140f64ef1: mov r8, qword ptr [r13 + 0xf8]
    r8 = v2053;

    // 0x140f64ef8: mov rsi, r10
    rsi = v3381;

    // 0x140f64efb: lea rdx, [r10 + r8]
    rdx = v3405;

    // 0x140f64f02: add r10, r10
    r10 = v3411;

    // 0x140f64f05: mov rdi, rdx
    rdi = v3409;

    // 0x140f64f08: sub rdx, r10
    rdx = v3409;

    // 0x140f64f27: mov r10, r12
    r10 = v3325;

    // 0x140f64f48: and rdi, r11
    rdi = t17;

    // 0x140f64f4b: mov rbx, r8
    rbx = v3405;

    // 0x140f64f4e: shr rbx, 0x26
    rbx = t18;

    // 0x140f64f52: mov r15, rcx
    r15 = v3398;

    // 0x140f64f77: mov r9, r8
    r9 = v3405;

    // 0x140f64f7a: shr r9, 0x25
    r9 = t19;

    // 0x140f64f87: adc r15d, ebx
    r15 = t20;

    // 0x140f64f8a: add r15d, eax
    r15 = t20;

    // 0x140f64f8d: and rdx, r11
    rdx = t21;

    // 0x140f64f93: sbb r15d, ecx
    r15 = t20;

    // 0x140f64f96: shl r15, 0x26
    r15 = t22;

    // 0x140f64f9a: or r15, rdx
    r15 = t23;

    // 0x140f64fae: mov rax, r12
    rax = v3325;

    // 0x140f64fb1: xor rax, rdx
    rax = v3689;

    // 0x140f64fb8: mov rcx, rax
    rcx = v3700;

    // 0x140f64fbf: mov rsi, rax
    rsi = v3700;

    // 0x140f64fd6: mov r9, r12
    r9 = v3325;

    // 0x140f64fd9: xor r9, rax
    r9 = v3736;

    // 0x140f64fe0: mov rcx, r9
    rcx = v3747;

    // 0x140f64fe7: mov rdi, r9
    rdi = v3747;

    // 0x140f65009: mov r9, r12
    r9 = v3325;

    // 0x140f6500c: xor r9, rax
    r9 = v3798;

    // 0x140f65013: mov rcx, r9
    rcx = v3809;

    // 0x140f6501a: mov r10, r9
    r10 = v3809;

    // 0x140f6505a: mov rdi, r12
    rdi = v3325;

    // 0x140f65064: xor rdi, rax
    rdi = v3882;

    // 0x140f6506b: mov rcx, rdi
    rcx = v3904;

    // 0x140f65072: mov r9, rdi
    r9 = v3904;

    // 0x140f650a7: mov rdi, r12
    rdi = v3325;

    // 0x140f650aa: xor rdi, rax
    rdi = v3979;

    // 0x140f650b1: mov rcx, rdi
    rcx = v3990;

    // 0x140f650b8: mov r9, rdi
    r9 = v3990;

    // 0x140f650e7: mov rsi, qword ptr [r13 + 0x50]
    rsi = v2054;

    // 0x140f650f5: mov rax, rsi
    rax = v4072;

    // 0x140f650f8: xor rax, rdi
    rax = t24;

    // 0x140f650fb: imul rax, rdi
    rax = t25;

    // 0x140f650ff: mov rcx, rax
    rcx = v4085;

    // 0x140f65102: shr rcx, 0x3c
    rcx = t26;

    // 0x140f65106: mov r10, rax
    r10 = v4085;

    // 0x140f65109: shr r10, 0x20
    r10 = t27;

    // 0x140f6510d: shr r10, cl
    r10 = t28;

    // 0x140f65110: xor r10, rax
    r10 = t29;

    // 0x140f6511d: mov r11, rsi
    r11 = v4072;

    // 0x140f65120: xor r11, rax
    r11 = t30;

    // 0x140f65123: imul r11, rax
    r11 = t31;

    // 0x140f65127: mov rcx, r11
    rcx = v4132;

    // 0x140f6512a: shr rcx, 0x3c
    rcx = t32;

    // 0x140f6512e: mov r9, r11
    r9 = v4132;

    // 0x140f65131: shr r9, 0x20
    r9 = t33;

    // 0x140f65135: shr r9, cl
    r9 = t34;

    // 0x140f65138: imul r10, rdi
    r10 = t35;

    // 0x140f6513c: xor r9, r11
    r9 = t36;

    // 0x140f6513f: imul r9, rax
    r9 = t37;

    // 0x140f65151: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2842;

    // 0x140f6515a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2840;

    // 0x140f6516b: sub rdi, rdx
    rdi = v4213;

    // 0x140f65175: imul rdi, rax
    rdi = v4215;

    // 0x140f65179: xor r10, r9
    r10 = t38;

    // 0x140f65189: sete r14b
    r14 = t39;

    // 0x140f6519b: mov r10, rsi
    r10 = v4072;

    // 0x140f6519e: xor r10, rax
    r10 = t40;

    // 0x140f651a1: imul r10, rax
    r10 = t41;

    // 0x140f651a5: mov rcx, r10
    rcx = v4274;

    // 0x140f651a8: shr rcx, 0x3c
    rcx = t42;

    // 0x140f651ac: mov r11, r10
    r11 = v4274;

    // 0x140f651af: shr r11, 0x20
    r11 = t43;

    // 0x140f651b3: shr r11, cl
    r11 = t44;

    // 0x140f651b6: xor r11, r10
    r11 = t45;

    // 0x140f651b9: imul r11, rax
    r11 = t46;

    // 0x140f651bd: xor r11, r9
    r11 = t47;

    // 0x140f651cd: sete r15b
    r15 = t48;

    // 0x140f651df: mov r10, rsi
    r10 = v4072;

    // 0x140f651e2: xor r10, rax
    r10 = t49;

    // 0x140f651e5: imul r10, rax
    r10 = t50;

    // 0x140f651e9: mov rcx, r10
    rcx = v4348;

    // 0x140f651ec: shr rcx, 0x3c
    rcx = t51;

    // 0x140f651f0: mov r11, r10
    r11 = v4348;

    // 0x140f651f3: shr r11, 0x20
    r11 = t52;

    // 0x140f651f7: shr r11, cl
    r11 = t53;

    // 0x140f651fa: xor r11, r10
    r11 = t54;

    // 0x140f651fd: imul r11, rax
    r11 = t55;

    // 0x140f65201: xor r11, r9
    r11 = t56;

    // 0x140f65211: sete r11b
    r11 = t57;

    // 0x140f65223: xor rsi, rax
    rsi = t58;

    // 0x140f65226: imul rsi, rax
    rsi = t59;

    // 0x140f6522a: mov rcx, rsi
    rcx = v4420;

    // 0x140f6522d: shr rcx, 0x3c
    rcx = t60;

    // 0x140f65231: mov r10, rsi
    r10 = v4420;

    // 0x140f65234: shr r10, 0x20
    r10 = t61;

    // 0x140f65238: shr r10, cl
    r10 = t62;

    // 0x140f6523b: xor r10, rsi
    r10 = t63;

    // 0x140f6523e: imul r10, rax
    r10 = t64;

    // 0x140f65242: xor r10, r9
    r10 = t65;

    // 0x140f6524c: add rdi, rdx
    rdi = v4236;

    // 0x140f6524f: mov rax, r10
    rax = v4460;

    // 0x140f65252: sub rax, rdi
    rax = t66;

    // 0x140f6525f: add r10, rax
    r10 = t67;

    // 0x140f65262: mov eax, r15d
    rax = t68;

    // 0x140f65265: and al, r14b
    rax = t69;

    // 0x140f65268: and al, r11b
    rax = t70;

    // 0x140f6526b: movzx eax, al
    rax = t71;

    // 0x140f6526e: and eax, ebx
    rax = t72;

    // 0x140f65270: mov r9, rax
    r9 = v4528;

    // 0x140f65281: mov rsi, r8
    rsi = v3405;

    // 0x140f65284: xor rsi, rax
    rsi = t73;

    // 0x140f65287: imul rsi, rax
    rsi = t74;

    // 0x140f6528b: mov rcx, rsi
    rcx = v4559;

    // 0x140f6528e: shr rcx, 0x3c
    rcx = t75;

    // 0x140f65292: mov rdx, rsi
    rdx = v4559;

    // 0x140f65295: shr rdx, 0x20
    rdx = t76;

    // 0x140f65299: shr rdx, cl
    rdx = t77;

    // 0x140f6529c: imul r10, r9
    r10 = t78;

    // 0x140f652a0: add r10, rdi
    r10 = t79;

    // 0x140f652a3: xor rdx, rsi
    rdx = t80;

    // 0x140f652a6: imul rdx, rax
    rdx = t81;

    // 0x140f652b4: mov rsi, r8
    rsi = v3405;

    // 0x140f652b7: xor rsi, rax
    rsi = t82;

    // 0x140f652ba: imul rsi, rax
    rsi = t83;

    // 0x140f652be: mov rcx, rsi
    rcx = v4622;

    // 0x140f652c1: shr rcx, 0x3c
    rcx = t84;

    // 0x140f652c5: mov rdi, rsi
    rdi = v4622;

    // 0x140f652c8: shr rdi, 0x20
    rdi = t85;

    // 0x140f652cc: shr rdi, cl
    rdi = t86;

    // 0x140f652cf: xor rdi, rsi
    rdi = t87;

    // 0x140f652d2: imul rdi, rax
    rdi = t88;

    // 0x140f652d9: mov r9, r12
    r9 = v4204;

    // 0x140f652eb: sub rcx, r10
    rcx = t89;

    // 0x140f652fc: mov r15, rcx
    r15 = v4698;

    // 0x140f652ff: xor rdx, rdi
    rdx = t90;

    // 0x140f6530c: xor rax, rdx
    rax = t91;

    // 0x140f65316: sete r11b
    r11 = t92;

    // 0x140f65328: mov rdx, r8
    rdx = v3405;

    // 0x140f6532b: xor rdx, rax
    rdx = t93;

    // 0x140f6532e: imul rdx, rax
    rdx = t94;

    // 0x140f65332: mov rcx, rdx
    rcx = v4748;

    // 0x140f65335: shr rcx, 0x3c
    rcx = t95;

    // 0x140f65339: mov rsi, rdx
    rsi = v4748;

    // 0x140f6533c: shr rsi, 0x20
    rsi = t96;

    // 0x140f65340: shr rsi, cl
    rsi = t97;

    // 0x140f65343: xor rsi, rdx
    rsi = t98;

    // 0x140f65346: imul rsi, rax
    rsi = t99;

    // 0x140f6534a: xor rsi, rdi
    rsi = t100;

    // 0x140f65359: xor rcx, rsi
    rcx = t101;

    // 0x140f65363: sete al
    rax = t102;

    // 0x140f65366: mov r14d, eax
    r14 = t103;

    // 0x140f65376: mov rdx, r8
    rdx = v3405;

    // 0x140f65379: xor rdx, rax
    rdx = t104;

    // 0x140f6537c: imul rdx, rax
    rdx = t105;

    // 0x140f65380: mov rcx, rdx
    rcx = v4845;

    // 0x140f65383: shr rcx, 0x3c
    rcx = t106;

    // 0x140f65387: mov rsi, rdx
    rsi = v4845;

    // 0x140f6538a: shr rsi, 0x20
    rsi = t107;

    // 0x140f6538e: shr rsi, cl
    rsi = t108;

    // 0x140f65391: xor rsi, rdx
    rsi = t109;

    // 0x140f65394: imul rsi, rax
    rsi = t110;

    // 0x140f65398: mov edx, r11d
    rdx = t111;

    // 0x140f6539b: and dl, r14b
    rdx = t112;

    // 0x140f6539e: and dl, bl
    rdx = t113;

    // 0x140f653a0: xor rsi, rdi
    rsi = t114;

    // 0x140f653af: xor rcx, rsi
    rcx = t115;

    // 0x140f653b9: sete al
    rax = t116;

    // 0x140f653bc: mov ebx, eax
    rbx = t117;

    // 0x140f653cb: xor r8, rax
    r8 = t118;

    // 0x140f653ce: imul r8, rax
    r8 = t119;

    // 0x140f653d2: mov rcx, r8
    rcx = v4957;

    // 0x140f653d5: shr rcx, 0x3c
    rcx = t120;

    // 0x140f653d9: mov rsi, r8
    rsi = v4957;

    // 0x140f653dc: shr rsi, 0x20
    rsi = t121;

    // 0x140f653e0: shr rsi, cl
    rsi = t122;

    // 0x140f653ea: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140f653f2: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x140f65438: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x140f65446: mov r11, qword ptr [rbp - 0x100]
    r11 = v2807;

    // 0x140f6544d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2882;

    // 0x140f65457: xor rsi, r8
    rsi = t123;

    // 0x140f6545a: imul rsi, rax
    rsi = t124;

    // 0x140f6545e: xor rsi, rdi
    rsi = t125;

    // 0x140f65461: sub rsi, r10
    rsi = t126;

    // 0x140f65464: mov r14, r15
    r14 = v4702;

    // 0x140f6546e: sub rsi, r15
    rsi = v5112;

    // 0x140f6547b: add r8, rsi
    r8 = t127;

    // 0x140f654a9: mov rsi, r11
    rsi = v5088;

    // 0x140f654ac: xor rsi, rax
    rsi = t128;

    // 0x140f654af: imul rsi, rax
    rsi = t129;

    // 0x140f654b3: mov rcx, rsi
    rcx = v5207;

    // 0x140f654b6: shr rcx, 0x3c
    rcx = t130;

    // 0x140f654ba: mov rdx, rsi
    rdx = v5207;

    // 0x140f654bd: shr rdx, 0x20
    rdx = t131;

    // 0x140f654c1: shr rdx, cl
    rdx = t132;

    // 0x140f654ce: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2936;

    // 0x140f654d7: xor rdx, rsi
    rdx = t133;

    // 0x140f654da: imul rdx, rax
    rdx = t134;

    // 0x140f654e8: mov rdi, r11
    rdi = v5088;

    // 0x140f654eb: xor rdi, rsi
    rdi = t135;

    // 0x140f654ee: imul rdi, rsi
    rdi = t136;

    // 0x140f654f2: mov rcx, rdi
    rcx = v5264;

    // 0x140f654f5: shr rcx, 0x3c
    rcx = t137;

    // 0x140f654f9: mov rax, rdi
    rax = v5264;

    // 0x140f654fc: shr rax, 0x20
    rax = t138;

    // 0x140f65500: shr rax, cl
    rax = t139;

    // 0x140f65503: xor rax, rdi
    rax = t140;

    // 0x140f65506: imul rax, rsi
    rax = t141;

    // 0x140f65520: add r9, r10
    r9 = v4592;

    // 0x140f6552d: sub rsi, r9
    rsi = t142;

    // 0x140f65534: xor rdx, rax
    rdx = t143;

    // 0x140f65546: sete dil
    rdi = t144;

    // 0x140f6554a: mov r12d, edi
    r12 = t145;

    // 0x140f6555a: mov rdi, r11
    rdi = v5088;

    // 0x140f6555d: xor rdi, rdx
    rdi = t146;

    // 0x140f65560: imul rdi, rdx
    rdi = t147;

    // 0x140f65564: mov rcx, rdi
    rcx = v5406;

    // 0x140f65567: shr rcx, 0x3c
    rcx = t148;

    // 0x140f6556b: mov rbx, rdi
    rbx = v5406;

    // 0x140f6556e: shr rbx, 0x20
    rbx = t149;

    // 0x140f65572: shr rbx, cl
    rbx = t150;

    // 0x140f6557f: mov r14, qword ptr [rbp - 0x30]
    r14 = v3019;

    // 0x140f65589: xor rbx, rdi
    rbx = t151;

    // 0x140f6558c: imul rbx, rdx
    rbx = t152;

    // 0x140f65590: xor rbx, rax
    rbx = t153;

    // 0x140f655a0: sete r13b
    r13 = t154;

    // 0x140f655b2: mov rdi, r11
    rdi = v5088;

    // 0x140f655b5: xor rdi, rdx
    rdi = t155;

    // 0x140f655b8: imul rdi, rdx
    rdi = t156;

    // 0x140f655bc: mov rcx, rdi
    rcx = v5503;

    // 0x140f655bf: shr rcx, 0x3c
    rcx = t157;

    // 0x140f655c3: mov r14, rdi
    r14 = v5503;

    // 0x140f655c6: shr r14, 0x20
    r14 = t158;

    // 0x140f655ca: shr r14, cl
    r14 = t159;

    // 0x140f655d7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3105;

    // 0x140f655e0: xor r14, rdi
    r14 = t160;

    // 0x140f655e3: imul r14, rdx
    r14 = t161;

    // 0x140f655e7: mov edx, r12d
    rdx = t145;

    // 0x140f655ea: and dl, r13b
    rdx = t162;

    // 0x140f655ed: and dl, r15b
    rdx = t163;

    // 0x140f655f0: xor r14, rax
    r14 = t164;

    // 0x140f65602: sete dil
    rdi = t165;

    // 0x140f65606: mov r13d, edi
    r13 = t166;

    // 0x140f65616: mov rdi, r11
    rdi = v5088;

    // 0x140f65619: xor rdi, r14
    rdi = t167;

    // 0x140f6561c: imul rdi, r14
    rdi = t168;

    // 0x140f65620: mov rcx, rdi
    rcx = v5629;

    // 0x140f65623: shr rcx, 0x3c
    rcx = t169;

    // 0x140f65627: mov rbx, rdi
    rbx = v5629;

    // 0x140f6562a: shr rbx, 0x20
    rbx = t170;

    // 0x140f6562e: shr rbx, cl
    rbx = t171;

    // 0x140f6563b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3289;

    // 0x140f6563f: mov r15, qword ptr [rbp - 0x90]
    r15 = v3671;

    // 0x140f6564a: xor rbx, rdi
    rbx = t172;

    // 0x140f6564d: imul rbx, r14
    rbx = t173;

    // 0x140f65651: xor rbx, rax
    rbx = t174;

    // 0x140f65658: mov rax, rbx
    rax = v5686;

    // 0x140f6565b: sub rax, r10
    rax = t175;

    // 0x140f6565e: sub rax, qword ptr [rbp - 0x98]
    rax = v5706;

    // 0x140f65665: sub rax, r8
    rax = v5714;

    // 0x140f65668: sub rax, rsi
    rax = v5722;

    // 0x140f65675: add rcx, rax
    rcx = t176;

    // 0x140f65678: add r9, qword ptr [rbp - 0x80]
    r9 = t177;

    // 0x140f6567c: add r9, rsi
    r9 = v5748;

    // 0x140f65689: add rax, r9
    rax = t178;

    // 0x140f65696: mov r12, rdx
    r12 = v5776;

    // 0x140f6569d: add rax, rcx
    rax = v5766;

    // 0x140f656a4: mov r8, qword ptr [rbp - 0x10]
    r8 = v5153;

    // 0x140f656a8: or r8, qword ptr [rbp - 0xa0]
    r8 = v4685;

    // 0x140f656bd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2840;

    // 0x140f656c4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3126;

    // 0x140f656d8: mov r14, qword ptr [rbp - 0x118]
    r14 = v3167;

    // 0x140f656df: mov rax, r14
    rax = v5870;

    // 0x140f656e2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4178;

    // 0x140f656ea: mov r10, qword ptr [rbp - 0x110]
    r10 = v3146;

    // 0x140f656f1: add r11, r10
    r11 = t179;

    // 0x140f656f4: mov rdx, r11
    rdx = v5882;

    // 0x140f656f7: sub rdx, rax
    rdx = v5890;

    // 0x140f656fa: mov r15, qword ptr [rbp - 0x50]
    r15 = v4223;

    // 0x140f656fe: imul rdx, r15
    rdx = v5892;

    // 0x140f65702: mov rcx, r13
    rcx = v5862;

    // 0x140f65705: sub rcx, rax
    rcx = v5906;

    // 0x140f65708: add rax, rdx
    rax = v5902;

    // 0x140f6570b: sub rcx, rdx
    rcx = t180;

    // 0x140f6571b: mov rdx, r8
    rdx = v5821;

    // 0x140f6571e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4528;

    // 0x140f65722: or rdx, rdi
    rdx = v5944;

    // 0x140f65725: sub r14, rax
    r14 = t181;

    // 0x140f65728: mov rdi, r14
    rdi = v5953;

    // 0x140f6572b: imul rdi, rdx
    rdi = t182;

    // 0x140f6572f: sub rcx, rdi
    rcx = t183;

    // 0x140f65732: sub r14, rdi
    r14 = t184;

    // 0x140f65735: add rax, r9
    rax = t185;

    // 0x140f65738: add rax, rdi
    rax = t186;

    // 0x140f6573b: mov r8, qword ptr [rbp - 0x20]
    r8 = v5322;

    // 0x140f65743: mov rdi, r14
    rdi = v5975;

    // 0x140f65746: sub rdi, rcx
    rdi = v6005;

    // 0x140f65749: add rax, rcx
    rax = v5991;

    // 0x140f65750: add rax, rdi
    rax = v6015;

    // 0x140f65753: mov rdi, r10
    rdi = v5880;

    // 0x140f65756: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3325;

    // 0x140f6575d: add r12, r10
    r12 = v5880;

    // 0x140f65760: mov rcx, r12
    rcx = v6039;

    // 0x140f65763: mov r14, rsi
    r14 = v5874;

    // 0x140f6576a: sub rdi, rcx
    rdi = v6035;

    // 0x140f6576d: add rdi, qword ptr [rbp - 0x90]
    rdi = t187;

    // 0x140f65774: imul rdi, r15
    rdi = v6063;

    // 0x140f65778: mov r10, rdi
    r10 = v6071;

    // 0x140f6577b: add rdi, rcx
    rdi = v6071;

    // 0x140f6577e: sub r12, rdi
    r12 = t188;

    // 0x140f65781: imul rdx, r12
    rdx = t189;

    // 0x140f65785: mov rdi, r13
    rdi = v5862;

    // 0x140f65788: sub rdi, rcx
    rdi = v6097;

    // 0x140f6578b: sub rdi, rdx
    rdi = t190;

    // 0x140f6578e: sub rdi, r10
    rdi = t191;

    // 0x140f65791: add rcx, r9
    rcx = v5934;

    // 0x140f65798: add rcx, r10
    rcx = t192;

    // 0x140f6579b: sub r12, rdx
    r12 = t193;

    // 0x140f6579e: add rcx, rdx
    rcx = t194;

    // 0x140f657a5: sub r12, rdi
    r12 = v6150;

    // 0x140f657a8: add rcx, rdi
    rcx = v6158;

    // 0x140f657ab: mov r15, qword ptr [rbp - 0x18]
    r15 = v5776;

    // 0x140f657b3: add rcx, r12
    rcx = v6178;

    // 0x140f657b6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4918;

    // 0x140f657bd: or rsi, qword ptr [rbp - 0xc0]
    rsi = t195;

    // 0x140f657c8: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2966;

    // 0x140f657cf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5075;

    // 0x140f657d6: sub rdi, rbx
    rdi = t196;

    // 0x140f657d9: mov r10b, byte ptr [rbp - 8]
    r10 = t197;

    // 0x140f657e0: or rsi, qword ptr [rbp - 0xd8]
    rsi = t198;

    // 0x140f657e7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3308;

    // 0x140f657ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5800;

    // 0x140f65803: setne al
    rax = t199;

    // 0x140f65806: or al, r10b
    rax = t200;

    // 0x140f65809: and al, dl
    rax = t201;

    // 0x140f65811: movzx eax, al
    rax = t202;

    // 0x140f65814: or ecx, eax
    rcx = t202;

    // 0x140f65816: imul rcx, rdi
    rcx = t203;

    // 0x140f6581a: add rcx, rbx
    rcx = t204;

    // 0x140f65825: mov r10, qword ptr [rbp - 0x50]
    r10 = v4223;

    // 0x140f65829: or r10, r14
    r10 = v6337;

    // 0x140f6582c: or r10, qword ptr [rbp - 0x48]
    r10 = t205;

    // 0x140f65830: or r10, qword ptr [rbp - 0x10]
    r10 = v6346;

    // 0x140f65834: mov rax, r10
    rax = v6353;

    // 0x140f65837: imul rax, r11
    rax = t206;

    // 0x140f6583b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3188;

    // 0x140f65842: sub rcx, rax
    rcx = t207;

    // 0x140f65849: sub r11, rax
    r11 = t208;

    // 0x140f6584c: sub r11, rcx
    r11 = v6380;

    // 0x140f6584f: add rax, r9
    rax = t209;

    // 0x140f65852: add rax, rcx
    rax = v6396;

    // 0x140f65859: add rax, r11
    rax = v6404;

    // 0x140f65866: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5036;

    // 0x140f6586d: sub r9, r15
    r9 = v6428;

    // 0x140f65875: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5023;

    // 0x140f6587c: sbb r8, r14
    r8 = v6440;

    // 0x140f65895: mov al, byte ptr [rbp - 5]
    rax = t39;

    // 0x140f65898: and al, byte ptr [rbp - 4]
    rax = t210;

    // 0x140f6589b: and al, byte ptr [rbp - 6]
    rax = t211;

    // 0x140f6589e: movzx edi, al
    rdi = t212;

    // 0x140f658a1: mov rax, qword ptr [rbp - 0x88]
    rax = v2842;

    // 0x140f658a8: and edi, eax
    rdi = t213;

    // 0x140f658b7: mov r11, qword ptr [rbp - 0x40]
    r11 = v2840;

    // 0x140f658c0: mov eax, dword ptr [rbp - 0x54]
    rax = t214;

    // 0x140f658c3: and al, dl
    rax = t215;

    // 0x140f658c5: and al, byte ptr [rbp - 2]
    rax = t215;

    // 0x140f658cb: mov ecx, dword ptr [rbp - 0x5c]
    rcx = t216;

    // 0x140f658d0: mov eax, dword ptr [rbp - 0x60]
    rax = t217;

    // 0x140f658d3: and al, byte ptr [rbp - 3]
    rax = t218;

    // 0x140f658d6: and al, bl
    rax = t219;

    // 0x140f658db: mov edx, dword ptr [rbp - 0x64]
    rdx = t220;

    // 0x140f658e2: or edi, ecx
    rdi = t213;

    // 0x140f658e4: or edi, edx
    rdi = t221;

    // 0x140f658e6: mov rax, rdi
    rax = v6620;

    // 0x140f658f0: add rdx, r8
    rdx = v6634;

    // 0x140f658f3: add rax, r15
    rax = v6426;

    // 0x140f65909: mov rax, qword ptr [rbp - 0x130]
    rax = v3209;

    // 0x140f65910: imul r10, rax
    r10 = t222;

    // 0x140f65914: sub r13, r10
    r13 = t223;

    // 0x140f65917: sub rax, r10
    rax = t224;

    // 0x140f6591a: add r10, qword ptr [rbp - 0x38]
    r10 = t225;

    // 0x140f6591e: mov r14, qword ptr [rbp - 0x20]
    r14 = v5322;

    // 0x140f65926: sub rax, r13
    rax = v6698;

    // 0x140f65929: add r10, r13
    r10 = v6706;

    // 0x140f6592c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5776;

    // 0x140f65934: add r10, rax
    r10 = v6728;

    // 0x140f65941: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5062;

    // 0x140f65948: sub rdx, rsi
    rdx = v6754;

    // 0x140f65950: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5049;

    // 0x140f65957: sbb r9, rcx
    r9 = v6766;

    // 0x140f65962: mov rax, rdi
    rax = v6620;

    // 0x140f6596c: add rdx, r9
    rdx = v6794;

    // 0x140f6596f: add rax, rsi
    rax = v6752;

    // 0x140f65992: mov r10, qword ptr [rbp - 0x80]
    r10 = v4997;

    // 0x140f65996: mov rdx, r10
    rdx = v6853;

    // 0x140f65999: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5010;

    // 0x140f659b3: add rcx, qword ptr [rbp - 0x108]
    rcx = t226;

    // 0x140f659c7: mov r8, qword ptr [rbp - 0x48]
    r8 = v4528;

    // 0x140f659cb: imul rcx, r8
    rcx = t227;

    // 0x140f659d2: sub rsi, rcx
    rsi = t228;

    // 0x140f659df: add rdi, rsi
    rdi = t229;

    // 0x140f659e2: add rdx, qword ptr [rbp - 0x30]
    rdx = t230;

    // 0x140f659ea: sub rdx, rcx
    rdx = t231;

    // 0x140f659ed: sub rdx, rdi
    rdx = v6946;

    // 0x140f659fa: add rsi, rdx
    rsi = t232;

    // 0x140f65a00: add rax, rcx
    rax = t233;

    // 0x140f65a03: add rax, rdi
    rax = v6980;

    // 0x140f65a10: add rcx, rax
    rcx = t234;

    // 0x140f65a17: add rcx, rsi
    rcx = v6998;

    // 0x140f65a29: mov rdx, r10
    rdx = v6853;

    // 0x140f65a3c: add rcx, rax
    rcx = v7045;

    // 0x140f65a51: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4178;

    // 0x140f65a71: add rdx, rcx
    rdx = v7086;

    // 0x140f65a74: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7088;

    // 0x140f65a8a: imul rdi, r8
    rdi = t235;

    // 0x140f65a8e: sub rcx, rdi
    rcx = t236;

    // 0x140f65a9b: add r8, rcx
    r8 = t237;

    // 0x140f65aa3: sub rcx, r8
    rcx = v7116;

    // 0x140f65ab0: add r10, rcx
    r10 = t238;

    // 0x140f65ab7: sub rcx, r10
    rcx = v7138;

    // 0x140f65aba: add rcx, rsi
    rcx = t239;

    // 0x140f65ac1: add rax, r9
    rax = v6857;

    // 0x140f65ac7: add rax, rdi
    rax = t240;

    // 0x140f65aca: add rax, r8
    rax = v7196;

    // 0x140f65acd: add rax, r10
    rax = v7204;

    // 0x140f65ad0: add rax, rcx
    rax = v7212;

    // 0x140f65add: add rcx, rax
    rcx = t241;

    // 0x140f65ae0: add rcx, qword ptr [rbp - 0x28]
    rcx = t242;

    // 0x140f65aeb: pop rbp
    rbp = v2057;

    // 0x1403dd8fc: mov rsp, r12
    rsp = v6241;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6027;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6192;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6318;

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
    rbx = v6416;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6742;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dd90c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403de995: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014d3ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014d3fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14014d412: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140f64cda: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f64d07: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7ca832738e264d;

    // 0x140f64d19: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7ca832738e264e;

    // 0x140f64d30: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t327;
    *(uint8_t*)0x7fff001fed36 = t328;
    *(uint8_t*)0x7fff001fed35 = t329;
    *(uint8_t*)0x7fff001fed34 = t330;
    *(uint8_t*)0x7fff001fed33 = t331;
    *(uint8_t*)0x7fff001fed32 = t332;
    *(uint8_t*)0x7fff001fed31 = t333;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x140f64d3d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2842;

    // 0x140f64d48: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140f64d73: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v2936;

    // 0x140f64da7: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t348;
    *(uint8_t*)0x7fff001fed16 = t349;
    *(uint8_t*)0x7fff001fed15 = t350;
    *(uint8_t*)0x7fff001fed14 = t351;
    *(uint8_t*)0x7fff001fed13 = t352;
    *(uint8_t*)0x7fff001fed12 = t353;
    *(uint8_t*)0x7fff001fed11 = t354;
    *(uint64_t*)0x7fff001fed10 = v2966;

    // 0x140f64db1: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t355;
    *(uint8_t*)0x7fff001fee06 = t356;
    *(uint8_t*)0x7fff001fee05 = t357;
    *(uint8_t*)0x7fff001fee04 = t358;
    *(uint8_t*)0x7fff001fee03 = t359;
    *(uint8_t*)0x7fff001fee02 = t360;
    *(uint8_t*)0x7fff001fee01 = t361;
    *(uint64_t*)0x7fff001fee00 = v3019;

    // 0x140f64dbf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x5b;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0xa1;
    *(uint8_t*)0x7fff001fedf3 = 0xf3;
    *(uint8_t*)0x7fff001fedf2 = 0x2a;
    *(uint8_t*)0x7fff001fedf1 = 0x45;
    *(uint64_t*)0x7fff001fedf0 = v2840;

    // 0x140f64df5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v3105;

    // 0x140f64e06: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3126;

    // 0x140f64e17: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x73;
    *(uint8_t*)0x7fff001fed26 = 0xf2;
    *(uint8_t*)0x7fff001fed25 = 0xa7;
    *(uint8_t*)0x7fff001fed24 = 0x72;
    *(uint8_t*)0x7fff001fed23 = 0xfa;
    *(uint8_t*)0x7fff001fed22 = 0x4a;
    *(uint8_t*)0x7fff001fed21 = 0x7;
    *(uint64_t*)0x7fff001fed20 = v3146;

    // 0x140f64e26: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t369;
    *(uint8_t*)0x7fff001fed1e = t370;
    *(uint8_t*)0x7fff001fed1d = t371;
    *(uint8_t*)0x7fff001fed1c = t372;
    *(uint8_t*)0x7fff001fed1b = t373;
    *(uint8_t*)0x7fff001fed1a = t374;
    *(uint8_t*)0x7fff001fed19 = t375;
    *(uint64_t*)0x7fff001fed18 = v3167;

    // 0x140f64e35: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x73;
    *(uint8_t*)0x7fff001fed0e = 0xf3;
    *(uint8_t*)0x7fff001fed0d = 0x7;
    *(uint8_t*)0x7fff001fed0c = 0x72;
    *(uint8_t*)0x7fff001fed0b = 0xfa;
    *(uint8_t*)0x7fff001fed0a = 0x4a;
    *(uint8_t*)0x7fff001fed09 = 0xb;
    *(uint64_t*)0x7fff001fed08 = v3188;

    // 0x140f64e47: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t376;
    *(uint8_t*)0x7fff001fed06 = t377;
    *(uint8_t*)0x7fff001fed05 = t378;
    *(uint8_t*)0x7fff001fed04 = t379;
    *(uint8_t*)0x7fff001fed03 = t380;
    *(uint8_t*)0x7fff001fed02 = t381;
    *(uint8_t*)0x7fff001fed01 = t382;
    *(uint64_t*)0x7fff001fed00 = v3209;

    // 0x140f64e58: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xe99ae2baa4de362f;

    // 0x140f64e69: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xe99ae2baa4de3630;

    // 0x140f64e6f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f64e8e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3289;

    // 0x140f64f5c: cmp r9, rax
    *(bytes<0>*)<sym> = v3367;

    // 0x140f64f63: cmp rcx, rax
    *(bytes<0>*)<sym> = v3398;

    // 0x140f64f84: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3512;

    // 0x140f64f87: adc r15d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x140f64f90: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f64f9d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v3671;

    // 0x140f65045: cmp r10, rax
    *(bytes<0>*)<sym> = 0x44b73eab084f339b;

    // 0x140f6504c: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140f6505d: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3325;

    // 0x140f65092: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3dd068f432f02231;

    // 0x140f6509a: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140f650db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb115cfce5e9f4028;

    // 0x140f650e4: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140f65149: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4178;

    // 0x140f65171: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4223;

    // 0x140f65186: cmp r10, rax
    *(bytes<0>*)<sym> = t391;

    // 0x140f6518d: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t392;
    *(uint8_t*)0x7fff001fee2b = t392;

    // 0x140f651ca: cmp r11, rax
    *(bytes<0>*)<sym> = t393;

    // 0x140f651d1: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = t394;
    *(uint8_t*)0x7fff001fee2a = t394;

    // 0x140f6520e: cmp r11, rax
    *(bytes<0>*)<sym> = t395;

    // 0x140f65215: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t396;
    *(uint8_t*)0x7fff001fee2c = t396;

    // 0x140f65245: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t397;
    *(uint8_t*)0x7fff001fed2e = t398;
    *(uint8_t*)0x7fff001fed2d = t399;
    *(uint8_t*)0x7fff001fed2c = t400;
    *(uint8_t*)0x7fff001fed2b = t401;
    *(uint8_t*)0x7fff001fed2a = t402;
    *(uint8_t*)0x7fff001fed29 = t403;
    *(uint64_t*)0x7fff001fed28 = v4460;

    // 0x140f65262: mov eax, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x140f6526b: movzx eax, al
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x140f6526e: and eax, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x140f65273: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v4528;

    // 0x140f652f1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4685;

    // 0x140f6530f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v4713;

    // 0x140f6531a: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t422;
    *(uint8_t*)0x7fff001fee2d = t422;

    // 0x140f6535c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v4804;

    // 0x140f65366: mov r14d, eax
    *(bytes<0>*)<sym> = t430;

    // 0x140f65369: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t431;
    *(uint32_t*)0x7fff001fedcc = t430;

    // 0x140f65398: mov edx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x140f653b2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t433;
    *(uint8_t*)0x7fff001fed7e = t434;
    *(uint8_t*)0x7fff001fed7d = t435;
    *(uint8_t*)0x7fff001fed7c = t436;
    *(uint8_t*)0x7fff001fed7b = t437;
    *(uint8_t*)0x7fff001fed7a = t438;
    *(uint8_t*)0x7fff001fed79 = t439;
    *(uint64_t*)0x7fff001fed78 = v4918;

    // 0x140f653bc: mov ebx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x140f653be: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t441;
    *(uint32_t*)0x7fff001fedd0 = t440;

    // 0x140f653e3: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v3308;

    // 0x140f653ee: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xcf;
    *(uint8_t*)0x7fff001fedb6 = 0xa2;
    *(uint8_t*)0x7fff001fedb5 = 0xf;
    *(uint8_t*)0x7fff001fedb4 = 0xaf;
    *(uint8_t*)0x7fff001fedb3 = 0x6e;
    *(uint8_t*)0x7fff001fedb2 = 0x3d;
    *(uint8_t*)0x7fff001fedb1 = 0x2c;
    *(uint64_t*)0x7fff001fedb0 = v4997;

    // 0x140f653f9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v5010;

    // 0x140f65407: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5023;

    // 0x140f65415: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5036;

    // 0x140f65423: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5049;

    // 0x140f65431: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5062;

    // 0x140f6543f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0xc7;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0xf6;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xc5;
    *(uint64_t*)0x7fff001fed88 = v5075;

    // 0x140f65467: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4702;

    // 0x140f65483: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5153;

    // 0x140f65497: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8ead5645d2b1e25a;

    // 0x140f65512: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140f65518: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5322;

    // 0x140f65543: cmp rdx, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140f6554a: mov r12d, edi
    *(bytes<0>*)<sym> = t443;

    // 0x140f6554d: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t444;
    *(uint32_t*)0x7fff001fedd4 = t443;

    // 0x140f6559d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x140f655a4: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t446;
    *(uint8_t*)0x7fff001fee2e = t446;

    // 0x140f655db: movdqu xmmword ptr [rcx + rbx], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140f655ff: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x140f65606: mov r13d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x140f65609: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t449;
    *(uint32_t*)0x7fff001feddc = t448;

    // 0x140f65646: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff00f = t450;
    *(uint8_t*)0x7fff001ff00e = t451;
    *(uint8_t*)0x7fff001ff00d = t452;
    *(uint8_t*)0x7fff001ff00c = t453;
    *(uint8_t*)0x7fff001ff00b = t454;
    *(uint8_t*)0x7fff001ff00a = t455;
    *(uint8_t*)0x7fff001ff009 = t456;
    *(uint64_t*)0x7fff001ff008 = v5662;

    // 0x140f65654: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t457;
    *(uint8_t*)0x7fff001fee06 = t458;
    *(uint8_t*)0x7fff001fee05 = t459;
    *(uint8_t*)0x7fff001fee04 = t460;
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint64_t*)0x7fff001fee00 = v5686;

    // 0x140f65699: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5776;

    // 0x140f656a0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t464;
    *(uint8_t*)0x7fff001fee0e = t465;
    *(uint8_t*)0x7fff001fee0d = t466;
    *(uint8_t*)0x7fff001fee0c = t467;
    *(uint8_t*)0x7fff001fee0b = t468;
    *(uint8_t*)0x7fff001fee0a = t469;
    *(uint8_t*)0x7fff001fee09 = t470;
    *(uint64_t*)0x7fff001fee08 = v5800;

    // 0x140f656af: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5821;

    // 0x140f65794: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x8c;
    *(uint8_t*)0x7fff001fedfe = 0xd;
    *(uint8_t*)0x7fff001fedfd = 0x58;
    *(uint8_t*)0x7fff001fedfc = 0x8d;
    *(uint8_t*)0x7fff001fedfb = 0x5;
    *(uint8_t*)0x7fff001fedfa = 0xb5;
    *(uint8_t*)0x7fff001fedf9 = 0xf8;
    *(uint64_t*)0x7fff001fedf8 = v5934;

    // 0x140f657f2: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v6243;

    // 0x140f657f6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v6027;

    // 0x140f657fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v6192;

    // 0x140f65811: movzx eax, al
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x140f6581d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v6318;

    // 0x140f6587f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t501;
    *(uint8_t*)0x7fff001fef96 = t502;
    *(uint8_t*)0x7fff001fef95 = t503;
    *(uint8_t*)0x7fff001fef94 = t504;
    *(uint8_t*)0x7fff001fef93 = t505;
    *(uint8_t*)0x7fff001fef92 = t506;
    *(uint8_t*)0x7fff001fef91 = t507;
    *(uint64_t*)0x7fff001fef90 = v6416;

    // 0x140f6589e: movzx edi, al
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x140f658a8: and edi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140f658c0: mov eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t448;

    // 0x140f658cb: mov ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t443;

    // 0x140f658d0: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t440;

    // 0x140f658db: mov edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t430;

    // 0x140f658e4: or edi, edx
    *(bytes<0>*)<sym> = t511;

    // 0x140f658f9: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6646;

    // 0x140f65901: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6654;

    // 0x140f6595a: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v6742;

    // 0x140f65975: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v6806;

    // 0x140f6597d: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6814;

    // 0x140f65a1a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v7010;

    // 0x140f65a3f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xc9;
    *(uint64_t*)0x7fff001fefe0 = v7053;

    // 0x1403dd8ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403dd904;

    // 0x1403dd90c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd910;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;
```
