# Devirtualized pseudocode — chain driver_14039bb5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039bb5e` |
| seed | `0x60f8e2e55cbe7f1c` |
| insns_emulated | `3548` |
| expected_insns | `1209` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3271a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1111 |
| raw mem_writes | 5872 |
| stmts after lifting | 2513 |
| constant-only writes before fold | 1400 |
| constant-only writes after fold  | 1400 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 812 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3271a3
```

## CSE common sub-expressions

```
    t1 = (v4088 & v3953)
    t2 = (v4115 & v3953)
    t3 = (v4075 >> 0x27)
    t4 = zext<?>(v4150)
    t5 = zext<?>(v4153)
    t6 = (v4154 << 0x27)
    t7 = (v4117 - v4049)
    t8 = (v4169 + v4162)
    t9 = (v4257 * v3703)
   t10 = (v4274 & v3953)
   t11 = zext<?>(v4294)
   t12 = zext<?>(v4297)
   t13 = zext<?>(v4305)
   t14 = (v3949 + v4259)
   t15 = (v4316 - v4306)
   t16 = (v4318 + v4326)
   t17 = (v4336 >> 0x27)
   t18 = (v4259 + v4326)
   t19 = (v4358 & v3953)
   t20 = concat(0x0, ((v4376 == 1) ? 0x1 : 0x0))
   t21 = (v4328 & v3953)
   t22 = zext<?>(v4403)
   t23 = zext<?>(v4417)
   t24 = (v4356 - v4306)
   t25 = (v4426 & v4391)
   t26 = zext<?>(v4449)
   t27 = (v4450 << 0x27)
   t28 = (v4384 - v4191)
   t29 = (v4465 + v4458)
   t30 = (v4639 * v3809)
   t31 = (v4647 & v4645)
   t32 = (v4637 + v4662)
   t33 = zext<?>(v4673)
   t34 = zext<?>(v4681)
   t35 = (v4669 + v3949)
   t36 = (v4690 - v4682)
   t37 = concat(0x0, (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0))
   t38 = (v4692 & v4391)
   t39 = zext<?>(v4732)
   t40 = (v4741 - v4682)
   t41 = zext<?>(v4759)
   t42 = (v4760 << 0x27)
   t43 = (v4717 - v4487)
   t44 = (v4775 + v4768)
   t45 = (v4799 + 0x4)
   t46 = (v4801 & v4391)
   t47 = zext<?>(v4820)
   t48 = (v4821 << 0x27)
   t49 = (v4803 - v4487)
   t50 = (v4836 + v4829)
   t51 = zext<?>(v4924)
   t52 = zext<?>(v4927)
   t53 = zext<?>(v4935)
   t54 = (v4944 - v4936)
   t55 = (v4946 + v4954)
   t56 = (v4954 + v4922)
   t57 = (v4972 & v4391)
   t58 = concat(0x0, (((~(v4990) & ~(v4994)) == 1) ? 0x1 : 0x0))
   t59 = (v4964 - v4936)
   t60 = (v4998 & v4391)
   t61 = zext<?>(v5034)
   t62 = (v4956 & v4391)
   t63 = zext<?>(v5073)
   t64 = (v5074 << 0x27)
   t65 = (v5054 - v4487)
   t66 = (v5089 + v5082)
   t67 = (v5413 + v5406)
   t68 = (v5415 & v5329)
   t69 = zext<?>(v5440)
   t70 = (v5441 << 0x27)
   t71 = (v5423 - v4487)
   t72 = (v5456 + v5449)
   t73 = zext<?>(v5546)
   t74 = zext<?>(v5549)
   t75 = zext<?>(v5557)
   t76 = (v4314 - v5558)
   t77 = (v5566 + 0x54)
   t78 = (0x54 + v5544)
   t79 = (v5584 & v5329)
   t80 = concat(0x0, (((~(v5602) & ~(v5606)) == 1) ? 0x1 : 0x0))
   t81 = (v5582 - v5558)
   t82 = (v5610 & v5329)
   t83 = zext<?>(v5644)
   t84 = (v5574 & v5329)
   t85 = zext<?>(v5681)
   t86 = (v5682 << 0x27)
   t87 = (v5664 - v4487)
   t88 = (v5697 + v5690)
   t89 = zext<?>(v5719)
   t90 = zext<?>(v5726)
   t91 = zext<?>(v5734)
   t92 = zext<?>(v5742)
   t93 = (v5717 + v5727)
   t94 = (v3949 + v5751)
   t95 = (v5761 - v5743)
   t96 = concat(0x0, (((~(v5786) & ~(v5790)) == 1) ? 0x1 : 0x0))
   t97 = (v5769 & v5329)
   t98 = zext<?>(v5811)
   t99 = (v5820 - v5743)
  t100 = zext<?>(v5838)
  t101 = (v5839 << 0x27)
  t102 = (v5794 - v4487)
  t103 = (v5854 + v5847)
  t104 = (v6414 ^ v6410)
  t105 = (v6416 * v6410)
  t106 = (v6427 >> 0x3c)
  t107 = (v6436 >> 0x20)
  t108 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t109 = (v6454 ^ v6452)
  t110 = (v6456 * v6452)
  t111 = (v6467 >> 0x3c)
  t112 = (v6476 >> 0x20)
  t113 = (v6478 >> (zext<64>(extract<7:0>(v6469)) & 0x3f))
  t114 = (v6445 ^ v6423)
  t115 = (v6492 * v6410)
  t116 = (v6485 ^ v6463)
  t117 = (v6503 * v6452)
  t118 = (v6499 ^ v6510)
  t119 = (v6521 ^ v6514)
  t120 = (v6532 ^ v6530)
  t121 = (v6534 * v6530)
  t122 = (v6545 >> 0x3c)
  t123 = (v6554 >> 0x20)
  t124 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
  t125 = (v6563 ^ v6541)
  t126 = (v6570 * v6530)
  t127 = (v6577 ^ v6510)
  t128 = (v6588 ^ v6581)
  t129 = (v6599 ^ v6597)
  t130 = (v6601 * v6597)
  t131 = (v6612 >> 0x3c)
  t132 = (v6621 >> 0x20)
  t133 = (v6623 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
  t134 = (v6590 | v6523)
  t135 = (v6630 ^ v6608)
  t136 = (v6644 * v6597)
  t137 = (v6651 ^ v6510)
  t138 = (v6662 ^ v6655)
  t139 = (v6664 | v6637)
  t140 = concat(0x0, ((v6718 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6724)
  t142 = (v6747 ^ v6745)
  t143 = (v6749 * v6745)
  t144 = (v6760 >> 0x3c)
  t145 = (v6769 >> 0x20)
  t146 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t147 = (v6778 ^ v6756)
  t148 = (v6785 * v6745)
  t149 = (v6792 ^ v6510)
  t150 = (v6822 - v6814)
  t151 = (v6832 + v6824)
  t152 = (v6834 * v6732)
  t153 = (v6842 + v6814)
  t154 = (v7126 - v6888)
  t155 = (v7245 - v6888)
  t156 = (v7305 + v7255)
  t157 = (v7487 - v7479)
  t158 = (v7695 - v6888)
  t159 = (v7729 + v7721)
  t160 = (v7479 + v3690)
  t161 = (v7755 + v7747)
  t162 = zext<?>(v7853)
  t163 = (v7854 << 0x27)
  t164 = (v7862 + v5006)
  t165 = (v7877 * v7869)
  t166 = (v7879 + v7885)
  t167 = zext<?>(v7921)
  t168 = (v7922 << 0x27)
  t169 = (v7930 + v5618)
  t170 = (v7945 * v7937)
  t171 = (v7988 + v7980)
  t172 = (v7990 * v7998)
  t173 = (v7238 - v8004)
  t174 = (v8020 + v8012)
  t175 = (v7688 - v8004)
  t176 = (v8071 - v8044)
  t177 = (v8106 + v8098)
  t178 = concat(extract<63:8>(v8108), 0x62)
  t179 = (v8178 | v7998)
  t180 = (v8204 * v8185)
  t181 = (v8194 - v8212)
  t182 = (v8248 + v8240)
  t183 = (v8288 + v8280)
  t184 = (v8321 + v8313)
  t185 = (v8333 - v8331)
  t186 = (v8360 * v8331)
  t187 = (v7895 * v8382)
  t188 = (v8393 - v8389)
  t189 = (v7911 - v8389)
  t190 = (v8550 + v8542)
  t191 = (v8560 + v8542)
  t192 = (v8542 + v4259)
  t193 = (v8552 * v8136)
  t194 = (v8562 - v8578)
  t195 = (v8570 - v8578)
  t196 = (v8578 + v8540)
  t197 = (v8626 + v8618)
  t198 = (v8747 * v8736)
  t199 = (v8745 + v8755)
  t200 = (v8761 - v8755)
  t201 = (v8426 + v7829)
  t202 = (v8824 + v8816)
  t203 = (v8884 * v8494)
  t204 = (v8890 + v8886)
  t205 = (v8892 * v3796)
  t206 = (v8919 * v8187)
  t207 = (v8939 - v8931)
  t208 = (v8953 - v8931)
  t209 = (v9002 + v3690)
  t210 = (v9022 + v9020)
  t211 = (v9065 + v8212)
  t212 = (v9105 + v9097)
  t213 = (v9107 + v7769)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v3703)
  t299 = extract<55:48>(v3703)
  t300 = extract<47:40>(v3703)
  t301 = extract<39:32>(v3703)
  t302 = extract<31:24>(v3703)
  t303 = extract<23:16>(v3703)
  t304 = extract<15:8>(v3703)
  t305 = extract<63:56>(v3716)
  t306 = extract<55:48>(v3716)
  t307 = extract<47:40>(v3716)
  t308 = extract<39:32>(v3716)
  t309 = extract<31:24>(v3716)
  t310 = extract<23:16>(v3716)
  t311 = extract<15:8>(v3716)
  t312 = extract<63:56>(v3742)
  t313 = extract<55:48>(v3742)
  t314 = extract<47:40>(v3742)
  t315 = extract<39:32>(v3742)
  t316 = extract<31:24>(v3742)
  t317 = extract<23:16>(v3742)
  t318 = extract<15:8>(v3742)
  t319 = extract<63:56>(v3796)
  t320 = extract<55:48>(v3796)
  t321 = extract<47:40>(v3796)
  t322 = extract<39:32>(v3796)
  t323 = extract<31:24>(v3796)
  t324 = extract<23:16>(v3796)
  t325 = extract<15:8>(v3796)
  t326 = extract<63:56>(v3809)
  t327 = extract<55:48>(v3809)
  t328 = extract<47:40>(v3809)
  t329 = extract<39:32>(v3809)
  t330 = extract<31:24>(v3809)
  t331 = extract<23:16>(v3809)
  t332 = extract<15:8>(v3809)
  t333 = extract<63:56>(v3781)
  t334 = extract<55:48>(v3781)
  t335 = extract<47:40>(v3781)
  t336 = extract<39:32>(v3781)
  t337 = extract<31:24>(v3781)
  t338 = extract<23:16>(v3781)
  t339 = extract<15:8>(v3781)
  t340 = extract<63:56>(v4090)
  t341 = extract<55:48>(v4090)
  t342 = extract<47:40>(v4090)
  t343 = extract<39:32>(v4090)
  t344 = extract<31:24>(v4090)
  t345 = extract<23:16>(v4090)
  t346 = extract<15:8>(v4090)
  t347 = extract<63:56>(v4124)
  t348 = extract<55:48>(v4124)
  t349 = extract<47:40>(v4124)
  t350 = extract<39:32>(v4124)
  t351 = extract<31:24>(v4124)
  t352 = extract<23:16>(v4124)
  t353 = extract<15:8>(v4124)
  t354 = extract<31:0>(v4124)
  t355 = (v4150 + zext<?>(v4144))
  t356 = extract<63:56>(v4259)
  t357 = extract<55:48>(v4259)
  t358 = extract<47:40>(v4259)
  t359 = extract<39:32>(v4259)
  t360 = extract<31:24>(v4259)
  t361 = extract<23:16>(v4259)
  t362 = extract<15:8>(v4259)
  t363 = extract<63:56>(v4276)
  t364 = extract<55:48>(v4276)
  t365 = extract<47:40>(v4276)
  t366 = extract<39:32>(v4276)
  t367 = extract<31:24>(v4276)
  t368 = extract<23:16>(v4276)
  t369 = extract<15:8>(v4276)
  t370 = extract<31:0>(v4259)
  t371 = (v4294 & 0xb2)
  t372 = (v4297 + v4297)
  t373 = extract<63:56>(v4338)
  t374 = extract<55:48>(v4338)
  t375 = extract<47:40>(v4338)
  t376 = extract<39:32>(v4338)
  t377 = extract<31:24>(v4338)
  t378 = extract<23:16>(v4338)
  t379 = extract<15:8>(v4338)
  t380 = (v4360 - v4326)
  t381 = (v4384 - v3957)
  t382 = extract<31:0>((v4401 + v4338))
  t383 = extract<63:56>(v4404)
  t384 = extract<55:48>(v4404)
  t385 = extract<47:40>(v4404)
  t386 = extract<39:32>(v4404)
  t387 = extract<31:24>((v4401 + v4338))
  t388 = extract<23:16>((v4401 + v4338))
  t389 = extract<15:8>((v4401 + v4338))
  t390 = ((extract<31:0>(v4382) + v4403) + zext<?>(v4395))
  t391 = (v4360 - v4434)
  t392 = (v4417 - zext<?>(v4443))
  t393 = extract<63:56>(v4641)
  t394 = extract<55:48>(v4641)
  t395 = extract<47:40>(v4641)
  t396 = extract<39:32>(v4641)
  t397 = extract<31:24>(v4641)
  t398 = extract<23:16>(v4641)
  t399 = extract<15:8>(v4641)
  t400 = (0x1 & extract<31:0>(v4649))
  t401 = (v4673 + v4673)
  t402 = (v4662 - v4669)
  t403 = (v4717 - v3957)
  t404 = ((extract<31:0>(v4715) + 0xa4bf76) + zext<?>(v4726))
  t405 = (v4669 - v4743)
  t406 = (v4732 - zext<?>(v4753))
  t407 = (v4803 - v4090)
  t408 = (extract<31:0>(v4818) + zext<?>(v4812))
  t409 = extract<31:0>(v4922)
  t410 = (v4924 & 0xa6)
  t411 = (v4927 + v4927)
  t412 = (v4276 - v4974)
  t413 = extract<63:56>(v5006)
  t414 = extract<55:48>(v5006)
  t415 = extract<47:40>(v5006)
  t416 = extract<39:32>(v5006)
  t417 = extract<31:24>(v5006)
  t418 = extract<23:16>(v5006)
  t419 = extract<15:8>(v5006)
  t420 = (v4974 - v5006)
  t421 = (extract<31:0>(v5032) - zext<?>(v5026))
  t422 = extract<63:56>(v5035)
  t423 = extract<55:48>(v5035)
  t424 = extract<47:40>(v5035)
  t425 = extract<39:32>(v5035)
  t426 = extract<31:24>(v5034)
  t427 = extract<23:16>(v5034)
  t428 = extract<15:8>(v5034)
  t429 = (v5054 - v5063)
  t430 = ((v5034 + extract<31:0>((v4401 + v4338))) + zext<?>(v5067))
  t431 = (v5423 - v5406)
  t432 = (extract<31:0>(v5438) + zext<?>(v5432))
  t433 = extract<31:0>(v5544)
  t434 = (v5546 & 0x54)
  t435 = (v5549 + v5549)
  t436 = (v4276 - v5586)
  t437 = extract<63:56>(v5618)
  t438 = extract<55:48>(v5618)
  t439 = extract<47:40>(v5618)
  t440 = extract<39:32>(v5618)
  t441 = extract<31:24>(v5618)
  t442 = extract<23:16>(v5618)
  t443 = extract<15:8>(v5618)
  t444 = (v5586 - v5618)
  t445 = (extract<31:0>(v5608) - zext<?>(v5638))
  t446 = extract<63:56>(v5645)
  t447 = extract<55:48>(v5645)
  t448 = extract<47:40>(v5645)
  t449 = extract<39:32>(v5645)
  t450 = extract<31:24>(v5644)
  t451 = extract<23:16>(v5644)
  t452 = extract<15:8>(v5644)
  t453 = (v5664 - v5618)
  t454 = ((v4403 + v5644) + zext<?>(v5673))
  t455 = (extract<31:0>(v3716) * 0xd2f88595)
  t456 = (0xff & v5719)
  t457 = (v5719 & 0x3)
  t458 = (v5734 + v5734)
  t459 = (v5759 - v5751)
  t460 = (v5794 - v3957)
  t461 = ((extract<31:0>(v5792) + 0xa4bf76) + zext<?>(v5803))
  t462 = (v5751 - v5822)
  t463 = (v5811 - zext<?>(v5832))
  t464 = (extract<31:0>(v6722) & 0x1)
  t465 = extract<63:56>(v6725)
  t466 = extract<55:48>(v6725)
  t467 = extract<47:40>(v6725)
  t468 = extract<39:32>(v6725)
  t469 = extract<31:24>(v6724)
  t470 = extract<23:16>(v6724)
  t471 = extract<15:8>(v6724)
  t472 = extract<63:56>(v6796)
  t473 = extract<55:48>(v6796)
  t474 = extract<47:40>(v6796)
  t475 = extract<39:32>(v6796)
  t476 = extract<31:24>(v6796)
  t477 = extract<23:16>(v6796)
  t478 = extract<15:8>(v6796)
  t479 = extract<63:56>(v7769)
  t480 = extract<55:48>(v7769)
  t481 = extract<47:40>(v7769)
  t482 = extract<39:32>(v7769)
  t483 = extract<31:24>(v7769)
  t484 = extract<23:16>(v7769)
  t485 = extract<15:8>(v7769)
  t486 = (v5034 + extract<31:0>(v7849))
  t487 = (v5644 + extract<31:0>(v7849))
  t488 = extract<63:56>(v7947)
  t489 = extract<55:48>(v7947)
  t490 = extract<47:40>(v7947)
  t491 = extract<39:32>(v7947)
  t492 = extract<31:24>(v7947)
  t493 = extract<23:16>(v7947)
  t494 = extract<15:8>(v7947)
  t495 = extract<63:56>(v8044)
  t496 = extract<55:48>(v8044)
  t497 = extract<47:40>(v8044)
  t498 = extract<39:32>(v8044)
  t499 = extract<31:24>(v8044)
  t500 = extract<23:16>(v8044)
  t501 = extract<15:8>(v8044)
  t502 = extract<63:56>(v8212)
  t503 = extract<55:48>(v8212)
  t504 = extract<47:40>(v8212)
  t505 = extract<39:32>(v8212)
  t506 = extract<31:24>(v8212)
  t507 = extract<23:16>(v8212)
  t508 = extract<15:8>(v8212)
  t509 = extract<63:56>(v8650)
  t510 = extract<55:48>(v8650)
  t511 = extract<47:40>(v8650)
  t512 = extract<39:32>(v8650)
  t513 = extract<31:24>(v8650)
  t514 = extract<23:16>(v8650)
  t515 = extract<15:8>(v8650)
  t516 = extract<63:56>(v8640)
  t517 = extract<55:48>(v8640)
  t518 = extract<47:40>(v8640)
  t519 = extract<39:32>(v8640)
  t520 = extract<31:24>(v8640)
  t521 = extract<23:16>(v8640)
  t522 = extract<15:8>(v8640)
  t523 = extract<63:56>(v8686)
  t524 = extract<55:48>(v8686)
  t525 = extract<47:40>(v8686)
  t526 = extract<39:32>(v8686)
  t527 = extract<31:24>(v8686)
  t528 = extract<23:16>(v8686)
  t529 = extract<15:8>(v8686)
  t530 = extract<63:56>(v8789)
  t531 = extract<55:48>(v8789)
  t532 = extract<47:40>(v8789)
  t533 = extract<39:32>(v8789)
  t534 = extract<31:24>(v8789)
  t535 = extract<23:16>(v8789)
  t536 = extract<15:8>(v8789)
  t537 = extract<63:56>(v8834)
  t538 = extract<55:48>(v8834)
  t539 = extract<47:40>(v8834)
  t540 = extract<39:32>(v8834)
  t541 = extract<31:24>(v8834)
  t542 = extract<23:16>(v8834)
  t543 = extract<15:8>(v8834)
  t544 = extract<63:56>(v8900)
  t545 = extract<55:48>(v8900)
  t546 = extract<47:40>(v8900)
  t547 = extract<39:32>(v8900)
  t548 = extract<31:24>(v8900)
  t549 = extract<23:16>(v8900)
  t550 = extract<15:8>(v8900)
  t551 = extract<63:56>(v8983)
  t552 = extract<55:48>(v8983)
  t553 = extract<47:40>(v8983)
  t554 = extract<39:32>(v8983)
  t555 = extract<31:24>(v8983)
  t556 = extract<23:16>(v8983)
  t557 = extract<15:8>(v8983)
  t558 = extract<63:56>(v9032)
  t559 = extract<55:48>(v9032)
  t560 = extract<47:40>(v9032)
  t561 = extract<39:32>(v9032)
  t562 = extract<31:24>(v9032)
  t563 = extract<23:16>(v9032)
  t564 = extract<15:8>(v9032)
  t565 = extract<7:0>(v9181)
  t566 = (0x2 * extract<7:0>(v9181))
  t567 = (0x3 * extract<7:0>(v9181))
  t568 = (0x4 * extract<7:0>(v9181))
  t569 = (0x5 * extract<7:0>(v9181))
  t570 = (0x6 * extract<7:0>(v9181))
  t571 = (0x7 * extract<7:0>(v9181))
  t572 = (0x8 * extract<7:0>(v9181))
  t573 = (0x9 * extract<7:0>(v9181))
  t574 = (0xa * extract<7:0>(v9181))
  t575 = (0xb * extract<7:0>(v9181))
  t576 = (0xc * extract<7:0>(v9181))
  t577 = (0xd * extract<7:0>(v9181))
  t578 = (0xe * extract<7:0>(v9181))
  t579 = (0xf * extract<7:0>(v9181))
  t580 = (0x10 * extract<7:0>(v9181))
  t581 = (0x11 * extract<7:0>(v9181))
  t582 = (0x12 * extract<7:0>(v9181))
  t583 = (0x13 * extract<7:0>(v9181))
  t584 = (0x14 * extract<7:0>(v9181))
  t585 = (0x15 * extract<7:0>(v9181))
  t586 = (0x16 * extract<7:0>(v9181))
  t587 = (0x17 * extract<7:0>(v9181))
  t588 = (0x18 * extract<7:0>(v9181))
  t589 = (0x19 * extract<7:0>(v9181))
  t590 = (0x1a * extract<7:0>(v9181))
  t591 = (0x1b * extract<7:0>(v9181))
  t592 = (0x1c * extract<7:0>(v9181))
  t593 = (0x1d * extract<7:0>(v9181))
  t594 = (0x1e * extract<7:0>(v9181))
  t595 = (0x1f * extract<7:0>(v9181))
  t596 = (0x20 * extract<7:0>(v9181))
  t597 = (0x21 * extract<7:0>(v9181))
  t598 = (0x22 * extract<7:0>(v9181))
  t599 = (0x23 * extract<7:0>(v9181))
  t600 = (0x24 * extract<7:0>(v9181))
  t601 = (0x25 * extract<7:0>(v9181))
  t602 = (0x26 * extract<7:0>(v9181))
  t603 = (0x27 * extract<7:0>(v9181))
  t604 = (0x28 * extract<7:0>(v9181))
  t605 = (0x29 * extract<7:0>(v9181))
  t606 = (0x2a * extract<7:0>(v9181))
  t607 = (0x2b * extract<7:0>(v9181))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a54811: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140de32fd: mov rbp, rsp
    rbp = v2770;

    // 0x140de3307: mov r9, r12
    r9 = v2673;

    // 0x140de330a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140de3312: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140de3358: mov rdx, r8
    rdx = v2848;

    // 0x140de336b: imul r10, rdi
    r10 = v2862;

    // 0x140de339a: imul rdx, rdi
    rdx = v2931;

    // 0x140de33dd: add r12, rdx
    r12 = v2939;

    // 0x140de33f2: mov r10, rcx
    r10 = v3048;

    // 0x140de33f9: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x140de3400: mov rsi, rax
    rsi = v3063;

    // 0x140de3403: mov r8, rax
    r8 = v3063;

    // 0x140de341b: mov rax, rsi
    rax = v3080;

    // 0x140de3421: mov rcx, rax
    rcx = v3091;

    // 0x140de342b: add rdi, rdx
    rdi = v3092;

    // 0x140de3438: mov rsi, r8
    rsi = v3067;

    // 0x140de343e: mov r8, rsi
    r8 = v3114;

    // 0x140de344f: mov rax, rsi
    rax = v3114;

    // 0x140de3455: mov r11, rax
    r11 = v3134;

    // 0x140de3458: sub r8, rsi
    r8 = v3123;

    // 0x140de345b: add rdx, r8
    rdx = v3141;

    // 0x140de3473: add r11, rcx
    r11 = v3096;

    // 0x140de34ad: mov rax, r11
    rax = v3190;

    // 0x140de34ba: mov r14, r11
    r14 = v3190;

    // 0x140de34ec: mov r10, r11
    r10 = v3190;

    // 0x140de3503: mov rsi, r11
    rsi = v3190;

    // 0x140de3551: mov r8, rdx
    r8 = v3198;

    // 0x140de3561: mov r11, qword ptr [rbp - 0x10]
    r11 = v2796;

    // 0x140de35ab: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x140de35b2: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x140de35bc: mov r10, qword ptr [rdx + 8]
    r10 = v2048;

    // 0x140de35c7: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x140de35dd: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x140de35e8: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x140de3601: mov r13, qword ptr [rdx + 0x120]
    r13 = v2057;

    // 0x140de3616: mov r8, qword ptr [rdx + 0x150]
    r8 = v2403;

    // 0x140de3624: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x140de363c: mov r8, qword ptr [rbp - 0x48]
    r8 = v2885;

    // 0x140de3659: btr r9, 0x3f
    r9 = v3557;

    // 0x140de368d: add rcx, r9
    rcx = v3867;

    // 0x140de3690: mov rax, qword ptr [rbp - 0x18]
    rax = v3159;

    // 0x140de36b4: mov rdi, rbx
    rdi = v3949;

    // 0x140de36cf: mov rax, rsi
    rax = v3966;

    // 0x140de36d5: lea rcx, [rsi + rbx]
    rcx = v3949;

    // 0x140de36e0: mov rdx, rbx
    rdx = v3949;

    // 0x140de3701: mov r15, qword ptr [rbp - 0x40]
    r15 = v3048;

    // 0x140de370e: mov r14, r13
    r14 = v3781;

    // 0x140de3715: mov rax, r13
    rax = v3781;

    // 0x140de3718: and rax, r8
    rax = t1;

    // 0x140de3722: lea rax, [rcx + r13]
    rax = v3781;

    // 0x140de3726: and rax, r8
    rax = t2;

    // 0x140de3729: shr r14, 0x27
    r14 = t3;

    // 0x140de3734: mov ecx, r14d
    rcx = t4;

    // 0x140de3737: adc ecx, 0
    rcx = t5;

    // 0x140de373a: shl rcx, 0x27
    rcx = t6;

    // 0x140de373e: sub rax, r11
    rax = t7;

    // 0x140de3741: add rax, rcx
    rax = t8;

    // 0x140de374c: mov r14, r11
    r14 = v4049;

    // 0x140de377d: imul rdx, r10
    rdx = t9;

    // 0x140de3785: mov rax, rdx
    rax = v4259;

    // 0x140de3788: and rax, r8
    rax = t10;

    // 0x140de378f: mov ecx, edx
    rcx = t11;

    // 0x140de3791: and ecx, 0xb2
    rcx = t12;

    // 0x140de3797: add ecx, ecx
    rcx = t13;

    // 0x140de3799: lea r11, [rbx + rdx]
    r11 = t14;

    // 0x140de379d: mov rax, r11
    rax = v4314;

    // 0x140de37a0: sub rax, rcx
    rax = t15;

    // 0x140de37a9: add rax, r10
    rax = t16;

    // 0x140de37ac: mov rsi, rdx
    rsi = v4259;

    // 0x140de37af: shr rsi, 0x27
    rsi = t17;

    // 0x140de37b7: lea r12, [rdx + r10]
    r12 = t18;

    // 0x140de37bb: mov r13, r12
    r13 = v4356;

    // 0x140de37be: and r13, r8
    r13 = t19;

    // 0x140de37c7: setb r9b
    r9 = t20;

    // 0x140de37cb: and rax, r8
    rax = t21;

    // 0x140de37ce: mov r10, r8
    r10 = v3953;

    // 0x140de37d4: mov r8, qword ptr [rbp - 0x20]
    r8 = v4008;

    // 0x140de37d8: lea edx, [r8 + rsi]
    rdx = t22;

    // 0x140de37e0: adc r9d, edx
    r9 = t23;

    // 0x140de37e3: sub r12, rcx
    r12 = t24;

    // 0x140de37e6: and r12, r10
    r12 = t25;

    // 0x140de37ec: sbb r9d, 0
    r9 = t26;

    // 0x140de37f0: shl r9, 0x27
    r9 = t27;

    // 0x140de37f4: sub rax, r14
    rax = t28;

    // 0x140de37f7: add rax, r9
    rax = t29;

    // 0x140de3803: mov r13, r14
    r13 = v4191;

    // 0x140de3822: lea r9, [r14 + rbx]
    r9 = v3949;

    // 0x140de382a: sub rax, r12
    rax = v4521;

    // 0x140de382d: lea rsi, [rdx + r14]
    rsi = v4485;

    // 0x140de3846: mov rdx, rsi
    rdx = v4531;

    // 0x140de3849: sub rdx, r12
    rdx = v4584;

    // 0x140de386f: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t30;

    // 0x140de387c: mov rdx, rcx
    rdx = v4641;

    // 0x140de387f: mov r12, rcx
    r12 = v4641;

    // 0x140de3889: and rdx, rsi
    rdx = t31;

    // 0x140de388c: lea rsi, [rax + rdx]
    rsi = t32;

    // 0x140de3892: and ecx, r12d
    rcx = t33;

    // 0x140de3895: add ecx, ecx
    rcx = t34;

    // 0x140de3897: lea r12, [rsi + rbx]
    r12 = t35;

    // 0x140de389b: sub r12, rcx
    r12 = t36;

    // 0x140de38a3: seta al
    rax = t37;

    // 0x140de38a6: and r12, r10
    r12 = t38;

    // 0x140de38ac: adc eax, r8d
    rax = t39;

    // 0x140de38af: mov rdx, rsi
    rdx = v4669;

    // 0x140de38b2: sub rdx, rcx
    rdx = t40;

    // 0x140de38b8: sbb eax, 0
    rax = t41;

    // 0x140de38bb: shl rax, 0x27
    rax = t42;

    // 0x140de38bf: sub r12, r13
    r12 = t43;

    // 0x140de38c2: add r12, rax
    r12 = t44;

    // 0x140de38c5: mov rdi, r15
    rdi = v4067;

    // 0x140de38d1: mov r8, qword ptr [rbp - 0x68]
    r8 = v3781;

    // 0x140de38d5: lea r12, [r8 + rax*4]
    r12 = t45;

    // 0x140de38d9: and r12, r10
    r12 = t46;

    // 0x140de38e0: mov rax, qword ptr [rbp - 0x28]
    rax = v4124;

    // 0x140de38e4: adc eax, 0
    rax = t47;

    // 0x140de38e7: shl rax, 0x27
    rax = t48;

    // 0x140de38eb: sub r12, r13
    r12 = t49;

    // 0x140de38ee: add r12, rax
    r12 = t50;

    // 0x140de3919: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4259;

    // 0x140de391d: mov eax, ecx
    rax = t51;

    // 0x140de391f: and eax, 0xa6
    rax = t52;

    // 0x140de3924: add eax, eax
    rax = t53;

    // 0x140de3926: mov r15, r11
    r15 = v4314;

    // 0x140de3929: sub r15, rax
    r15 = t54;

    // 0x140de3931: add r15, rdx
    r15 = t55;

    // 0x140de3934: add rdx, rcx
    rdx = t56;

    // 0x140de3937: mov rcx, rdx
    rcx = v4964;

    // 0x140de393a: and rcx, r10
    rcx = t57;

    // 0x140de3943: seta sil
    rsi = t58;

    // 0x140de3947: sub rdx, rax
    rdx = t59;

    // 0x140de394a: and rdx, r10
    rdx = t60;

    // 0x140de3957: mov rax, rsi
    rax = v4996;

    // 0x140de395a: sbb eax, 0
    rax = t61;

    // 0x140de3964: and r15, r10
    r15 = t62;

    // 0x140de3967: mov r12, r10
    r12 = v4391;

    // 0x140de396a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3957;

    // 0x140de3971: adc eax, dword ptr [rbp - 0x38]
    rax = t63;

    // 0x140de3974: shl rax, 0x27
    rax = t64;

    // 0x140de3978: sub r15, r13
    r15 = t65;

    // 0x140de397b: add r15, rax
    r15 = t66;

    // 0x140de3987: lea rcx, [rax + r14]
    rcx = v5109;

    // 0x140de3997: sub r9, r10
    r9 = v5130;

    // 0x140de39a8: mov r15, qword ptr [rbp - 0x20]
    r15 = v4008;

    // 0x140de39af: mov rax, rcx
    rax = v5111;

    // 0x140de39b2: sub rax, r10
    rax = v5188;

    // 0x140de39f4: lea r12, [r14 + rbx]
    r12 = v3949;

    // 0x140de39fc: sub rax, rdx
    rax = v5288;

    // 0x140de39ff: lea rsi, [rcx + r14]
    rsi = v5241;

    // 0x140de3a0d: mov rcx, rsi
    rcx = v5298;

    // 0x140de3a10: sub rcx, rdx
    rcx = v5317;

    // 0x140de3a13: mov rdx, rcx
    rdx = v5319;

    // 0x140de3a49: mov rdx, r8
    rdx = v4799;

    // 0x140de3a4c: add rdx, rax
    rdx = t67;

    // 0x140de3a4f: and rdx, r9
    rdx = t68;

    // 0x140de3a55: mov rax, qword ptr [rbp - 0x28]
    rax = v4124;

    // 0x140de3a59: adc eax, 0
    rax = t69;

    // 0x140de3a5c: shl rax, 0x27
    rax = t70;

    // 0x140de3a60: sub rdx, r13
    rdx = t71;

    // 0x140de3a63: add rdx, rax
    rdx = t72;

    // 0x140de3a6e: mov rsi, rdx
    rsi = v5472;

    // 0x140de3a94: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4259;

    // 0x140de3a98: mov eax, ecx
    rax = t73;

    // 0x140de3a9a: and eax, 0x54
    rax = t74;

    // 0x140de3a9d: add eax, eax
    rax = t75;

    // 0x140de3a9f: sub r11, rax
    r11 = t76;

    // 0x140de3aa2: add r11, 0x54
    r11 = t77;

    // 0x140de3aa6: lea rdx, [rcx + 0x54]
    rdx = t78;

    // 0x140de3aaa: mov rcx, rdx
    rcx = v5582;

    // 0x140de3aad: and rcx, r9
    rcx = t79;

    // 0x140de3ab6: seta sil
    rsi = t80;

    // 0x140de3aba: sub rdx, rax
    rdx = t81;

    // 0x140de3abd: and rdx, r9
    rdx = t82;

    // 0x140de3ac7: sbb esi, 0
    rsi = t83;

    // 0x140de3ace: and r11, r9
    r11 = t84;

    // 0x140de3ad4: mov rax, qword ptr [rbp - 0x38]
    rax = v4404;

    // 0x140de3ad8: adc eax, esi
    rax = t85;

    // 0x140de3ada: shl rax, 0x27
    rax = t86;

    // 0x140de3ade: sub r11, r13
    r11 = t87;

    // 0x140de3ae1: add r11, rax
    r11 = t88;

    // 0x140de3aed: imul ecx, dword ptr [rbp - 0xb0], 0xd2f88595
    rcx = t89;

    // 0x140de3afc: and edx, ecx
    rdx = t90;

    // 0x140de3afe: and ecx, eax
    rcx = t91;

    // 0x140de3b00: add ecx, ecx
    rcx = t92;

    // 0x140de3b02: add rax, rdx
    rax = t93;

    // 0x140de3b05: mov rsi, rdx
    rsi = v5727;

    // 0x140de3b08: add rbx, rax
    rbx = t94;

    // 0x140de3b0b: sub rbx, rcx
    rbx = t95;

    // 0x140de3b13: seta dl
    rdx = t96;

    // 0x140de3b16: and rbx, r9
    rbx = t97;

    // 0x140de3b1d: mov r11, r15
    r11 = v5178;

    // 0x140de3b20: adc edx, r11d
    rdx = t98;

    // 0x140de3b23: mov rsi, rax
    rsi = v5751;

    // 0x140de3b26: sub rsi, rcx
    rsi = t99;

    // 0x140de3b2c: sbb edx, 0
    rdx = t100;

    // 0x140de3b2f: shl rdx, 0x27
    rdx = t101;

    // 0x140de3b33: sub rbx, r13
    rbx = t102;

    // 0x140de3b36: add rbx, rdx
    rbx = t103;

    // 0x140de3b3d: mov r15, rdi
    r15 = v4791;

    // 0x140de3b4f: sub r12, rcx
    r12 = v5895;

    // 0x140de3b52: add r14, rax
    r14 = v5876;

    // 0x140de3b5d: mov rax, r14
    rax = v5911;

    // 0x140de3b60: sub rax, rcx
    rax = v5936;

    // 0x140de3b63: mov rcx, rax
    rcx = v5938;

    // 0x140de3b8c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3063;

    // 0x140de3b93: mov rdx, r8
    rdx = v6019;

    // 0x140de3b96: xor rdx, rax
    rdx = v6017;

    // 0x140de3b9d: mov rcx, rdx
    rcx = v6030;

    // 0x140de3ba4: mov rsi, rdx
    rsi = v6030;

    // 0x140de3bb1: mov r10, rsi
    r10 = v6059;

    // 0x140de3bbe: mov rdi, r8
    rdi = v6019;

    // 0x140de3bc1: xor rdi, rsi
    rdi = v6068;

    // 0x140de3bc8: mov rcx, rdi
    rcx = v6079;

    // 0x140de3bcf: mov rdx, rdi
    rdx = v6079;

    // 0x140de3bee: mov rsi, r8
    rsi = v6019;

    // 0x140de3bf1: mov r9, r8
    r9 = v6019;

    // 0x140de3bf4: xor rsi, rax
    rsi = v6123;

    // 0x140de3bfb: mov rcx, rsi
    rcx = v6136;

    // 0x140de3c02: mov r8, rsi
    r8 = v6136;

    // 0x140de3c2d: mov rsi, r9
    rsi = v6127;

    // 0x140de3c30: xor rsi, rax
    rsi = v6192;

    // 0x140de3c37: mov rcx, rsi
    rcx = v6203;

    // 0x140de3c3e: mov r8, rsi
    r8 = v6203;

    // 0x140de3c45: shr r8, cl
    r8 = v6218;

    // 0x140de3c8e: mov r8, r9
    r8 = v6127;

    // 0x140de3c91: xor r8, rdi
    r8 = v6318;

    // 0x140de3c98: mov rcx, r8
    rcx = v6329;

    // 0x140de3c9f: mov r10, r8
    r10 = v6329;

    // 0x140de3cca: mov rbx, rcx
    rbx = v6390;

    // 0x140de3cdb: mov r9, qword ptr [rbp - 0x60]
    r9 = v3742;

    // 0x140de3cdf: mov r8, r9
    r8 = v6412;

    // 0x140de3ce2: xor r8, rsi
    r8 = t104;

    // 0x140de3ce5: imul r8, rsi
    r8 = t105;

    // 0x140de3ce9: mov rcx, r8
    rcx = v6423;

    // 0x140de3cec: shr rcx, 0x3c
    rcx = t106;

    // 0x140de3cf0: mov rdi, r8
    rdi = v6423;

    // 0x140de3cf3: shr rdi, 0x20
    rdi = t107;

    // 0x140de3cf7: shr rdi, cl
    rdi = t108;

    // 0x140de3d04: mov r11, r9
    r11 = v6412;

    // 0x140de3d07: xor r11, r10
    r11 = t109;

    // 0x140de3d0a: imul r11, r10
    r11 = t110;

    // 0x140de3d0e: mov rcx, r11
    rcx = v6463;

    // 0x140de3d11: shr rcx, 0x3c
    rcx = t111;

    // 0x140de3d15: mov rdx, r11
    rdx = v6463;

    // 0x140de3d18: shr rdx, 0x20
    rdx = t112;

    // 0x140de3d1c: shr rdx, cl
    rdx = t113;

    // 0x140de3d1f: xor rdi, r8
    rdi = t114;

    // 0x140de3d22: imul rdi, rsi
    rdi = t115;

    // 0x140de3d26: xor rdx, r11
    rdx = t116;

    // 0x140de3d29: imul rdx, r10
    rdx = t117;

    // 0x140de3d2d: xor rdi, rdx
    rdi = t118;

    // 0x140de3d3a: xor rsi, rdi
    rsi = t119;

    // 0x140de3d47: mov r8, r9
    r8 = v6412;

    // 0x140de3d4a: xor r8, rdi
    r8 = t120;

    // 0x140de3d4d: imul r8, rdi
    r8 = t121;

    // 0x140de3d51: mov rcx, r8
    rcx = v6541;

    // 0x140de3d54: shr rcx, 0x3c
    rcx = t122;

    // 0x140de3d58: mov r10, r8
    r10 = v6541;

    // 0x140de3d5b: shr r10, 0x20
    r10 = t123;

    // 0x140de3d5f: shr r10, cl
    r10 = t124;

    // 0x140de3d62: xor r10, r8
    r10 = t125;

    // 0x140de3d65: imul r10, rdi
    r10 = t126;

    // 0x140de3d69: xor r10, rdx
    r10 = t127;

    // 0x140de3d76: xor rdi, r10
    rdi = t128;

    // 0x140de3d83: mov r10, r9
    r10 = v6412;

    // 0x140de3d86: xor r10, r8
    r10 = t129;

    // 0x140de3d89: imul r10, r8
    r10 = t130;

    // 0x140de3d8d: mov rcx, r10
    rcx = v6608;

    // 0x140de3d90: shr rcx, 0x3c
    rcx = t131;

    // 0x140de3d94: mov r11, r10
    r11 = v6608;

    // 0x140de3d97: shr r11, 0x20
    r11 = t132;

    // 0x140de3d9b: shr r11, cl
    r11 = t133;

    // 0x140de3d9e: or rdi, rsi
    rdi = t134;

    // 0x140de3da1: xor r11, r10
    r11 = t135;

    // 0x140de3da4: imul r11, r8
    r11 = t136;

    // 0x140de3da8: xor r11, rdx
    r11 = t137;

    // 0x140de3db5: xor rcx, r11
    rcx = t138;

    // 0x140de3dbc: mov r15, qword ptr [rbp - 0x10]
    r15 = v2796;

    // 0x140de3dc3: mov r8, qword ptr [rbp - 0x70]
    r8 = v2838;

    // 0x140de3dd8: sub rsi, rax
    rsi = v6699;

    // 0x140de3ddb: imul rsi, r10
    rsi = v6701;

    // 0x140de3ddf: or rcx, rdi
    rcx = t139;

    // 0x140de3de7: sete cl
    rcx = t140;

    // 0x140de3dea: and ecx, r8d
    rcx = t141;

    // 0x140de3ded: mov r10, rcx
    r10 = v6725;

    // 0x140de3dfe: mov r8, r9
    r8 = v6412;

    // 0x140de3e01: xor r8, rdi
    r8 = t142;

    // 0x140de3e04: imul r8, rdi
    r8 = t143;

    // 0x140de3e08: mov rcx, r8
    rcx = v6756;

    // 0x140de3e0b: shr rcx, 0x3c
    rcx = t144;

    // 0x140de3e0f: mov r9, r8
    r9 = v6756;

    // 0x140de3e12: shr r9, 0x20
    r9 = t145;

    // 0x140de3e16: shr r9, cl
    r9 = t146;

    // 0x140de3e19: xor r9, r8
    r9 = t147;

    // 0x140de3e1c: imul r9, rdi
    r9 = t148;

    // 0x140de3e20: xor r9, rdx
    r9 = t149;

    // 0x140de3e27: add rsi, rax
    rsi = v6709;

    // 0x140de3e2a: mov rax, r9
    rax = v6796;

    // 0x140de3e2d: sub rax, rsi
    rax = t150;

    // 0x140de3e3a: add r13, rax
    r13 = t151;

    // 0x140de3e3d: imul r13, r10
    r13 = t152;

    // 0x140de3e4b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3729;

    // 0x140de3e52: mov rdi, r8
    rdi = v6848;

    // 0x140de3e5c: mov rcx, rdi
    rcx = v6859;

    // 0x140de3e63: mov rdx, rdi
    rdx = v6859;

    // 0x140de3e6d: add r13, rsi
    r13 = t153;

    // 0x140de3e81: mov rdi, r8
    rdi = v6848;

    // 0x140de3e8b: mov rcx, rdi
    rcx = v6918;

    // 0x140de3e92: mov rsi, rdi
    rsi = v6918;

    // 0x140de3ebd: mov r10, r8
    r10 = v6848;

    // 0x140de3ec7: mov rcx, r10
    rcx = v6985;

    // 0x140de3ece: mov rdx, r10
    rdx = v6985;

    // 0x140de3eec: mov r10, r8
    r10 = v6848;

    // 0x140de3ef6: mov rcx, r10
    rcx = v7043;

    // 0x140de3efd: mov r11, r10
    r11 = v7043;

    // 0x140de3f2e: mov r11, qword ptr [rbp - 8]
    r11 = v2960;

    // 0x140de3f42: sub r9, r13
    r9 = t154;

    // 0x140de3f62: mov r10, r8
    r10 = v6848;

    // 0x140de3f6c: mov rcx, r10
    rcx = v7180;

    // 0x140de3f73: mov r14, r10
    r14 = v7180;

    // 0x140de3f91: mov r10, r14
    r10 = v7238;

    // 0x140de3f94: sub r10, r13
    r10 = t155;

    // 0x140de3f97: sub r10, r9
    r10 = v7247;

    // 0x140de3fa4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5245;

    // 0x140de3fa8: mov rbx, rsi
    rbx = v7265;

    // 0x140de3fab: xor rbx, r11
    rbx = v7263;

    // 0x140de3fb2: mov rcx, rbx
    rcx = v7276;

    // 0x140de3fb9: mov rdi, rbx
    rdi = v7276;

    // 0x140de3fc0: shr rdi, cl
    rdi = v7291;

    // 0x140de3fcd: add r8, r10
    r8 = t156;

    // 0x140de3fe1: mov r11, rsi
    r11 = v7265;

    // 0x140de3fe4: xor r11, r10
    r11 = v7326;

    // 0x140de3feb: mov rcx, r11
    rcx = v7337;

    // 0x140de3ff2: mov rbx, r11
    rbx = v7337;

    // 0x140de3ff9: shr rbx, cl
    rbx = v7352;

    // 0x140de401d: mov rbx, rsi
    rbx = v7265;

    // 0x140de4020: xor rbx, r11
    rbx = v7393;

    // 0x140de4027: mov rcx, rbx
    rcx = v7404;

    // 0x140de402e: mov r15, rbx
    r15 = v7404;

    // 0x140de4053: mov rax, qword ptr [rbp - 0x10]
    rax = v2796;

    // 0x140de405a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3048;

    // 0x140de4065: add r11, r13
    r11 = v6888;

    // 0x140de4072: sub rbx, r11
    rbx = t157;

    // 0x140de4095: mov rax, rsi
    rax = v7265;

    // 0x140de4098: xor rax, r15
    rax = v7523;

    // 0x140de409f: mov rcx, rax
    rcx = v7534;

    // 0x140de40a6: mov r12, rax
    r12 = v7534;

    // 0x140de40d1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6259;

    // 0x140de40f9: xor rsi, r10
    rsi = v7639;

    // 0x140de4100: mov rcx, rsi
    rcx = v7648;

    // 0x140de4107: mov r12, rsi
    r12 = v7648;

    // 0x140de411b: mov rcx, r12
    rcx = v7688;

    // 0x140de411e: sub rcx, r13
    rcx = t158;

    // 0x140de4121: sub rcx, r9
    rcx = v7697;

    // 0x140de4124: sub rcx, r8
    rcx = v7705;

    // 0x140de4127: sub rcx, rbx
    rcx = v7713;

    // 0x140de4134: add rdx, rcx
    rdx = t159;

    // 0x140de4137: add r11, qword ptr [rbp - 0xe0]
    r11 = t160;

    // 0x140de413e: add r11, rbx
    r11 = v7739;

    // 0x140de414b: add rcx, r11
    rcx = t161;

    // 0x140de4152: add rcx, rdx
    rcx = v7757;

    // 0x140de4176: mov rax, qword ptr [rbp - 0x10]
    rax = v2796;

    // 0x140de4191: mov rdx, rcx
    rdx = v7829;

    // 0x140de419b: mov rax, qword ptr [rbp - 0x78]
    rax = v4338;

    // 0x140de419f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5035;

    // 0x140de41a6: add ecx, eax
    rcx = t162;

    // 0x140de41a8: shl rcx, 0x27
    rcx = t163;

    // 0x140de41ac: add rcx, qword ptr [rbp - 0x110]
    rcx = t164;

    // 0x140de41bd: imul r11, rcx
    r11 = t165;

    // 0x140de41ce: mov r9, qword ptr [rbp - 0x80]
    r9 = v3768;

    // 0x140de41d2: add r9, r13
    r9 = v7885;

    // 0x140de41d5: add r11, r13
    r11 = t166;

    // 0x140de41d8: add r13, qword ptr [rbp - 0x88]
    r13 = v7885;

    // 0x140de41df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5645;

    // 0x140de41e3: add ecx, eax
    rcx = t167;

    // 0x140de41e5: shl rcx, 0x27
    rcx = t168;

    // 0x140de41e9: add rcx, qword ptr [rbp - 0x28]
    rcx = t169;

    // 0x140de41f7: imul rax, rcx
    rax = t170;

    // 0x140de420d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6390;

    // 0x140de4215: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6796;

    // 0x140de4219: sub rsi, rax
    rsi = v7978;

    // 0x140de4226: add rcx, rsi
    rcx = t171;

    // 0x140de4229: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6725;

    // 0x140de422d: imul rcx, rsi
    rcx = t172;

    // 0x140de4231: add rcx, rax
    rcx = v8000;

    // 0x140de4234: sub r14, rcx
    r14 = t173;

    // 0x140de4241: add rax, r14
    rax = t174;

    // 0x140de4244: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7209;

    // 0x140de424f: sub r12, rcx
    r12 = t175;

    // 0x140de4252: add rcx, rax
    rcx = v8004;

    // 0x140de4259: sub r12, rax
    r12 = v8036;

    // 0x140de4266: sub rax, rcx
    rax = t176;

    // 0x140de4269: mov r8, qword ptr [rbp - 0x100]
    r8 = v7497;

    // 0x140de4278: sub r12, rax
    r12 = v8063;

    // 0x140de4285: add rax, r12
    rax = t177;

    // 0x140de4288: mov r12, rax
    r12 = v8108;

    // 0x140de428b: mov al, byte ptr [rbp - 0x90]
    rax = t178;

    // 0x140de4291: or al, byte ptr [rbp - 0x98]
    rax = t178;

    // 0x140de429f: or r14, rsi
    r14 = v7998;

    // 0x140de42ac: mov rcx, rdx
    rcx = v7972;

    // 0x140de42bd: add rdx, rax
    rdx = v8151;

    // 0x140de42c0: mov r15, qword ptr [rbp - 0x30]
    r15 = v6681;

    // 0x140de42c4: imul rdx, r15
    rdx = v8153;

    // 0x140de42cf: or r15, rcx
    r15 = v8161;

    // 0x140de42d2: mov rcx, rsi
    rcx = v7998;

    // 0x140de42d5: or r15, rsi
    r15 = t179;

    // 0x140de42e8: imul rsi, rcx
    rsi = t180;

    // 0x140de42f0: mov rcx, rdi
    rcx = v8030;

    // 0x140de42f3: mov rbx, rdi
    rbx = v8030;

    // 0x140de42f6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7136;

    // 0x140de42fa: or rbx, rdx
    rbx = v8231;

    // 0x140de42fd: sub rax, rsi
    rax = t181;

    // 0x140de430a: add rsi, rax
    rsi = t182;

    // 0x140de4315: or rcx, r8
    rcx = v8081;

    // 0x140de4318: sub rax, rsi
    rax = v8240;

    // 0x140de4325: add rsi, rax
    rsi = t183;

    // 0x140de4333: sub rax, rsi
    rax = v8280;

    // 0x140de4340: add r10, rax
    r10 = t184;

    // 0x140de4343: mov rax, qword ptr [rbp - 0xb0]
    rax = v3716;

    // 0x140de434a: mov rsi, qword ptr [rbp - 8]
    rsi = v7790;

    // 0x140de434e: sub rsi, rax
    rsi = t185;

    // 0x140de4351: mov rcx, r8
    rcx = v8081;

    // 0x140de4366: imul rdx, rax
    rdx = t186;

    // 0x140de436a: sub rdx, rsi
    rdx = v8362;

    // 0x140de436d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7621;

    // 0x140de4375: mov rdi, rbx
    rdi = v8233;

    // 0x140de4378: or rdi, r15
    rdi = v8187;

    // 0x140de437b: imul r9, rdi
    r9 = t187;

    // 0x140de437f: mov rax, r11
    rax = v7903;

    // 0x140de4382: sub rax, r9
    rax = t188;

    // 0x140de438d: sub r13, r9
    r13 = t189;

    // 0x140de4390: mov r11, r9
    r11 = v8389;

    // 0x140de4393: sub r13, rax
    r13 = v8418;

    // 0x140de439a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3783;

    // 0x140de43a1: mov r9, qword ptr [rbp - 0x10]
    r9 = v7947;

    // 0x140de43a5: sub r9, rax
    r9 = v8442;

    // 0x140de43be: sub rsi, r9
    rsi = v8469;

    // 0x140de43c1: mov r9, r8
    r9 = v8374;

    // 0x140de43c8: or rdi, rcx
    rdi = v8382;

    // 0x140de43cb: or rdi, r8
    rdi = v8487;

    // 0x140de43e1: or r9, rcx
    r9 = v8343;

    // 0x140de43ee: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7809;

    // 0x140de43f8: mov r12, qword ptr [rbp - 0x120]
    r12 = v3703;

    // 0x140de43ff: add r12, rax
    r12 = t190;

    // 0x140de4402: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3796;

    // 0x140de4409: add rcx, rax
    rcx = t191;

    // 0x140de440c: add rax, qword ptr [rbp - 0x48]
    rax = t192;

    // 0x140de4410: imul r12, r14
    r12 = t193;

    // 0x140de4414: sub rcx, r12
    rcx = t194;

    // 0x140de4417: sub rax, r12
    rax = t195;

    // 0x140de441a: add r12, r8
    r12 = t196;

    // 0x140de4421: sub rax, rcx
    rax = v8590;

    // 0x140de4424: add r12, rcx
    r12 = v8598;

    // 0x140de4431: add rcx, r12
    rcx = t197;

    // 0x140de4438: add rcx, rax
    rcx = v8628;

    // 0x140de443b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x140de4442: mov rax, qword ptr [rbp - 0x40]
    rax = v7769;

    // 0x140de444f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3716;

    // 0x140de4456: mov rcx, qword ptr [rbp - 8]
    rcx = v8345;

    // 0x140de445a: add rax, rcx
    rax = v8674;

    // 0x140de445d: add rdx, rax
    rdx = v8678;

    // 0x140de4465: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3729;

    // 0x140de447e: add rax, rdx
    rax = v8705;

    // 0x140de4486: or r14, rbx
    r14 = v8136;

    // 0x140de4489: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3063;

    // 0x140de4490: mov rax, qword ptr [rbp - 0x128]
    rax = v3867;

    // 0x140de449a: imul rcx, r14
    rcx = t198;

    // 0x140de449e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5245;

    // 0x140de44a5: add rax, rcx
    rax = t199;

    // 0x140de44a8: sub r10, rcx
    r10 = t200;

    // 0x140de44af: add r10, rax
    r10 = v8769;

    // 0x140de44ba: add r11, qword ptr [rbp - 0xe8]
    r11 = t201;

    // 0x140de44c1: add r11, qword ptr [rbp - 0x78]
    r11 = v8808;

    // 0x140de44cf: add rax, r11
    rax = t202;

    // 0x140de44d2: add rax, r13
    rax = v8826;

    // 0x140de44dd: mov rax, qword ptr [rbp - 0xa8]
    rax = v3783;

    // 0x140de44e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8452;

    // 0x140de44e8: add rax, rcx
    rax = v8855;

    // 0x140de44eb: add rsi, rax
    rsi = v8857;

    // 0x140de4500: imul rax, rdi
    rax = t203;

    // 0x140de450e: add rcx, rax
    rcx = t204;

    // 0x140de4511: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t205;

    // 0x140de4521: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3809;

    // 0x140de4528: mov rax, qword ptr [rbp - 0x130]
    rax = v3826;

    // 0x140de452f: sub rcx, rax
    rcx = v8915;

    // 0x140de4532: imul rcx, r15
    rcx = t206;

    // 0x140de4536: add rcx, rax
    rcx = v8927;

    // 0x140de4539: mov rax, rdx
    rax = v8705;

    // 0x140de453c: sub rax, rcx
    rax = t207;

    // 0x140de4543: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4641;

    // 0x140de454a: sub rdx, rcx
    rdx = t208;

    // 0x140de454d: sub rdx, rax
    rdx = v8955;

    // 0x140de4554: add rax, rcx
    rax = v8931;

    // 0x140de4557: add rax, rdx
    rax = v8975;

    // 0x140de4562: mov rax, qword ptr [rbp - 0x38]
    rax = v8044;

    // 0x140de4566: add rax, qword ptr [rbp - 0xe0]
    rax = t209;

    // 0x140de456d: add rax, qword ptr [rbp - 0x28]
    rax = v9004;

    // 0x140de4571: mov rcx, rax
    rcx = v9012;

    // 0x140de457e: add rax, rcx
    rax = t210;

    // 0x140de4581: add rax, qword ptr [rbp - 0x80]
    rax = v9024;

    // 0x140de459c: add rax, qword ptr [rbp - 0x138]
    rax = v3755;

    // 0x140de45aa: add rax, qword ptr [rbp - 0x30]
    rax = t211;

    // 0x140de45ae: add rax, qword ptr [rbp - 0x20]
    rax = v9073;

    // 0x140de45b2: add rax, qword ptr [rbp - 0x90]
    rax = v9081;

    // 0x140de45b9: add rax, qword ptr [rbp - 0x88]
    rax = v9089;

    // 0x140de45ca: add rcx, rax
    rcx = t212;

    // 0x140de45cd: add rcx, qword ptr [rbp - 0x40]
    rcx = t213;

    // 0x140de45d8: pop rbp
    rbp = v2057;

    // 0x140399ccd: mov rsp, r12
    rsp = v8648;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8640;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8686;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8717;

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
    rax = v8789;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8834;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8865;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8900;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8983;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399cdd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x14039bb75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a54822: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a54833: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140de32fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140de3331: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x17634cccfe5ea365;

    // 0x140de3347: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x17634cccfe5ea366;

    // 0x140de336f: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2838;

    // 0x140de3376: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x140de33aa: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf306c1d14bbbc0b2;

    // 0x140de33b1: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2960;

    // 0x140de33c2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x140de33ec: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa411bf9dc937949c;

    // 0x140de33f5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x140de3406: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3063;

    // 0x140de3468: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3159;

    // 0x140de3479: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140de34ca: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de34d0: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x125fd7;

    // 0x140de3523: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de352c: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x32179;

    // 0x140de3583: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xffe52d30;

    // 0x140de3598: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de35a5: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de35b5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xe8;
    *(uint8_t*)0x7fff001fed56 = 0xd4;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0xd5;
    *(uint8_t*)0x7fff001fed51 = 0x42;
    *(uint64_t*)0x7fff001fed50 = v3690;

    // 0x140de35c0: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t298;
    *(uint8_t*)0x7fff001fed16 = t299;
    *(uint8_t*)0x7fff001fed15 = t300;
    *(uint8_t*)0x7fff001fed14 = t301;
    *(uint8_t*)0x7fff001fed13 = t302;
    *(uint8_t*)0x7fff001fed12 = t303;
    *(uint8_t*)0x7fff001fed11 = t304;
    *(uint64_t*)0x7fff001fed10 = v3703;

    // 0x140de35cb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t305;
    *(uint8_t*)0x7fff001fed86 = t306;
    *(uint8_t*)0x7fff001fed85 = t307;
    *(uint8_t*)0x7fff001fed84 = t308;
    *(uint8_t*)0x7fff001fed83 = t309;
    *(uint8_t*)0x7fff001fed82 = t310;
    *(uint8_t*)0x7fff001fed81 = t311;
    *(uint64_t*)0x7fff001fed80 = v3716;

    // 0x140de35d6: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3729;

    // 0x140de35e4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t312;
    *(uint8_t*)0x7fff001fedd6 = t313;
    *(uint8_t*)0x7fff001fedd5 = t314;
    *(uint8_t*)0x7fff001fedd4 = t315;
    *(uint8_t*)0x7fff001fedd3 = t316;
    *(uint8_t*)0x7fff001fedd2 = t317;
    *(uint8_t*)0x7fff001fedd1 = t318;
    *(uint64_t*)0x7fff001fedd0 = v3742;

    // 0x140de35ef: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3755;

    // 0x140de35fd: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3768;

    // 0x140de360f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3783;

    // 0x140de361d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t319;
    *(uint8_t*)0x7fff001fed5e = t320;
    *(uint8_t*)0x7fff001fed5d = t321;
    *(uint8_t*)0x7fff001fed5c = t322;
    *(uint8_t*)0x7fff001fed5b = t323;
    *(uint8_t*)0x7fff001fed5a = t324;
    *(uint8_t*)0x7fff001fed59 = t325;
    *(uint64_t*)0x7fff001fed58 = v3796;

    // 0x140de362b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t326;
    *(uint8_t*)0x7fff001fed6e = t327;
    *(uint8_t*)0x7fff001fed6d = t328;
    *(uint8_t*)0x7fff001fed6c = t329;
    *(uint8_t*)0x7fff001fed6b = t330;
    *(uint8_t*)0x7fff001fed6a = t331;
    *(uint8_t*)0x7fff001fed69 = t332;
    *(uint64_t*)0x7fff001fed68 = v3809;

    // 0x140de3644: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3826;

    // 0x140de3661: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xeb;
    *(uint8_t*)0x7fff001fed0e = 0x4b;
    *(uint8_t*)0x7fff001fed0d = 0x40;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint8_t*)0x7fff001fed0b = 0x2f;
    *(uint8_t*)0x7fff001fed0a = 0x32;
    *(uint8_t*)0x7fff001fed09 = 0x5f;
    *(uint64_t*)0x7fff001fed08 = v3867;

    // 0x140de3694: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v3924;

    // 0x140de36c8: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3966;

    // 0x140de36e7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4008;

    // 0x140de36eb: cmp rcx, rax
    *(bytes<0>*)<sym> = v3992;

    // 0x140de3711: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v3781;

    // 0x140de371b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t340;
    *(uint8_t*)0x7fff001fede6 = t341;
    *(uint8_t*)0x7fff001fede5 = t342;
    *(uint8_t*)0x7fff001fede4 = t343;
    *(uint8_t*)0x7fff001fede3 = t344;
    *(uint8_t*)0x7fff001fede2 = t345;
    *(uint8_t*)0x7fff001fede1 = t346;
    *(uint64_t*)0x7fff001fede0 = v4090;

    // 0x140de372d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v4124;

    // 0x140de3731: cmp rax, rcx
    *(bytes<0>*)<sym> = v4117;

    // 0x140de3734: mov ecx, r14d
    *(bytes<0>*)<sym> = t354;

    // 0x140de3737: adc ecx, 0
    *(bytes<0>*)<sym> = t355;

    // 0x140de3762: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140de3781: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v4259;

    // 0x140de378b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t363;
    *(uint8_t*)0x7fff001fee1e = t364;
    *(uint8_t*)0x7fff001fee1d = t365;
    *(uint8_t*)0x7fff001fee1c = t366;
    *(uint8_t*)0x7fff001fee1b = t367;
    *(uint8_t*)0x7fff001fee1a = t368;
    *(uint8_t*)0x7fff001fee19 = t369;
    *(uint64_t*)0x7fff001fee18 = v4276;

    // 0x140de378f: mov ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x140de3791: and ecx, 0xb2
    *(bytes<0>*)<sym> = t371;

    // 0x140de3797: add ecx, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x140de37b3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v4338;

    // 0x140de37c4: cmp r13, r10
    *(bytes<0>*)<sym> = t380;

    // 0x140de37d1: cmp rax, rdi
    *(bytes<0>*)<sym> = t381;

    // 0x140de37d8: lea edx, [r8 + rsi]
    *(bytes<0>*)<sym> = t382;

    // 0x140de37dc: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v4404;

    // 0x140de37e0: adc r9d, edx
    *(bytes<0>*)<sym> = t390;

    // 0x140de37e9: cmp r13, r12
    *(bytes<0>*)<sym> = t391;

    // 0x140de37ec: sbb r9d, 0
    *(bytes<0>*)<sym> = t392;

    // 0x140de3833: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de383c: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140de383f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3957;

    // 0x140de384c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de3882: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t393;
    *(uint8_t*)0x7fff001fed1e = t394;
    *(uint8_t*)0x7fff001fed1d = t395;
    *(uint8_t*)0x7fff001fed1c = t396;
    *(uint8_t*)0x7fff001fed1b = t397;
    *(uint8_t*)0x7fff001fed1a = t398;
    *(uint8_t*)0x7fff001fed19 = t399;
    *(uint64_t*)0x7fff001fed18 = v4641;

    // 0x140de3892: and ecx, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x140de3895: add ecx, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x140de38a0: cmp rdx, rsi
    *(bytes<0>*)<sym> = t402;

    // 0x140de38a9: cmp r12, rdi
    *(bytes<0>*)<sym> = t403;

    // 0x140de38ac: adc eax, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x140de38b5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t405;

    // 0x140de38b8: sbb eax, 0
    *(bytes<0>*)<sym> = t406;

    // 0x140de38dc: cmp r12, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t407;

    // 0x140de38e4: adc eax, 0
    *(bytes<0>*)<sym> = t408;

    // 0x140de390a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140de391d: mov eax, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x140de391f: and eax, 0xa6
    *(bytes<0>*)<sym> = t410;

    // 0x140de3924: add eax, eax
    *(bytes<0>*)<sym> = t411;

    // 0x140de393f: cmp qword ptr [rbp - 0x18], rcx
    *(bytes<0>*)<sym> = t412;

    // 0x140de394d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t413;
    *(uint8_t*)0x7fff001fed26 = t414;
    *(uint8_t*)0x7fff001fed25 = t415;
    *(uint8_t*)0x7fff001fed24 = t416;
    *(uint8_t*)0x7fff001fed23 = t417;
    *(uint8_t*)0x7fff001fed22 = t418;
    *(uint8_t*)0x7fff001fed21 = t419;
    *(uint64_t*)0x7fff001fed20 = v5006;

    // 0x140de3954: cmp rcx, rdx
    *(bytes<0>*)<sym> = t420;

    // 0x140de395a: sbb eax, 0
    *(bytes<0>*)<sym> = t421;

    // 0x140de395d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v5035;

    // 0x140de396e: cmp r15, rsi
    *(bytes<0>*)<sym> = t429;

    // 0x140de3971: adc eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t430;

    // 0x140de399c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de39a5: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x2;

    // 0x140de39b5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de39e0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5245;

    // 0x140de3a06: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de3a26: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x4b0fc6a400;

    // 0x140de3a2c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de3a52: cmp rdx, rax
    *(bytes<0>*)<sym> = t431;

    // 0x140de3a59: adc eax, 0
    *(bytes<0>*)<sym> = t432;

    // 0x140de3a85: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140de3a90: mov dword ptr [rsi + r13], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x3;
    *(uint32_t*)0x7fff001fed78 = 0x3;

    // 0x140de3a98: mov eax, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x140de3a9a: and eax, 0x54
    *(bytes<0>*)<sym> = t434;

    // 0x140de3a9d: add eax, eax
    *(bytes<0>*)<sym> = t435;

    // 0x140de3ab2: cmp qword ptr [rbp - 0x18], rcx
    *(bytes<0>*)<sym> = t436;

    // 0x140de3ac0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v5618;

    // 0x140de3ac4: cmp rcx, rdx
    *(bytes<0>*)<sym> = t444;

    // 0x140de3ac7: sbb esi, 0
    *(bytes<0>*)<sym> = t445;

    // 0x140de3aca: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v5645;

    // 0x140de3ad1: cmp r11, rdx
    *(bytes<0>*)<sym> = t453;

    // 0x140de3ad8: adc eax, esi
    *(bytes<0>*)<sym> = t454;

    // 0x140de3aed: imul ecx, dword ptr [rbp - 0xb0], 0xd2f88595
    *(bytes<0>*)<sym> = t455;

    // 0x140de3afc: and edx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x140de3afe: and ecx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x140de3b00: add ecx, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x140de3b10: cmp rsi, rax
    *(bytes<0>*)<sym> = t459;

    // 0x140de3b19: cmp rbx, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t460;

    // 0x140de3b20: adc edx, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x140de3b29: cmp rax, rsi
    *(bytes<0>*)<sym> = t462;

    // 0x140de3b2c: sbb edx, 0
    *(bytes<0>*)<sym> = t463;

    // 0x140de3b57: cmp rax, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de3b6c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4b0fc6a400;

    // 0x140de3b72: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140de3c63: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6259;

    // 0x140de3c6a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6274;

    // 0x140de3cbd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x821b3c1e70473425;

    // 0x140de3ccd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6390;

    // 0x140de3dca: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6681;

    // 0x140de3dea: and ecx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x140de3df0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v6725;

    // 0x140de3e23: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t472;
    *(uint8_t*)0x7fff001fedd6 = t473;
    *(uint8_t*)0x7fff001fedd5 = t474;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint8_t*)0x7fff001fedd3 = t476;
    *(uint8_t*)0x7fff001fedd2 = t477;
    *(uint8_t*)0x7fff001fedd1 = t478;
    *(uint64_t*)0x7fff001fedd0 = v6796;

    // 0x140de3f48: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7136;

    // 0x140de3f80: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7209;

    // 0x140de4079: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7497;

    // 0x140de40c7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5f863bf5605a4d9c;

    // 0x140de40d9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7602;

    // 0x140de40eb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7621;

    // 0x140de4155: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t479;
    *(uint8_t*)0x7fff001fedf6 = t480;
    *(uint8_t*)0x7fff001fedf5 = t481;
    *(uint8_t*)0x7fff001fedf4 = t482;
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
    *(uint64_t*)0x7fff001fedf0 = v7769;

    // 0x140de4168: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7790;

    // 0x140de417d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xf8;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0x3d;
    *(uint8_t*)0x7fff001fed43 = 0x44;
    *(uint8_t*)0x7fff001fed42 = 0x81;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v7809;

    // 0x140de4194: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe8;
    *(uint8_t*)0x7fff001fed4e = 0xba;
    *(uint8_t*)0x7fff001fed4d = 0x21;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x6b;
    *(uint8_t*)0x7fff001fed4a = 0xeb;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v7829;

    // 0x140de41a6: add ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140de41e3: add ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x140de41fb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v7947;

    // 0x140de4255: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v8044;

    // 0x140de4274: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8083;

    // 0x140de42c8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xfa;
    *(uint8_t*)0x7fff001fed9e = 0x37;
    *(uint8_t*)0x7fff001fed9d = 0x33;
    *(uint8_t*)0x7fff001fed9c = 0xba;
    *(uint8_t*)0x7fff001fed9b = 0x29;
    *(uint8_t*)0x7fff001fed9a = 0xc0;
    *(uint8_t*)0x7fff001fed99 = 0x38;
    *(uint64_t*)0x7fff001fed98 = v8163;

    // 0x140de42ec: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t502;
    *(uint8_t*)0x7fff001fee06 = t503;
    *(uint8_t*)0x7fff001fee05 = t504;
    *(uint8_t*)0x7fff001fee04 = t505;
    *(uint8_t*)0x7fff001fee03 = t506;
    *(uint8_t*)0x7fff001fee02 = t507;
    *(uint8_t*)0x7fff001fee01 = t508;
    *(uint64_t*)0x7fff001fee00 = v8212;

    // 0x140de4311: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8258;

    // 0x140de432c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8298;

    // 0x140de4358: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8345;

    // 0x140de4389: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8403;

    // 0x140de43ac: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8452;

    // 0x140de43d2: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8501;

    // 0x140de43da: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8516;

    // 0x140de4446: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v8650;

    // 0x140de444a: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v8640;

    // 0x140de4460: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v8686;

    // 0x140de4481: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8717;

    // 0x140de44b2: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v8789;

    // 0x140de44d5: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t537;
    *(uint8_t*)0x7fff001fef4e = t538;
    *(uint8_t*)0x7fff001fef4d = t539;
    *(uint8_t*)0x7fff001fef4c = t540;
    *(uint8_t*)0x7fff001fef4b = t541;
    *(uint8_t*)0x7fff001fef4a = t542;
    *(uint8_t*)0x7fff001fef49 = t543;
    *(uint64_t*)0x7fff001fef48 = v8834;

    // 0x140de44ee: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8865;

    // 0x140de4519: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v8900;

    // 0x140de455a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t551;
    *(uint8_t*)0x7fff001fefb6 = t552;
    *(uint8_t*)0x7fff001fefb5 = t553;
    *(uint8_t*)0x7fff001fefb4 = t554;
    *(uint8_t*)0x7fff001fefb3 = t555;
    *(uint8_t*)0x7fff001fefb2 = t556;
    *(uint8_t*)0x7fff001fefb1 = t557;
    *(uint64_t*)0x7fff001fefb0 = v8983;

    // 0x140de4585: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v9032;

    // 0x140399cd0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140399cd5;

    // 0x140399cdd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140399ce1;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t565;
    *(uint8_t*)0xeb4b40642f325fd7 = t565;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t566;
    *(uint8_t*)0xeb4b40642f325fd7 = t566;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t567;
    *(uint8_t*)0xeb4b40642f325fd7 = t567;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t568;
    *(uint8_t*)0xeb4b40642f325fd7 = t568;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t569;
    *(uint8_t*)0xeb4b40642f325fd7 = t569;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t570;
    *(uint8_t*)0xeb4b40642f325fd7 = t570;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t571;
    *(uint8_t*)0xeb4b40642f325fd7 = t571;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t572;
    *(uint8_t*)0xeb4b40642f325fd7 = t572;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t573;
    *(uint8_t*)0xeb4b40642f325fd7 = t573;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t574;
    *(uint8_t*)0xeb4b40642f325fd7 = t574;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t575;
    *(uint8_t*)0xeb4b40642f325fd7 = t575;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t576;
    *(uint8_t*)0xeb4b40642f325fd7 = t576;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t577;
    *(uint8_t*)0xeb4b40642f325fd7 = t577;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t578;
    *(uint8_t*)0xeb4b40642f325fd7 = t578;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t579;
    *(uint8_t*)0xeb4b40642f325fd7 = t579;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t580;
    *(uint8_t*)0xeb4b40642f325fd7 = t580;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t581;
    *(uint8_t*)0xeb4b40642f325fd7 = t581;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t582;
    *(uint8_t*)0xeb4b40642f325fd7 = t582;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t583;
    *(uint8_t*)0xeb4b40642f325fd7 = t583;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t584;
    *(uint8_t*)0xeb4b40642f325fd7 = t584;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t585;
    *(uint8_t*)0xeb4b40642f325fd7 = t585;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t586;
    *(uint8_t*)0xeb4b40642f325fd7 = t586;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t587;
    *(uint8_t*)0xeb4b40642f325fd7 = t587;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t588;
    *(uint8_t*)0xeb4b40642f325fd7 = t588;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t589;
    *(uint8_t*)0xeb4b40642f325fd7 = t589;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t590;
    *(uint8_t*)0xeb4b40642f325fd7 = t590;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t591;
    *(uint8_t*)0xeb4b40642f325fd7 = t591;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t592;
    *(uint8_t*)0xeb4b40642f325fd7 = t592;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t593;
    *(uint8_t*)0xeb4b40642f325fd7 = t593;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t594;
    *(uint8_t*)0xeb4b40642f325fd7 = t594;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t595;
    *(uint8_t*)0xeb4b40642f325fd7 = t595;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t596;
    *(uint8_t*)0xeb4b40642f325fd7 = t596;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t597;
    *(uint8_t*)0xeb4b40642f325fd7 = t597;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t598;
    *(uint8_t*)0xeb4b40642f325fd7 = t598;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t599;
    *(uint8_t*)0xeb4b40642f325fd7 = t599;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t600;
    *(uint8_t*)0xeb4b40642f325fd7 = t600;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t601;
    *(uint8_t*)0xeb4b40642f325fd7 = t601;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t602;
    *(uint8_t*)0xeb4b40642f325fd7 = t602;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t603;
    *(uint8_t*)0xeb4b40642f325fd7 = t603;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t604;
    *(uint8_t*)0xeb4b40642f325fd7 = t604;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t605;
    *(uint8_t*)0xeb4b40642f325fd7 = t605;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t606;
    *(uint8_t*)0xeb4b40642f325fd7 = t606;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t607;
    *(uint8_t*)0xeb4b40642f325fd7 = t607;
```
