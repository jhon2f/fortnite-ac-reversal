# Devirtualized pseudocode — chain driver_1403b29a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b29a9` |
| seed | `0x2d309bf458dce86b` |
| insns_emulated | `3471` |
| expected_insns | `990` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 955 |
| raw mem_writes | 6098 |
| stmts after lifting | 2373 |
| constant-only writes before fold | 1267 |
| constant-only writes after fold  | 1267 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258b0
```

## CSE common sub-expressions

```
    t1 = (v4464 * v4233)
    t2 = (v4477 ^ v4475)
    t3 = (v4479 * v4475)
    t4 = (v4490 >> 0x3c)
    t5 = (v4499 >> 0x20)
    t6 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
    t7 = (v4508 ^ v4486)
    t8 = (v4519 * v4475)
    t9 = (v4532 ^ v4530)
   t10 = (v4534 * v4530)
   t11 = (v4545 >> 0x3c)
   t12 = (v4554 >> 0x20)
   t13 = (v4556 >> (zext<64>(extract<7:0>(v4547)) & 0x3f))
   t14 = (v4563 ^ v4541)
   t15 = (v4570 * v4530)
   t16 = (v4526 ^ v4577)
   t17 = (v4588 ^ v4581)
   t18 = (v4612 ^ v4610)
   t19 = (v4614 * v4610)
   t20 = (v4625 >> 0x3c)
   t21 = (v4634 >> 0x20)
   t22 = (v4636 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t23 = (v4643 ^ v4621)
   t24 = (v4650 * v4610)
   t25 = (v4657 ^ v4577)
   t26 = (v4670 ^ v4668)
   t27 = (v4672 * v4668)
   t28 = (v4683 >> 0x3c)
   t29 = (v4692 >> 0x20)
   t30 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t31 = (v4708 ^ v4661)
   t32 = (v4701 ^ v4679)
   t33 = (v4730 * v4668)
   t34 = (v4737 ^ v4577)
   t35 = (v4748 ^ v4741)
   t36 = (v4808 | v4597)
   t37 = (v4810 | v4757)
   t38 = concat(0x0, ((v4829 == 1) ? 0x1 : 0x0))
   t39 = (v4471 ^ v4835)
   t40 = (v4837 * v4835)
   t41 = (v4848 >> 0x3c)
   t42 = (v4857 >> 0x20)
   t43 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t44 = zext<?>(v4890)
   t45 = (v4866 ^ v4844)
   t46 = (v4909 * v4835)
   t47 = (v4916 ^ v4577)
   t48 = (v4946 - v4938)
   t49 = (v4956 + v4948)
   t50 = (v4958 * v4891)
   t51 = (v4966 + v4938)
   t52 = (v5176 - v4970)
   t53 = (v5431 - v4970)
   t54 = (v5433 - v5199)
   t55 = (v5449 + v5441)
   t56 = (v5463 ^ v5459)
   t57 = (v5465 * v5459)
   t58 = (v5476 >> 0x3c)
   t59 = (v5485 >> 0x20)
   t60 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t61 = (v5494 ^ v5472)
   t62 = (v5510 ^ v5508)
   t63 = (v5512 * v5508)
   t64 = (v5523 >> 0x3c)
   t65 = (v5532 >> 0x20)
   t66 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t67 = (v5501 * v5459)
   t68 = (v5541 ^ v5519)
   t69 = (v5552 * v5508)
   t70 = (v5548 ^ v5559)
   t71 = (v5572 ^ v5570)
   t72 = (v5574 * v5570)
   t73 = (v5585 >> 0x3c)
   t74 = (v5594 >> 0x20)
   t75 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t76 = (v5610 ^ v5563)
   t77 = (v5603 ^ v5581)
   t78 = (v5619 * v5570)
   t79 = (v5626 ^ v5559)
   t80 = (v5637 ^ v5630)
   t81 = (v5639 | v5612)
   t82 = (v5655 ^ v5653)
   t83 = (v5657 * v5653)
   t84 = (v5668 >> 0x3c)
   t85 = (v5677 >> 0x20)
   t86 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t87 = (v5686 ^ v5664)
   t88 = (v5693 * v5653)
   t89 = (v5700 ^ v5559)
   t90 = (v5711 ^ v5704)
   t91 = (v5750 + v4970)
   t92 = (v5760 - v5752)
   t93 = (v5713 | v5646)
   t94 = concat(0x0, ((v5792 == 1) ? 0x1 : 0x0))
   t95 = (v5807 ^ v5805)
   t96 = (v5811 * v5805)
   t97 = (v5822 >> 0x3c)
   t98 = (v5831 >> 0x20)
   t99 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t100 = (v5840 ^ v5818)
  t101 = (v5847 * v5805)
  t102 = (v5854 ^ v5559)
  t103 = (v5865 - v4970)
  t104 = (v5867 - v5199)
  t105 = (v5899 + v5891)
  t106 = (v5752 + v4207)
  t107 = (v5917 + v5929)
  t108 = (v6124 | v4776)
  t109 = (v6133 * v6148)
  t110 = (v6154 * v6150)
  t111 = (v6160 * v6150)
  t112 = (v6185 - v6148)
  t113 = (v6156 + v6148)
  t114 = (v6177 ^ v4311)
  t115 = (v6210 * v6203)
  t116 = (v6203 + v6187)
  t117 = (v6212 + v6187)
  t118 = (v6187 + v6232)
  t119 = (v6162 - v6242)
  t120 = (v6216 - v6242)
  t121 = (v6224 - v6242)
  t122 = (v6270 + v6242)
  t123 = zext<?>(v6353)
  t124 = zext<?>(v6365)
  t125 = -(v6351)
  t126 = (v6380 * v6135)
  t127 = zext<?>(v6394)
  t128 = zext<?>(v6399)
  t129 = zext<?>(v6407)
  t130 = (v6431 >> 0x1d)
  t131 = zext<?>(v6440)
  t132 = zext<?>(v6443)
  t133 = zext<?>(v6451)
  t134 = zext<?>(v6454)
  t135 = concat(0x0, (((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6506)
  t137 = zext<?>(v6522)
  t138 = zext<?>(v6531)
  t139 = (v6523 << 0x1d)
  t140 = (v6388 + v6351)
  t141 = (v6397 >> 0x3a)
  t142 = concat(0x0, extract<7:0>(v6562))
  t143 = concat(extract<63:8>(v6444), 0x0)
  t144 = concat(extract<63:8>(v6532), (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6629)
  t146 = zext<?>(v6638)
  t147 = concat(extract<63:8>(v6639), ((v6652 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)) | (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)) | (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6562)))
  t151 = concat(0x0, (extract<7:0>(v6562) - ((((((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)) | (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6562))))
  t152 = (v6702 & v6546)
  t153 = zext<?>(v6712)
  t154 = (v6713 << 0x3a)
  t155 = (v6704 | v6715)
  t156 = (v6729 - v6560)
  t157 = (v6560 + v6741)
  t158 = (v6741 + v6388)
  t159 = -(v6753)
  t160 = (v6794 | v4710)
  t161 = (v6805 - v6803)
  t162 = concat(extract<63:8>(v6507), 0x0)
  t163 = (v6796 | v4590)
  t164 = concat(extract<63:8>(v6835), ((v6840 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v6835), (((v6840 == 0) ? 0x1 : 0x0) & 0x18))
  t166 = zext<?>(v6870)
  t167 = (v6862 | v6871)
  t168 = (v6887 * v6880)
  t169 = (v6889 + v6803)
  t170 = (v6817 | v6871)
  t171 = (v6928 * v6930)
  t172 = (v6936 * v6932)
  t173 = (v6938 + v2841)
  t174 = (v6932 * v6956)
  t175 = (v6958 + v6952)
  t176 = (v7000 - v6722)
  t177 = (v7080 - v7082)
  t178 = (v7101 | v4891)
  t179 = (v7115 * v7084)
  t180 = (v7122 + v7082)
  t181 = (v7136 - v7138)
  t182 = (v7140 * v6880)
  t183 = (v7148 + v7138)
  t184 = (v7160 - v7162)
  t185 = (v7164 * v6880)
  t186 = (v7172 + v7162)
  t187 = -(v7190)
  t188 = concat(extract<63:8>(v6974), 0x1)
  t189 = (v7367 + v7190)
  t190 = (v5858 + v7390)
  t191 = (v7478 - v7471)
  t192 = (v7496 + v7488)
  t193 = (v7539 + v4920)
  t194 = (v7541 * v4891)
  t195 = (v7567 + v7549)
  t196 = (v7594 * v7596)
  t197 = (v7604 * v7596)
  t198 = (v7616 + v7612)
  t199 = (v7612 - v7626)
  t200 = (v7638 + v7630)
  t201 = (v7660 + v7652)
  t202 = (v7674 + v7682)
  t203 = (v7684 + 0x59117)
  t204 = (v7598 + v7553)
  t205 = (v7704 + v7626)
  t206 = (v7744 + v7736)
  t207 = (v7746 + v5939)
  t208 = (v7928 * v7926)
  t209 = (v7934 >> 0x20)
  t210 = (v7943 >> 0x3c)
  t211 = (v7936 >> (zext<64>(extract<7:0>(v7945)) & 0x3f))
  t212 = (v7952 ^ v7930)
  t213 = (v7961 * v7926)
  t214 = (v7968 ^ v7922)
  t215 = (v7993 * v7972)
  t216 = -(v7995)
  t217 = (v8011 * v7972)
  t218 = (v8017 ^ v7922)
  t219 = (v8019 ^ v8013)
  t220 = (v8033 * v7972)
  t221 = (v8039 - v8035)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v4220)
  t307 = extract<55:48>(v4220)
  t308 = extract<47:40>(v4220)
  t309 = extract<39:32>(v4220)
  t310 = extract<31:24>(v4220)
  t311 = extract<23:16>(v4220)
  t312 = extract<15:8>(v4220)
  t313 = extract<63:56>(v4233)
  t314 = extract<55:48>(v4233)
  t315 = extract<47:40>(v4233)
  t316 = extract<39:32>(v4233)
  t317 = extract<31:24>(v4233)
  t318 = extract<23:16>(v4233)
  t319 = extract<15:8>(v4233)
  t320 = extract<63:56>(v4246)
  t321 = extract<55:48>(v4246)
  t322 = extract<47:40>(v4246)
  t323 = extract<39:32>(v4246)
  t324 = extract<31:24>(v4246)
  t325 = extract<23:16>(v4246)
  t326 = extract<15:8>(v4246)
  t327 = extract<63:56>(v4259)
  t328 = extract<55:48>(v4259)
  t329 = extract<47:40>(v4259)
  t330 = extract<39:32>(v4259)
  t331 = extract<31:24>(v4259)
  t332 = extract<23:16>(v4259)
  t333 = extract<15:8>(v4259)
  t334 = extract<63:56>(v4272)
  t335 = extract<55:48>(v4272)
  t336 = extract<47:40>(v4272)
  t337 = extract<39:32>(v4272)
  t338 = extract<31:24>(v4272)
  t339 = extract<23:16>(v4272)
  t340 = extract<15:8>(v4272)
  t341 = extract<63:56>(v4285)
  t342 = extract<55:48>(v4285)
  t343 = extract<47:40>(v4285)
  t344 = extract<39:32>(v4285)
  t345 = extract<31:24>(v4285)
  t346 = extract<23:16>(v4285)
  t347 = extract<15:8>(v4285)
  t348 = extract<63:56>(v4298)
  t349 = extract<55:48>(v4298)
  t350 = extract<47:40>(v4298)
  t351 = extract<39:32>(v4298)
  t352 = extract<31:24>(v4298)
  t353 = extract<23:16>(v4298)
  t354 = extract<15:8>(v4298)
  t355 = extract<63:56>(v4311)
  t356 = extract<55:48>(v4311)
  t357 = extract<47:40>(v4311)
  t358 = extract<39:32>(v4311)
  t359 = extract<31:24>(v4311)
  t360 = extract<23:16>(v4311)
  t361 = extract<15:8>(v4311)
  t362 = extract<63:56>(v4324)
  t363 = extract<55:48>(v4324)
  t364 = extract<47:40>(v4324)
  t365 = extract<39:32>(v4324)
  t366 = extract<31:24>(v4324)
  t367 = extract<23:16>(v4324)
  t368 = extract<15:8>(v4324)
  t369 = extract<63:56>(v4590)
  t370 = extract<55:48>(v4590)
  t371 = extract<47:40>(v4590)
  t372 = extract<39:32>(v4590)
  t373 = extract<31:24>(v4590)
  t374 = extract<23:16>(v4590)
  t375 = extract<15:8>(v4590)
  t376 = extract<63:56>(v4710)
  t377 = extract<55:48>(v4710)
  t378 = extract<47:40>(v4710)
  t379 = extract<39:32>(v4710)
  t380 = extract<31:24>(v4710)
  t381 = extract<23:16>(v4710)
  t382 = extract<15:8>(v4710)
  t383 = extract<63:56>(v4750)
  t384 = extract<55:48>(v4750)
  t385 = extract<47:40>(v4750)
  t386 = extract<39:32>(v4750)
  t387 = extract<31:24>(v4750)
  t388 = extract<23:16>(v4750)
  t389 = extract<15:8>(v4750)
  t390 = (extract<31:0>(v4833) & 0x1)
  t391 = extract<63:56>(v4891)
  t392 = extract<55:48>(v4891)
  t393 = extract<47:40>(v4891)
  t394 = extract<39:32>(v4891)
  t395 = extract<31:24>(v4890)
  t396 = extract<23:16>(v4890)
  t397 = extract<15:8>(v4890)
  t398 = extract<63:56>(v4920)
  t399 = extract<55:48>(v4920)
  t400 = extract<47:40>(v4920)
  t401 = extract<39:32>(v4920)
  t402 = extract<31:24>(v4920)
  t403 = extract<23:16>(v4920)
  t404 = extract<15:8>(v4920)
  t405 = extract<63:56>(v5939)
  t406 = extract<55:48>(v5939)
  t407 = extract<47:40>(v5939)
  t408 = extract<39:32>(v5939)
  t409 = extract<31:24>(v5939)
  t410 = extract<23:16>(v5939)
  t411 = extract<15:8>(v5939)
  t412 = extract<63:56>(v6126)
  t413 = extract<55:48>(v6126)
  t414 = extract<47:40>(v6126)
  t415 = extract<39:32>(v6126)
  t416 = extract<31:24>(v6126)
  t417 = extract<23:16>(v6126)
  t418 = extract<15:8>(v6126)
  t419 = extract<63:56>(v6332)
  t420 = extract<55:48>(v6332)
  t421 = extract<47:40>(v6332)
  t422 = extract<39:32>(v6332)
  t423 = extract<31:24>(v6332)
  t424 = extract<23:16>(v6332)
  t425 = extract<15:8>(v6332)
  t426 = extract<31:0>(v6351)
  t427 = (v6394 & 0x1fffffff)
  t428 = (v6365 & 0x1fffffff)
  t429 = extract<31:0>(v6433)
  t430 = (v6440 & 0x1fffffff)
  t431 = -(v6407)
  t432 = (v6451 & 0x1fffffff)
  t433 = -(extract<31:0>(v6494))
  t434 = (0x1fffffff & v6522)
  t435 = (v6531 - v6506)
  t436 = (v6454 + extract<31:0>(v6494))
  t437 = -(v6629)
  t438 = (v6638 & 0x1fffffff)
  t439 = (extract<7:0>(v6562) - ((((((~(v6488) & ~(v6492)) == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)) | (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6562)))
  t440 = zext<?>(v6711)
  t441 = (((v6840 == 0) ? 0x1 : 0x0) & 0x18)
  t442 = zext<?>(v6869)
  t443 = extract<63:56>(v6893)
  t444 = extract<55:48>(v6893)
  t445 = extract<47:40>(v6893)
  t446 = extract<39:32>(v6893)
  t447 = extract<31:24>(v6893)
  t448 = extract<23:16>(v6893)
  t449 = extract<15:8>(v6893)
  t450 = extract<63:56>(v7211)
  t451 = extract<55:48>(v7211)
  t452 = extract<47:40>(v7211)
  t453 = extract<39:32>(v7211)
  t454 = extract<31:24>(v7211)
  t455 = extract<23:16>(v7211)
  t456 = extract<15:8>(v7211)
  t457 = extract<63:56>(v7237)
  t458 = extract<55:48>(v7237)
  t459 = extract<47:40>(v7237)
  t460 = extract<39:32>(v7237)
  t461 = extract<31:24>(v7237)
  t462 = extract<23:16>(v7237)
  t463 = extract<15:8>(v7237)
  t464 = extract<63:56>(v6786)
  t465 = extract<55:48>(v6786)
  t466 = extract<47:40>(v6786)
  t467 = extract<39:32>(v6786)
  t468 = extract<31:24>(v6786)
  t469 = extract<23:16>(v6786)
  t470 = extract<15:8>(v6786)
  t471 = extract<63:56>(v7261)
  t472 = extract<55:48>(v7261)
  t473 = extract<47:40>(v7261)
  t474 = extract<39:32>(v7261)
  t475 = extract<31:24>(v7261)
  t476 = extract<23:16>(v7261)
  t477 = extract<15:8>(v7261)
  t478 = extract<63:56>(v6974)
  t479 = extract<55:48>(v6974)
  t480 = extract<47:40>(v6974)
  t481 = extract<39:32>(v6974)
  t482 = extract<31:24>(v6974)
  t483 = extract<23:16>(v6974)
  t484 = extract<15:8>(v6974)
  t485 = extract<63:56>(v7014)
  t486 = extract<55:48>(v7014)
  t487 = extract<47:40>(v7014)
  t488 = extract<39:32>(v7014)
  t489 = extract<31:24>(v7014)
  t490 = extract<23:16>(v7014)
  t491 = extract<15:8>(v7014)
  t492 = extract<63:56>(v7134)
  t493 = extract<55:48>(v7134)
  t494 = extract<47:40>(v7134)
  t495 = extract<39:32>(v7134)
  t496 = extract<31:24>(v7134)
  t497 = extract<23:16>(v7134)
  t498 = extract<15:8>(v7134)
  t499 = extract<63:56>(v7152)
  t500 = extract<55:48>(v7152)
  t501 = extract<47:40>(v7152)
  t502 = extract<39:32>(v7152)
  t503 = extract<31:24>(v7152)
  t504 = extract<23:16>(v7152)
  t505 = extract<15:8>(v7152)
  t506 = extract<63:56>(v7184)
  t507 = extract<55:48>(v7184)
  t508 = extract<47:40>(v7184)
  t509 = extract<39:32>(v7184)
  t510 = extract<31:24>(v7184)
  t511 = extract<23:16>(v7184)
  t512 = extract<15:8>(v7184)
  t513 = extract<63:56>(v7371)
  t514 = extract<55:48>(v7371)
  t515 = extract<47:40>(v7371)
  t516 = extract<39:32>(v7371)
  t517 = extract<31:24>(v7371)
  t518 = extract<23:16>(v7371)
  t519 = extract<15:8>(v7371)
  t520 = extract<63:56>(v7575)
  t521 = extract<55:48>(v7575)
  t522 = extract<47:40>(v7575)
  t523 = extract<39:32>(v7575)
  t524 = extract<31:24>(v7575)
  t525 = extract<23:16>(v7575)
  t526 = extract<15:8>(v7575)
  t527 = extract<63:56>(v7800)
  t528 = extract<55:48>(v7800)
  t529 = extract<47:40>(v7800)
  t530 = extract<39:32>(v7800)
  t531 = extract<31:24>(v7800)
  t532 = extract<23:16>(v7800)
  t533 = extract<15:8>(v7800)
  t534 = extract<63:56>(v7808)
  t535 = extract<55:48>(v7808)
  t536 = extract<47:40>(v7808)
  t537 = extract<39:32>(v7808)
  t538 = extract<31:24>(v7808)
  t539 = extract<23:16>(v7808)
  t540 = extract<15:8>(v7808)
  t541 = extract<63:56>(v7840)
  t542 = extract<55:48>(v7840)
  t543 = extract<47:40>(v7840)
  t544 = extract<39:32>(v7840)
  t545 = extract<31:24>(v7840)
  t546 = extract<23:16>(v7840)
  t547 = extract<15:8>(v7840)
  t548 = extract<63:56>(v7838)
  t549 = extract<55:48>(v7838)
  t550 = extract<47:40>(v7838)
  t551 = extract<39:32>(v7838)
  t552 = extract<31:24>(v7838)
  t553 = extract<23:16>(v7838)
  t554 = extract<15:8>(v7838)
  t555 = extract<7:0>(v7986)
  t556 = (0x2 * extract<7:0>(v7986))
  t557 = (0x3 * extract<7:0>(v7986))
  t558 = (0x4 * extract<7:0>(v7986))
  t559 = (0x5 * extract<7:0>(v7986))
  t560 = (0x6 * extract<7:0>(v7986))
  t561 = (0x7 * extract<7:0>(v7986))
  t562 = (0x8 * extract<7:0>(v7986))
  t563 = (0x9 * extract<7:0>(v7986))
  t564 = (0xa * extract<7:0>(v7986))
  t565 = (0xb * extract<7:0>(v7986))
  t566 = (0xc * extract<7:0>(v7986))
  t567 = (0xd * extract<7:0>(v7986))
  t568 = (0xe * extract<7:0>(v7986))
  t569 = (0xf * extract<7:0>(v7986))
  t570 = (0x10 * extract<7:0>(v7986))
  t571 = (0x11 * extract<7:0>(v7986))
  t572 = (0x12 * extract<7:0>(v7986))
  t573 = (0x13 * extract<7:0>(v7986))
  t574 = (0x14 * extract<7:0>(v7986))
  t575 = (0x15 * extract<7:0>(v7986))
  t576 = (0x16 * extract<7:0>(v7986))
  t577 = (0x17 * extract<7:0>(v7986))
  t578 = (0x18 * extract<7:0>(v7986))
  t579 = (0x19 * extract<7:0>(v7986))
  t580 = (0x1a * extract<7:0>(v7986))
  t581 = (0x1b * extract<7:0>(v7986))
  t582 = (0x1c * extract<7:0>(v7986))
  t583 = (0x1d * extract<7:0>(v7986))
  t584 = (0x1e * extract<7:0>(v7986))
  t585 = (0x1f * extract<7:0>(v7986))
  t586 = (0x20 * extract<7:0>(v7986))
  t587 = (0x21 * extract<7:0>(v7986))
  t588 = (0x22 * extract<7:0>(v7986))
  t589 = (0x23 * extract<7:0>(v7986))
  t590 = (0x24 * extract<7:0>(v7986))
  t591 = (0x25 * extract<7:0>(v7986))
  t592 = (0x26 * extract<7:0>(v7986))
  t593 = (0x27 * extract<7:0>(v7986))
  t594 = (0x28 * extract<7:0>(v7986))
  t595 = (0x29 * extract<7:0>(v7986))
  t596 = (0x2a * extract<7:0>(v7986))
  t597 = (0x2b * extract<7:0>(v7986))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007c0e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b446cd: mov rbp, rsp
    rbp = v2783;

    // 0x142b446d7: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142b44702: mov rax, rsi
    rax = v2822;

    // 0x142b4470c: mov rcx, rsi
    rcx = v2822;

    // 0x142b4470f: mov rdi, rsi
    rdi = v2822;

    // 0x142b44722: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x142b44731: mov r11, rsi
    r11 = v2884;

    // 0x142b4475f: mov r8, rsi
    r8 = v2935;

    // 0x142b447ae: mov r15, r8
    r15 = v2937;

    // 0x142b447b8: mov r14, rsi
    r14 = v3015;

    // 0x142b447bb: mov r8, rsi
    r8 = v3015;

    // 0x142b447c4: imul r14, rdx
    r14 = v3021;

    // 0x142b447ee: mov rsi, r8
    rsi = v3019;

    // 0x142b447f4: imul rsi, rdx
    rsi = v3100;

    // 0x142b44814: mov rsi, r8
    rsi = v3019;

    // 0x142b4481a: imul r8, rdx
    r8 = v3166;

    // 0x142b4483a: mov r8, rsi
    r8 = v3164;

    // 0x142b44840: imul r8, rdx
    r8 = v3232;

    // 0x142b4486f: imul r8, r10
    r8 = v3308;

    // 0x142b44873: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142b4487b: mov rax, rdx
    rax = v3331;

    // 0x142b448af: mov rsi, r15
    rsi = v3013;

    // 0x142b448b2: imul r11, r15
    r11 = v3392;

    // 0x142b44902: imul r8, r10
    r8 = v3508;

    // 0x142b4493d: mov r8, rdi
    r8 = v3498;

    // 0x142b44940: imul rbx, rsi
    rbx = v3547;

    // 0x142b44944: mov rdi, rsi
    rdi = v3400;

    // 0x142b44966: mov rax, qword ptr [rbp - 0xd0]
    rax = v2805;

    // 0x142b4496d: mov rsi, r8
    rsi = v3582;

    // 0x142b449a0: imul r8, rdi
    r8 = v3680;

    // 0x142b449bb: mov r10, rax
    r10 = v3738;

    // 0x142b449ff: mov rsi, rcx
    rsi = v3805;

    // 0x142b44a02: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x142b44a09: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x142b44a1a: mov r12, rax
    r12 = v3817;

    // 0x142b44a1d: xor r12, rbx
    r12 = v3819;

    // 0x142b44a24: mov rcx, r12
    rcx = v3830;

    // 0x142b44a2b: mov rdx, r12
    rdx = v3830;

    // 0x142b44a39: add rsi, r8
    rsi = v3813;

    // 0x142b44a51: mov rbx, rax
    rbx = v3817;

    // 0x142b44a54: mov rsi, rax
    rsi = v3817;

    // 0x142b44a57: xor rbx, r8
    rbx = v3893;

    // 0x142b44a5e: mov rcx, rbx
    rcx = v3906;

    // 0x142b44a65: mov r12, rbx
    r12 = v3906;

    // 0x142b44a83: xor rax, rdi
    rax = v3953;

    // 0x142b44a8a: mov rcx, rax
    rcx = v3962;

    // 0x142b44a91: mov rbx, rax
    rbx = v3962;

    // 0x142b44abc: mov rdi, rsi
    rdi = v3897;

    // 0x142b44ac6: xor rdi, rax
    rdi = v4019;

    // 0x142b44acd: mov rcx, rdi
    rcx = v4041;

    // 0x142b44ad4: mov r12, rdi
    r12 = v4041;

    // 0x142b44b06: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3630;

    // 0x142b44b2e: mov rdi, rsi
    rdi = v3897;

    // 0x142b44b31: xor rdi, rax
    rdi = v4165;

    // 0x142b44b38: mov rcx, rdi
    rcx = v4176;

    // 0x142b44b3f: mov rbx, rdi
    rbx = v4176;

    // 0x142b44b49: mov rcx, r9
    rcx = v3815;

    // 0x142b44b4c: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x142b44b56: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x142b44b5e: mov r9, qword ptr [r9 + 0x30]
    r9 = v2050;

    // 0x142b44b66: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x142b44b71: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x142b44b7c: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x142b44b8a: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x142b44b98: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x142b44ba6: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x142b44bb4: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x142b44bc2: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x142b44bd0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2985;

    // 0x142b44bd4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2884;

    // 0x142b44bdb: mov r10, qword ptr [rbp - 0x98]
    r10 = v3031;

    // 0x142b44bff: mov rax, qword ptr [rbp - 0x88]
    rax = v3080;

    // 0x142b44c06: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3108;

    // 0x142b44c0a: mov rax, qword ptr [rcx + rax]
    rax = v4350;

    // 0x142b44c15: mov rax, qword ptr [rbp - 0x78]
    rax = v3174;

    // 0x142b44c19: mov rax, qword ptr [rax + r13]
    rax = v4350;

    // 0x142b44c24: mov rax, qword ptr [rbp - 0x70]
    rax = v3240;

    // 0x142b44c28: mov rax, qword ptr [rax + r14]
    rax = v4350;

    // 0x142b44c33: mov rax, qword ptr [rbp - 0x68]
    rax = v3444;

    // 0x142b44c4f: imul rax, r9
    rax = t1;

    // 0x142b44c5d: mov r9, rax
    r9 = v4471;

    // 0x142b44c60: xor r9, rsi
    r9 = t2;

    // 0x142b44c63: imul r9, rsi
    r9 = t3;

    // 0x142b44c67: mov rcx, r9
    rcx = v4486;

    // 0x142b44c6a: shr rcx, 0x3c
    rcx = t4;

    // 0x142b44c6e: mov rdx, r9
    rdx = v4486;

    // 0x142b44c71: shr rdx, 0x20
    rdx = t5;

    // 0x142b44c75: shr rdx, cl
    rdx = t6;

    // 0x142b44c7c: xor rdx, r9
    rdx = t7;

    // 0x142b44c7f: imul rdx, rsi
    rdx = t8;

    // 0x142b44c8d: mov r9, rax
    r9 = v4471;

    // 0x142b44c90: xor r9, r8
    r9 = t9;

    // 0x142b44c93: imul r9, r8
    r9 = t10;

    // 0x142b44c97: mov rcx, r9
    rcx = v4541;

    // 0x142b44c9a: shr rcx, 0x3c
    rcx = t11;

    // 0x142b44c9e: mov rsi, r9
    rsi = v4541;

    // 0x142b44ca1: shr rsi, 0x20
    rsi = t12;

    // 0x142b44ca5: shr rsi, cl
    rsi = t13;

    // 0x142b44ca8: xor rsi, r9
    rsi = t14;

    // 0x142b44cab: imul rsi, r8
    rsi = t15;

    // 0x142b44caf: xor rdx, rsi
    rdx = t16;

    // 0x142b44cbc: xor rcx, rdx
    rcx = t17;

    // 0x142b44cbf: mov rbx, rcx
    rbx = v4590;

    // 0x142b44cd0: mov r9, rax
    r9 = v4471;

    // 0x142b44cd3: xor r9, r8
    r9 = t18;

    // 0x142b44cd6: imul r9, r8
    r9 = t19;

    // 0x142b44cda: mov rcx, r9
    rcx = v4621;

    // 0x142b44cdd: shr rcx, 0x3c
    rcx = t20;

    // 0x142b44ce1: mov rdx, r9
    rdx = v4621;

    // 0x142b44ce4: shr rdx, 0x20
    rdx = t21;

    // 0x142b44ce8: shr rdx, cl
    rdx = t22;

    // 0x142b44ceb: xor rdx, r9
    rdx = t23;

    // 0x142b44cee: imul rdx, r8
    rdx = t24;

    // 0x142b44cf2: xor rdx, rsi
    rdx = t25;

    // 0x142b44cff: mov r9, rax
    r9 = v4471;

    // 0x142b44d02: xor r9, r8
    r9 = t26;

    // 0x142b44d05: imul r9, r8
    r9 = t27;

    // 0x142b44d09: mov rcx, r9
    rcx = v4679;

    // 0x142b44d0c: shr rcx, 0x3c
    rcx = t28;

    // 0x142b44d10: mov r10, r9
    r10 = v4679;

    // 0x142b44d13: shr r10, 0x20
    r10 = t29;

    // 0x142b44d17: shr r10, cl
    r10 = t30;

    // 0x142b44d24: xor rcx, rdx
    rcx = t31;

    // 0x142b44d27: mov r14, rcx
    r14 = v4710;

    // 0x142b44d2e: xor r10, r9
    r10 = t32;

    // 0x142b44d31: imul r10, r8
    r10 = t33;

    // 0x142b44d35: xor r10, rsi
    r10 = t34;

    // 0x142b44d42: xor rcx, r10
    rcx = t35;

    // 0x142b44d45: mov r9, rcx
    r9 = v4750;

    // 0x142b44d4c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2875;

    // 0x142b44d56: mov r12, qword ptr [rbp - 0x90]
    r12 = v2956;

    // 0x142b44d6e: sub rdx, rdi
    rdx = v4794;

    // 0x142b44d71: imul rdx, rcx
    rdx = v4796;

    // 0x142b44d75: mov rcx, r14
    rcx = v4717;

    // 0x142b44d78: or rcx, rbx
    rcx = t36;

    // 0x142b44d7e: or rcx, r9
    rcx = t37;

    // 0x142b44d81: sete r8b
    r8 = t38;

    // 0x142b44d85: mov r9, r8
    r9 = v4831;

    // 0x142b44d92: xor rax, r8
    rax = t39;

    // 0x142b44d95: imul rax, r8
    rax = t40;

    // 0x142b44d99: mov rcx, rax
    rcx = v4844;

    // 0x142b44d9c: shr rcx, 0x3c
    rcx = t41;

    // 0x142b44da0: mov r10, rax
    r10 = v4844;

    // 0x142b44da3: shr r10, 0x20
    r10 = t42;

    // 0x142b44da7: shr r10, cl
    r10 = t43;

    // 0x142b44daa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3601;

    // 0x142b44dae: mov r11, qword ptr [rbp - 0x10]
    r11 = v4119;

    // 0x142b44dba: and r9d, r12d
    r9 = t44;

    // 0x142b44dc1: xor r10, rax
    r10 = t45;

    // 0x142b44dc4: imul r10, r8
    r10 = t46;

    // 0x142b44dc8: xor r10, rsi
    r10 = t47;

    // 0x142b44dd2: add rdx, rdi
    rdx = v4804;

    // 0x142b44dd5: mov rax, r10
    rax = v4920;

    // 0x142b44dd8: sub rax, rdx
    rax = t48;

    // 0x142b44de5: add rdi, rax
    rdi = t49;

    // 0x142b44de8: imul rdi, r9
    rdi = t50;

    // 0x142b44dec: add rdi, rdx
    rdi = t51;

    // 0x142b44df9: mov r12, r15
    r12 = v4451;

    // 0x142b44dfc: mov r8, r15
    r8 = v4451;

    // 0x142b44dff: xor r8, rsi
    r8 = v4978;

    // 0x142b44e06: mov rcx, r8
    rcx = v4991;

    // 0x142b44e0d: mov rdx, r8
    rdx = v4991;

    // 0x142b44e14: shr rdx, cl
    rdx = v5006;

    // 0x142b44e21: mov r10, r15
    r10 = v4451;

    // 0x142b44e24: xor r10, r9
    r10 = v5020;

    // 0x142b44e2b: mov rcx, r10
    rcx = v5031;

    // 0x142b44e32: mov rax, r10
    rax = v5031;

    // 0x142b44e64: mov r8, r15
    r8 = v4451;

    // 0x142b44e67: xor r8, rdx
    r8 = v5098;

    // 0x142b44e6e: mov rcx, r8
    rcx = v5109;

    // 0x142b44e75: mov r9, r8
    r9 = v5109;

    // 0x142b44e96: mov r10, qword ptr [rbp - 0x18]
    r10 = v3400;

    // 0x142b44eaa: sub r15, rdi
    r15 = t52;

    // 0x142b44eb4: imul r15, rcx
    r15 = v5178;

    // 0x142b44ecf: mov r8, r12
    r8 = v4980;

    // 0x142b44ed9: xor r8, rsi
    r8 = v5223;

    // 0x142b44ee0: mov rcx, r8
    rcx = v5245;

    // 0x142b44ee7: mov r9, r8
    r9 = v5245;

    // 0x142b44ef1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3709;

    // 0x142b44ef5: mov r11, qword ptr [rbp - 0x30]
    r11 = v3863;

    // 0x142b44ef9: mov r14, qword ptr [rbp - 0x60]
    r14 = v4134;

    // 0x142b44f30: mov r11, rsi
    r11 = v5342;

    // 0x142b44f41: mov rsi, r12
    rsi = v4980;

    // 0x142b44f44: xor rsi, rdx
    rsi = v5362;

    // 0x142b44f4b: mov rcx, rsi
    rcx = v5373;

    // 0x142b44f52: mov r8, rsi
    r8 = v5373;

    // 0x142b44f6a: mov rax, r8
    rax = v5413;

    // 0x142b44f6d: sub rax, rdi
    rax = t53;

    // 0x142b44f70: sub rax, r15
    rax = t54;

    // 0x142b44f7d: add r14, rax
    r14 = t55;

    // 0x142b44f8a: mov r10, qword ptr [rbp - 0x48]
    r10 = v4259;

    // 0x142b44f8e: mov rax, r10
    rax = v5461;

    // 0x142b44f91: xor rax, rsi
    rax = t56;

    // 0x142b44f94: imul rax, rsi
    rax = t57;

    // 0x142b44f98: mov rcx, rax
    rcx = v5472;

    // 0x142b44f9b: shr rcx, 0x3c
    rcx = t58;

    // 0x142b44f9f: mov rdx, rax
    rdx = v5472;

    // 0x142b44fa2: shr rdx, 0x20
    rdx = t59;

    // 0x142b44fa6: shr rdx, cl
    rdx = t60;

    // 0x142b44fa9: xor rdx, rax
    rdx = t61;

    // 0x142b44fb6: mov r9, r10
    r9 = v5461;

    // 0x142b44fb9: xor r9, r8
    r9 = t62;

    // 0x142b44fbc: imul r9, r8
    r9 = t63;

    // 0x142b44fc0: mov rcx, r9
    rcx = v5519;

    // 0x142b44fc3: shr rcx, 0x3c
    rcx = t64;

    // 0x142b44fc7: mov rax, r9
    rax = v5519;

    // 0x142b44fca: shr rax, 0x20
    rax = t65;

    // 0x142b44fce: shr rax, cl
    rax = t66;

    // 0x142b44fd1: imul rdx, rsi
    rdx = t67;

    // 0x142b44fd5: xor rax, r9
    rax = t68;

    // 0x142b44fd8: imul rax, r8
    rax = t69;

    // 0x142b44fdc: xor rdx, rax
    rdx = t70;

    // 0x142b44fe9: mov r8, r10
    r8 = v5461;

    // 0x142b44fec: xor r8, rsi
    r8 = t71;

    // 0x142b44fef: imul r8, rsi
    r8 = t72;

    // 0x142b44ff3: mov rcx, r8
    rcx = v5581;

    // 0x142b44ff6: shr rcx, 0x3c
    rcx = t73;

    // 0x142b44ffa: mov r9, r8
    r9 = v5581;

    // 0x142b44ffd: shr r9, 0x20
    r9 = t74;

    // 0x142b45001: shr r9, cl
    r9 = t75;

    // 0x142b4500e: xor rcx, rdx
    rcx = t76;

    // 0x142b45011: xor r9, r8
    r9 = t77;

    // 0x142b45014: imul r9, rsi
    r9 = t78;

    // 0x142b45018: xor r9, rax
    r9 = t79;

    // 0x142b45025: xor rsi, r9
    rsi = t80;

    // 0x142b45028: or rsi, rcx
    rsi = t81;

    // 0x142b45035: mov r8, r10
    r8 = v5461;

    // 0x142b45038: xor r8, rdx
    r8 = t82;

    // 0x142b4503b: imul r8, rdx
    r8 = t83;

    // 0x142b4503f: mov rcx, r8
    rcx = v5664;

    // 0x142b45042: shr rcx, 0x3c
    rcx = t84;

    // 0x142b45046: mov r9, r8
    r9 = v5664;

    // 0x142b45049: shr r9, 0x20
    r9 = t85;

    // 0x142b4504d: shr r9, cl
    r9 = t86;

    // 0x142b45050: xor r9, r8
    r9 = t87;

    // 0x142b45053: imul r9, rdx
    r9 = t88;

    // 0x142b45057: xor r9, rax
    r9 = t89;

    // 0x142b45064: xor rcx, r9
    rcx = t90;

    // 0x142b4506b: mov rdx, r13
    rdx = v4770;

    // 0x142b45079: mov r13, qword ptr [rbp - 0x38]
    r13 = v3431;

    // 0x142b45082: lea r9, [r15 + r14]
    r9 = v5199;

    // 0x142b45086: add r9, rdi
    r9 = t91;

    // 0x142b45093: sub rdx, r9
    rdx = t92;

    // 0x142b450a2: or rcx, rsi
    rcx = t93;

    // 0x142b450aa: sete bl
    rbx = t94;

    // 0x142b450ba: mov r8, r10
    r8 = v5461;

    // 0x142b450bd: mov r11, r10
    r11 = v5461;

    // 0x142b450c0: xor r8, rsi
    r8 = t95;

    // 0x142b450c3: imul r8, rsi
    r8 = t96;

    // 0x142b450c7: mov rcx, r8
    rcx = v5818;

    // 0x142b450ca: shr rcx, 0x3c
    rcx = t97;

    // 0x142b450ce: mov r13, r8
    r13 = v5818;

    // 0x142b450d1: shr r13, 0x20
    r13 = t98;

    // 0x142b450d5: shr r13, cl
    r13 = t99;

    // 0x142b450d8: xor r13, r8
    r13 = t100;

    // 0x142b450db: imul r13, rsi
    r13 = t101;

    // 0x142b450df: xor r13, rax
    r13 = t102;

    // 0x142b450e2: mov rax, r13
    rax = v5858;

    // 0x142b450e5: sub rax, rdi
    rax = t103;

    // 0x142b450e8: sub rax, r15
    rax = t104;

    // 0x142b450eb: sub rax, r14
    rax = v5875;

    // 0x142b450ee: sub rax, rdx
    rax = v5883;

    // 0x142b450fb: add rcx, rax
    rcx = t105;

    // 0x142b450fe: add r9, qword ptr [rbp - 0xc8]
    r9 = t106;

    // 0x142b45105: add r9, rdx
    r9 = v5909;

    // 0x142b45116: add r9, rax
    r9 = t107;

    // 0x142b45119: add r9, rcx
    r9 = v5931;

    // 0x142b45120: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2875;

    // 0x142b45130: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4980;

    // 0x142b45137: mov rax, r15
    rax = v5977;

    // 0x142b4513d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4220;

    // 0x142b45141: sub rdx, rax
    rdx = v5988;

    // 0x142b45157: mov r8, qword ptr [rbp - 0x18]
    r8 = v5342;

    // 0x142b4515b: mov rcx, r8
    rcx = v6027;

    // 0x142b4515e: or rcx, rdi
    rcx = v6009;

    // 0x142b45165: sub r11, rax
    r11 = v5809;

    // 0x142b45168: add rax, rcx
    rax = v6038;

    // 0x142b4516b: sub r11, rcx
    r11 = v6042;

    // 0x142b4516e: mov rcx, rbx
    rcx = v5798;

    // 0x142b45171: mov r9, rbx
    r9 = v5798;

    // 0x142b45178: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5770;

    // 0x142b4517c: or rcx, rbx
    rcx = v6081;

    // 0x142b4518a: add r11, rax
    r11 = v6050;

    // 0x142b45191: mov rax, qword ptr [rbp - 0x28]
    rax = v4891;

    // 0x142b45195: or rax, qword ptr [rbp - 0x40]
    rax = t108;

    // 0x142b45199: mov rcx, rax
    rcx = v6126;

    // 0x142b4519c: mov r14, rax
    r14 = v6126;

    // 0x142b451a6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4233;

    // 0x142b451aa: imul rcx, rsi
    rcx = t109;

    // 0x142b451b8: imul r11, rcx
    r11 = t110;

    // 0x142b451c6: imul rax, rcx
    rax = t111;

    // 0x142b451e4: mov rdx, rax
    rdx = v6162;

    // 0x142b451e7: sub rdx, rsi
    rdx = t112;

    // 0x142b451ea: add r11, rsi
    r11 = t113;

    // 0x142b451ed: xor rcx, qword ptr [rbp - 0xb8]
    rcx = t114;

    // 0x142b451fe: imul rsi, rcx
    rsi = t115;

    // 0x142b45202: add rcx, rdx
    rcx = t116;

    // 0x142b45205: add rsi, rdx
    rsi = t117;

    // 0x142b45208: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4298;

    // 0x142b4520f: add rdx, rdi
    rdx = t118;

    // 0x142b45212: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6234;

    // 0x142b45217: sub rax, rdx
    rax = t119;

    // 0x142b4521a: sub rcx, rdx
    rcx = t120;

    // 0x142b4521d: sub rsi, rdx
    rsi = t121;

    // 0x142b45220: mov rdi, r11
    rdi = v6195;

    // 0x142b45223: add rdi, rdx
    rdi = t122;

    // 0x142b4522a: sub rcx, rax
    rcx = v6254;

    // 0x142b4522d: sub rsi, rax
    rsi = v6262;

    // 0x142b45230: add rdi, rax
    rdi = v6272;

    // 0x142b45237: sub rsi, rcx
    rsi = v6292;

    // 0x142b4523a: add rdi, rcx
    rdi = v6300;

    // 0x142b45241: add rdi, rsi
    rdi = v6320;

    // 0x142b45248: mov r9, qword ptr [rbp - 0x110]
    r9 = v4246;

    // 0x142b4524f: mov eax, r9d
    rax = t123;

    // 0x142b45252: mov rdi, r15
    rdi = v5977;

    // 0x142b45255: or eax, edi
    rax = t123;

    // 0x142b45257: lea r8d, [r15 + r9]
    r8 = t124;

    // 0x142b4525b: mov ebx, r8d
    rbx = t124;

    // 0x142b45261: mov r12, r15
    r12 = v5977;

    // 0x142b45264: sub r12, r9
    r12 = t125;

    // 0x142b45267: imul r12, r14
    r12 = t126;

    // 0x142b45270: mov ecx, r9d
    rcx = t127;

    // 0x142b45273: mov r14, r9
    r14 = v6351;

    // 0x142b45276: and ecx, esi
    rcx = t128;

    // 0x142b45278: and ebx, esi
    rbx = t129;

    // 0x142b4527d: mov r11, r15
    r11 = v5977;

    // 0x142b45284: mov rax, r9
    rax = v6351;

    // 0x142b45287: shr rax, 0x1d
    rax = t130;

    // 0x142b4528b: mov r15d, eax
    r15 = t131;

    // 0x142b4528e: and r15d, esi
    r15 = t132;

    // 0x142b45291: lea r10d, [r11 + rax]
    r10 = t133;

    // 0x142b45295: or eax, r11d
    rax = t134;

    // 0x142b452a4: seta cl
    rcx = t135;

    // 0x142b452a7: add r10d, edx
    r10 = t133;

    // 0x142b452aa: mov ebx, r10d
    rbx = t133;

    // 0x142b452ad: and ebx, esi
    rbx = t136;

    // 0x142b452b2: sub r10d, ecx
    r10 = t137;

    // 0x142b452b5: and esi, r10d
    rsi = t138;

    // 0x142b452b8: shl r10, 0x1d
    r10 = t139;

    // 0x142b452bc: or r8, r10
    r8 = v6539;

    // 0x142b452c3: lea r10, [r12 + r9]
    r10 = t140;

    // 0x142b452c7: shr r14, 0x3a
    r14 = t141;

    // 0x142b452ce: or r9b, r14b
    r9 = t142;

    // 0x142b452d4: seta r15b
    r15 = t143;

    // 0x142b452ee: seta sil
    rsi = t144;

    // 0x142b452f2: add eax, ecx
    rax = t145;

    // 0x142b452f4: neg eax
    rax = t146;

    // 0x142b452fb: sete al
    rax = t147;

    // 0x142b452fe: add dil, r14b
    rdi = t142;

    // 0x142b45301: add dil, dl
    rdi = t142;

    // 0x142b45304: and cl, al
    rcx = t148;

    // 0x142b45306: or cl, sil
    rcx = t149;

    // 0x142b45309: add cl, r9b
    rcx = t150;

    // 0x142b4530c: sub dil, cl
    rdi = t151;

    // 0x142b45319: and rcx, r8
    rcx = t152;

    // 0x142b4531c: movzx eax, dil
    rax = t153;

    // 0x142b45320: shl rax, 0x3a
    rax = t154;

    // 0x142b45324: or rcx, rax
    rcx = t155;

    // 0x142b45327: mov rdx, rcx
    rdx = v6722;

    // 0x142b4532a: sub rdx, r10
    rdx = t156;

    // 0x142b4532d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5186;

    // 0x142b45331: imul rdx, r8
    rdx = v6731;

    // 0x142b45335: add r10, rdx
    r10 = t157;

    // 0x142b45338: add rdx, r12
    rdx = t158;

    // 0x142b4533b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5342;

    // 0x142b4533f: mov rax, rdi
    rax = v6761;

    // 0x142b45342: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6083;

    // 0x142b45349: or rax, r12
    rax = v6765;

    // 0x142b4534c: neg rdx
    rdx = t159;

    // 0x142b45353: add rdx, r10
    rdx = v6745;

    // 0x142b45356: mov rax, qword ptr [rbp - 0x68]
    rax = v4750;

    // 0x142b4535a: or rax, qword ptr [rbp - 0x70]
    rax = t160;

    // 0x142b4535e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4436;

    // 0x142b45365: mov r11, qword ptr [rbp - 0x48]
    r11 = v4259;

    // 0x142b45369: sub r11, rsi
    r11 = t161;

    // 0x142b4536c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5770;

    // 0x142b45370: or r14, r8
    r14 = v6739;

    // 0x142b45373: mov bl, byte ptr [rbp - 3]
    rbx = t162;

    // 0x142b4537d: or rax, qword ptr [rbp - 0x78]
    rax = t163;

    // 0x142b45381: setne al
    rax = t164;

    // 0x142b45384: or al, bl
    rax = t164;

    // 0x142b45386: and al, r8b
    rax = t165;

    // 0x142b45389: mov r15, qword ptr [rbp - 0x30]
    r15 = v5798;

    // 0x142b4538d: mov r8, r15
    r8 = v6858;

    // 0x142b45390: or r8, r14
    r8 = v6817;

    // 0x142b45393: movzx eax, al
    rax = t166;

    // 0x142b45396: or r8, rax
    r8 = t167;

    // 0x142b45399: or r8, rdi
    r8 = v6873;

    // 0x142b4539c: mov r9, r11
    r9 = v6807;

    // 0x142b4539f: imul r9, r8
    r9 = t168;

    // 0x142b453a3: add r9, rsi
    r9 = t169;

    // 0x142b453aa: or r14, rax
    r14 = t170;

    // 0x142b453ad: or r14, rdi
    r14 = v6912;

    // 0x142b453b0: mov rbx, rdi
    rbx = v6761;

    // 0x142b453b3: mov rax, r14
    rax = v6919;

    // 0x142b453b6: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2805;

    // 0x142b453bd: imul rax, r9
    rax = t171;

    // 0x142b453cb: imul rsi, rax
    rsi = t172;

    // 0x142b453cf: add rsi, qword ptr [rbp - 0x140]
    rsi = t173;

    // 0x142b453ee: imul rax, r9
    rax = t174;

    // 0x142b453f2: add rax, rdi
    rax = t175;

    // 0x142b453f9: add rax, rsi
    rax = v6942;

    // 0x142b453fc: mov r11, r12
    r11 = v6765;

    // 0x142b453ff: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6009;

    // 0x142b45406: or rsi, r12
    rsi = v6765;

    // 0x142b45409: or rsi, rbx
    rsi = v6926;

    // 0x142b4540c: mov r10, qword ptr [rbp - 0x118]
    r10 = v4272;

    // 0x142b45413: sub r10, rcx
    r10 = t176;

    // 0x142b4541a: add r10, rcx
    r10 = v6722;

    // 0x142b4542b: mov r9, qword ptr [rbp - 0x128]
    r9 = v3897;

    // 0x142b45448: add rdi, rsi
    rdi = v7028;

    // 0x142b4545d: add r14, rsi
    r14 = v7052;

    // 0x142b45464: add r14, rdi
    r14 = v7042;

    // 0x142b45467: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4285;

    // 0x142b4546e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4337;

    // 0x142b45475: sub rcx, rsi
    rcx = t177;

    // 0x142b45478: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4776;

    // 0x142b45480: or rdi, r12
    rdi = v7094;

    // 0x142b45483: or rdi, qword ptr [rbp - 0x28]
    rdi = t178;

    // 0x142b45487: or rdi, rbx
    rdi = v7108;

    // 0x142b4548a: imul rdi, rcx
    rdi = t179;

    // 0x142b4548e: add rdi, rsi
    rdi = t180;

    // 0x142b45491: mov rbx, rdi
    rbx = v7126;

    // 0x142b45494: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4298;

    // 0x142b4549b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4406;

    // 0x142b454a2: sub r9, rsi
    r9 = t181;

    // 0x142b454a5: imul r9, r8
    r9 = t182;

    // 0x142b454a9: add r9, rsi
    r9 = t183;

    // 0x142b454ac: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4311;

    // 0x142b454b3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4421;

    // 0x142b454ba: sub rcx, rsi
    rcx = t184;

    // 0x142b454bd: imul rcx, r8
    rcx = t185;

    // 0x142b454c1: add rcx, rsi
    rcx = t186;

    // 0x142b454c4: mov r8, rcx
    r8 = v7176;

    // 0x142b454c7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4877;

    // 0x142b454cb: mov rcx, rdi
    rcx = v7186;

    // 0x142b454ce: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4324;

    // 0x142b454d5: sub rcx, rsi
    rcx = t187;

    // 0x142b454d8: mov r12, qword ptr [rbp - 0x100]
    r12 = v5318;

    // 0x142b454e6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x142b454ed: mov r15, qword ptr [rbp - 0x38]
    r15 = v5939;

    // 0x142b454f5: mov r15, qword ptr [rbp - 0x58]
    r15 = v6105;

    // 0x142b454fe: mov r15, qword ptr [rbp - 0x50]
    r15 = v6332;

    // 0x142b4550c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6893;

    // 0x142b45548: setne al
    rax = t188;

    // 0x142b4554b: or al, byte ptr [rbp - 1]
    rax = t188;

    // 0x142b45551: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5186;

    // 0x142b45557: or rax, r11
    rax = v7353;

    // 0x142b4555a: imul rax, rcx
    rax = v7192;

    // 0x142b4555e: add rax, rsi
    rax = t189;

    // 0x142b45569: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4207;

    // 0x142b45570: mov rax, rdx
    rax = v7390;

    // 0x142b45573: sub rax, rdi
    rax = v7392;

    // 0x142b45587: mov r10, qword ptr [rbp - 0x18]
    r10 = v5342;

    // 0x142b4558f: add rcx, rdi
    rcx = v7186;

    // 0x142b4559c: sub rax, rcx
    rax = v7434;

    // 0x142b4559f: mov r9, qword ptr [rbp - 0x30]
    r9 = v5798;

    // 0x142b455a7: add rax, rcx
    rax = v7426;

    // 0x142b455c3: add r13, rdx
    r13 = t190;

    // 0x142b455c6: mov rsi, rdx
    rsi = v7390;

    // 0x142b455c9: sub r13, rax
    r13 = t191;

    // 0x142b455d6: add rcx, r13
    rcx = t192;

    // 0x142b455ea: add rdx, rcx
    rdx = v7508;

    // 0x142b455ff: add rax, qword ptr [rbp - 0x90]
    rax = t193;

    // 0x142b45606: imul rax, qword ptr [rbp - 0x28]
    rax = t194;

    // 0x142b4560b: mov r8, qword ptr [rbp - 0x148]
    r8 = v3331;

    // 0x142b45612: mov rdx, rsi
    rdx = v7486;

    // 0x142b45625: add rcx, rax
    rcx = t195;

    // 0x142b4563a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6126;

    // 0x142b45641: imul rax, rcx
    rax = t196;

    // 0x142b45656: imul rdi, rcx
    rdi = t197;

    // 0x142b45664: add rcx, rdi
    rcx = t198;

    // 0x142b45667: imul rcx, rbx
    rcx = v7618;

    // 0x142b4566b: sub rdi, rcx
    rdi = t199;

    // 0x142b45678: add rdx, rdi
    rdx = t200;

    // 0x142b4567f: sub rdi, rdx
    rdi = v7630;

    // 0x142b4568c: add rsi, rdi
    rsi = t201;

    // 0x142b45694: sub rdi, rsi
    rdi = v7652;

    // 0x142b456a1: add rdi, r10
    rdi = t202;

    // 0x142b456a4: add rdi, 0x59117
    rdi = t203;

    // 0x142b456af: add rax, r8
    rax = t204;

    // 0x142b456b2: add rax, rcx
    rax = t205;

    // 0x142b456b5: add rax, rdx
    rax = v7712;

    // 0x142b456b8: add rax, rsi
    rax = v7720;

    // 0x142b456bb: add rax, rdi
    rax = v7728;

    // 0x142b456c8: add rcx, rax
    rcx = t206;

    // 0x142b456cb: add rcx, qword ptr [rbp - 0x38]
    rcx = t207;

    // 0x142b456d6: pop rbp
    rbp = v2057;

    // 0x1403b4d24: mov rsp, r12
    rsp = v7209;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7224;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7237;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6786;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7261;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7014;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7072;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7134;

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
    rbx = v7152;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7184;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7371;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7794;

    // 0x14014ff7b: mov rax, rcx
    rax = v7788;

    // 0x14014ff88: mov r10, rsi
    r10 = v7922;

    // 0x14014ff8b: imul r10, r8
    r10 = t208;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7930;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t209;

    // 0x14014ff96: mov rcx, r10
    rcx = v7930;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t210;

    // 0x14014ff9d: shr rbx, cl
    rbx = t211;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7844;

    // 0x14014ffa3: xor rbx, r10
    rbx = t212;

    // 0x14014ffa6: imul rbx, r8
    rbx = t213;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t214;

    // 0x14014ffb1: or rax, r9
    rax = v7818;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t215;

    // 0x14014ffc9: neg rcx
    rcx = t216;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t217;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t218;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t219;

    // 0x14014fff8: imul rdx, rbx
    rdx = t220;

    // 0x140150003: sub r9, rdx
    r9 = t221;

    // 0x140150006: mov rdx, rax
    rdx = v7986;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x1403b29c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007c0f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007c0ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14007c114: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142b446cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b446df: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142b44719: cmp rdx, 0x48
    *(bytes<0>*)<sym> = 0x778c7fd000;

    // 0x142b44734: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2884;

    // 0x142b44745: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x228491b0c7db1ce7;

    // 0x142b44748: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142b44758: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x228491b0c7db1ce8;

    // 0x142b4476f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x3cfcdc053f7eced6;

    // 0x142b44780: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x3cfcdc053f7eced5;

    // 0x142b44787: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142b447a5: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2985;

    // 0x142b447c8: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3031;

    // 0x142b447d6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x50;

    // 0x142b447e7: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3080;

    // 0x142b447f8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3108;

    // 0x142b44803: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x142b4481e: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3174;

    // 0x142b44829: cmp r8, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x142b44844: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3240;

    // 0x142b4484c: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0xe2;
    *(uint8_t*)0x7fff001fecf5 = 0x72;
    *(uint8_t*)0x7fff001fecf4 = 0x77;
    *(uint8_t*)0x7fff001fecf3 = 0x8c;
    *(uint8_t*)0x7fff001fecf2 = 0x7f;
    *(uint8_t*)0x7fff001fecf1 = 0xd0;
    *(uint64_t*)0x7fff001fecf0 = v2841;

    // 0x142b44856: cmp r8, rax
    *(bytes<0>*)<sym> = 0x68;

    // 0x142b44868: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2956;

    // 0x142b4487e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3331;

    // 0x142b44888: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142b448c6: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffc12f1d34edac90;

    // 0x142b448df: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3444;

    // 0x142b448ea: cmp r8, 0x70
    *(bytes<0>*)<sym> = 0x778c7fd000;

    // 0x142b44947: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3400;

    // 0x142b4494e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3601;

    // 0x142b44962: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3630;

    // 0x142b449a7: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3709;

    // 0x142b449c8: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x8e;
    *(uint8_t*)0x7fff001fed8e = 0x78;
    *(uint8_t*)0x7fff001fed8d = 0x64;
    *(uint8_t*)0x7fff001fed8c = 0xe7;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0xaf;
    *(uint8_t*)0x7fff001fed89 = 0x3b;
    *(uint64_t*)0x7fff001fed88 = v2875;

    // 0x142b44a3c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3863;

    // 0x142b44abf: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3897;

    // 0x142b44b02: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3431;

    // 0x142b44b0e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4119;

    // 0x142b44b16: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4134;

    // 0x142b44b4f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x54;
    *(uint8_t*)0x7fff001fed6e = 0x5b;
    *(uint8_t*)0x7fff001fed6d = 0xcf;
    *(uint8_t*)0x7fff001fed6c = 0xbd;
    *(uint8_t*)0x7fff001fed6b = 0x13;
    *(uint8_t*)0x7fff001fed6a = 0x8b;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v4207;

    // 0x142b44b5a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t306;
    *(uint8_t*)0x7fff001fedde = t307;
    *(uint8_t*)0x7fff001feddd = t308;
    *(uint8_t*)0x7fff001feddc = t309;
    *(uint8_t*)0x7fff001feddb = t310;
    *(uint8_t*)0x7fff001fedda = t311;
    *(uint8_t*)0x7fff001fedd9 = t312;
    *(uint64_t*)0x7fff001fedd8 = v4220;

    // 0x142b44b62: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t313;
    *(uint8_t*)0x7fff001fede6 = t314;
    *(uint8_t*)0x7fff001fede5 = t315;
    *(uint8_t*)0x7fff001fede4 = t316;
    *(uint8_t*)0x7fff001fede3 = t317;
    *(uint8_t*)0x7fff001fede2 = t318;
    *(uint8_t*)0x7fff001fede1 = t319;
    *(uint64_t*)0x7fff001fede0 = v4233;

    // 0x142b44b6a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t320;
    *(uint8_t*)0x7fff001fed26 = t321;
    *(uint8_t*)0x7fff001fed25 = t322;
    *(uint8_t*)0x7fff001fed24 = t323;
    *(uint8_t*)0x7fff001fed23 = t324;
    *(uint8_t*)0x7fff001fed22 = t325;
    *(uint8_t*)0x7fff001fed21 = t326;
    *(uint64_t*)0x7fff001fed20 = v4246;

    // 0x142b44b78: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t327;
    *(uint8_t*)0x7fff001fedee = t328;
    *(uint8_t*)0x7fff001feded = t329;
    *(uint8_t*)0x7fff001fedec = t330;
    *(uint8_t*)0x7fff001fedeb = t331;
    *(uint8_t*)0x7fff001fedea = t332;
    *(uint8_t*)0x7fff001fede9 = t333;
    *(uint64_t*)0x7fff001fede8 = v4259;

    // 0x142b44b83: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t334;
    *(uint8_t*)0x7fff001fed1e = t335;
    *(uint8_t*)0x7fff001fed1d = t336;
    *(uint8_t*)0x7fff001fed1c = t337;
    *(uint8_t*)0x7fff001fed1b = t338;
    *(uint8_t*)0x7fff001fed1a = t339;
    *(uint8_t*)0x7fff001fed19 = t340;
    *(uint64_t*)0x7fff001fed18 = v4272;

    // 0x142b44b91: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t341;
    *(uint8_t*)0x7fff001fed06 = t342;
    *(uint8_t*)0x7fff001fed05 = t343;
    *(uint8_t*)0x7fff001fed04 = t344;
    *(uint8_t*)0x7fff001fed03 = t345;
    *(uint8_t*)0x7fff001fed02 = t346;
    *(uint8_t*)0x7fff001fed01 = t347;
    *(uint64_t*)0x7fff001fed00 = v4285;

    // 0x142b44b9f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v4298;

    // 0x142b44bad: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v4311;

    // 0x142b44bbb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t362;
    *(uint8_t*)0x7fff001fecfe = t363;
    *(uint8_t*)0x7fff001fecfd = t364;
    *(uint8_t*)0x7fff001fecfc = t365;
    *(uint8_t*)0x7fff001fecfb = t366;
    *(uint8_t*)0x7fff001fecfa = t367;
    *(uint8_t*)0x7fff001fecf9 = t368;
    *(uint64_t*)0x7fff001fecf8 = v4324;

    // 0x142b44bc9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x3a;
    *(uint8_t*)0x7fff001fed16 = 0xcf;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0x69;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0x79;
    *(uint64_t*)0x7fff001fed10 = v4337;

    // 0x142b44be2: mov qword ptr [r10 + rsi], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd4;
    *(uint8_t*)0x7fff001fed5e = 0xe8;
    *(uint8_t*)0x7fff001fed5d = 0x35;
    *(uint8_t*)0x7fff001fed5c = 0xb4;
    *(uint8_t*)0x7fff001fed5b = 0xe8;
    *(uint8_t*)0x7fff001fed5a = 0xba;
    *(uint8_t*)0x7fff001fed59 = 0xca;
    *(uint64_t*)0x7fff001fed58 = v4350;

    // 0x142b44bfc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x17cdf8f7019b3d2f;

    // 0x142b44c0e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0xe8;
    *(uint8_t*)0x7fff001fed9d = 0x35;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0xe8;
    *(uint8_t*)0x7fff001fed9a = 0xba;
    *(uint8_t*)0x7fff001fed99 = 0xca;
    *(uint64_t*)0x7fff001fed98 = v4406;

    // 0x142b44c1d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xd4;
    *(uint8_t*)0x7fff001fed96 = 0xe8;
    *(uint8_t*)0x7fff001fed95 = 0x35;
    *(uint8_t*)0x7fff001fed94 = 0xb4;
    *(uint8_t*)0x7fff001fed93 = 0xe8;
    *(uint8_t*)0x7fff001fed92 = 0xba;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v4421;

    // 0x142b44c2c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd4;
    *(uint8_t*)0x7fff001fedae = 0xe8;
    *(uint8_t*)0x7fff001fedad = 0x35;
    *(uint8_t*)0x7fff001fedac = 0xb4;
    *(uint8_t*)0x7fff001fedab = 0xe8;
    *(uint8_t*)0x7fff001fedaa = 0xba;
    *(uint8_t*)0x7fff001feda9 = 0xca;
    *(uint64_t*)0x7fff001feda8 = v4436;

    // 0x142b44cc2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v4590;

    // 0x142b44d2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t376;
    *(uint8_t*)0x7fff001fedc6 = t377;
    *(uint8_t*)0x7fff001fedc5 = t378;
    *(uint8_t*)0x7fff001fedc4 = t379;
    *(uint8_t*)0x7fff001fedc3 = t380;
    *(uint8_t*)0x7fff001fedc2 = t381;
    *(uint8_t*)0x7fff001fedc1 = t382;
    *(uint64_t*)0x7fff001fedc0 = v4710;

    // 0x142b44d48: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t383;
    *(uint8_t*)0x7fff001fedce = t384;
    *(uint8_t*)0x7fff001fedcd = t385;
    *(uint8_t*)0x7fff001fedcc = t386;
    *(uint8_t*)0x7fff001fedcb = t387;
    *(uint8_t*)0x7fff001fedca = t388;
    *(uint8_t*)0x7fff001fedc9 = t389;
    *(uint64_t*)0x7fff001fedc8 = v4750;

    // 0x142b44d60: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4776;

    // 0x142b44db6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4877;

    // 0x142b44dba: and r9d, r12d
    *(bytes<0>*)<sym> = t390;

    // 0x142b44dbd: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v4891;

    // 0x142b44dcb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t398;
    *(uint8_t*)0x7fff001feda6 = t399;
    *(uint8_t*)0x7fff001feda5 = t400;
    *(uint8_t*)0x7fff001feda4 = t401;
    *(uint8_t*)0x7fff001feda3 = t402;
    *(uint8_t*)0x7fff001feda2 = t403;
    *(uint8_t*)0x7fff001feda1 = t404;
    *(uint64_t*)0x7fff001feda0 = v4920;

    // 0x142b44eb0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5186;

    // 0x142b44ebb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x9f;
    *(uint8_t*)0x7fff001fed2e = 0xe3;
    *(uint8_t*)0x7fff001fed2d = 0xb7;
    *(uint8_t*)0x7fff001fed2c = 0xf9;
    *(uint8_t*)0x7fff001fed2b = 0xbc;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xf8;
    *(uint64_t*)0x7fff001fed28 = v5203;

    // 0x142b44ed2: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4980;

    // 0x142b44efd: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5276;

    // 0x142b44f1b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x19;
    *(uint8_t*)0x7fff001fed36 = 0xd7;
    *(uint8_t*)0x7fff001fed35 = 0x27;
    *(uint8_t*)0x7fff001fed34 = 0xd3;
    *(uint8_t*)0x7fff001fed33 = 0xa3;
    *(uint8_t*)0x7fff001fed32 = 0xbb;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v5318;

    // 0x142b44f33: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x142b44f66: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x1;
    *(uint8_t*)0x7fff001fedd6 = 0x96;
    *(uint8_t*)0x7fff001fedd5 = 0x6d;
    *(uint8_t*)0x7fff001fedd4 = 0x53;
    *(uint8_t*)0x7fff001fedd3 = 0xcf;
    *(uint8_t*)0x7fff001fedd2 = 0x95;
    *(uint8_t*)0x7fff001fedd1 = 0xa0;
    *(uint64_t*)0x7fff001fedd0 = v5413;

    // 0x142b45075: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x18;

    // 0x142b4509a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5770;

    // 0x142b4511c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t409;
    *(uint8_t*)0x7fff001fedfa = t410;
    *(uint8_t*)0x7fff001fedf9 = t411;
    *(uint64_t*)0x7fff001fedf8 = v5939;

    // 0x142b45150: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6009;

    // 0x142b45174: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5798;

    // 0x142b4517f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6083;

    // 0x142b4518d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6105;

    // 0x142b4519f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t412;
    *(uint8_t*)0x7fff001fed3e = t413;
    *(uint8_t*)0x7fff001fed3d = t414;
    *(uint8_t*)0x7fff001fed3c = t415;
    *(uint8_t*)0x7fff001fed3b = t416;
    *(uint8_t*)0x7fff001fed3a = t417;
    *(uint8_t*)0x7fff001fed39 = t418;
    *(uint64_t*)0x7fff001fed38 = v6126;

    // 0x142b45244: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v6332;

    // 0x142b4524f: mov eax, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x142b45257: lea r8d, [r15 + r9]
    *(bytes<0>*)<sym> = t426;

    // 0x142b45270: mov ecx, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x142b45276: and ecx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x142b45278: and ebx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x142b4528b: mov r15d, eax
    *(bytes<0>*)<sym> = t429;

    // 0x142b4528e: and r15d, esi
    *(bytes<0>*)<sym> = t430;

    // 0x142b45291: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t429;

    // 0x142b45295: or eax, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x142b4529a: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b452a1: cmp r8d, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x142b452ad: and ebx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x142b452b2: sub r10d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x142b452b5: and esi, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x142b452d1: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b452db: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b452ec: cmp esi, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x142b452f2: add eax, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x142b452f4: neg eax
    *(bytes<0>*)<sym> = t437;

    // 0x142b452f6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t438;

    // 0x142b4531c: movzx eax, dil
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x142b45393: movzx eax, al
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x142b453a6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t443;
    *(uint8_t*)0x7fff001fedee = t444;
    *(uint8_t*)0x7fff001feded = t445;
    *(uint8_t*)0x7fff001fedec = t446;
    *(uint8_t*)0x7fff001fedeb = t447;
    *(uint8_t*)0x7fff001fedea = t448;
    *(uint8_t*)0x7fff001fede9 = t449;
    *(uint64_t*)0x7fff001fede8 = v6893;

    // 0x142b454f1: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v7211;

    // 0x142b454f9: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7224;

    // 0x142b45502: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v7237;

    // 0x142b45507: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
    *(uint64_t*)0x7fff001fee90 = v6786;

    // 0x142b45510: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v7261;

    // 0x142b45518: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t478;
    *(uint8_t*)0x7fff001feeee = t479;
    *(uint8_t*)0x7fff001feeed = t480;
    *(uint8_t*)0x7fff001feeec = t481;
    *(uint8_t*)0x7fff001feeeb = t482;
    *(uint8_t*)0x7fff001feeea = t483;
    *(uint8_t*)0x7fff001feee9 = t484;
    *(uint64_t*)0x7fff001feee8 = v6974;

    // 0x142b45520: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v7014;

    // 0x142b45528: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7072;

    // 0x142b45530: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t492;
    *(uint8_t*)0x7fff001fef46 = t493;
    *(uint8_t*)0x7fff001fef45 = t494;
    *(uint8_t*)0x7fff001fef44 = t495;
    *(uint8_t*)0x7fff001fef43 = t496;
    *(uint8_t*)0x7fff001fef42 = t497;
    *(uint8_t*)0x7fff001fef41 = t498;
    *(uint64_t*)0x7fff001fef40 = v7134;

    // 0x142b45538: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t499;
    *(uint8_t*)0x7fff001fef96 = t500;
    *(uint8_t*)0x7fff001fef95 = t501;
    *(uint8_t*)0x7fff001fef94 = t502;
    *(uint8_t*)0x7fff001fef93 = t503;
    *(uint8_t*)0x7fff001fef92 = t504;
    *(uint8_t*)0x7fff001fef91 = t505;
    *(uint64_t*)0x7fff001fef90 = v7152;

    // 0x142b45540: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t506;
    *(uint8_t*)0x7fff001fef9e = t507;
    *(uint8_t*)0x7fff001fef9d = t508;
    *(uint8_t*)0x7fff001fef9c = t509;
    *(uint8_t*)0x7fff001fef9b = t510;
    *(uint8_t*)0x7fff001fef9a = t511;
    *(uint8_t*)0x7fff001fef99 = t512;
    *(uint64_t*)0x7fff001fef98 = v7184;

    // 0x142b45561: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t513;
    *(uint8_t*)0x7fff001fefb6 = t514;
    *(uint8_t*)0x7fff001fefb5 = t515;
    *(uint8_t*)0x7fff001fefb4 = t516;
    *(uint8_t*)0x7fff001fefb3 = t517;
    *(uint8_t*)0x7fff001fefb2 = t518;
    *(uint8_t*)0x7fff001fefb1 = t519;
    *(uint64_t*)0x7fff001fefb0 = v7371;

    // 0x142b455aa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7450;

    // 0x142b455ed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7520;

    // 0x142b45628: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t520;
    *(uint8_t*)0x7fff001fefee = t521;
    *(uint8_t*)0x7fff001fefed = t522;
    *(uint8_t*)0x7fff001fefec = t523;
    *(uint8_t*)0x7fff001fefeb = t524;
    *(uint8_t*)0x7fff001fefea = t525;
    *(uint8_t*)0x7fff001fefe9 = t526;
    *(uint64_t*)0x7fff001fefe8 = v7575;

    // 0x1403b4d27: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4d2c;

    // 0x1403b4d34: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4d38;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t527;
    *(uint8_t*)0x7fff001feff6 = t528;
    *(uint8_t*)0x7fff001feff5 = t529;
    *(uint8_t*)0x7fff001feff4 = t530;
    *(uint8_t*)0x7fff001feff3 = t531;
    *(uint8_t*)0x7fff001feff2 = t532;
    *(uint8_t*)0x7fff001feff1 = t533;
    *(uint64_t*)0x7fff001feff0 = v7800;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t534;
    *(uint8_t*)0x7fff001fefee = t535;
    *(uint8_t*)0x7fff001fefed = t536;
    *(uint8_t*)0x7fff001fefec = t537;
    *(uint8_t*)0x7fff001fefeb = t538;
    *(uint8_t*)0x7fff001fefea = t539;
    *(uint8_t*)0x7fff001fefe9 = t540;
    *(uint64_t*)0x7fff001fefe8 = v7808;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t541;
    *(uint8_t*)0x7fff001fefe6 = t542;
    *(uint8_t*)0x7fff001fefe5 = t543;
    *(uint8_t*)0x7fff001fefe4 = t544;
    *(uint8_t*)0x7fff001fefe3 = t545;
    *(uint8_t*)0x7fff001fefe2 = t546;
    *(uint8_t*)0x7fff001fefe1 = t547;
    *(uint64_t*)0x7fff001fefe0 = v7840;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t548;
    *(uint8_t*)0x7fff001fefde = t549;
    *(uint8_t*)0x7fff001fefdd = t550;
    *(uint8_t*)0x7fff001fefdc = t551;
    *(uint8_t*)0x7fff001fefdb = t552;
    *(uint8_t*)0x7fff001fefda = t553;
    *(uint8_t*)0x7fff001fefd9 = t554;
    *(uint64_t*)0x7fff001fefd8 = v7838;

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
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;
```
