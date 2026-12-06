# Devirtualized pseudocode — chain driver_1404891d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404891d7` |
| seed | `0x9810c135f8d8ac18` |
| insns_emulated | `3602` |
| expected_insns | `877` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c87` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 6374 |
| stmts after lifting | 2132 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c89
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3169)
    t2 = zext<?>(v4025)
    t3 = zext<?>(v4047)
    t4 = zext<?>(v4064)
    t5 = zext<?>(v4085)
    t6 = (v4347 ^ v4343)
    t7 = (v4349 * v4343)
    t8 = (v4360 >> 0x3c)
    t9 = (v4369 >> 0x20)
   t10 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t11 = (v4378 ^ v4356)
   t12 = (v4397 * v4343)
   t13 = (v4410 ^ v4408)
   t14 = (v4412 * v4408)
   t15 = (v4423 >> 0x3c)
   t16 = (v4432 >> 0x20)
   t17 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t18 = (v4441 ^ v4419)
   t19 = (v4448 * v4408)
   t20 = (v4455 ^ v4404)
   t21 = (v4468 ^ v4466)
   t22 = (v4470 * v4466)
   t23 = (v4481 >> 0x3c)
   t24 = (v4490 >> 0x20)
   t25 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t26 = (v4506 + v4459)
   t27 = (v4499 ^ v4477)
   t28 = (v4516 * v4466)
   t29 = (v4523 ^ v4404)
   t30 = (v4536 ^ v4534)
   t31 = (v4538 * v4534)
   t32 = (v4549 >> 0x3c)
   t33 = (v4558 >> 0x20)
   t34 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t35 = (v4574 ^ v4527)
   t36 = (v4567 ^ v4545)
   t37 = (v4583 * v4534)
   t38 = (v4590 ^ v4404)
   t39 = (v4601 ^ v4594)
   t40 = (v4603 | v4576)
   t41 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t42 = (v4345 ^ v4662)
   t43 = (v4664 * v4662)
   t44 = (v4675 >> 0x3c)
   t45 = (v4684 >> 0x20)
   t46 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t47 = (v4693 ^ v4671)
   t48 = (v4709 * v4662)
   t49 = (v4716 ^ v4404)
   t50 = concat(0x0, ((v4742 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4788)
   t52 = (v4789 * v4508)
   t53 = (v4873 - v4796)
   t54 = (v4875 + 0x54123)
   t55 = (v5184 - v5191)
   t56 = (v5207 + v5199)
   t57 = (v5233 ^ v5229)
   t58 = (v5235 * v5229)
   t59 = (v5246 >> 0x3c)
   t60 = (v5255 >> 0x20)
   t61 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
   t62 = (v5264 ^ v5242)
   t63 = (v5280 ^ v5278)
   t64 = (v5282 * v5278)
   t65 = (v5293 >> 0x3c)
   t66 = (v5302 >> 0x20)
   t67 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t68 = (v5271 * v5229)
   t69 = (v5311 ^ v5289)
   t70 = (v5322 * v5278)
   t71 = (v5329 ^ v5318)
   t72 = (v5342 ^ v5340)
   t73 = (v5346 * v5340)
   t74 = (v5357 >> 0x3c)
   t75 = (v5366 >> 0x20)
   t76 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t77 = (v5382 ^ v5333)
   t78 = (v5375 ^ v5353)
   t79 = (v5404 * v5340)
   t80 = (v5411 ^ v5318)
   t81 = (v5422 ^ v5415)
   t82 = (v5455 - v5221)
   t83 = (v5482 | v5424)
   t84 = concat(extract<63:8>(v5391), ((v5489 == 1) ? 0x1 : 0x0))
   t85 = (v5495 ^ v5493)
   t86 = (v5497 * v5493)
   t87 = (v5508 >> 0x3c)
   t88 = (v5517 >> 0x20)
   t89 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t90 = concat(extract<63:8>(v5391), 0x0)
   t91 = (v5526 ^ v5504)
   t92 = (v5540 * v5493)
   t93 = (v5547 ^ v5318)
   t94 = (v5558 ^ v5551)
   t95 = concat(0x0, ((v5572 == 1) ? 0x1 : 0x0))
   t96 = (v5591 ^ v5589)
   t97 = (v5593 * v5589)
   t98 = (v5604 >> 0x3c)
   t99 = (v5613 >> 0x20)
  t100 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
  t101 = (v5622 ^ v5600)
  t102 = (v5651 * v5589)
  t103 = (v5658 ^ v5318)
  t104 = (v5662 - v5221)
  t105 = (v5727 + v5677)
  t106 = (v5826 - v5818)
  t107 = (v6124 - v5221)
  t108 = (v6158 + v6150)
  t109 = (v5818 + v2805)
  t110 = (v6184 + v6176)
  t111 = concat(extract<63:8>(v6198), 0x1)
  t112 = concat(extract<63:8>(v6198), 0x59)
  t113 = (v6372 - v6370)
  t114 = (v6374 - v6382)
  t115 = (v6392 + v6384)
  t116 = (v6593 - v6585)
  t117 = (v6603 + v6595)
  t118 = (v6782 | v5384)
  t119 = (v6791 - v6793)
  t120 = (v6784 | v5424)
  t121 = concat(0x7fff001fee, ((v6819 == 0) ? 0x1 : 0x0))
  t122 = concat(0x7fff001fee, (((v6819 == 0) ? 0x1 : 0x0) | 0x1))
  t123 = concat(0x7fff001fee, ((((v6819 == 0) ? 0x1 : 0x0) | 0x1) & 0x59))
  t124 = zext<?>(v6912)
  t125 = (v6915 * v6795)
  t126 = (v6922 + v6793)
  t127 = (v6947 - v6954)
  t128 = (v6964 + v6956)
  t129 = (v7217 + v6198)
  t130 = (v7468 * v7466)
  t131 = (v7474 >> 0x20)
  t132 = (v7483 >> 0x3c)
  t133 = (v7476 >> (zext<64>(extract<7:0>(v7485)) & 0x3f))
  t134 = (v7492 ^ v7470)
  t135 = (v7499 * v7466)
  t136 = (v7506 ^ v7460)
  t137 = (v7517 * v7510)
  t138 = (v7523 ^ v7519)
  t139 = (v7525 * v7458)
  t140 = (v7536 * v7510)
  t141 = -(v7538)
  t142 = (v7554 * v7510)
  t143 = -(v7556)
  t144 = (v7572 * v7510)
  t145 = (v7578 ^ v7460)
  t146 = (v7580 ^ v7574)
  t147 = (v7462 * v7510)
  t148 = (v7614 - v7610)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v3048)
  t234 = extract<55:48>(v3048)
  t235 = extract<47:40>(v3048)
  t236 = extract<39:32>(v3048)
  t237 = extract<31:24>(v3048)
  t238 = extract<23:16>(v3048)
  t239 = extract<15:8>(v3048)
  t240 = extract<63:56>(v3077)
  t241 = extract<55:48>(v3077)
  t242 = extract<47:40>(v3077)
  t243 = extract<39:32>(v3077)
  t244 = extract<31:24>(v3077)
  t245 = extract<23:16>(v3077)
  t246 = extract<15:8>(v3077)
  t247 = extract<63:56>(v3102)
  t248 = extract<55:48>(v3102)
  t249 = extract<47:40>(v3102)
  t250 = extract<39:32>(v3102)
  t251 = extract<31:24>(v3102)
  t252 = extract<23:16>(v3102)
  t253 = extract<15:8>(v3102)
  t254 = extract<63:56>(v3117)
  t255 = extract<55:48>(v3117)
  t256 = extract<47:40>(v3117)
  t257 = extract<39:32>(v3117)
  t258 = extract<31:24>(v3117)
  t259 = extract<23:16>(v3117)
  t260 = extract<15:8>(v3117)
  t261 = extract<63:56>(v3143)
  t262 = extract<55:48>(v3143)
  t263 = extract<47:40>(v3143)
  t264 = extract<39:32>(v3143)
  t265 = extract<31:24>(v3143)
  t266 = extract<23:16>(v3143)
  t267 = extract<15:8>(v3143)
  t268 = extract<63:56>(v3156)
  t269 = extract<55:48>(v3156)
  t270 = extract<47:40>(v3156)
  t271 = extract<39:32>(v3156)
  t272 = extract<31:24>(v3156)
  t273 = extract<23:16>(v3156)
  t274 = extract<15:8>(v3156)
  t275 = extract<31:0>(v2059)
  t276 = extract<63:56>(v3198)
  t277 = extract<55:48>(v3198)
  t278 = extract<47:40>(v3198)
  t279 = extract<39:32>(v3198)
  t280 = extract<31:24>(v3198)
  t281 = extract<23:16>(v3198)
  t282 = extract<15:8>(v3198)
  t283 = (v3169 - extract<31:0>(v4023))
  t284 = (0x1af4f2e2 - extract<31:0>(v4023))
  t285 = (v4047 + 0x6c8f5512)
  t286 = extract<31:0>(v4023)
  t287 = extract<31:24>(v4023)
  t288 = extract<23:16>(v4023)
  t289 = extract<15:8>(v4023)
  t290 = extract<7:0>(v4023)
  t291 = (v4720 - v4727)
  t292 = (extract<31:0>(v4744) & extract<31:0>(v4660))
  t293 = extract<63:56>(v5384)
  t294 = extract<55:48>(v5384)
  t295 = extract<47:40>(v5384)
  t296 = extract<39:32>(v5384)
  t297 = extract<31:24>(v5384)
  t298 = extract<23:16>(v5384)
  t299 = extract<15:8>(v5384)
  t300 = extract<63:56>(v5424)
  t301 = extract<55:48>(v5424)
  t302 = extract<47:40>(v5424)
  t303 = extract<39:32>(v5424)
  t304 = extract<31:24>(v5424)
  t305 = extract<23:16>(v5424)
  t306 = extract<15:8>(v5424)
  t307 = extract<63:56>(v5567)
  t308 = extract<55:48>(v5567)
  t309 = extract<47:40>(v5567)
  t310 = extract<39:32>(v5567)
  t311 = extract<31:24>(v5567)
  t312 = extract<23:16>(v5567)
  t313 = extract<15:8>(v5567)
  t314 = extract<63:56>(v6198)
  t315 = extract<55:48>(v6198)
  t316 = extract<47:40>(v6198)
  t317 = extract<39:32>(v6198)
  t318 = extract<31:24>(v6198)
  t319 = extract<23:16>(v6198)
  t320 = extract<15:8>(v6198)
  t321 = extract<63:56>(v6823)
  t322 = extract<55:48>(v6823)
  t323 = extract<47:40>(v6823)
  t324 = extract<39:32>(v6823)
  t325 = extract<31:24>(v6823)
  t326 = extract<23:16>(v6823)
  t327 = extract<15:8>(v6823)
  t328 = ((((v6819 == 0) ? 0x1 : 0x0) | 0x1) & 0x59)
  t329 = zext<?>(v6911)
  t330 = extract<63:56>(v6926)
  t331 = extract<55:48>(v6926)
  t332 = extract<47:40>(v6926)
  t333 = extract<39:32>(v6926)
  t334 = extract<31:24>(v6926)
  t335 = extract<23:16>(v6926)
  t336 = extract<15:8>(v6926)
  t337 = extract<63:56>(v6978)
  t338 = extract<55:48>(v6978)
  t339 = extract<47:40>(v6978)
  t340 = extract<39:32>(v6978)
  t341 = extract<31:24>(v6978)
  t342 = extract<23:16>(v6978)
  t343 = extract<15:8>(v6978)
  t344 = extract<63:56>(v7295)
  t345 = extract<55:48>(v7295)
  t346 = extract<47:40>(v7295)
  t347 = extract<39:32>(v7295)
  t348 = extract<31:24>(v7295)
  t349 = extract<23:16>(v7295)
  t350 = extract<15:8>(v7295)
  t351 = extract<63:56>(v7271)
  t352 = extract<55:48>(v7271)
  t353 = extract<47:40>(v7271)
  t354 = extract<39:32>(v7271)
  t355 = extract<31:24>(v7271)
  t356 = extract<23:16>(v7271)
  t357 = extract<15:8>(v7271)
  t358 = extract<63:56>(v7293)
  t359 = extract<55:48>(v7293)
  t360 = extract<47:40>(v7293)
  t361 = extract<39:32>(v7293)
  t362 = extract<31:24>(v7293)
  t363 = extract<23:16>(v7293)
  t364 = extract<15:8>(v7293)
  t365 = extract<63:56>(v7279)
  t366 = extract<55:48>(v7279)
  t367 = extract<47:40>(v7279)
  t368 = extract<39:32>(v7279)
  t369 = extract<31:24>(v7279)
  t370 = extract<23:16>(v7279)
  t371 = extract<15:8>(v7279)
  t372 = extract<63:56>(v7311)
  t373 = extract<55:48>(v7311)
  t374 = extract<47:40>(v7311)
  t375 = extract<39:32>(v7311)
  t376 = extract<31:24>(v7311)
  t377 = extract<23:16>(v7311)
  t378 = extract<15:8>(v7311)
  t379 = extract<63:56>(v7301)
  t380 = extract<55:48>(v7301)
  t381 = extract<47:40>(v7301)
  t382 = extract<39:32>(v7301)
  t383 = extract<31:24>(v7301)
  t384 = extract<23:16>(v7301)
  t385 = extract<15:8>(v7301)
  t386 = extract<63:56>(v7309)
  t387 = extract<55:48>(v7309)
  t388 = extract<47:40>(v7309)
  t389 = extract<39:32>(v7309)
  t390 = extract<31:24>(v7309)
  t391 = extract<23:16>(v7309)
  t392 = extract<15:8>(v7309)
  t393 = extract<7:0>(v7616)
  t394 = (0x2 * extract<7:0>(v7616))
  t395 = (0x3 * extract<7:0>(v7616))
  t396 = (0x4 * extract<7:0>(v7616))
  t397 = (0x5 * extract<7:0>(v7616))
  t398 = (0x6 * extract<7:0>(v7616))
  t399 = (0x7 * extract<7:0>(v7616))
  t400 = (0x8 * extract<7:0>(v7616))
  t401 = (0x9 * extract<7:0>(v7616))
  t402 = (0xa * extract<7:0>(v7616))
  t403 = (0xb * extract<7:0>(v7616))
  t404 = (0xc * extract<7:0>(v7616))
  t405 = (0xd * extract<7:0>(v7616))
  t406 = (0xe * extract<7:0>(v7616))
  t407 = (0xf * extract<7:0>(v7616))
  t408 = (0x10 * extract<7:0>(v7616))
  t409 = (0x11 * extract<7:0>(v7616))
  t410 = (0x12 * extract<7:0>(v7616))
  t411 = (0x13 * extract<7:0>(v7616))
  t412 = (0x14 * extract<7:0>(v7616))
  t413 = (0x15 * extract<7:0>(v7616))
  t414 = (0x16 * extract<7:0>(v7616))
  t415 = (0x17 * extract<7:0>(v7616))
  t416 = (0x18 * extract<7:0>(v7616))
  t417 = (0x19 * extract<7:0>(v7616))
  t418 = (0x1a * extract<7:0>(v7616))
  t419 = (0x1b * extract<7:0>(v7616))
  t420 = (0x1c * extract<7:0>(v7616))
  t421 = (0x1d * extract<7:0>(v7616))
  t422 = (0x1e * extract<7:0>(v7616))
  t423 = (0x1f * extract<7:0>(v7616))
  t424 = (0x20 * extract<7:0>(v7616))
  t425 = (0x21 * extract<7:0>(v7616))
  t426 = (0x22 * extract<7:0>(v7616))
  t427 = (0x23 * extract<7:0>(v7616))
  t428 = (0x24 * extract<7:0>(v7616))
  t429 = (0x25 * extract<7:0>(v7616))
  t430 = (0x26 * extract<7:0>(v7616))
  t431 = (0x27 * extract<7:0>(v7616))
  t432 = (0x28 * extract<7:0>(v7616))
  t433 = (0x29 * extract<7:0>(v7616))
  t434 = (0x2a * extract<7:0>(v7616))
  t435 = (0x2b * extract<7:0>(v7616))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f3428: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410b5a77: mov rbp, rsp
    rbp = v2783;

    // 0x1410b5a81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410b5a8c: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1410b5ab8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410b5b05: add r9, rax
    r9 = v2822;

    // 0x1410b5b0f: mov rdx, rcx
    rdx = v2933;

    // 0x1410b5b2d: mov r14, rsi
    r14 = v2923;

    // 0x1410b5b65: sub rdx, rax
    rdx = v3022;

    // 0x1410b5b75: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1410b5b81: add r9, rax
    r9 = v3061;

    // 0x1410b5b84: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410b5b94: add r9, r8
    r9 = v3069;

    // 0x1410b5b97: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410b5ba3: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410b5bab: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410b5bba: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1410b5bc6: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x1410b5bd5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410b5be1: mov r8d, dword ptr [r12 + 0x158]
    r8 = t1;

    // 0x1410b5be9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1410b5c01: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1410b5c4c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2846;

    // 0x1410b5c54: add r9, r10
    r9 = v3228;

    // 0x1410b5c5a: mov r10, rcx
    r10 = v3276;

    // 0x1410b5c6d: mov rax, r14
    rax = v2978;

    // 0x1410b5c84: sub r10, rbx
    r10 = v3319;

    // 0x1410b5c9b: add r9, rbx
    r9 = v3345;

    // 0x1410b5ca2: add r9, r14
    r9 = v3364;

    // 0x1410b5ce1: add r10, r9
    r10 = v3399;

    // 0x1410b5ce4: mov r9, rcx
    r9 = v3276;

    // 0x1410b5d0b: sub r9, rbx
    r9 = v3478;

    // 0x1410b5d1e: add r10, rbx
    r10 = v3504;

    // 0x1410b5d25: add r10, r14
    r10 = v3512;

    // 0x1410b5d7d: mov rbx, rdi
    rbx = v3560;

    // 0x1410b5d84: sub r14, rbx
    r14 = v3598;

    // 0x1410b5d8b: mov rdx, r11
    rdx = v3011;

    // 0x1410b5d9f: add rbx, rdi
    rbx = v3639;

    // 0x1410b5da2: add rbx, r14
    rbx = v3631;

    // 0x1410b5de1: add r10, r14
    r10 = v3689;

    // 0x1410b5de4: mov r14, rcx
    r14 = v3276;

    // 0x1410b5e0b: sub r14, r15
    r14 = v3768;

    // 0x1410b5e22: mov r11, qword ptr [rbp - 0x28]
    r11 = v3115;

    // 0x1410b5e29: add r10, r15
    r10 = v3807;

    // 0x1410b5e30: add r10, r12
    r10 = v3815;

    // 0x1410b5e6c: mov rdi, r13
    rdi = v2818;

    // 0x1410b5e7f: mov r13, rsi
    r13 = v3262;

    // 0x1410b5e86: add r9, r10
    r9 = v3871;

    // 0x1410b5e89: mov r10, rcx
    r10 = v3276;

    // 0x1410b5e9c: mov r15, rax
    r15 = v3304;

    // 0x1410b5eb7: sub r10, rbx
    r10 = v3967;

    // 0x1410b5eca: add r9, rbx
    r9 = v3993;

    // 0x1410b5ecd: mov rsi, rdx
    rsi = v3635;

    // 0x1410b5ed4: add r9, r14
    r9 = v4001;

    // 0x1410b5ed7: mov rax, qword ptr [rbp - 0x58]
    rax = v3156;

    // 0x1410b5edb: sub r8d, eax
    r8 = t2;

    // 0x1410b5eea: sub ebx, eax
    rbx = t3;

    // 0x1410b5eec: sub ebx, r8d
    rbx = t3;

    // 0x1410b5eef: add ebx, 0x6c8f5512
    rbx = t4;

    // 0x1410b5efb: add ebx, eax
    rbx = t5;

    // 0x1410b5f2b: add rdx, r10
    rdx = v4096;

    // 0x1410b5f52: sub rcx, r10
    rcx = v4173;

    // 0x1410b5f65: add rdx, r10
    rdx = v4199;

    // 0x1410b5f6c: mov rax, rsi
    rax = v4009;

    // 0x1410b5f73: add rdx, r14
    rdx = v4207;

    // 0x1410b5fb1: mov rsi, rdi
    rsi = v3887;

    // 0x1410b5fb7: sub r8, r10
    r8 = v4291;

    // 0x1410b5fcb: add rcx, r10
    rcx = v4317;

    // 0x1410b5fe5: mov r11, qword ptr [rbp - 0x40]
    r11 = v3102;

    // 0x1410b5fe9: mov r12, r11
    r12 = v4345;

    // 0x1410b5fec: xor r12, r15
    r12 = t6;

    // 0x1410b5fef: imul r12, r15
    r12 = t7;

    // 0x1410b5ff3: mov rcx, r12
    rcx = v4356;

    // 0x1410b5ff6: shr rcx, 0x3c
    rcx = t8;

    // 0x1410b5ffa: mov r10, r12
    r10 = v4356;

    // 0x1410b5ffd: shr r10, 0x20
    r10 = t9;

    // 0x1410b6001: shr r10, cl
    r10 = t10;

    // 0x1410b6008: add r8, r14
    r8 = v4335;

    // 0x1410b600b: xor r10, r12
    r10 = t11;

    // 0x1410b600e: imul r10, r15
    r10 = t12;

    // 0x1410b601c: mov r15, r11
    r15 = v4345;

    // 0x1410b601f: xor r15, r14
    r15 = t13;

    // 0x1410b6022: imul r15, r14
    r15 = t14;

    // 0x1410b6026: mov rcx, r15
    rcx = v4419;

    // 0x1410b6029: shr rcx, 0x3c
    rcx = t15;

    // 0x1410b602d: mov r12, r15
    r12 = v4419;

    // 0x1410b6030: shr r12, 0x20
    r12 = t16;

    // 0x1410b6034: shr r12, cl
    r12 = t17;

    // 0x1410b6037: xor r12, r15
    r12 = t18;

    // 0x1410b603a: imul r12, r14
    r12 = t19;

    // 0x1410b603e: xor r12, r10
    r12 = t20;

    // 0x1410b604b: mov rdi, r11
    rdi = v4345;

    // 0x1410b604e: xor rdi, rax
    rdi = t21;

    // 0x1410b6051: imul rdi, rax
    rdi = t22;

    // 0x1410b6055: mov rcx, rdi
    rcx = v4477;

    // 0x1410b6058: shr rcx, 0x3c
    rcx = t23;

    // 0x1410b605c: mov r15, rdi
    r15 = v4477;

    // 0x1410b605f: shr r15, 0x20
    r15 = t24;

    // 0x1410b6063: shr r15, cl
    r15 = t25;

    // 0x1410b6070: add r14, r12
    r14 = t26;

    // 0x1410b6073: xor r15, rdi
    r15 = t27;

    // 0x1410b6076: imul r15, rax
    r15 = t28;

    // 0x1410b607a: xor r15, r10
    r15 = t29;

    // 0x1410b6087: mov rdi, r11
    rdi = v4345;

    // 0x1410b608a: xor rdi, rax
    rdi = t30;

    // 0x1410b608d: imul rdi, rax
    rdi = t31;

    // 0x1410b6091: mov rcx, rdi
    rcx = v4545;

    // 0x1410b6094: shr rcx, 0x3c
    rcx = t32;

    // 0x1410b6098: mov r12, rdi
    r12 = v4545;

    // 0x1410b609b: shr r12, 0x20
    r12 = t33;

    // 0x1410b609f: shr r12, cl
    r12 = t34;

    // 0x1410b60ac: xor rcx, r15
    rcx = t35;

    // 0x1410b60af: xor r12, rdi
    r12 = t36;

    // 0x1410b60b2: imul r12, rax
    r12 = t37;

    // 0x1410b60b6: xor r12, r10
    r12 = t38;

    // 0x1410b60c3: xor rax, r12
    rax = t39;

    // 0x1410b60c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3850;

    // 0x1410b60d8: or rax, rcx
    rax = t40;

    // 0x1410b60db: sete r15b
    r15 = t41;

    // 0x1410b60e9: xor r11, rax
    r11 = t42;

    // 0x1410b60ec: imul r11, rax
    r11 = t43;

    // 0x1410b60f0: mov rcx, r11
    rcx = v4671;

    // 0x1410b60f3: shr rcx, 0x3c
    rcx = t44;

    // 0x1410b60f7: mov rdi, r11
    rdi = v4671;

    // 0x1410b60fa: shr rdi, 0x20
    rdi = t45;

    // 0x1410b60fe: shr rdi, cl
    rdi = t46;

    // 0x1410b610f: xor rdi, r11
    rdi = t47;

    // 0x1410b6112: imul rdi, rax
    rdi = t48;

    // 0x1410b6116: xor rdi, r10
    rdi = t49;

    // 0x1410b6128: sete al
    rax = t50;

    // 0x1410b6135: mov r10, qword ptr [rbp - 0x78]
    r10 = v3213;

    // 0x1410b6139: mov r9, r10
    r9 = v4748;

    // 0x1410b613c: xor r9, rdi
    r9 = v4746;

    // 0x1410b6143: mov rcx, r9
    rcx = v4759;

    // 0x1410b614a: mov r12, r9
    r12 = v4759;

    // 0x1410b6154: and eax, r15d
    rax = t51;

    // 0x1410b6157: imul rax, r14
    rax = t52;

    // 0x1410b616c: mov r9, r10
    r9 = v4748;

    // 0x1410b616f: mov r11, r10
    r11 = v4748;

    // 0x1410b6172: xor r9, rdi
    r9 = v4811;

    // 0x1410b6179: mov rcx, r9
    rcx = v4824;

    // 0x1410b6180: mov r10, r9
    r10 = v4824;

    // 0x1410b61a1: sub r9, rax
    r9 = t53;

    // 0x1410b61a4: add r9, 0x54123
    r9 = t54;

    // 0x1410b61d8: mov r15, r11
    r15 = v4815;

    // 0x1410b61db: xor r11, rdi
    r11 = v4941;

    // 0x1410b61e2: mov rcx, r11
    rcx = v4952;

    // 0x1410b61e9: mov r14, r11
    r14 = v4952;

    // 0x1410b621a: mov r14, r15
    r14 = v4943;

    // 0x1410b621d: xor r14, r11
    r14 = v5018;

    // 0x1410b6224: mov rcx, r14
    rcx = v5029;

    // 0x1410b622b: mov r12, r14
    r12 = v5029;

    // 0x1410b626b: mov r8, r15
    r8 = v4943;

    // 0x1410b626e: xor r8, rdx
    r8 = v5108;

    // 0x1410b6275: mov rcx, r8
    rcx = v5119;

    // 0x1410b627c: mov r11, r8
    r11 = v5119;

    // 0x1410b629a: add r9, rax
    r9 = v4796;

    // 0x1410b629d: sub r11, r9
    r11 = t55;

    // 0x1410b62aa: add r10, r11
    r10 = t56;

    // 0x1410b62b1: add r10, r9
    r10 = v5191;

    // 0x1410b62be: mov r13, qword ptr [rbp - 0x58]
    r13 = v3156;

    // 0x1410b62c2: mov rdi, r13
    rdi = v5231;

    // 0x1410b62c5: xor rdi, rdx
    rdi = t57;

    // 0x1410b62c8: imul rdi, rdx
    rdi = t58;

    // 0x1410b62cc: mov rcx, rdi
    rcx = v5242;

    // 0x1410b62cf: shr rcx, 0x3c
    rcx = t59;

    // 0x1410b62d3: mov rax, rdi
    rax = v5242;

    // 0x1410b62d6: shr rax, 0x20
    rax = t60;

    // 0x1410b62da: shr rax, cl
    rax = t61;

    // 0x1410b62dd: xor rax, rdi
    rax = t62;

    // 0x1410b62ea: mov r9, r13
    r9 = v5231;

    // 0x1410b62ed: xor r9, r8
    r9 = t63;

    // 0x1410b62f0: imul r9, r8
    r9 = t64;

    // 0x1410b62f4: mov rcx, r9
    rcx = v5289;

    // 0x1410b62f7: shr rcx, 0x3c
    rcx = t65;

    // 0x1410b62fb: mov rdi, r9
    rdi = v5289;

    // 0x1410b62fe: shr rdi, 0x20
    rdi = t66;

    // 0x1410b6302: shr rdi, cl
    rdi = t67;

    // 0x1410b6305: imul rax, rdx
    rax = t68;

    // 0x1410b6309: xor rdi, r9
    rdi = t69;

    // 0x1410b630c: imul rdi, r8
    rdi = t70;

    // 0x1410b6310: xor rdi, rax
    rdi = t71;

    // 0x1410b631d: mov r8, r13
    r8 = v5231;

    // 0x1410b6320: mov r11, r13
    r11 = v5231;

    // 0x1410b6323: xor r8, rdx
    r8 = t72;

    // 0x1410b6326: imul r8, rdx
    r8 = t73;

    // 0x1410b632a: mov rcx, r8
    rcx = v5353;

    // 0x1410b632d: shr rcx, 0x3c
    rcx = t74;

    // 0x1410b6331: mov r9, r8
    r9 = v5353;

    // 0x1410b6334: shr r9, 0x20
    r9 = t75;

    // 0x1410b6338: shr r9, cl
    r9 = t76;

    // 0x1410b6345: xor rcx, rdi
    rcx = t77;

    // 0x1410b6348: mov rbx, rcx
    rbx = v5384;

    // 0x1410b6352: xor r9, r8
    r9 = t78;

    // 0x1410b6355: imul r9, rdx
    r9 = t79;

    // 0x1410b6359: xor r9, rax
    r9 = t80;

    // 0x1410b6366: xor rdx, r9
    rdx = t81;

    // 0x1410b6370: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3304;

    // 0x1410b6376: mov r13, rsi
    r13 = v4289;

    // 0x1410b6386: sub r12, r10
    r12 = t82;

    // 0x1410b6394: mov rcx, rbx
    rcx = v5391;

    // 0x1410b6397: or rcx, rdx
    rcx = t83;

    // 0x1410b639a: sete bl
    rbx = t84;

    // 0x1410b63a7: mov r8, r11
    r8 = v5344;

    // 0x1410b63aa: xor r8, rdx
    r8 = t85;

    // 0x1410b63ad: imul r8, rdx
    r8 = t86;

    // 0x1410b63b1: mov rcx, r8
    rcx = v5504;

    // 0x1410b63b4: shr rcx, 0x3c
    rcx = t87;

    // 0x1410b63b8: mov r9, r8
    r9 = v5504;

    // 0x1410b63bb: shr r9, 0x20
    r9 = t88;

    // 0x1410b63bf: shr r9, cl
    r9 = t89;

    // 0x1410b63c2: and bl, dil
    rbx = t90;

    // 0x1410b63c5: xor r9, r8
    r9 = t91;

    // 0x1410b63c8: imul r9, rdx
    r9 = t92;

    // 0x1410b63cc: xor r9, rax
    r9 = t93;

    // 0x1410b63db: xor rcx, r9
    rcx = t94;

    // 0x1410b63e5: sete dl
    rdx = t95;

    // 0x1410b63e8: mov rsi, rdx
    rsi = v5585;

    // 0x1410b63f5: mov r9, r11
    r9 = v5344;

    // 0x1410b63f8: xor r9, r8
    r9 = t96;

    // 0x1410b63fb: imul r9, r8
    r9 = t97;

    // 0x1410b63ff: mov rcx, r9
    rcx = v5600;

    // 0x1410b6402: shr rcx, 0x3c
    rcx = t98;

    // 0x1410b6406: mov rdx, r9
    rdx = v5600;

    // 0x1410b6409: shr rdx, 0x20
    rdx = t99;

    // 0x1410b640d: shr rdx, cl
    rdx = t100;

    // 0x1410b6415: mov r11, rsi
    r11 = v5631;

    // 0x1410b641c: xor rdx, r9
    rdx = t101;

    // 0x1410b641f: imul rdx, r8
    rdx = t102;

    // 0x1410b6423: xor rdx, rax
    rdx = t103;

    // 0x1410b6426: sub rdx, r10
    rdx = t104;

    // 0x1410b6429: sub rdx, r12
    rdx = v5669;

    // 0x1410b6436: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3130;

    // 0x1410b643a: mov r9, rdi
    r9 = v5687;

    // 0x1410b643d: xor r9, r8
    r9 = v5685;

    // 0x1410b6444: mov rcx, r9
    rcx = v5698;

    // 0x1410b644b: mov rax, r9
    rax = v5698;

    // 0x1410b645f: add r14, rdx
    r14 = t105;

    // 0x1410b6473: mov r9, rdi
    r9 = v5687;

    // 0x1410b6476: mov rbx, rdi
    rbx = v5687;

    // 0x1410b6479: xor r9, r8
    r9 = v5748;

    // 0x1410b6480: mov rcx, r9
    rcx = v5761;

    // 0x1410b6487: mov rsi, r9
    rsi = v5761;

    // 0x1410b649c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4009;

    // 0x1410b64a9: add r8, r10
    r8 = v5221;

    // 0x1410b64b6: sub r9, r8
    r9 = t106;

    // 0x1410b64e6: mov rax, rbx
    rax = v5752;

    // 0x1410b64e9: xor rax, rdx
    rax = v5886;

    // 0x1410b64f0: mov rcx, rax
    rcx = v5897;

    // 0x1410b64f7: mov r11, rax
    r11 = v5897;

    // 0x1410b6527: mov r15, rbx
    r15 = v5752;

    // 0x1410b652a: xor r15, rdx
    r15 = v5963;

    // 0x1410b6531: mov rcx, r15
    rcx = v5974;

    // 0x1410b6538: mov r11, r15
    r11 = v5974;

    // 0x1410b6566: mov rdx, rbx
    rdx = v5752;

    // 0x1410b6577: xor rdx, r11
    rdx = v6061;

    // 0x1410b657e: mov rcx, rdx
    rcx = v6070;

    // 0x1410b6585: mov rbx, rdx
    rbx = v6070;

    // 0x1410b659c: mov rcx, rbx
    rcx = v6117;

    // 0x1410b659f: sub rcx, r10
    rcx = t107;

    // 0x1410b65a2: sub rcx, r12
    rcx = v6126;

    // 0x1410b65a5: sub rcx, r14
    rcx = v6134;

    // 0x1410b65a8: sub rcx, r9
    rcx = v6142;

    // 0x1410b65b5: add rdx, rcx
    rdx = t108;

    // 0x1410b65b8: add r8, qword ptr [rbp - 0x90]
    r8 = t109;

    // 0x1410b65bf: add r8, r9
    r8 = v6168;

    // 0x1410b65cc: add rax, r8
    rax = t110;

    // 0x1410b65d3: add rax, rdx
    rax = v6186;

    // 0x1410b65da: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3048;

    // 0x1410b65de: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3213;

    // 0x1410b65e2: sub rcx, rsi
    rcx = v6217;

    // 0x1410b65f0: mov al, byte ptr [rbp - 0x18]
    rax = t111;

    // 0x1410b65f3: or al, dil
    rax = t112;

    // 0x1410b65f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5631;

    // 0x1410b65fa: or rdi, qword ptr [rbp - 0x28]
    rdi = v5465;

    // 0x1410b6618: add r10, rsi
    r10 = v6219;

    // 0x1410b6645: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5155;

    // 0x1410b6649: mov r8, rdi
    r8 = v6353;

    // 0x1410b664c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4891;

    // 0x1410b6650: or r8, rdx
    r8 = v6357;

    // 0x1410b6657: lea r11, [rsi + r9]
    r11 = v6319;

    // 0x1410b665b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3077;

    // 0x1410b6662: sub rcx, r11
    rcx = t113;

    // 0x1410b6665: mov rax, qword ptr [rbp - 0x68]
    rax = v2859;

    // 0x1410b6669: sub rcx, rax
    rcx = t114;

    // 0x1410b6676: add r14, rcx
    r14 = t115;

    // 0x1410b6689: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6253;

    // 0x1410b6691: sub r12, r14
    r12 = v6411;

    // 0x1410b66a4: add rsi, r9
    rsi = v6443;

    // 0x1410b66a7: add rsi, r14
    rsi = v6451;

    // 0x1410b66b7: mov r9, r15
    r9 = v6099;

    // 0x1410b66ba: or r9, qword ptr [rbp - 0x30]
    r9 = v5836;

    // 0x1410b66c2: add r14, r11
    r14 = v6469;

    // 0x1410b66c5: mov rax, qword ptr [rbp - 0x28]
    rax = v5465;

    // 0x1410b66c9: or rax, rdx
    rax = v6357;

    // 0x1410b66cc: or rax, r9
    rax = v6479;

    // 0x1410b66cf: or rax, qword ptr [rbp - 0x70]
    rax = v5631;

    // 0x1410b66d3: or rax, rdi
    rax = v6353;

    // 0x1410b66db: mov rdi, rax
    rdi = v6528;

    // 0x1410b6713: add r12, rsi
    r12 = v6536;

    // 0x1410b6716: mov rax, qword ptr [rbp - 0xe0]
    rax = v3117;

    // 0x1410b671d: sub rax, r12
    rax = t116;

    // 0x1410b672a: add rsi, rax
    rsi = t117;

    // 0x1410b6741: sub r11, rsi
    r11 = v6626;

    // 0x1410b6751: add rsi, r12
    rsi = v6585;

    // 0x1410b6765: add r12, rax
    r12 = v6662;

    // 0x1410b6770: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3639;

    // 0x1410b6774: add rdi, rdx
    rdi = v6686;

    // 0x1410b6777: mov r13, rdi
    r13 = v6688;

    // 0x1410b677a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5752;

    // 0x1410b677e: sub rsi, r8
    rsi = v6698;

    // 0x1410b6785: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3598;

    // 0x1410b678c: sub rdi, r8
    rdi = v6712;

    // 0x1410b678f: mov rax, rdi
    rax = v6714;

    // 0x1410b6792: sub rax, rsi
    rax = v6722;

    // 0x1410b6799: add rdx, r8
    rdx = v6682;

    // 0x1410b67a0: add rsi, rdx
    rsi = v6736;

    // 0x1410b67a3: add rsi, rax
    rsi = v6732;

    // 0x1410b67aa: mov rax, qword ptr [rbp - 0xa0]
    rax = v5567;

    // 0x1410b67b1: or rax, qword ptr [rbp - 0xa8]
    rax = t118;

    // 0x1410b67b8: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3143;

    // 0x1410b67bf: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3172;

    // 0x1410b67c6: sub r11, rdx
    r11 = t119;

    // 0x1410b67d3: or rax, qword ptr [rbp - 0xb0]
    rax = t120;

    // 0x1410b67da: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1410b67e1: mov r15, qword ptr [rbp - 0x20]
    r15 = v6198;

    // 0x1410b67fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6763;

    // 0x1410b6806: mov r12, rax
    r12 = v6821;

    // 0x1410b6809: setne al
    rax = t121;

    // 0x1410b680c: or al, sil
    rax = t122;

    // 0x1410b680f: and al, cl
    rax = t123;

    // 0x1410b6811: movzx eax, al
    rax = t124;

    // 0x1410b6814: or rax, r9
    rax = v6913;

    // 0x1410b6817: imul rax, r11
    rax = t125;

    // 0x1410b681b: add rax, rdx
    rax = t126;

    // 0x1410b6837: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3156;

    // 0x1410b683b: sub rax, rdx
    rax = t127;

    // 0x1410b6848: add rsi, rax
    rsi = t128;

    // 0x1410b684f: add rsi, rdx
    rsi = v6954;

    // 0x1410b685a: mov rax, qword ptr [rbp - 0x88]
    rax = v3198;

    // 0x1410b6861: sub rax, r8
    rax = v6997;

    // 0x1410b6864: mov r8, qword ptr [rbp - 0x18]
    r8 = v6253;

    // 0x1410b686c: sub rdi, rax
    rdi = v6714;

    // 0x1410b6873: add rax, qword ptr [rbp - 0x60]
    rax = v6736;

    // 0x1410b6877: add rax, rdi
    rax = v7021;

    // 0x1410b68a8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4891;

    // 0x1410b68c8: add rsi, rcx
    rsi = v7095;

    // 0x1410b68d0: sub rcx, rsi
    rcx = v7091;

    // 0x1410b68dd: add rdi, rcx
    rdi = v7117;

    // 0x1410b68e4: sub rcx, rdi
    rcx = v7109;

    // 0x1410b68f1: add rdx, rcx
    rdx = v7139;

    // 0x1410b68f9: sub rcx, rdx
    rcx = v7131;

    // 0x1410b6906: add r8, rcx
    r8 = v7161;

    // 0x1410b690e: add rax, qword ptr [rbp - 0x68]
    rax = v2859;

    // 0x1410b6912: add rax, rsi
    rax = v7175;

    // 0x1410b6915: add rax, rdi
    rax = v7183;

    // 0x1410b6918: add rax, rdx
    rax = v7191;

    // 0x1410b691b: add rax, r8
    rax = v7199;

    // 0x1410b692b: add rdx, qword ptr [rbp - 0x20]
    rdx = t129;

    // 0x1410b6936: pop rbp
    rbp = v2057;

    // 0x1403df741: mov rsp, r12
    rsp = v6893;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6309;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6490;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6696;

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
    r9 = v6674;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6880;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6926;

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
    rbx = v6978;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7033;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7289;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7265;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7259;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t5;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3143;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7460;

    // 0x1401c0827: imul r8, rdx
    r8 = t130;

    // 0x1401c082b: mov r13, r8
    r13 = v7470;

    // 0x1401c082e: shr r13, 0x20
    r13 = t131;

    // 0x1401c0832: mov rcx, r8
    rcx = v7470;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t132;

    // 0x1401c0839: shr r13, cl
    r13 = t133;

    // 0x1401c083c: xor r13, r8
    r13 = t134;

    // 0x1401c083f: imul r13, rdx
    r13 = t135;

    // 0x1401c0843: xor r13, rbx
    r13 = t136;

    // 0x1401c0850: imul rcx, r13
    rcx = t137;

    // 0x1401c085e: xor r14, rcx
    r14 = t138;

    // 0x1401c0861: imul r14, rax
    r14 = t139;

    // 0x1401c086f: imul rax, r13
    rax = t140;

    // 0x1401c087a: neg rax
    rax = t141;

    // 0x1401c088b: imul rax, r13
    rax = t142;

    // 0x1401c0896: neg rax
    rax = t143;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t144;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t145;

    // 0x1401c08b8: xor rbp, rax
    rbp = t146;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7552;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t147;

    // 0x1401c08d0: sub rax, r12
    rax = t148;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7587;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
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
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404891ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f3439: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f3447: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f345c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410b5a76: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410b5a85: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0xed;
    *(uint8_t*)0x7fff001feda4 = 0x5e;
    *(uint8_t*)0x7fff001feda3 = 0x31;
    *(uint8_t*)0x7fff001feda2 = 0x89;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1410b5aad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf9fc43133b33f71c;

    // 0x1410b5ab4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x1410b5aeb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba59fc693b5b422f;

    // 0x1410b5aee: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410b5afe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba59fc693b5b4230;

    // 0x1410b5b18: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2859;

    // 0x1410b5b3a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xac9af2fec086e927;

    // 0x1410b5b4e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xac9af2fec086e928;

    // 0x1410b5b7a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t233;
    *(uint8_t*)0x7fff001fede6 = t234;
    *(uint8_t*)0x7fff001fede5 = t235;
    *(uint8_t*)0x7fff001fede4 = t236;
    *(uint8_t*)0x7fff001fede3 = t237;
    *(uint8_t*)0x7fff001fede2 = t238;
    *(uint8_t*)0x7fff001fede1 = t239;
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x1410b5b89: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t240;
    *(uint8_t*)0x7fff001fed66 = t241;
    *(uint8_t*)0x7fff001fed65 = t242;
    *(uint8_t*)0x7fff001fed64 = t243;
    *(uint8_t*)0x7fff001fed63 = t244;
    *(uint8_t*)0x7fff001fed62 = t245;
    *(uint8_t*)0x7fff001fed61 = t246;
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x1410b5b9f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t247;
    *(uint8_t*)0x7fff001fedf6 = t248;
    *(uint8_t*)0x7fff001fedf5 = t249;
    *(uint8_t*)0x7fff001fedf4 = t250;
    *(uint8_t*)0x7fff001fedf3 = t251;
    *(uint8_t*)0x7fff001fedf2 = t252;
    *(uint8_t*)0x7fff001fedf1 = t253;
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x1410b5bb3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t254;
    *(uint8_t*)0x7fff001fed56 = t255;
    *(uint8_t*)0x7fff001fed55 = t256;
    *(uint8_t*)0x7fff001fed54 = t257;
    *(uint8_t*)0x7fff001fed53 = t258;
    *(uint8_t*)0x7fff001fed52 = t259;
    *(uint8_t*)0x7fff001fed51 = t260;
    *(uint64_t*)0x7fff001fed50 = v3117;

    // 0x1410b5bc2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3130;

    // 0x1410b5bce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t261;
    *(uint8_t*)0x7fff001fed5e = t262;
    *(uint8_t*)0x7fff001fed5d = t263;
    *(uint8_t*)0x7fff001fed5c = t264;
    *(uint8_t*)0x7fff001fed5b = t265;
    *(uint8_t*)0x7fff001fed5a = t266;
    *(uint8_t*)0x7fff001fed59 = t267;
    *(uint64_t*)0x7fff001fed58 = v3143;

    // 0x1410b5bdd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t268;
    *(uint8_t*)0x7fff001fedde = t269;
    *(uint8_t*)0x7fff001feddd = t270;
    *(uint8_t*)0x7fff001feddc = t271;
    *(uint8_t*)0x7fff001feddb = t272;
    *(uint8_t*)0x7fff001fedda = t273;
    *(uint8_t*)0x7fff001fedd9 = t274;
    *(uint64_t*)0x7fff001fedd8 = v3156;

    // 0x1410b5be1: mov r8d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t275;

    // 0x1410b5bf1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x3b;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0x8b;
    *(uint8_t*)0x7fff001fed4c = 0xcc;
    *(uint8_t*)0x7fff001fed4b = 0x18;
    *(uint8_t*)0x7fff001fed4a = 0xd8;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v3172;

    // 0x1410b5bfd: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x1410b5c09: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v3198;

    // 0x1410b5c1e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3213;

    // 0x1410b5c97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3115;

    // 0x1410b5caf: mov qword ptr [r10 + r9], r15
    *(uint8_t*)0x7fff001ff03f = t261;
    *(uint8_t*)0x7fff001ff03e = t262;
    *(uint8_t*)0x7fff001ff03d = t263;
    *(uint8_t*)0x7fff001ff03c = t264;
    *(uint8_t*)0x7fff001ff03b = t265;
    *(uint8_t*)0x7fff001ff03a = t266;
    *(uint8_t*)0x7fff001ff039 = t267;
    *(uint64_t*)0x7fff001ff038 = v3143;

    // 0x1410b5d52: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0x7a;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0xe2;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0x55;
    *(uint8_t*)0x7fff001fed71 = 0x7b;
    *(uint64_t*)0x7fff001fed70 = v3560;

    // 0x1410b5d76: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xab;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0xc1;
    *(uint8_t*)0x7fff001fed6c = 0x7d;
    *(uint8_t*)0x7fff001fed6b = 0x87;
    *(uint8_t*)0x7fff001fed6a = 0x7a;
    *(uint8_t*)0x7fff001fed69 = 0xd1;
    *(uint64_t*)0x7fff001fed68 = v3598;

    // 0x1410b5d9b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3639;

    // 0x1410b5daf: mov qword ptr [r14 + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3666;

    // 0x1410b5e0e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1410b5e3d: mov qword ptr [r14 + r10], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3666;

    // 0x1410b5e4e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3850;

    // 0x1410b5e9f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3304;

    // 0x1410b5edb: sub r8d, eax
    *(bytes<0>*)<sym> = t283;

    // 0x1410b5eea: sub ebx, eax
    *(bytes<0>*)<sym> = t284;

    // 0x1410b5eef: add ebx, 0x6c8f5512
    *(bytes<0>*)<sym> = t285;

    // 0x1410b5efb: add ebx, eax
    *(bytes<0>*)<sym> = t286;

    // 0x1410b5f6f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4009;

    // 0x1410b60ca: add qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x1410b60ce: add qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v3198;

    // 0x1410b610b: mov dword ptr [rcx + r9], ebx
    *(uint8_t*)0x7fff001ff023 = t287;
    *(uint8_t*)0x7fff001ff022 = t288;
    *(uint8_t*)0x7fff001ff021 = t289;
    *(uint8_t*)0x7fff001ff020 = t290;
    *(uint32_t*)0x7fff001ff020 = v4085;

    // 0x1410b6125: cmp rdi, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x1410b6154: and eax, r15d
    *(bytes<0>*)<sym> = t292;

    // 0x1410b61ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4891;

    // 0x1410b61c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf82403938e5e83ae;

    // 0x1410b6209: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ace53708f4a6b6d;

    // 0x1410b623f: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4389;

    // 0x1410b625a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1e4d21a95e5c016;

    // 0x1410b628c: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5155;

    // 0x1410b634b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t293;
    *(uint8_t*)0x7fff001fed8e = t294;
    *(uint8_t*)0x7fff001fed8d = t295;
    *(uint8_t*)0x7fff001fed8c = t296;
    *(uint8_t*)0x7fff001fed8b = t297;
    *(uint8_t*)0x7fff001fed8a = t298;
    *(uint8_t*)0x7fff001fed89 = t299;
    *(uint64_t*)0x7fff001fed88 = v5384;

    // 0x1410b6369: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t300;
    *(uint8_t*)0x7fff001fed86 = t301;
    *(uint8_t*)0x7fff001fed85 = t302;
    *(uint8_t*)0x7fff001fed84 = t303;
    *(uint8_t*)0x7fff001fed83 = t304;
    *(uint8_t*)0x7fff001fed82 = t305;
    *(uint8_t*)0x7fff001fed81 = t306;
    *(uint64_t*)0x7fff001fed80 = v5424;

    // 0x1410b638c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5465;

    // 0x1410b63de: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t307;
    *(uint8_t*)0x7fff001fed96 = t308;
    *(uint8_t*)0x7fff001fed95 = t309;
    *(uint8_t*)0x7fff001fed94 = t310;
    *(uint8_t*)0x7fff001fed93 = t311;
    *(uint8_t*)0x7fff001fed92 = t312;
    *(uint8_t*)0x7fff001fed91 = t313;
    *(uint64_t*)0x7fff001fed90 = v5567;

    // 0x1410b6418: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5631;

    // 0x1410b64bc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5836;

    // 0x1410b64d3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd5c32bf709c13811;

    // 0x1410b6517: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c308df9e1a2eb6e;

    // 0x1410b6556: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x50dbbd32456354f5;

    // 0x1410b6569: add qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5752;

    // 0x1410b65d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v6198;

    // 0x1410b65fe: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6253;

    // 0x1410b6610: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6099;

    // 0x1410b66f8: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x2e;
    *(uint8_t*)0x7fff001fed9e = 0x4e;
    *(uint8_t*)0x7fff001fed9d = 0xe1;
    *(uint8_t*)0x7fff001fed9c = 0x3b;
    *(uint8_t*)0x7fff001fed9b = 0xd2;
    *(uint8_t*)0x7fff001fed9a = 0xa1;
    *(uint8_t*)0x7fff001fed99 = 0xfa;
    *(uint64_t*)0x7fff001fed98 = v5446;

    // 0x1410b679c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6736;

    // 0x1410b67a6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6763;

    // 0x1410b67e5: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t321;
    *(uint8_t*)0x7fff001fee46 = t322;
    *(uint8_t*)0x7fff001fee45 = t323;
    *(uint8_t*)0x7fff001fee44 = t324;
    *(uint8_t*)0x7fff001fee43 = t325;
    *(uint8_t*)0x7fff001fee42 = t326;
    *(uint8_t*)0x7fff001fee41 = t327;
    *(uint64_t*)0x7fff001fee40 = v6823;

    // 0x1410b67e8: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6309;

    // 0x1410b67ec: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0xc2;
    *(uint64_t*)0x7fff001fee70 = v6490;

    // 0x1410b67f0: mov qword ptr [rax + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6696;

    // 0x1410b67f4: mov qword ptr [rax + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = 0xb5;
    *(uint8_t*)0x7fff001fef2e = 0xb3;
    *(uint8_t*)0x7fff001fef2d = 0x69;
    *(uint8_t*)0x7fff001fef2c = 0x6f;
    *(uint8_t*)0x7fff001fef2b = 0x49;
    *(uint8_t*)0x7fff001fef2a = 0xfc;
    *(uint8_t*)0x7fff001fef29 = 0x93;
    *(uint64_t*)0x7fff001fef28 = v6674;

    // 0x1410b67ff: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6880;

    // 0x1410b6811: movzx eax, al
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x1410b681e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
    *(uint64_t*)0x7fff001fef40 = v6926;

    // 0x1410b6852: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v6978;

    // 0x1410b687a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7033;

    // 0x1410b6896: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7062;

    // 0x1403df744: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1403df749;

    // 0x1403df751: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1403df755;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t344;
    *(uint8_t*)0x7fff001feff6 = t345;
    *(uint8_t*)0x7fff001feff5 = t346;
    *(uint8_t*)0x7fff001feff4 = t347;
    *(uint8_t*)0x7fff001feff3 = t348;
    *(uint8_t*)0x7fff001feff2 = t349;
    *(uint8_t*)0x7fff001feff1 = t350;
    *(uint64_t*)0x7fff001feff0 = v7295;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t351;
    *(uint8_t*)0x7fff001fefee = t352;
    *(uint8_t*)0x7fff001fefed = t353;
    *(uint8_t*)0x7fff001fefec = t354;
    *(uint8_t*)0x7fff001fefeb = t355;
    *(uint8_t*)0x7fff001fefea = t356;
    *(uint8_t*)0x7fff001fefe9 = t357;
    *(uint64_t*)0x7fff001fefe8 = v7271;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v7293;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7269;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t365;
    *(uint8_t*)0x7fff001fefd6 = t366;
    *(uint8_t*)0x7fff001fefd5 = t367;
    *(uint8_t*)0x7fff001fefd4 = t368;
    *(uint8_t*)0x7fff001fefd3 = t369;
    *(uint8_t*)0x7fff001fefd2 = t370;
    *(uint8_t*)0x7fff001fefd1 = t371;
    *(uint64_t*)0x7fff001fefd0 = v7279;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t372;
    *(uint8_t*)0x7fff001fefce = t373;
    *(uint8_t*)0x7fff001fefcd = t374;
    *(uint8_t*)0x7fff001fefcc = t375;
    *(uint8_t*)0x7fff001fefcb = t376;
    *(uint8_t*)0x7fff001fefca = t377;
    *(uint8_t*)0x7fff001fefc9 = t378;
    *(uint64_t*)0x7fff001fefc8 = v7311;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t379;
    *(uint8_t*)0x7fff001fefc6 = t380;
    *(uint8_t*)0x7fff001fefc5 = t381;
    *(uint8_t*)0x7fff001fefc4 = t382;
    *(uint8_t*)0x7fff001fefc3 = t383;
    *(uint8_t*)0x7fff001fefc2 = t384;
    *(uint8_t*)0x7fff001fefc1 = t385;
    *(uint64_t*)0x7fff001fefc0 = v7301;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t386;
    *(uint8_t*)0x7fff001fefbe = t387;
    *(uint8_t*)0x7fff001fefbd = t388;
    *(uint8_t*)0x7fff001fefbc = t389;
    *(uint8_t*)0x7fff001fefbb = t390;
    *(uint8_t*)0x7fff001fefba = t391;
    *(uint8_t*)0x7fff001fefb9 = t392;
    *(uint64_t*)0x7fff001fefb8 = v7309;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7315;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t393;
    *(uint8_t*)0xc7ac146427047829 = t393;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t394;
    *(uint8_t*)0xc7ac146427047829 = t394;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t395;
    *(uint8_t*)0xc7ac146427047829 = t395;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t396;
    *(uint8_t*)0xc7ac146427047829 = t396;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t397;
    *(uint8_t*)0xc7ac146427047829 = t397;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t398;
    *(uint8_t*)0xc7ac146427047829 = t398;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t399;
    *(uint8_t*)0xc7ac146427047829 = t399;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t400;
    *(uint8_t*)0xc7ac146427047829 = t400;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t401;
    *(uint8_t*)0xc7ac146427047829 = t401;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t402;
    *(uint8_t*)0xc7ac146427047829 = t402;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t403;
    *(uint8_t*)0xc7ac146427047829 = t403;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t404;
    *(uint8_t*)0xc7ac146427047829 = t404;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t405;
    *(uint8_t*)0xc7ac146427047829 = t405;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t406;
    *(uint8_t*)0xc7ac146427047829 = t406;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t407;
    *(uint8_t*)0xc7ac146427047829 = t407;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t408;
    *(uint8_t*)0xc7ac146427047829 = t408;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t409;
    *(uint8_t*)0xc7ac146427047829 = t409;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t410;
    *(uint8_t*)0xc7ac146427047829 = t410;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t411;
    *(uint8_t*)0xc7ac146427047829 = t411;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t412;
    *(uint8_t*)0xc7ac146427047829 = t412;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t413;
    *(uint8_t*)0xc7ac146427047829 = t413;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t414;
    *(uint8_t*)0xc7ac146427047829 = t414;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t415;
    *(uint8_t*)0xc7ac146427047829 = t415;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t416;
    *(uint8_t*)0xc7ac146427047829 = t416;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t417;
    *(uint8_t*)0xc7ac146427047829 = t417;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t418;
    *(uint8_t*)0xc7ac146427047829 = t418;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t419;
    *(uint8_t*)0xc7ac146427047829 = t419;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t420;
    *(uint8_t*)0xc7ac146427047829 = t420;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t421;
    *(uint8_t*)0xc7ac146427047829 = t421;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t422;
    *(uint8_t*)0xc7ac146427047829 = t422;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t423;
    *(uint8_t*)0xc7ac146427047829 = t423;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t424;
    *(uint8_t*)0xc7ac146427047829 = t424;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t425;
    *(uint8_t*)0xc7ac146427047829 = t425;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t426;
    *(uint8_t*)0xc7ac146427047829 = t426;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t427;
    *(uint8_t*)0xc7ac146427047829 = t427;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t428;
    *(uint8_t*)0xc7ac146427047829 = t428;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t429;
    *(uint8_t*)0xc7ac146427047829 = t429;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t430;
    *(uint8_t*)0xc7ac146427047829 = t430;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t431;
    *(uint8_t*)0xc7ac146427047829 = t431;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t432;
    *(uint8_t*)0xc7ac146427047829 = t432;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t433;
    *(uint8_t*)0xc7ac146427047829 = t433;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t434;
    *(uint8_t*)0xc7ac146427047829 = t434;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t435;
    *(uint8_t*)0xc7ac146427047829 = t435;
```
