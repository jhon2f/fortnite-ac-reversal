# Devirtualized pseudocode — chain driver_1403c6852

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6852` |
| seed | `0x9a0f12fcac999f96` |
| insns_emulated | `3405` |
| expected_insns | `964` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c3c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 5800 |
| stmts after lifting | 2042 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 620 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x600000000400
   rdx = 0x200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c3c9
```

## CSE common sub-expressions

```
    t1 = (v4596 & v4594)
    t2 = (v4527 & v4594)
    t3 = (v4612 >> 0x29)
    t4 = (v4693 >> 0x28)
    t5 = zext<?>(v4717)
    t6 = (v4529 & v4594)
    t7 = (v4749 << 0x29)
    t8 = (v4774 | v4734)
    t9 = (v4788 & v4508)
   t10 = (v4831 - v4410)
   t11 = (v5188 ^ v5184)
   t12 = (v5190 * v5184)
   t13 = (v5201 >> 0x3c)
   t14 = (v5210 >> 0x20)
   t15 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t16 = (v5219 ^ v5197)
   t17 = (v5250 * v5184)
   t18 = (v5263 ^ v5261)
   t19 = (v5265 * v5261)
   t20 = (v5276 >> 0x3c)
   t21 = (v5285 >> 0x20)
   t22 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t23 = (v5294 ^ v5272)
   t24 = (v5301 * v5261)
   t25 = (v5308 ^ v5257)
   t26 = (v5321 ^ v5319)
   t27 = (v5323 * v5319)
   t28 = (v5334 >> 0x3c)
   t29 = (v5343 >> 0x20)
   t30 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t31 = (v5359 ^ v5312)
   t32 = (v5352 ^ v5330)
   t33 = (v5368 * v5319)
   t34 = (v5375 ^ v5257)
   t35 = (v5386 ^ v5379)
   t36 = (v5388 | v5361)
   t37 = (v5404 ^ v5402)
   t38 = (v5408 * v5402)
   t39 = (v5419 >> 0x3c)
   t40 = (v5428 >> 0x20)
   t41 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t42 = (v5437 ^ v5415)
   t43 = (v5444 * v5402)
   t44 = (v5451 ^ v5257)
   t45 = (v5462 ^ v5455)
   t46 = (v5464 | v5395)
   t47 = concat(0x0, ((v5537 == 1) ? 0x1 : 0x0))
   t48 = (v5545 ^ v5543)
   t49 = (v5547 * v5543)
   t50 = (v5558 >> 0x3c)
   t51 = (v5567 >> 0x20)
   t52 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
   t53 = zext<?>(v5583)
   t54 = (v5576 ^ v5554)
   t55 = (v5602 * v5543)
   t56 = (v5609 ^ v5257)
   t57 = (v5613 - v5620)
   t58 = (v5636 + v5628)
   t59 = (v5650 ^ v5646)
   t60 = (v5652 * v5646)
   t61 = (v5663 >> 0x3c)
   t62 = (v5672 >> 0x20)
   t63 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t64 = (v5638 * v5584)
   t65 = (v5688 + v5620)
   t66 = (v5681 ^ v5659)
   t67 = (v5700 * v5646)
   t68 = (v5713 ^ v5711)
   t69 = (v5715 * v5711)
   t70 = (v5726 >> 0x3c)
   t71 = (v5735 >> 0x20)
   t72 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
   t73 = (v5744 ^ v5722)
   t74 = (v5751 * v5711)
   t75 = (v5758 ^ v5707)
   t76 = (v5771 ^ v5769)
   t77 = (v5773 * v5769)
   t78 = (v5784 >> 0x3c)
   t79 = (v5793 >> 0x20)
   t80 = (v5795 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
   t81 = (v5809 ^ v5762)
   t82 = (v5802 ^ v5780)
   t83 = (v5818 * v5769)
   t84 = (v5825 ^ v5707)
   t85 = (v5836 ^ v5829)
   t86 = (v5838 | v5811)
   t87 = (v5854 ^ v5852)
   t88 = (v5856 * v5852)
   t89 = (v5867 >> 0x3c)
   t90 = (v5876 >> 0x20)
   t91 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t92 = (v5885 ^ v5863)
   t93 = (v5892 * v5852)
   t94 = (v5899 ^ v5707)
   t95 = (v5910 ^ v5903)
   t96 = (v5932 - v5692)
   t97 = (v5912 | v5845)
   t98 = concat(0x0, ((v5971 == 1) ? 0x1 : 0x0))
   t99 = (v5979 ^ v5977)
  t100 = (v5981 * v5977)
  t101 = (v5992 >> 0x3c)
  t102 = (v6001 >> 0x20)
  t103 = (v6003 >> (zext<64>(extract<7:0>(v5994)) & 0x3f))
  t104 = (v6010 ^ v5988)
  t105 = (v6037 * v5977)
  t106 = (v6044 ^ v5707)
  t107 = (v6055 - v5692)
  t108 = (v6115 + v6065)
  t109 = (v6369 - v6361)
  t110 = (v6465 - v5692)
  t111 = (v6504 + v6496)
  t112 = (v6361 + v3326)
  t113 = (v6530 + v6522)
  t114 = (v6578 - v6075)
  t115 = (v6608 * v6580)
  t116 = (v6616 - v6576)
  t117 = (v6618 - v6610)
  t118 = (v6614 - v6642)
  t119 = (v6642 + v6626)
  t120 = -(v6674)
  t121 = (v6755 - v6748)
  t122 = (v6765 + v6757)
  t123 = (v6767 * v6815)
  t124 = (v6865 >> 0x25)
  t125 = (v6867 & v6912)
  t126 = zext<?>(v6938)
  t127 = (v6994 << 0x25)
  t128 = (v7002 | v6923)
  t129 = (v7018 * v7009)
  t130 = (v7009 * v7032)
  t131 = (v7048 + v3365)
  t132 = (v7083 | v6808)
  t133 = (v7090 * v7064)
  t134 = (v7097 + v7040)
  t135 = (v7131 - v7124)
  t136 = (v7141 + v7133)
  t137 = (v7143 * v6815)
  t138 = (v7153 + v7161)
  t139 = (v6601 * v7188)
  t140 = (v7200 - v7196)
  t141 = (v7186 + v7216)
  t142 = (v7188 - v7216)
  t143 = (v7240 - v7216)
  t144 = (v7304 - v7297)
  t145 = (v7314 + v7306)
  t146 = (v7316 * v6815)
  t147 = (v7330 + v7324)
  t148 = (v6048 + v7359)
  t149 = (v7397 + v7389)
  t150 = (v7491 * v5584)
  t151 = (v7481 - v7499)
  t152 = (v7511 + v7503)
  t153 = (v7533 + v7525)
  t154 = (v7555 + v7547)
  t155 = (v7577 + v7569)
  t156 = (v7591 + v7499)
  t157 = (v7639 + v7631)
  t158 = (v7641 + v6544)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v3339)
  t244 = extract<55:48>(v3339)
  t245 = extract<47:40>(v3339)
  t246 = extract<39:32>(v3339)
  t247 = extract<31:24>(v3339)
  t248 = extract<23:16>(v3339)
  t249 = extract<15:8>(v3339)
  t250 = extract<63:56>(v3352)
  t251 = extract<55:48>(v3352)
  t252 = extract<47:40>(v3352)
  t253 = extract<39:32>(v3352)
  t254 = extract<31:24>(v3352)
  t255 = extract<23:16>(v3352)
  t256 = extract<15:8>(v3352)
  t257 = extract<63:56>(v3378)
  t258 = extract<55:48>(v3378)
  t259 = extract<47:40>(v3378)
  t260 = extract<39:32>(v3378)
  t261 = extract<31:24>(v3378)
  t262 = extract<23:16>(v3378)
  t263 = extract<15:8>(v3378)
  t264 = extract<63:56>(v3391)
  t265 = extract<55:48>(v3391)
  t266 = extract<47:40>(v3391)
  t267 = extract<39:32>(v3391)
  t268 = extract<31:24>(v3391)
  t269 = extract<23:16>(v3391)
  t270 = extract<15:8>(v3391)
  t271 = extract<63:56>(v3404)
  t272 = extract<55:48>(v3404)
  t273 = extract<47:40>(v3404)
  t274 = extract<39:32>(v3404)
  t275 = extract<31:24>(v3404)
  t276 = extract<23:16>(v3404)
  t277 = extract<15:8>(v3404)
  t278 = extract<63:56>(v3417)
  t279 = extract<55:48>(v3417)
  t280 = extract<47:40>(v3417)
  t281 = extract<39:32>(v3417)
  t282 = extract<31:24>(v3417)
  t283 = extract<23:16>(v3417)
  t284 = extract<15:8>(v3417)
  t285 = extract<63:56>(v3430)
  t286 = extract<55:48>(v3430)
  t287 = extract<47:40>(v3430)
  t288 = extract<39:32>(v3430)
  t289 = extract<31:24>(v3430)
  t290 = extract<23:16>(v3430)
  t291 = extract<15:8>(v3430)
  t292 = extract<63:56>(v3443)
  t293 = extract<55:48>(v3443)
  t294 = extract<47:40>(v3443)
  t295 = extract<39:32>(v3443)
  t296 = extract<31:24>(v3443)
  t297 = extract<23:16>(v3443)
  t298 = extract<15:8>(v3443)
  t299 = extract<63:56>(v3456)
  t300 = extract<55:48>(v3456)
  t301 = extract<47:40>(v3456)
  t302 = extract<39:32>(v3456)
  t303 = extract<31:24>(v3456)
  t304 = extract<23:16>(v3456)
  t305 = extract<15:8>(v3456)
  t306 = (v4605 - v4598)
  t307 = (extract<31:0>(v4614) + zext<?>(v4711))
  t308 = extract<63:56>(v4759)
  t309 = extract<55:48>(v4759)
  t310 = extract<47:40>(v4759)
  t311 = extract<39:32>(v4759)
  t312 = extract<31:24>(v4759)
  t313 = extract<23:16>(v4759)
  t314 = extract<15:8>(v4759)
  t315 = extract<63:56>(v4833)
  t316 = extract<55:48>(v4833)
  t317 = extract<47:40>(v4833)
  t318 = extract<39:32>(v4833)
  t319 = extract<31:24>(v4833)
  t320 = extract<23:16>(v4833)
  t321 = extract<15:8>(v4833)
  t322 = (extract<31:0>(v5541) & 0x1)
  t323 = extract<63:56>(v5584)
  t324 = extract<55:48>(v5584)
  t325 = extract<47:40>(v5584)
  t326 = extract<39:32>(v5584)
  t327 = extract<31:24>(v5583)
  t328 = extract<23:16>(v5583)
  t329 = extract<15:8>(v5583)
  t330 = extract<63:56>(v6544)
  t331 = extract<55:48>(v6544)
  t332 = extract<47:40>(v6544)
  t333 = extract<39:32>(v6544)
  t334 = extract<31:24>(v6544)
  t335 = extract<23:16>(v6544)
  t336 = extract<15:8>(v6544)
  t337 = extract<63:56>(v6727)
  t338 = extract<55:48>(v6727)
  t339 = extract<47:40>(v6727)
  t340 = extract<39:32>(v6727)
  t341 = extract<31:24>(v6727)
  t342 = extract<23:16>(v6727)
  t343 = extract<15:8>(v6727)
  t344 = (extract<31:0>(v6876) + zext<?>(v6932))
  t345 = extract<63:56>(v6957)
  t346 = extract<55:48>(v6957)
  t347 = extract<47:40>(v6957)
  t348 = extract<39:32>(v6957)
  t349 = extract<31:24>(v6957)
  t350 = extract<23:16>(v6957)
  t351 = extract<15:8>(v6957)
  t352 = extract<63:56>(v6970)
  t353 = extract<55:48>(v6970)
  t354 = extract<47:40>(v6970)
  t355 = extract<39:32>(v6970)
  t356 = extract<31:24>(v6970)
  t357 = extract<23:16>(v6970)
  t358 = extract<15:8>(v6970)
  t359 = extract<63:56>(v6826)
  t360 = extract<55:48>(v6826)
  t361 = extract<47:40>(v6826)
  t362 = extract<39:32>(v6826)
  t363 = extract<31:24>(v6826)
  t364 = extract<23:16>(v6826)
  t365 = extract<15:8>(v6826)
  t366 = extract<63:56>(v7101)
  t367 = extract<55:48>(v7101)
  t368 = extract<47:40>(v7101)
  t369 = extract<39:32>(v7101)
  t370 = extract<31:24>(v7101)
  t371 = extract<23:16>(v7101)
  t372 = extract<15:8>(v7101)
  t373 = extract<63:56>(v7165)
  t374 = extract<55:48>(v7165)
  t375 = extract<47:40>(v7165)
  t376 = extract<39:32>(v7165)
  t377 = extract<31:24>(v7165)
  t378 = extract<23:16>(v7165)
  t379 = extract<15:8>(v7165)
  t380 = extract<63:56>(v7276)
  t381 = extract<55:48>(v7276)
  t382 = extract<47:40>(v7276)
  t383 = extract<39:32>(v7276)
  t384 = extract<31:24>(v7276)
  t385 = extract<23:16>(v7276)
  t386 = extract<15:8>(v7276)
  t387 = extract<63:56>(v7338)
  t388 = extract<55:48>(v7338)
  t389 = extract<47:40>(v7338)
  t390 = extract<39:32>(v7338)
  t391 = extract<31:24>(v7338)
  t392 = extract<23:16>(v7338)
  t393 = extract<15:8>(v7338)
  t394 = extract<7:0>(v7717)
  t395 = (0x2 * extract<7:0>(v7717))
  t396 = (0x3 * extract<7:0>(v7717))
  t397 = (0x4 * extract<7:0>(v7717))
  t398 = (0x5 * extract<7:0>(v7717))
  t399 = (0x6 * extract<7:0>(v7717))
  t400 = (0x7 * extract<7:0>(v7717))
  t401 = (0x8 * extract<7:0>(v7717))
  t402 = (0x9 * extract<7:0>(v7717))
  t403 = (0xa * extract<7:0>(v7717))
  t404 = (0xb * extract<7:0>(v7717))
  t405 = (0xc * extract<7:0>(v7717))
  t406 = (0xd * extract<7:0>(v7717))
  t407 = (0xe * extract<7:0>(v7717))
  t408 = (0xf * extract<7:0>(v7717))
  t409 = (0x10 * extract<7:0>(v7717))
  t410 = (0x11 * extract<7:0>(v7717))
  t411 = (0x12 * extract<7:0>(v7717))
  t412 = (0x13 * extract<7:0>(v7717))
  t413 = (0x14 * extract<7:0>(v7717))
  t414 = (0x15 * extract<7:0>(v7717))
  t415 = (0x16 * extract<7:0>(v7717))
  t416 = (0x17 * extract<7:0>(v7717))
  t417 = (0x18 * extract<7:0>(v7717))
  t418 = (0x19 * extract<7:0>(v7717))
  t419 = (0x1a * extract<7:0>(v7717))
  t420 = (0x1b * extract<7:0>(v7717))
  t421 = (0x1c * extract<7:0>(v7717))
  t422 = (0x1d * extract<7:0>(v7717))
  t423 = (0x1e * extract<7:0>(v7717))
  t424 = (0x1f * extract<7:0>(v7717))
  t425 = (0x20 * extract<7:0>(v7717))
  t426 = (0x21 * extract<7:0>(v7717))
  t427 = (0x22 * extract<7:0>(v7717))
  t428 = (0x23 * extract<7:0>(v7717))
  t429 = (0x24 * extract<7:0>(v7717))
  t430 = (0x25 * extract<7:0>(v7717))
  t431 = (0x26 * extract<7:0>(v7717))
  t432 = (0x27 * extract<7:0>(v7717))
  t433 = (0x28 * extract<7:0>(v7717))
  t434 = (0x29 * extract<7:0>(v7717))
  t435 = (0x2a * extract<7:0>(v7717))
  t436 = (0x2b * extract<7:0>(v7717))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417863f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd4572: mov rbp, rsp
    rbp = v2770;

    // 0x140fd457c: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140fd4584: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140fd458c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140fd45ab: mov rax, r15
    rax = v2809;

    // 0x140fd45fa: mov rsi, rdx
    rsi = v2796;

    // 0x140fd4615: add r10, rcx
    r10 = v2939;

    // 0x140fd463c: mov rax, r11
    rax = v2794;

    // 0x140fd463f: mov r9, r11
    r9 = v2794;

    // 0x140fd4642: xor r9, r8
    r9 = v2974;

    // 0x140fd4649: mov rcx, r9
    rcx = v2987;

    // 0x140fd4650: mov r11, r9
    r11 = v2987;

    // 0x140fd466e: mov r8, rax
    r8 = v2976;

    // 0x140fd4671: mov rdx, rax
    rdx = v2976;

    // 0x140fd4674: xor r8, rsi
    r8 = v3035;

    // 0x140fd467b: mov rcx, r8
    rcx = v3048;

    // 0x140fd4682: mov r9, r8
    r9 = v3048;

    // 0x140fd4696: mov rax, r11
    rax = v3031;

    // 0x140fd46b0: mov r9, rdx
    r9 = v3039;

    // 0x140fd46b3: mov rsi, rdx
    rsi = v3039;

    // 0x140fd46ba: xor r9, rdi
    r9 = v3106;

    // 0x140fd46c1: mov rcx, r9
    rcx = v3130;

    // 0x140fd46c8: mov r11, r9
    r11 = v3130;

    // 0x140fd46ff: xor rsi, r8
    rsi = v3213;

    // 0x140fd4706: mov rcx, rsi
    rcx = v3222;

    // 0x140fd470d: mov r11, rsi
    r11 = v3222;

    // 0x140fd4750: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140fd475f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fd476a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fd4773: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fd478b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fd4794: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140fd47a0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140fd47af: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140fd47bb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fd47ca: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fd47d6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140fd47fd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2796;

    // 0x140fd4804: mov rax, r15
    rax = v2809;

    // 0x140fd481e: add rdx, rcx
    rdx = v3517;

    // 0x140fd4849: add rcx, rax
    rcx = v3575;

    // 0x140fd4877: imul rax, qword ptr [rbp - 0x18]
    rax = v3631;

    // 0x140fd48af: add r13, rdx
    r13 = v3699;

    // 0x140fd48cc: mov r8, rdi
    r8 = v3747;

    // 0x140fd48e6: sub rcx, rdx
    rcx = v3779;

    // 0x140fd48f6: mov rcx, rax
    rcx = v3797;

    // 0x140fd48fe: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3039;

    // 0x140fd4902: mov rbx, rdx
    rbx = v3809;

    // 0x140fd490f: mov r12, rdx
    r12 = v3809;

    // 0x140fd4920: mov rax, r9
    rax = v3847;

    // 0x140fd492e: mov rdi, r14
    rdi = v3860;

    // 0x140fd4940: add rdi, rdx
    rdi = v3873;

    // 0x140fd4943: mov r13, rdi
    r13 = v3888;

    // 0x140fd4946: add rdi, rax
    rdi = v3853;

    // 0x140fd4990: mov rcx, rsi
    rcx = v3930;

    // 0x140fd49eb: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd49ff: mov r9, rsi
    r9 = v3930;

    // 0x140fd4a8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v3039;

    // 0x140fd4a92: mov rcx, r13
    rcx = v4419;

    // 0x140fd4a98: mov r10, r13
    r10 = v4419;

    // 0x140fd4ab0: mov rdi, r8
    rdi = v4450;

    // 0x140fd4ab7: add rdi, rsi
    rdi = v4446;

    // 0x140fd4ac1: mov r11, r9
    r11 = v4471;

    // 0x140fd4ac8: add r11, rdi
    r11 = v4463;

    // 0x140fd4adb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3443;

    // 0x140fd4adf: lea rax, [r11 + r15]
    rax = v4508;

    // 0x140fd4ae6: add r11, r11
    r11 = v4512;

    // 0x140fd4ae9: mov rdx, rax
    rdx = v4510;

    // 0x140fd4aec: sub rax, r11
    rax = v4510;

    // 0x140fd4b05: mov r10, r13
    r10 = v4419;

    // 0x140fd4b23: mov r10, r15
    r10 = v4508;

    // 0x140fd4b26: and r10, r8
    r10 = t1;

    // 0x140fd4b29: and rdx, r8
    rdx = t2;

    // 0x140fd4b2c: mov r11, r15
    r11 = v4508;

    // 0x140fd4b2f: shr r11, 0x29
    r11 = t3;

    // 0x140fd4b33: mov r9, rcx
    r9 = v4501;

    // 0x140fd4b5b: mov rdi, r15
    rdi = v4508;

    // 0x140fd4b5e: shr rdi, 0x28
    rdi = t4;

    // 0x140fd4b67: adc r9d, r11d
    r9 = t5;

    // 0x140fd4b6a: add r9d, esi
    r9 = t5;

    // 0x140fd4b6d: and rax, r8
    rax = t6;

    // 0x140fd4b73: sbb r9d, ecx
    r9 = t5;

    // 0x140fd4b80: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3417;

    // 0x140fd4b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3525;

    // 0x140fd4b8c: shl r9, 0x29
    r9 = t7;

    // 0x140fd4b90: or r9, rax
    r9 = t8;

    // 0x140fd4b9d: mov rdx, r13
    rdx = v4419;

    // 0x140fd4ba3: and rax, r15
    rax = t9;

    // 0x140fd4ba6: mov rsi, r13
    rsi = v4419;

    // 0x140fd4bb5: add rsi, rdi
    rsi = v4819;

    // 0x140fd4bb8: mov rcx, r9
    rcx = v4781;

    // 0x140fd4bbb: sub rcx, r12
    rcx = t10;

    // 0x140fd4bc2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2854;

    // 0x140fd4bcd: mov r8, rsi
    r8 = v4823;

    // 0x140fd4bd8: add rsi, rax
    rsi = v4858;

    // 0x140fd4be8: lea rax, [rsi + rdi]
    rax = v4895;

    // 0x140fd4bef: add rdi, rdi
    rdi = v4899;

    // 0x140fd4bf2: mov rdx, rax
    rdx = v4897;

    // 0x140fd4bf5: sub rax, rdi
    rax = v4897;

    // 0x140fd4bfc: mov rdi, rsi
    rdi = v4879;

    // 0x140fd4c10: mov r10, rsi
    r10 = v4879;

    // 0x140fd4c40: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3583;

    // 0x140fd4c66: sub rdi, rcx
    rdi = v5077;

    // 0x140fd4c6e: add rdi, rcx
    rdi = v4854;

    // 0x140fd4c71: add rdi, r12
    rdi = v4410;

    // 0x140fd4c82: mov rax, r13
    rax = v4419;

    // 0x140fd4c85: xor rax, rdx
    rax = v5135;

    // 0x140fd4c8c: mov rcx, rax
    rcx = v5146;

    // 0x140fd4c93: mov rsi, rax
    rsi = v5146;

    // 0x140fd4ca0: mov r10, rsi
    r10 = v5175;

    // 0x140fd4cad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd4cb1: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cb4: xor r8, rsi
    r8 = t11;

    // 0x140fd4cb7: imul r8, rsi
    r8 = t12;

    // 0x140fd4cbb: mov rcx, r8
    rcx = v5197;

    // 0x140fd4cbe: shr rcx, 0x3c
    rcx = t13;

    // 0x140fd4cc2: mov rax, r8
    rax = v5197;

    // 0x140fd4cc5: shr rax, 0x20
    rax = t14;

    // 0x140fd4cc9: shr rax, cl
    rax = t15;

    // 0x140fd4cd4: mov r11, r10
    r11 = v5230;

    // 0x140fd4cdb: xor rax, r8
    rax = t16;

    // 0x140fd4cde: imul rax, rsi
    rax = t17;

    // 0x140fd4cec: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cef: xor r8, rsi
    r8 = t18;

    // 0x140fd4cf2: imul r8, rsi
    r8 = t19;

    // 0x140fd4cf6: mov rcx, r8
    rcx = v5272;

    // 0x140fd4cf9: shr rcx, 0x3c
    rcx = t20;

    // 0x140fd4cfd: mov rdx, r8
    rdx = v5272;

    // 0x140fd4d00: shr rdx, 0x20
    rdx = t21;

    // 0x140fd4d04: shr rdx, cl
    rdx = t22;

    // 0x140fd4d07: xor rdx, r8
    rdx = t23;

    // 0x140fd4d0a: imul rdx, rsi
    rdx = t24;

    // 0x140fd4d0e: xor rdx, rax
    rdx = t25;

    // 0x140fd4d1b: mov r8, rdi
    r8 = v5186;

    // 0x140fd4d1e: xor r8, rsi
    r8 = t26;

    // 0x140fd4d21: imul r8, rsi
    r8 = t27;

    // 0x140fd4d25: mov rcx, r8
    rcx = v5330;

    // 0x140fd4d28: shr rcx, 0x3c
    rcx = t28;

    // 0x140fd4d2c: mov r10, r8
    r10 = v5330;

    // 0x140fd4d2f: shr r10, 0x20
    r10 = t29;

    // 0x140fd4d33: shr r10, cl
    r10 = t30;

    // 0x140fd4d40: xor rcx, rdx
    rcx = t31;

    // 0x140fd4d43: xor r10, r8
    r10 = t32;

    // 0x140fd4d46: imul r10, rsi
    r10 = t33;

    // 0x140fd4d4a: xor r10, rax
    r10 = t34;

    // 0x140fd4d57: xor r8, r10
    r8 = t35;

    // 0x140fd4d5a: or r8, rcx
    r8 = t36;

    // 0x140fd4d67: mov rsi, rdi
    rsi = v5186;

    // 0x140fd4d6a: mov r15, rdi
    r15 = v5186;

    // 0x140fd4d6d: xor rsi, rdx
    rsi = t37;

    // 0x140fd4d70: imul rsi, rdx
    rsi = t38;

    // 0x140fd4d74: mov rcx, rsi
    rcx = v5415;

    // 0x140fd4d77: shr rcx, 0x3c
    rcx = t39;

    // 0x140fd4d7b: mov r10, rsi
    r10 = v5415;

    // 0x140fd4d7e: shr r10, 0x20
    r10 = t40;

    // 0x140fd4d82: shr r10, cl
    r10 = t41;

    // 0x140fd4d85: xor r10, rsi
    r10 = t42;

    // 0x140fd4d88: imul r10, rdx
    r10 = t43;

    // 0x140fd4d8c: xor r10, rax
    r10 = t44;

    // 0x140fd4d99: xor rcx, r10
    rcx = t45;

    // 0x140fd4db1: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x140fd4db8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd4dc9: sub rdx, rsi
    rdx = v5498;

    // 0x140fd4dd4: imul rdx, r10
    rdx = v5500;

    // 0x140fd4ddb: or rcx, r8
    rcx = t46;

    // 0x140fd4dde: sete r10b
    r10 = t47;

    // 0x140fd4de2: mov rbx, r10
    rbx = v5539;

    // 0x140fd4def: mov r10, r15
    r10 = v5406;

    // 0x140fd4df2: xor r10, r8
    r10 = t48;

    // 0x140fd4df5: imul r10, r8
    r10 = t49;

    // 0x140fd4df9: mov rcx, r10
    rcx = v5554;

    // 0x140fd4dfc: shr rcx, 0x3c
    rcx = t50;

    // 0x140fd4e00: mov r11, r10
    r11 = v5554;

    // 0x140fd4e03: shr r11, 0x20
    r11 = t51;

    // 0x140fd4e07: shr r11, cl
    r11 = t52;

    // 0x140fd4e0a: and ebx, r14d
    rbx = t53;

    // 0x140fd4e11: xor r11, r10
    r11 = t54;

    // 0x140fd4e14: imul r11, r8
    r11 = t55;

    // 0x140fd4e18: xor r11, rax
    r11 = t56;

    // 0x140fd4e1b: add rdx, rsi
    rdx = v5521;

    // 0x140fd4e1e: sub r11, rdx
    r11 = t57;

    // 0x140fd4e2b: add r14, r11
    r14 = t58;

    // 0x140fd4e38: mov r15, qword ptr [rbp - 0x30]
    r15 = v3378;

    // 0x140fd4e3c: mov r10, r15
    r10 = v5648;

    // 0x140fd4e3f: xor r10, rsi
    r10 = t59;

    // 0x140fd4e42: imul r10, rsi
    r10 = t60;

    // 0x140fd4e46: mov rcx, r10
    rcx = v5659;

    // 0x140fd4e49: shr rcx, 0x3c
    rcx = t61;

    // 0x140fd4e4d: mov rax, r10
    rax = v5659;

    // 0x140fd4e50: shr rax, 0x20
    rax = t62;

    // 0x140fd4e54: shr rax, cl
    rax = t63;

    // 0x140fd4e57: imul r14, rbx
    r14 = t64;

    // 0x140fd4e5b: add r14, rdx
    r14 = t65;

    // 0x140fd4e5e: xor rax, r10
    rax = t66;

    // 0x140fd4e61: imul rax, rsi
    rax = t67;

    // 0x140fd4e6f: mov r10, r15
    r10 = v5648;

    // 0x140fd4e72: xor r10, rsi
    r10 = t68;

    // 0x140fd4e75: imul r10, rsi
    r10 = t69;

    // 0x140fd4e79: mov rcx, r10
    rcx = v5722;

    // 0x140fd4e7c: shr rcx, 0x3c
    rcx = t70;

    // 0x140fd4e80: mov rdx, r10
    rdx = v5722;

    // 0x140fd4e83: shr rdx, 0x20
    rdx = t71;

    // 0x140fd4e87: shr rdx, cl
    rdx = t72;

    // 0x140fd4e8a: xor rdx, r10
    rdx = t73;

    // 0x140fd4e8d: imul rdx, rsi
    rdx = t74;

    // 0x140fd4e91: xor rdx, rax
    rdx = t75;

    // 0x140fd4e9e: mov r10, r15
    r10 = v5648;

    // 0x140fd4ea1: xor r10, rsi
    r10 = t76;

    // 0x140fd4ea4: imul r10, rsi
    r10 = t77;

    // 0x140fd4ea8: mov rcx, r10
    rcx = v5780;

    // 0x140fd4eab: shr rcx, 0x3c
    rcx = t78;

    // 0x140fd4eaf: mov r11, r10
    r11 = v5780;

    // 0x140fd4eb2: shr r11, 0x20
    r11 = t79;

    // 0x140fd4eb6: shr r11, cl
    r11 = t80;

    // 0x140fd4ec3: xor rcx, rdx
    rcx = t81;

    // 0x140fd4ec6: xor r11, r10
    r11 = t82;

    // 0x140fd4ec9: imul r11, rsi
    r11 = t83;

    // 0x140fd4ecd: xor r11, rax
    r11 = t84;

    // 0x140fd4eda: xor rdx, r11
    rdx = t85;

    // 0x140fd4edd: or rdx, rcx
    rdx = t86;

    // 0x140fd4eea: mov r10, r15
    r10 = v5648;

    // 0x140fd4eed: xor r10, rsi
    r10 = t87;

    // 0x140fd4ef0: imul r10, rsi
    r10 = t88;

    // 0x140fd4ef4: mov rcx, r10
    rcx = v5863;

    // 0x140fd4ef7: shr rcx, 0x3c
    rcx = t89;

    // 0x140fd4efb: mov r11, r10
    r11 = v5863;

    // 0x140fd4efe: shr r11, 0x20
    r11 = t90;

    // 0x140fd4f02: shr r11, cl
    r11 = t91;

    // 0x140fd4f05: xor r11, r10
    r11 = t92;

    // 0x140fd4f08: imul r11, rsi
    r11 = t93;

    // 0x140fd4f0c: xor r11, rax
    r11 = t94;

    // 0x140fd4f19: xor rcx, r11
    rcx = t95;

    // 0x140fd4f1c: mov rsi, r9
    rsi = v4852;

    // 0x140fd4f24: mov r10, rdi
    r10 = v5489;

    // 0x140fd4f31: sub r8, r14
    r8 = t96;

    // 0x140fd4f41: or rcx, rdx
    rcx = t97;

    // 0x140fd4f44: sete dil
    rdi = t98;

    // 0x140fd4f48: mov r9, rdi
    r9 = v5973;

    // 0x140fd4f55: mov rdi, r15
    rdi = v5648;

    // 0x140fd4f58: xor rdi, rdx
    rdi = t99;

    // 0x140fd4f5b: imul rdi, rdx
    rdi = t100;

    // 0x140fd4f5f: mov rcx, rdi
    rcx = v5988;

    // 0x140fd4f62: shr rcx, 0x3c
    rcx = t101;

    // 0x140fd4f66: mov r15, rdi
    r15 = v5988;

    // 0x140fd4f69: shr r15, 0x20
    r15 = t102;

    // 0x140fd4f6d: shr r15, cl
    r15 = t103;

    // 0x140fd4f73: mov rsi, r9
    rsi = v6017;

    // 0x140fd4f7a: xor r15, rdi
    r15 = t104;

    // 0x140fd4f7d: imul r15, rdx
    r15 = t105;

    // 0x140fd4f81: xor r15, rax
    r15 = t106;

    // 0x140fd4f84: mov rax, r15
    rax = v6048;

    // 0x140fd4f87: sub rax, r14
    rax = t107;

    // 0x140fd4f8a: sub rax, r8
    rax = v6057;

    // 0x140fd4f97: mov r9, qword ptr [rbp - 0x88]
    r9 = v3365;

    // 0x140fd4f9e: mov r12, r9
    r12 = v6075;

    // 0x140fd4fa8: mov rcx, r12
    rcx = v6086;

    // 0x140fd4faf: mov rbx, r12
    rbx = v6086;

    // 0x140fd4fc3: add rdi, rax
    rdi = t108;

    // 0x140fd4fd7: mov r12, r9
    r12 = v6075;

    // 0x140fd4fe1: mov rcx, r12
    rcx = v6147;

    // 0x140fd4fe8: mov rdx, r12
    rdx = v6147;

    // 0x140fd5013: mov r13, r9
    r13 = v6075;

    // 0x140fd501d: mov rcx, r13
    rcx = v6214;

    // 0x140fd5024: mov rbx, r13
    rbx = v6214;

    // 0x140fd5042: mov rax, r9
    rax = v6075;

    // 0x140fd504c: mov rcx, rax
    rcx = v6272;

    // 0x140fd5053: mov r13, rax
    r13 = v6272;

    // 0x140fd5088: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3747;

    // 0x140fd5096: add r11, r14
    r11 = v5692;

    // 0x140fd50a3: sub rbx, r11
    rbx = t109;

    // 0x140fd50cc: mov rax, r9
    rax = v6075;

    // 0x140fd50d6: mov rcx, rax
    rcx = v6425;

    // 0x140fd50dd: mov r12, rax
    r12 = v6425;

    // 0x140fd50f1: sub r12, r14
    r12 = t110;

    // 0x140fd50f4: sub r12, r8
    r12 = v6472;

    // 0x140fd50f7: sub r12, rdi
    r12 = v6480;

    // 0x140fd50fa: sub r12, rbx
    r12 = v6488;

    // 0x140fd5107: add rax, r12
    rax = t111;

    // 0x140fd510a: add r11, qword ptr [rbp - 0x98]
    r11 = t112;

    // 0x140fd5111: add r11, rbx
    r11 = v6514;

    // 0x140fd511e: add rcx, r11
    rcx = t113;

    // 0x140fd5125: add rcx, rax
    rcx = v6532;

    // 0x140fd512c: mov rdx, r10
    rdx = v5930;

    // 0x140fd5136: mov rcx, r9
    rcx = v6075;

    // 0x140fd5139: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3339;

    // 0x140fd513d: sub rdi, r9
    rdi = t114;

    // 0x140fd5148: mov r10, r9
    r10 = v6590;

    // 0x140fd514b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x140fd514f: or r10, r8
    r10 = v6599;

    // 0x140fd5152: mov rsi, r10
    rsi = v6601;

    // 0x140fd5155: imul rsi, rdi
    rsi = t115;

    // 0x140fd5159: mov rax, rdi
    rax = v6580;

    // 0x140fd515c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd5160: sub rdi, rcx
    rdi = t116;

    // 0x140fd5163: mov rbx, rcx
    rbx = v6576;

    // 0x140fd5166: sub rdi, rsi
    rdi = t117;

    // 0x140fd5169: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5942;

    // 0x140fd5171: add rdi, rsi
    rdi = v6610;

    // 0x140fd5174: sub rax, rdi
    rax = t118;

    // 0x140fd5177: mov r14, qword ptr [rbp - 0x30]
    r14 = v6017;

    // 0x140fd517f: lea rsi, [rdi + rbx]
    rsi = t119;

    // 0x140fd5183: add rsi, rax
    rsi = v6664;

    // 0x140fd5186: add rax, rdi
    rax = v6642;

    // 0x140fd5189: mov rdi, r13
    rdi = v6407;

    // 0x140fd5193: mov r12, qword ptr [rbp - 0x10]
    r12 = v6379;

    // 0x140fd5197: or rdi, r12
    rdi = v6695;

    // 0x140fd519e: neg rax
    rax = t120;

    // 0x140fd51a5: add rax, rsi
    rax = v6666;

    // 0x140fd51b9: mov rax, qword ptr [rbp - 0xc0]
    rax = v3352;

    // 0x140fd51c0: sub rax, rsi
    rax = t121;

    // 0x140fd51cd: add rdi, rax
    rdi = t122;

    // 0x140fd51dd: mov rsi, rcx
    rsi = v6636;

    // 0x140fd51e0: or rsi, r12
    rsi = v6695;

    // 0x140fd51e3: or r9, rsi
    r9 = v6787;

    // 0x140fd51e6: or r9, r13
    r9 = v6407;

    // 0x140fd51e9: or r8, r14
    r8 = v6599;

    // 0x140fd51ec: or r9, r8
    r9 = v6808;

    // 0x140fd51ef: imul rdi, r9
    rdi = t123;

    // 0x140fd51f3: add rbx, rdi
    rbx = v6822;

    // 0x140fd51ff: mov r12, rdi
    r12 = v6834;

    // 0x140fd5202: or r12, r14
    r12 = v6836;

    // 0x140fd5205: add r14, rdi
    r14 = v6836;

    // 0x140fd5208: mov rcx, r14
    rcx = v6847;

    // 0x140fd520e: mov rax, qword ptr [rbp - 0xc8]
    rax = v3430;

    // 0x140fd5215: lea rdx, [rcx + rax]
    rdx = v6865;

    // 0x140fd5219: shr rax, 0x25
    rax = t124;

    // 0x140fd521d: mov r11, rax
    r11 = v6869;

    // 0x140fd522a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3711;

    // 0x140fd5231: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3906;

    // 0x140fd5238: mov r13, qword ptr [rbp - 0x58]
    r13 = v5116;

    // 0x140fd524a: mov rax, rcx
    rax = v6857;

    // 0x140fd5250: and rdx, rdi
    rdx = t125;

    // 0x140fd5256: adc r12d, r11d
    r12 = t126;

    // 0x140fd525c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x140fd5263: mov rax, qword ptr [rbp - 0x20]
    rax = v6544;

    // 0x140fd526a: mov rax, qword ptr [rbp - 0x80]
    rax = v6727;

    // 0x140fd5276: sbb r12d, 0
    r12 = t126;

    // 0x140fd527a: shl r12, 0x25
    r12 = t127;

    // 0x140fd527e: or r12, rdx
    r12 = t128;

    // 0x140fd528f: imul rcx, r12
    rcx = t129;

    // 0x140fd5293: mov rdx, r12
    rdx = v7009;

    // 0x140fd5296: mov r14, qword ptr [rbp - 0x90]
    r14 = v3283;

    // 0x140fd52b3: add rbx, rcx
    rbx = v7020;

    // 0x140fd52b6: imul r12, rdi
    r12 = t130;

    // 0x140fd52ba: add r12, qword ptr [rbp - 0x88]
    r12 = t131;

    // 0x140fd52c5: add rdx, r12
    rdx = v7052;

    // 0x140fd52c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v5508;

    // 0x140fd52cc: or rsi, r12
    rsi = v7072;

    // 0x140fd52cf: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6407;

    // 0x140fd52d6: or rsi, r13
    rsi = v7074;

    // 0x140fd52d9: or rsi, r8
    rsi = t132;

    // 0x140fd52dc: imul rsi, rdx
    rsi = t133;

    // 0x140fd52e0: add rsi, rbx
    rsi = t134;

    // 0x140fd52f1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd52f8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3404;

    // 0x140fd52ff: sub rdx, rax
    rdx = t135;

    // 0x140fd530c: add rcx, rdx
    rcx = t136;

    // 0x140fd531c: imul rcx, r9
    rcx = t137;

    // 0x140fd5320: add rdx, rcx
    rdx = t138;

    // 0x140fd532a: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd532e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4410;

    // 0x140fd5335: imul r10, rax
    r10 = t139;

    // 0x140fd5339: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4833;

    // 0x140fd533d: sub rcx, r10
    rcx = t140;

    // 0x140fd5340: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5942;

    // 0x140fd5348: add rcx, r10
    rcx = v7196;

    // 0x140fd534b: add rsi, rcx
    rsi = t141;

    // 0x140fd534e: sub rax, rcx
    rax = t142;

    // 0x140fd5351: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5077;

    // 0x140fd5355: sub rdx, rcx
    rdx = t143;

    // 0x140fd5358: mov r8, qword ptr [rbp - 0x30]
    r8 = v6017;

    // 0x140fd5360: add rsi, rax
    rsi = v7224;

    // 0x140fd5363: sub rdx, rax
    rdx = v7242;

    // 0x140fd536b: add rdx, rsi
    rdx = v7256;

    // 0x140fd5382: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3456;

    // 0x140fd5389: sub rdx, rax
    rdx = t144;

    // 0x140fd5396: add rcx, rdx
    rcx = t145;

    // 0x140fd5399: imul rcx, r9
    rcx = t146;

    // 0x140fd53aa: add rdx, rcx
    rdx = t147;

    // 0x140fd53be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3326;

    // 0x140fd53d0: add r15, rdi
    r15 = t148;

    // 0x140fd53d3: sub r15, rax
    r15 = v7381;

    // 0x140fd53e0: add rcx, r15
    rcx = t149;

    // 0x140fd53ed: add rdx, rax
    rdx = v7407;

    // 0x140fd53f4: add rdx, rcx
    rdx = v7409;

    // 0x140fd542a: add rax, rdx
    rax = v7467;

    // 0x140fd542d: imul rax, r12
    rax = v7469;

    // 0x140fd5441: imul rsi, qword ptr [rbp - 0x18]
    rsi = t150;

    // 0x140fd5446: sub rdx, rsi
    rdx = t151;

    // 0x140fd5453: add rdi, rdx
    rdi = t152;

    // 0x140fd545a: sub rdx, rdi
    rdx = v7503;

    // 0x140fd5467: add rcx, rdx
    rcx = t153;

    // 0x140fd546e: sub rdx, rcx
    rdx = v7525;

    // 0x140fd547b: add r8, rdx
    r8 = t154;

    // 0x140fd5483: sub rdx, r8
    rdx = v7547;

    // 0x140fd5490: add r9, rdx
    r9 = t155;

    // 0x140fd549e: add rax, rsi
    rax = t156;

    // 0x140fd54a1: add rax, rdi
    rax = v7599;

    // 0x140fd54a4: add rax, rcx
    rax = v7607;

    // 0x140fd54a7: add rax, r8
    rax = v7615;

    // 0x140fd54aa: add rax, r9
    rax = v7623;

    // 0x140fd54b7: add rcx, rax
    rcx = t157;

    // 0x140fd54ba: add rcx, qword ptr [rbp - 0x20]
    rcx = t158;

    // 0x140fd54be: mov r12, r11
    r12 = v6955;

    // 0x140fd54c8: pop rbp
    rbp = v2057;

    // 0x140435338: mov rsp, r12
    rsp = v7657;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6826;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7101;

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
    r9 = v7165;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7276;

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
    rdx = v7338;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140435348: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x1403c6869: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141786407: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141786418: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd4571: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd45cb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe25792b6bf4b04da;

    // 0x140fd45d2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140fd45e2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3fea38991d8bc;

    // 0x140fd45e9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x140fd45f7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3fea38991d8bb;

    // 0x140fd45fd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x77;
    *(uint8_t*)0x7fff001fedbe = 0x62;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0x85;
    *(uint8_t*)0x7fff001fedbb = 0x7b;
    *(uint8_t*)0x7fff001fedba = 0xbd;
    *(uint8_t*)0x7fff001fedb9 = 0xcd;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x140fd4604: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fd46b6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3039;

    // 0x140fd46dc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x140fd472b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x451783f982b879a0;

    // 0x140fd473b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3283;

    // 0x140fd4758: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3307;

    // 0x140fd4763: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x15;
    *(uint8_t*)0x7fff001fed9e = 0xde;
    *(uint8_t*)0x7fff001fed9d = 0xfd;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v3326;

    // 0x140fd476f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t243;
    *(uint8_t*)0x7fff001fedb6 = t244;
    *(uint8_t*)0x7fff001fedb5 = t245;
    *(uint8_t*)0x7fff001fedb4 = t246;
    *(uint8_t*)0x7fff001fedb3 = t247;
    *(uint8_t*)0x7fff001fedb2 = t248;
    *(uint8_t*)0x7fff001fedb1 = t249;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x140fd4778: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t250;
    *(uint8_t*)0x7fff001fed76 = t251;
    *(uint8_t*)0x7fff001fed75 = t252;
    *(uint8_t*)0x7fff001fed74 = t253;
    *(uint8_t*)0x7fff001fed73 = t254;
    *(uint8_t*)0x7fff001fed72 = t255;
    *(uint8_t*)0x7fff001fed71 = t256;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x140fd4784: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3365;

    // 0x140fd4790: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t257;
    *(uint8_t*)0x7fff001fee06 = t258;
    *(uint8_t*)0x7fff001fee05 = t259;
    *(uint8_t*)0x7fff001fee04 = t260;
    *(uint8_t*)0x7fff001fee03 = t261;
    *(uint8_t*)0x7fff001fee02 = t262;
    *(uint8_t*)0x7fff001fee01 = t263;
    *(uint64_t*)0x7fff001fee00 = v3378;

    // 0x140fd479c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t264;
    *(uint8_t*)0x7fff001fedf6 = t265;
    *(uint8_t*)0x7fff001fedf5 = t266;
    *(uint8_t*)0x7fff001fedf4 = t267;
    *(uint8_t*)0x7fff001fedf3 = t268;
    *(uint8_t*)0x7fff001fedf2 = t269;
    *(uint8_t*)0x7fff001fedf1 = t270;
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x140fd47a8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x140fd47b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t278;
    *(uint8_t*)0x7fff001fedc6 = t279;
    *(uint8_t*)0x7fff001fedc5 = t280;
    *(uint8_t*)0x7fff001fedc4 = t281;
    *(uint8_t*)0x7fff001fedc3 = t282;
    *(uint8_t*)0x7fff001fedc2 = t283;
    *(uint8_t*)0x7fff001fedc1 = t284;
    *(uint64_t*)0x7fff001fedc0 = v3417;

    // 0x140fd47c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t285;
    *(uint8_t*)0x7fff001fed6e = t286;
    *(uint8_t*)0x7fff001fed6d = t287;
    *(uint8_t*)0x7fff001fed6c = t288;
    *(uint8_t*)0x7fff001fed6b = t289;
    *(uint8_t*)0x7fff001fed6a = t290;
    *(uint8_t*)0x7fff001fed69 = t291;
    *(uint64_t*)0x7fff001fed68 = v3430;

    // 0x140fd47d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t292;
    *(uint8_t*)0x7fff001fedee = t293;
    *(uint8_t*)0x7fff001feded = t294;
    *(uint8_t*)0x7fff001fedec = t295;
    *(uint8_t*)0x7fff001fedeb = t296;
    *(uint8_t*)0x7fff001fedea = t297;
    *(uint8_t*)0x7fff001fede9 = t298;
    *(uint64_t*)0x7fff001fede8 = v3443;

    // 0x140fd47de: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t299;
    *(uint8_t*)0x7fff001fed5e = t300;
    *(uint8_t*)0x7fff001fed5d = t301;
    *(uint8_t*)0x7fff001fed5c = t302;
    *(uint8_t*)0x7fff001fed5b = t303;
    *(uint8_t*)0x7fff001fed5a = t304;
    *(uint8_t*)0x7fff001fed59 = t305;
    *(uint64_t*)0x7fff001fed58 = v3456;

    // 0x140fd47ef: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3016;

    // 0x140fd4821: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3525;

    // 0x140fd484c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x140fd48b2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3711;

    // 0x140fd48c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0208ffd4076bb50;

    // 0x140fd48cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3747;

    // 0x140fd4908: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140fd493c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3873;

    // 0x140fd494d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3906;

    // 0x140fd49a3: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd49ac: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a09: cmp qword ptr [rbp - 0x60], r13
    *(bytes<0>*)<sym> = v3873;

    // 0x140fd4a11: cmp rsi, r13
    *(bytes<0>*)<sym> = v3930;

    // 0x140fd4a20: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a34: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a5b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b3d: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4446;

    // 0x140fd4b44: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4501;

    // 0x140fd4b64: cmp rdx, r10
    *(bytes<0>*)<sym> = t306;

    // 0x140fd4b67: adc r9d, r11d
    *(bytes<0>*)<sym> = t307;

    // 0x140fd4b70: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b88: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = t308;
    *(uint8_t*)0x7fff001ff026 = t309;
    *(uint8_t*)0x7fff001ff025 = t310;
    *(uint8_t*)0x7fff001ff024 = t311;
    *(uint8_t*)0x7fff001ff023 = t312;
    *(uint8_t*)0x7fff001ff022 = t313;
    *(uint8_t*)0x7fff001ff021 = t314;
    *(uint64_t*)0x7fff001ff020 = v4759;

    // 0x140fd4bbe: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t315;
    *(uint8_t*)0x7fff001fedc6 = t316;
    *(uint8_t*)0x7fff001fedc5 = t317;
    *(uint8_t*)0x7fff001fedc4 = t318;
    *(uint8_t*)0x7fff001fedc3 = t319;
    *(uint8_t*)0x7fff001fedc2 = t320;
    *(uint8_t*)0x7fff001fedc1 = t321;
    *(uint64_t*)0x7fff001fedc0 = v4833;

    // 0x140fd4c28: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4c30: cmp rdx, r10
    *(bytes<0>*)<sym> = v4958;

    // 0x140fd4c48: mov byte ptr [rdx + rsi], r8b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x140fd4c5b: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x80;
    *(uint8_t*)0x7fff001fedd6 = 0x1d;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0x40;
    *(uint8_t*)0x7fff001fedd3 = 0xc4;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0xb1;
    *(uint64_t*)0x7fff001fedd0 = v4410;

    // 0x140fd4c62: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xe6;
    *(uint8_t*)0x7fff001fedce = 0x3d;
    *(uint8_t*)0x7fff001fedcd = 0xe5;
    *(uint8_t*)0x7fff001fedcc = 0x11;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0x7f;
    *(uint8_t*)0x7fff001fedc9 = 0xa9;
    *(uint64_t*)0x7fff001fedc8 = v5077;

    // 0x140fd4c74: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x80;
    *(uint8_t*)0x7fff001fedde = 0x1d;
    *(uint8_t*)0x7fff001feddd = 0xd0;
    *(uint8_t*)0x7fff001feddc = 0x40;
    *(uint8_t*)0x7fff001feddb = 0xc4;
    *(uint8_t*)0x7fff001fedda = 0x71;
    *(uint8_t*)0x7fff001fedd9 = 0xb1;
    *(uint64_t*)0x7fff001fedd8 = v5116;

    // 0x140fd4cd7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x31;
    *(uint8_t*)0x7fff001fede6 = 0x96;
    *(uint8_t*)0x7fff001fede5 = 0x15;
    *(uint8_t*)0x7fff001fede4 = 0xce;
    *(uint8_t*)0x7fff001fede3 = 0xe7;
    *(uint8_t*)0x7fff001fede2 = 0x90;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v5230;

    // 0x140fd4dd0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5508;

    // 0x140fd4e0a: and ebx, r14d
    *(bytes<0>*)<sym> = t322;

    // 0x140fd4e0d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t323;
    *(uint8_t*)0x7fff001fee1e = t324;
    *(uint8_t*)0x7fff001fee1d = t325;
    *(uint8_t*)0x7fff001fee1c = t326;
    *(uint8_t*)0x7fff001fee1b = t327;
    *(uint8_t*)0x7fff001fee1a = t328;
    *(uint8_t*)0x7fff001fee19 = t329;
    *(uint64_t*)0x7fff001fee18 = v5584;

    // 0x140fd4f37: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5942;

    // 0x140fd4f76: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6017;

    // 0x140fd50aa: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6379;

    // 0x140fd5128: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t330;
    *(uint8_t*)0x7fff001fee16 = t331;
    *(uint8_t*)0x7fff001fee15 = t332;
    *(uint8_t*)0x7fff001fee14 = t333;
    *(uint8_t*)0x7fff001fee13 = t334;
    *(uint8_t*)0x7fff001fee12 = t335;
    *(uint8_t*)0x7fff001fee11 = t336;
    *(uint64_t*)0x7fff001fee10 = v6544;

    // 0x140fd518c: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6407;

    // 0x140fd519a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6697;

    // 0x140fd51a8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t337;
    *(uint8_t*)0x7fff001fedb6 = t338;
    *(uint8_t*)0x7fff001fedb5 = t339;
    *(uint8_t*)0x7fff001fedb4 = t340;
    *(uint8_t*)0x7fff001fedb3 = t341;
    *(uint8_t*)0x7fff001fedb2 = t342;
    *(uint8_t*)0x7fff001fedb1 = t343;
    *(uint64_t*)0x7fff001fedb0 = v6727;

    // 0x140fd5223: cmp rdi, r14
    *(bytes<0>*)<sym> = 0xffffffff00000010;

    // 0x140fd523c: mov qword ptr [rdi + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v6899;

    // 0x140fd5253: cmp rdx, rax
    *(bytes<0>*)<sym> = v6923;

    // 0x140fd5256: adc r12d, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x140fd5259: cmp r14, rcx
    *(bytes<0>*)<sym> = v6847;

    // 0x140fd5267: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t345;
    *(uint8_t*)0x7fff001fee46 = t346;
    *(uint8_t*)0x7fff001fee45 = t347;
    *(uint8_t*)0x7fff001fee44 = t348;
    *(uint8_t*)0x7fff001fee43 = t349;
    *(uint8_t*)0x7fff001fee42 = t350;
    *(uint8_t*)0x7fff001fee41 = t351;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x140fd526e: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
    *(uint64_t*)0x7fff001fee48 = v6970;

    // 0x140fd5272: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
    *(uint64_t*)0x7fff001fee70 = v6826;

    // 0x140fd52e3: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t366;
    *(uint8_t*)0x7fff001fee8e = t367;
    *(uint8_t*)0x7fff001fee8d = t368;
    *(uint8_t*)0x7fff001fee8c = t369;
    *(uint8_t*)0x7fff001fee8b = t370;
    *(uint8_t*)0x7fff001fee8a = t371;
    *(uint8_t*)0x7fff001fee89 = t372;
    *(uint64_t*)0x7fff001fee88 = v7101;

    // 0x140fd5323: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v7165;

    // 0x140fd536e: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t380;
    *(uint8_t*)0x7fff001fef36 = t381;
    *(uint8_t*)0x7fff001fef35 = t382;
    *(uint8_t*)0x7fff001fef34 = t383;
    *(uint8_t*)0x7fff001fef33 = t384;
    *(uint8_t*)0x7fff001fef32 = t385;
    *(uint8_t*)0x7fff001fef31 = t386;
    *(uint64_t*)0x7fff001fef30 = v7276;

    // 0x140fd53ad: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v7338;

    // 0x140fd53f7: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x27;
    *(uint8_t*)0x7fff001fefde = 0x90;
    *(uint8_t*)0x7fff001fefdd = 0x44;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0xd7;
    *(uint8_t*)0x7fff001fefda = 0x65;
    *(uint8_t*)0x7fff001fefd9 = 0x74;
    *(uint64_t*)0x7fff001fefd8 = v7421;

    // 0x140fd540b: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0x17;
    *(uint8_t*)0x7fff001fefe5 = 0xca;
    *(uint8_t*)0x7fff001fefe4 = 0x5c;
    *(uint8_t*)0x7fff001fefe3 = 0x5e;
    *(uint8_t*)0x7fff001fefe2 = 0x33;
    *(uint8_t*)0x7fff001fefe1 = 0x5b;
    *(uint64_t*)0x7fff001fefe0 = v7442;

    // 0x14043533b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x140435340;

    // 0x140435348: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x14043534c;

    // 0x801dd040c471b131: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t394;
    *(uint8_t*)0x801dd040c471b131 = t394;

    // 0x801dd040c471b133: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t395;
    *(uint8_t*)0x801dd040c471b131 = t395;

    // 0x801dd040c471b135: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t396;
    *(uint8_t*)0x801dd040c471b131 = t396;

    // 0x801dd040c471b137: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t397;
    *(uint8_t*)0x801dd040c471b131 = t397;

    // 0x801dd040c471b139: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t398;
    *(uint8_t*)0x801dd040c471b131 = t398;

    // 0x801dd040c471b13b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t399;
    *(uint8_t*)0x801dd040c471b131 = t399;

    // 0x801dd040c471b13d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t400;
    *(uint8_t*)0x801dd040c471b131 = t400;

    // 0x801dd040c471b13f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t401;
    *(uint8_t*)0x801dd040c471b131 = t401;

    // 0x801dd040c471b141: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t402;
    *(uint8_t*)0x801dd040c471b131 = t402;

    // 0x801dd040c471b143: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t403;
    *(uint8_t*)0x801dd040c471b131 = t403;

    // 0x801dd040c471b145: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t404;
    *(uint8_t*)0x801dd040c471b131 = t404;

    // 0x801dd040c471b147: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t405;
    *(uint8_t*)0x801dd040c471b131 = t405;

    // 0x801dd040c471b149: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t406;
    *(uint8_t*)0x801dd040c471b131 = t406;

    // 0x801dd040c471b14b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t407;
    *(uint8_t*)0x801dd040c471b131 = t407;

    // 0x801dd040c471b14d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t408;
    *(uint8_t*)0x801dd040c471b131 = t408;

    // 0x801dd040c471b14f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t409;
    *(uint8_t*)0x801dd040c471b131 = t409;

    // 0x801dd040c471b151: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t410;
    *(uint8_t*)0x801dd040c471b131 = t410;

    // 0x801dd040c471b153: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t411;
    *(uint8_t*)0x801dd040c471b131 = t411;

    // 0x801dd040c471b155: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t412;
    *(uint8_t*)0x801dd040c471b131 = t412;

    // 0x801dd040c471b157: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t413;
    *(uint8_t*)0x801dd040c471b131 = t413;

    // 0x801dd040c471b159: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t414;
    *(uint8_t*)0x801dd040c471b131 = t414;

    // 0x801dd040c471b15b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t415;
    *(uint8_t*)0x801dd040c471b131 = t415;

    // 0x801dd040c471b15d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t416;
    *(uint8_t*)0x801dd040c471b131 = t416;

    // 0x801dd040c471b15f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t417;
    *(uint8_t*)0x801dd040c471b131 = t417;

    // 0x801dd040c471b161: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t418;
    *(uint8_t*)0x801dd040c471b131 = t418;

    // 0x801dd040c471b163: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t419;
    *(uint8_t*)0x801dd040c471b131 = t419;

    // 0x801dd040c471b165: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t420;
    *(uint8_t*)0x801dd040c471b131 = t420;

    // 0x801dd040c471b167: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t421;
    *(uint8_t*)0x801dd040c471b131 = t421;

    // 0x801dd040c471b169: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t422;
    *(uint8_t*)0x801dd040c471b131 = t422;

    // 0x801dd040c471b16b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t423;
    *(uint8_t*)0x801dd040c471b131 = t423;

    // 0x801dd040c471b16d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t424;
    *(uint8_t*)0x801dd040c471b131 = t424;

    // 0x801dd040c471b16f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t425;
    *(uint8_t*)0x801dd040c471b131 = t425;

    // 0x801dd040c471b171: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t426;
    *(uint8_t*)0x801dd040c471b131 = t426;

    // 0x801dd040c471b173: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t427;
    *(uint8_t*)0x801dd040c471b131 = t427;

    // 0x801dd040c471b175: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t428;
    *(uint8_t*)0x801dd040c471b131 = t428;

    // 0x801dd040c471b177: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t429;
    *(uint8_t*)0x801dd040c471b131 = t429;

    // 0x801dd040c471b179: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t430;
    *(uint8_t*)0x801dd040c471b131 = t430;

    // 0x801dd040c471b17b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t431;
    *(uint8_t*)0x801dd040c471b131 = t431;

    // 0x801dd040c471b17d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t432;
    *(uint8_t*)0x801dd040c471b131 = t432;

    // 0x801dd040c471b17f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t433;
    *(uint8_t*)0x801dd040c471b131 = t433;

    // 0x801dd040c471b181: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t434;
    *(uint8_t*)0x801dd040c471b131 = t434;

    // 0x801dd040c471b183: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t435;
    *(uint8_t*)0x801dd040c471b131 = t435;

    // 0x801dd040c471b185: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t436;
    *(uint8_t*)0x801dd040c471b131 = t436;
```
