# Devirtualized pseudocode — chain driver_14047a23c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a23c` |
| seed | `0x2b1ed3cec2e56c54` |
| insns_emulated | `1852` |
| expected_insns | `1708` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1669 |
| raw mem_writes | 1969 |
| stmts after lifting | 3638 |
| constant-only writes before fold | 2435 |
| constant-only writes after fold  | 2435 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1603 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4526 - v4524)
    t2 = (v4545 - v4538)
    t3 = (v4555 + v4547)
    t4 = (v4524 - v4565)
    t5 = (v4538 + v4567)
    t6 = (v4583 + v4575)
    t7 = (v4585 + v4595)
    t8 = (v4618 + v4528)
    t9 = (v4609 + v4567)
   t10 = (v4632 + v4634)
   t11 = (v4636 + v4628)
   t12 = (v4652 - v4142)
   t13 = (v4662 + v4654)
   t14 = (v4142 + v4567)
   t15 = (v4680 + v4672)
   t16 = (v4682 + v4690)
   t17 = (v4704 - v4714)
   t18 = (v4729 + v4721)
   t19 = (v4710 + v4567)
   t20 = (v4714 + v4567)
   t21 = (v4757 + v4749)
   t22 = (v4759 + v4767)
   t23 = (v5442 ^ v5438)
   t24 = (v5444 * v5438)
   t25 = (v5455 >> 0x3c)
   t26 = (v5464 >> 0x20)
   t27 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t28 = (v5482 ^ v5480)
   t29 = (v5486 * v5480)
   t30 = (v5497 >> 0x3c)
   t31 = (v5506 >> 0x20)
   t32 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
   t33 = (v5473 ^ v5451)
   t34 = (v5522 * v5438)
   t35 = (v5515 ^ v5493)
   t36 = (v5533 * v5480)
   t37 = (v5546 - v5544)
   t38 = (v5540 ^ v5529)
   t39 = concat(0x0, ((v5578 == 0) ? 0x1 : 0x0))
   t40 = concat(0xa8e8c995b59d1d, ((v5578 == 1) ? 0x1 : 0x0))
   t41 = (v5601 ^ v5599)
   t42 = (v5603 * v5599)
   t43 = (v5614 >> 0x3c)
   t44 = (v5623 >> 0x20)
   t45 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t46 = (v5632 ^ v5610)
   t47 = (v5639 * v5599)
   t48 = (v5646 ^ v5529)
   t49 = concat(0x0, ((v5679 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
   t51 = (v5744 ^ v5742)
   t52 = (v5746 * v5742)
   t53 = (v5757 >> 0x3c)
   t54 = (v5766 >> 0x20)
   t55 = (v5768 >> (zext<64>(extract<7:0>(v5759)) & 0x3f))
   t56 = (v5775 ^ v5753)
   t57 = (v5791 * v5742)
   t58 = zext<?>(v5802)
   t59 = concat(extract<63:8>(v5803), (((v5679 == 1) ? 0x1 : 0x0) & ((v5578 == 1) ? 0x1 : 0x0)))
   t60 = (v5798 ^ v5529)
   t61 = concat(0x0, ((v5834 == 0) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v5834 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5983)
   t64 = zext<?>(v5986)
   t65 = (v6005 * v5987)
   t66 = (v6020 - v6007)
   t67 = (v6007 + v6409)
   t68 = concat(extract<63:8>(v6007), 0x0)
   t69 = zext<?>(v6753)
   t70 = concat(extract<63:8>(v6754), 0x0)
   t71 = (v6781 ^ v6779)
   t72 = (v6783 * v6779)
   t73 = (v6794 >> 0x3c)
   t74 = (v6803 >> 0x20)
   t75 = (v6805 >> (zext<64>(extract<7:0>(v6796)) & 0x3f))
   t76 = (v6812 ^ v6790)
   t77 = (v6819 * v6779)
   t78 = (v6826 ^ v5529)
   t79 = (v6900 + v6892)
   t80 = (v6933 + v6914)
   t81 = (v8147 * v8149)
   t82 = (v8151 - v8155)
   t83 = (v8171 + v8163)
   t84 = (v8149 - v8187)
   t85 = (v8195 + v8203)
   t86 = zext<?>(v8544)
   t87 = concat(extract<63:8>(v8545), (((v5834 == 1) ? 0x1 : 0x0) & ((v5578 == 1) ? 0x1 : 0x0)))
   t88 = zext<?>(v8555)
   t89 = zext<?>(v8560)
   t90 = concat(extract<63:8>(v8556), 0x0)
   t91 = (v9022 * v9024)
   t92 = (v9026 - v9030)
   t93 = (v9046 * v9024)
   t94 = (v9048 - v9052)
   t95 = (v9084 - v9030)
   t96 = (v9086 + v4133)
   t97 = (v9159 - v9030)
   t98 = (v9151 + v9177)
   t99 = (v9367 | v5958)
  t100 = (v9376 | v9369)
  t101 = (v9378 | v9396)
  t102 = (v9412 | v9394)
  t103 = (v9426 * v9419)
  t104 = (v9432 + v9428)
  t105 = (v9434 * v3445)
  t106 = (v9779 * v9419)
  t107 = (v9785 + v9781)
  t108 = (v9787 * v3523)
  t109 = (v9828 + v9830)
  t110 = (v9876 * v9030)
  t111 = (v9954 * v9928)
  t112 = (v9988 * v9928)
  t113 = (v10022 * v9928)
  t114 = (v10068 * v9419)
  t115 = (v10074 + v10070)
  t116 = (v10076 * v3562)
  t117 = (v11149 + v11151)
  t118 = (v11177 + v11175)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v3380)
  t204 = extract<55:48>(v3380)
  t205 = extract<47:40>(v3380)
  t206 = extract<39:32>(v3380)
  t207 = extract<31:24>(v3380)
  t208 = extract<23:16>(v3380)
  t209 = extract<15:8>(v3380)
  t210 = extract<63:56>(v3419)
  t211 = extract<55:48>(v3419)
  t212 = extract<47:40>(v3419)
  t213 = extract<39:32>(v3419)
  t214 = extract<31:24>(v3419)
  t215 = extract<23:16>(v3419)
  t216 = extract<15:8>(v3419)
  t217 = extract<63:56>(v3445)
  t218 = extract<55:48>(v3445)
  t219 = extract<47:40>(v3445)
  t220 = extract<39:32>(v3445)
  t221 = extract<31:24>(v3445)
  t222 = extract<23:16>(v3445)
  t223 = extract<15:8>(v3445)
  t224 = extract<63:56>(v3458)
  t225 = extract<55:48>(v3458)
  t226 = extract<47:40>(v3458)
  t227 = extract<39:32>(v3458)
  t228 = extract<31:24>(v3458)
  t229 = extract<23:16>(v3458)
  t230 = extract<15:8>(v3458)
  t231 = extract<63:56>(v3510)
  t232 = extract<55:48>(v3510)
  t233 = extract<47:40>(v3510)
  t234 = extract<39:32>(v3510)
  t235 = extract<31:24>(v3510)
  t236 = extract<23:16>(v3510)
  t237 = extract<15:8>(v3510)
  t238 = extract<63:56>(v3523)
  t239 = extract<55:48>(v3523)
  t240 = extract<47:40>(v3523)
  t241 = extract<39:32>(v3523)
  t242 = extract<31:24>(v3523)
  t243 = extract<23:16>(v3523)
  t244 = extract<15:8>(v3523)
  t245 = extract<63:56>(v3536)
  t246 = extract<55:48>(v3536)
  t247 = extract<47:40>(v3536)
  t248 = extract<39:32>(v3536)
  t249 = extract<31:24>(v3536)
  t250 = extract<23:16>(v3536)
  t251 = extract<15:8>(v3536)
  t252 = extract<63:56>(v3549)
  t253 = extract<55:48>(v3549)
  t254 = extract<47:40>(v3549)
  t255 = extract<39:32>(v3549)
  t256 = extract<31:24>(v3549)
  t257 = extract<23:16>(v3549)
  t258 = extract<15:8>(v3549)
  t259 = extract<63:56>(v3562)
  t260 = extract<55:48>(v3562)
  t261 = extract<47:40>(v3562)
  t262 = extract<39:32>(v3562)
  t263 = extract<31:24>(v3562)
  t264 = extract<23:16>(v3562)
  t265 = extract<15:8>(v3562)
  t266 = extract<63:56>(v3601)
  t267 = extract<55:48>(v3601)
  t268 = extract<47:40>(v3601)
  t269 = extract<39:32>(v3601)
  t270 = extract<31:24>(v3601)
  t271 = extract<23:16>(v3601)
  t272 = extract<15:8>(v3601)
  t273 = (v5556 - v5563)
  t274 = ((v5578 == 1) ? 0x1 : 0x0)
  t275 = (v5650 - v5657)
  t276 = extract<31:0>(v5729)
  t277 = (v5812 - v5819)
  t278 = ((v5834 == 1) ? 0x1 : 0x0)
  t279 = extract<31:0>(v5973)
  t280 = (((v5679 == 1) ? 0x1 : 0x0) & ((v5578 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v5982)
  t282 = (v5983 & extract<31:0>(v5973))
  t283 = extract<63:56>(v5987)
  t284 = extract<55:48>(v5987)
  t285 = extract<47:40>(v5987)
  t286 = extract<39:32>(v5987)
  t287 = extract<31:24>(v5986)
  t288 = extract<23:16>(v5986)
  t289 = extract<15:8>(v5986)
  t290 = extract<31:0>(v6689)
  t291 = extract<63:56>(v6830)
  t292 = extract<55:48>(v6830)
  t293 = extract<47:40>(v6830)
  t294 = extract<39:32>(v6830)
  t295 = extract<31:24>(v6830)
  t296 = extract<23:16>(v6830)
  t297 = extract<15:8>(v6830)
  t298 = (((v5834 == 1) ? 0x1 : 0x0) & ((v5578 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8554)
  t300 = (extract<31:0>(v8558) & v8555)
  t301 = extract<63:56>(v9094)
  t302 = extract<55:48>(v9094)
  t303 = extract<47:40>(v9094)
  t304 = extract<39:32>(v9094)
  t305 = extract<31:24>(v9094)
  t306 = extract<23:16>(v9094)
  t307 = extract<15:8>(v9094)
  t308 = extract<63:56>(v9215)
  t309 = extract<55:48>(v9215)
  t310 = extract<47:40>(v9215)
  t311 = extract<39:32>(v9215)
  t312 = extract<31:24>(v9215)
  t313 = extract<23:16>(v9215)
  t314 = extract<15:8>(v9215)
  t315 = extract<63:56>(v9442)
  t316 = extract<55:48>(v9442)
  t317 = extract<47:40>(v9442)
  t318 = extract<39:32>(v9442)
  t319 = extract<31:24>(v9442)
  t320 = extract<23:16>(v9442)
  t321 = extract<15:8>(v9442)
  t322 = extract<63:56>(v9610)
  t323 = extract<55:48>(v9610)
  t324 = extract<47:40>(v9610)
  t325 = extract<39:32>(v9610)
  t326 = extract<31:24>(v9610)
  t327 = extract<23:16>(v9610)
  t328 = extract<15:8>(v9610)
  t329 = extract<63:56>(v9795)
  t330 = extract<55:48>(v9795)
  t331 = extract<47:40>(v9795)
  t332 = extract<39:32>(v9795)
  t333 = extract<31:24>(v9795)
  t334 = extract<23:16>(v9795)
  t335 = extract<15:8>(v9795)
  t336 = extract<63:56>(v10084)
  t337 = extract<55:48>(v10084)
  t338 = extract<47:40>(v10084)
  t339 = extract<39:32>(v10084)
  t340 = extract<31:24>(v10084)
  t341 = extract<23:16>(v10084)
  t342 = extract<15:8>(v10084)
  t343 = extract<63:56>(v10292)
  t344 = extract<55:48>(v10292)
  t345 = extract<47:40>(v10292)
  t346 = extract<39:32>(v10292)
  t347 = extract<31:24>(v10292)
  t348 = extract<23:16>(v10292)
  t349 = extract<15:8>(v10292)
  t350 = extract<63:56>(v9916)
  t351 = extract<55:48>(v9916)
  t352 = extract<47:40>(v9916)
  t353 = extract<39:32>(v9916)
  t354 = extract<31:24>(v9916)
  t355 = extract<23:16>(v9916)
  t356 = extract<15:8>(v9916)
  t357 = extract<63:56>(v10060)
  t358 = extract<55:48>(v10060)
  t359 = extract<47:40>(v10060)
  t360 = extract<39:32>(v10060)
  t361 = extract<31:24>(v10060)
  t362 = extract<23:16>(v10060)
  t363 = extract<15:8>(v10060)
  t364 = extract<63:56>(v10577)
  t365 = extract<55:48>(v10577)
  t366 = extract<47:40>(v10577)
  t367 = extract<39:32>(v10577)
  t368 = extract<31:24>(v10577)
  t369 = extract<23:16>(v10577)
  t370 = extract<15:8>(v10577)
  t371 = extract<63:56>(v11574)
  t372 = extract<55:48>(v11574)
  t373 = extract<47:40>(v11574)
  t374 = extract<39:32>(v11574)
  t375 = extract<31:24>(v11574)
  t376 = extract<23:16>(v11574)
  t377 = extract<15:8>(v11574)
  t378 = extract<63:56>(v11550)
  t379 = extract<55:48>(v11550)
  t380 = extract<47:40>(v11550)
  t381 = extract<39:32>(v11550)
  t382 = extract<31:24>(v11550)
  t383 = extract<23:16>(v11550)
  t384 = extract<15:8>(v11550)
  t385 = extract<63:56>(v11572)
  t386 = extract<55:48>(v11572)
  t387 = extract<47:40>(v11572)
  t388 = extract<39:32>(v11572)
  t389 = extract<31:24>(v11572)
  t390 = extract<23:16>(v11572)
  t391 = extract<15:8>(v11572)
  t392 = extract<63:56>(v11558)
  t393 = extract<55:48>(v11558)
  t394 = extract<47:40>(v11558)
  t395 = extract<39:32>(v11558)
  t396 = extract<31:24>(v11558)
  t397 = extract<23:16>(v11558)
  t398 = extract<15:8>(v11558)
  t399 = extract<63:56>(v11590)
  t400 = extract<55:48>(v11590)
  t401 = extract<47:40>(v11590)
  t402 = extract<39:32>(v11590)
  t403 = extract<31:24>(v11590)
  t404 = extract<23:16>(v11590)
  t405 = extract<15:8>(v11590)
  t406 = extract<63:56>(v11588)
  t407 = extract<55:48>(v11588)
  t408 = extract<47:40>(v11588)
  t409 = extract<39:32>(v11588)
  t410 = extract<31:24>(v11588)
  t411 = extract<23:16>(v11588)
  t412 = extract<15:8>(v11588)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d4d37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14102b986: mov rbp, rsp
    rbp = v2770;

    // 0x14102b990: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14102b998: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14102b9c7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14102b9f1: mov rcx, rdx
    rcx = v2864;

    // 0x14102b9f4: mov r15, rdx
    r15 = v2864;

    // 0x14102ba19: mov r8, rcx
    r8 = v2916;

    // 0x14102ba1c: mov r10, rcx
    r10 = v2916;

    // 0x14102ba1f: xor r8, rdi
    r8 = v2918;

    // 0x14102ba26: mov rcx, r8
    rcx = v2931;

    // 0x14102ba2d: mov rsi, r8
    rsi = v2931;

    // 0x14102ba44: mov r9, r10
    r9 = v2922;

    // 0x14102ba47: mov r11, r10
    r11 = v2922;

    // 0x14102ba4a: xor r9, r8
    r9 = v2967;

    // 0x14102ba51: mov rcx, r9
    rcx = v2980;

    // 0x14102ba58: mov r10, r9
    r10 = v2980;

    // 0x14102ba70: mov r9, r10
    r9 = v3020;

    // 0x14102ba93: mov rdi, r11
    rdi = v2971;

    // 0x14102ba96: mov r14, r11
    r14 = v2971;

    // 0x14102baa0: xor rdi, rsi
    rdi = v3054;

    // 0x14102baa7: mov rcx, rdi
    rcx = v3078;

    // 0x14102baae: mov r8, rdi
    r8 = v3078;

    // 0x14102bac2: mov r11, r9
    r11 = v3031;

    // 0x14102bae9: mov r8, r14
    r8 = v3058;

    // 0x14102baec: xor r8, rdi
    r8 = v3157;

    // 0x14102baf3: mov rcx, r8
    rcx = v3168;

    // 0x14102bafa: mov r9, r8
    r9 = v3168;

    // 0x14102bb31: mov rdi, r12
    rdi = v2673;

    // 0x14102bb3b: mov r14, rbx
    r14 = v2792;

    // 0x14102bb57: imul rdx, r8
    rdx = v2908;

    // 0x14102bb6f: mov rdx, r15
    rdx = v2885;

    // 0x14102bb92: mov r12, qword ptr [rbp - 0x30]
    r12 = v2827;

    // 0x14102bb9a: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x14102bba4: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x14102bbc2: mov rdx, qword ptr [rdi + 0x30]
    rdx = v2050;

    // 0x14102bbd8: mov rdx, qword ptr [rdi + 0x50]
    rdx = v2054;

    // 0x14102bbe3: mov rdx, qword ptr [rdi + 0x88]
    rdx = v2058;

    // 0x14102bbee: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2390;

    // 0x14102bc12: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v2051;

    // 0x14102bc20: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x14102bc2e: mov rdx, qword ptr [rdi + 0x100]
    rdx = v2055;

    // 0x14102bc3c: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2057;

    // 0x14102bc4a: mov rdx, qword ptr [rdi + 0x150]
    rdx = v2403;

    // 0x14102bc74: mov rdx, qword ptr [rdi + 0x170]
    rdx = v2049;

    // 0x14102bcac: mov rdi, rcx
    rdi = v3640;

    // 0x14102bcaf: mov r10, rcx
    r10 = v3640;

    // 0x14102bcb2: xor rdi, rdx
    rdi = v3642;

    // 0x14102bcb9: mov rcx, rdi
    rcx = v3655;

    // 0x14102bcc0: mov r11, rdi
    r11 = v3655;

    // 0x14102bcca: mov r9, r10
    r9 = v3646;

    // 0x14102bccd: mov rbx, r10
    rbx = v3646;

    // 0x14102bcda: xor r9, r10
    r9 = v3688;

    // 0x14102bce1: mov rcx, r9
    rcx = v3697;

    // 0x14102bce8: mov r15, r9
    r15 = v3697;

    // 0x14102bd1a: mov rdi, rbx
    rdi = v3686;

    // 0x14102bd27: xor rdi, r9
    rdi = v3784;

    // 0x14102bd2e: mov rcx, rdi
    rcx = v3793;

    // 0x14102bd35: mov r10, rdi
    r10 = v3793;

    // 0x14102bd64: mov rdi, rbx
    rdi = v3686;

    // 0x14102bd71: xor rdi, r9
    rdi = v3872;

    // 0x14102bd78: mov rcx, rdi
    rcx = v3881;

    // 0x14102bd7f: mov r10, rdi
    r10 = v3881;

    // 0x14102bdc1: mov rdi, rbx
    rdi = v3976;

    // 0x14102bdc7: imul rax, rdi
    rax = v3340;

    // 0x14102bdcb: mov r9, rdi
    r9 = v3985;

    // 0x14102bde2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3471;

    // 0x14102be07: mov rsi, r8
    rsi = v4026;

    // 0x14102be24: imul rdi, r9
    rdi = v4056;

    // 0x14102be3f: mov rdx, r12
    rdx = v3361;

    // 0x14102be62: mov r12, r13
    r12 = v2794;

    // 0x14102be65: mov rsi, r11
    rsi = v4142;

    // 0x14102be7c: imul r9, rbx
    r9 = v4163;

    // 0x14102be80: mov r8, qword ptr [rbp - 0x40]
    r8 = v2864;

    // 0x14102be84: mov rsi, r8
    rsi = v4186;

    // 0x14102beab: mov r13, qword ptr [rbp - 0x50]
    r13 = v3289;

    // 0x14102beaf: imul r10, r13
    r10 = v4219;

    // 0x14102bed8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3484;

    // 0x14102bedc: sub r9, rdi
    r9 = v4297;

    // 0x14102beeb: mov r10, qword ptr [rbp - 0x20]
    r10 = v3497;

    // 0x14102beef: sbb r10, rsi
    r10 = v4320;

    // 0x14102bf0a: mov rcx, r9
    rcx = v4299;

    // 0x14102bf11: add rcx, rdi
    rcx = v4295;

    // 0x14102bf49: imul rsi, rbx
    rsi = v4444;

    // 0x14102bf4d: mov rdx, r8
    rdx = v4186;

    // 0x14102bf76: imul r10, r13
    r10 = v4476;

    // 0x14102bf7d: mov r15, rdx
    r15 = v4514;

    // 0x14102bf80: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3523;

    // 0x14102bf8e: sub rax, r13
    rax = t1;

    // 0x14102bf9e: mov rdx, rax
    rdx = v4528;

    // 0x14102bfa1: sub rdx, rcx
    rdx = t2;

    // 0x14102bfae: add rsi, rdx
    rsi = t3;

    // 0x14102bfb8: sub r13, rdx
    r13 = t4;

    // 0x14102bfbb: add rcx, r13
    rcx = t5;

    // 0x14102bfc8: add rbx, rcx
    rbx = t6;

    // 0x14102bfcb: mov r14, qword ptr [rbp - 0x18]
    r14 = v3985;

    // 0x14102bfcf: imul rsi, r14
    rsi = v4557;

    // 0x14102bfd3: add rbx, rsi
    rbx = t7;

    // 0x14102bff0: lea rsi, [rcx + rax]
    rsi = t8;

    // 0x14102bff4: imul rsi, r14
    rsi = v4626;

    // 0x14102bff8: lea r9, [rdi + r13]
    r9 = t9;

    // 0x14102c006: add r9, r8
    r9 = t10;

    // 0x14102c009: add r9, rsi
    r9 = t11;

    // 0x14102c00c: mov rsi, rax
    rsi = v4528;

    // 0x14102c00f: sub rsi, r11
    rsi = t12;

    // 0x14102c01c: add r10, rsi
    r10 = t13;

    // 0x14102c01f: add r11, r13
    r11 = t14;

    // 0x14102c02c: add r8, r11
    r8 = t15;

    // 0x14102c02f: imul r10, r14
    r10 = v4664;

    // 0x14102c033: add r8, r10
    r8 = t16;

    // 0x14102c036: mov rsi, r14
    rsi = v4593;

    // 0x14102c039: mov rdx, rax
    rdx = v4528;

    // 0x14102c03c: imul rsi, rax
    rsi = v4528;

    // 0x14102c040: mov r10, rsi
    r10 = v4706;

    // 0x14102c050: sub rdx, rax
    rdx = t17;

    // 0x14102c05d: add rsi, rdx
    rsi = t18;

    // 0x14102c060: add r10, r13
    r10 = t19;

    // 0x14102c063: mov rdx, r10
    rdx = v4739;

    // 0x14102c066: add rax, r13
    rax = t20;

    // 0x14102c073: add r10, rax
    r10 = t21;

    // 0x14102c076: imul rsi, r14
    rsi = v4731;

    // 0x14102c07a: add r10, rsi
    r10 = t22;

    // 0x14102c07d: mov rsi, r10
    rsi = v4771;

    // 0x14102c091: mov r11, qword ptr [rbp - 0x40]
    r11 = v2864;

    // 0x14102c098: imul rcx, r14
    rcx = v4801;

    // 0x14102c09f: mov r14, rdi
    r14 = v4813;

    // 0x14102c0a2: mov rax, qword ptr [rbp - 0x30]
    rax = v2827;

    // 0x14102c0ae: mov rcx, r12
    rcx = v4149;

    // 0x14102c0c4: mov r10, r12
    r10 = v4149;

    // 0x14102c111: mov r12, rax
    r12 = v4823;

    // 0x14102c11d: mov rax, qword ptr [rbp - 0x68]
    rax = v3686;

    // 0x14102c16e: mov r15, rax
    r15 = v5078;

    // 0x14102c178: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x14102c17f: mov rsi, rcx
    rsi = v5086;

    // 0x14102c19f: mov r14, r11
    r14 = v4799;

    // 0x14102c1bd: sub rsi, rbx
    rsi = v5158;

    // 0x14102c1cd: mov r8, qword ptr [rbp - 0x18]
    r8 = v3985;

    // 0x14102c1d1: imul rax, r8
    rax = v5135;

    // 0x14102c1db: add r13, rbx
    r13 = v5198;

    // 0x14102c1e2: add r13, r14
    r13 = v5206;

    // 0x14102c21f: imul rcx, r8
    rcx = v5272;

    // 0x14102c22a: sub rax, rsi
    rax = v5288;

    // 0x14102c240: add rbx, rsi
    rbx = v5322;

    // 0x14102c247: add rbx, r9
    rbx = v5330;

    // 0x14102c290: add rcx, rsi
    rcx = v5407;

    // 0x14102c2a1: mov rax, qword ptr [rbp - 0x28]
    rax = v3380;

    // 0x14102c2a5: mov r14, rax
    r14 = v5440;

    // 0x14102c2a8: xor r14, r9
    r14 = t23;

    // 0x14102c2ab: imul r14, r9
    r14 = t24;

    // 0x14102c2af: mov rcx, r14
    rcx = v5451;

    // 0x14102c2b2: shr rcx, 0x3c
    rcx = t25;

    // 0x14102c2b6: mov r15, r14
    r15 = v5451;

    // 0x14102c2b9: shr r15, 0x20
    r15 = t26;

    // 0x14102c2bd: shr r15, cl
    r15 = t27;

    // 0x14102c2ca: mov rdx, rax
    rdx = v5440;

    // 0x14102c2cd: mov r12, rax
    r12 = v5440;

    // 0x14102c2d0: xor rdx, rsi
    rdx = t28;

    // 0x14102c2d3: imul rdx, rsi
    rdx = t29;

    // 0x14102c2d7: mov rcx, rdx
    rcx = v5493;

    // 0x14102c2da: shr rcx, 0x3c
    rcx = t30;

    // 0x14102c2de: mov rax, rdx
    rax = v5493;

    // 0x14102c2e1: shr rax, 0x20
    rax = t31;

    // 0x14102c2e5: shr rax, cl
    rax = t32;

    // 0x14102c2e8: xor r15, r14
    r15 = t33;

    // 0x14102c2eb: imul r15, r9
    r15 = t34;

    // 0x14102c2ef: xor rax, rdx
    rax = t35;

    // 0x14102c2f2: imul rax, rsi
    rax = t36;

    // 0x14102c2fd: mov r14, qword ptr [rbp - 0x60]
    r14 = v3458;

    // 0x14102c301: sub r14, r8
    r14 = t37;

    // 0x14102c304: xor rax, r15
    rax = t38;

    // 0x14102c316: setne dl
    rdx = t39;

    // 0x14102c320: sete r9b
    r9 = t40;

    // 0x14102c332: mov rdx, r12
    rdx = v5484;

    // 0x14102c335: xor rdx, rax
    rdx = t41;

    // 0x14102c338: imul rdx, rax
    rdx = t42;

    // 0x14102c33c: mov rcx, rdx
    rcx = v5610;

    // 0x14102c33f: shr rcx, 0x3c
    rcx = t43;

    // 0x14102c343: mov rsi, rdx
    rsi = v5610;

    // 0x14102c346: shr rsi, 0x20
    rsi = t44;

    // 0x14102c34a: shr rsi, cl
    rsi = t45;

    // 0x14102c34d: xor rsi, rdx
    rsi = t46;

    // 0x14102c350: imul rsi, rax
    rsi = t47;

    // 0x14102c354: xor rsi, r15
    rsi = t48;

    // 0x14102c37c: mov rax, qword ptr [rbp - 0x98]
    rax = v4280;

    // 0x14102c388: mov rax, qword ptr [rbp - 0xc8]
    rax = v4844;

    // 0x14102c396: setne cl
    rcx = t49;

    // 0x14102c3a0: sete dl
    rdx = t50;

    // 0x14102c3a3: mov r11, rdx
    r11 = v5727;

    // 0x14102c3b4: mov rsi, r12
    rsi = v5484;

    // 0x14102c3b7: xor rsi, rdx
    rsi = t51;

    // 0x14102c3ba: imul rsi, rdx
    rsi = t52;

    // 0x14102c3be: mov rcx, rsi
    rcx = v5753;

    // 0x14102c3c1: shr rcx, 0x3c
    rcx = t53;

    // 0x14102c3c5: mov rdi, rsi
    rdi = v5753;

    // 0x14102c3c8: shr rdi, 0x20
    rdi = t54;

    // 0x14102c3cc: shr rdi, cl
    rdi = t55;

    // 0x14102c3cf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4825;

    // 0x14102c3d7: xor rdi, rsi
    rdi = t56;

    // 0x14102c3da: imul rdi, rdx
    rdi = t57;

    // 0x14102c3de: mov eax, r11d
    rax = t58;

    // 0x14102c3e1: and al, r9b
    rax = t59;

    // 0x14102c3e4: xor rdi, r15
    rdi = t60;

    // 0x14102c3f6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4893;

    // 0x14102c402: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4908;

    // 0x14102c40e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4923;

    // 0x14102c41a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4938;

    // 0x14102c426: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4953;

    // 0x14102c432: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4989;

    // 0x14102c439: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5007;

    // 0x14102c444: mov r11, r10
    r11 = v5687;

    // 0x14102c447: setne dl
    rdx = t61;

    // 0x14102c456: sete cl
    rcx = t62;

    // 0x14102c45f: movzx eax, al
    rax = t63;

    // 0x14102c462: and eax, ecx
    rax = t64;

    // 0x14102c468: mov r12, r14
    r12 = v5548;

    // 0x14102c46b: imul r12, rax
    r12 = t65;

    // 0x14102c46f: mov rax, qword ptr [rbp - 0x120]
    rax = v5048;

    // 0x14102c476: or rax, qword ptr [rbp - 0x30]
    rax = v6011;

    // 0x14102c487: mov r14, qword ptr [rbp - 0x118]
    r14 = v3432;

    // 0x14102c48e: mov rdi, r14
    rdi = v6030;

    // 0x14102c498: mov rcx, rdi
    rcx = v6041;

    // 0x14102c49f: mov rdx, rdi
    rdx = v6041;

    // 0x14102c4a9: sub r11, r12
    r11 = t66;

    // 0x14102c4ac: imul r11, rax
    r11 = v6070;

    // 0x14102c4c1: mov rsi, r14
    rsi = v6030;

    // 0x14102c4cb: mov rcx, rsi
    rcx = v6104;

    // 0x14102c4d2: mov rdi, rsi
    rdi = v6104;

    // 0x14102c4f0: mov r9, r14
    r9 = v6030;

    // 0x14102c4fa: mov rcx, r9
    rcx = v6162;

    // 0x14102c501: mov rsi, r9
    rsi = v6162;

    // 0x14102c52c: mov r8, r14
    r8 = v6030;

    // 0x14102c536: mov rcx, r8
    rcx = v6230;

    // 0x14102c53d: mov r9, r8
    r9 = v6230;

    // 0x14102c593: mov r8, r14
    r8 = v6030;

    // 0x14102c59d: mov rcx, r8
    rcx = v6337;

    // 0x14102c5a4: mov r9, r8
    r9 = v6337;

    // 0x14102c5b8: mov r10, qword ptr [rbp - 0x18]
    r10 = v5419;

    // 0x14102c5de: lea rcx, [r12 + rcx]
    rcx = t67;

    // 0x14102c5f0: mov rbx, rcx
    rbx = v6419;

    // 0x14102c604: mov r8, rdi
    r8 = v6413;

    // 0x14102c607: xor r8, rsi
    r8 = v6439;

    // 0x14102c60e: mov rcx, r8
    rcx = v6450;

    // 0x14102c615: mov rdx, r8
    rdx = v6450;

    // 0x14102c629: mov r10, rdi
    r10 = v6413;

    // 0x14102c62c: xor r10, r9
    r10 = v6479;

    // 0x14102c633: mov rcx, r10
    rcx = v6490;

    // 0x14102c63a: mov r11, r10
    r11 = v6490;

    // 0x14102c656: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4864;

    // 0x14102c668: mov r13, rcx
    r13 = v6545;

    // 0x14102c66b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5080;

    // 0x14102c680: sub rsi, rax
    rsi = v6584;

    // 0x14102c6a9: mov r9, rdi
    r9 = v6413;

    // 0x14102c6ac: xor r9, r8
    r9 = v6621;

    // 0x14102c6b3: mov rcx, r9
    rcx = v6632;

    // 0x14102c6ba: mov r10, r9
    r10 = v6632;

    // 0x14102c6db: sete r12b
    r12 = t68;

    // 0x14102c6ed: mov r9, rdi
    r9 = v6413;

    // 0x14102c6f0: xor r9, r8
    r9 = v6695;

    // 0x14102c6f7: mov rcx, r9
    rcx = v6706;

    // 0x14102c6fe: mov r10, r9
    r10 = v6706;

    // 0x14102c712: mov edx, r12d
    rdx = t69;

    // 0x14102c715: and dl, r11b
    rdx = t70;

    // 0x14102c737: mov r9, qword ptr [rbp - 0x28]
    r9 = v3380;

    // 0x14102c73b: xor r9, r8
    r9 = t71;

    // 0x14102c73e: imul r9, r8
    r9 = t72;

    // 0x14102c742: mov rcx, r9
    rcx = v6790;

    // 0x14102c745: shr rcx, 0x3c
    rcx = t73;

    // 0x14102c749: mov r10, r9
    r10 = v6790;

    // 0x14102c74c: shr r10, 0x20
    r10 = t74;

    // 0x14102c750: shr r10, cl
    r10 = t75;

    // 0x14102c753: xor r10, r9
    r10 = t76;

    // 0x14102c756: imul r10, r8
    r10 = t77;

    // 0x14102c75a: xor r10, r15
    r10 = t78;

    // 0x14102c75d: mov rcx, r10
    rcx = v6830;

    // 0x14102c767: add rsi, rax
    rsi = v6541;

    // 0x14102c76a: and dl, r11b
    rdx = t70;

    // 0x14102c770: or eax, dword ptr [rbp - 0x10]
    rax = t64;

    // 0x14102c779: sub rcx, rsi
    rcx = v6837;

    // 0x14102c786: add rdx, rcx
    rdx = t79;

    // 0x14102c78d: sub rcx, rdx
    rcx = v6892;

    // 0x14102c79e: add rbx, rcx
    rbx = t80;

    // 0x14102c7a1: mov r8, r14
    r8 = v6030;

    // 0x14102c7ab: mov r9, rdi
    r9 = v6413;

    // 0x14102c7bb: mov rcx, r9
    rcx = v6962;

    // 0x14102c818: mov r9, r10
    r9 = v7064;

    // 0x14102c822: mov rcx, r9
    rcx = v7110;

    // 0x14102c829: mov r14, r9
    r14 = v7110;

    // 0x14102c830: shr r14, cl
    r14 = v7125;

    // 0x14102c84d: mov r15, r10
    r15 = v7064;

    // 0x14102c857: mov rcx, r15
    rcx = v7177;

    // 0x14102c85e: mov r9, r15
    r9 = v7177;

    // 0x14102c87c: mov r13, r10
    r13 = v7064;

    // 0x14102c886: mov rcx, r13
    rcx = v7235;

    // 0x14102c88d: mov r15, r13
    r15 = v7235;

    // 0x14102c8bf: mov rcx, r10
    rcx = v7300;

    // 0x14102c8c6: mov r12, r10
    r12 = v7300;

    // 0x14102c909: mov rax, qword ptr [rbp - 0x10]
    rax = v5987;

    // 0x14102c928: mov rax, r11
    rax = v7444;

    // 0x14102c92e: sub rax, rbx
    rax = v7448;

    // 0x14102c93b: add r10, rax
    r10 = v7464;

    // 0x14102c93e: mov r15, qword ptr [rbp - 0x68]
    r15 = v3686;

    // 0x14102c942: mov rax, r15
    rax = v7474;

    // 0x14102c94f: xor rax, r9
    rax = v7478;

    // 0x14102c956: mov rcx, rax
    rcx = v7487;

    // 0x14102c95d: mov r8, rax
    r8 = v7487;

    // 0x14102c96e: mov rax, r15
    rax = v7474;

    // 0x14102c971: xor rax, rdi
    rax = v7166;

    // 0x14102c978: mov rcx, rax
    rcx = v7536;

    // 0x14102c97f: mov r14, rax
    r14 = v7536;

    // 0x14102c993: mov rax, r15
    rax = v7474;

    // 0x14102c9a0: xor rax, rdi
    rax = v7585;

    // 0x14102c9a7: mov rcx, rax
    rcx = v7594;

    // 0x14102c9ae: mov r9, rax
    r9 = v7594;

    // 0x14102c9df: mov rax, r15
    rax = v7474;

    // 0x14102c9e2: mov r13, r15
    r13 = v7474;

    // 0x14102c9ef: xor rax, rdi
    rax = v7670;

    // 0x14102c9f6: mov rcx, rax
    rcx = v7679;

    // 0x14102c9fd: mov r9, rax
    r9 = v7679;

    // 0x14102ca1e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2827;

    // 0x14102ca24: mov r12, qword ptr [rbp - 0x78]
    r12 = v4864;

    // 0x14102ca36: mov r15, qword ptr [rbp - 0x80]
    r15 = v3976;

    // 0x14102ca4b: mov rax, r13
    rax = v7668;

    // 0x14102ca58: xor rax, r8
    rax = v7799;

    // 0x14102ca5f: mov rcx, rax
    rcx = v7808;

    // 0x14102ca66: mov r9, rax
    r9 = v7808;

    // 0x14102ca85: mov rax, r9
    rax = v7848;

    // 0x14102ca88: sub rax, r11
    rax = v7866;

    // 0x14102ca8b: sub rax, rbx
    rax = v7868;

    // 0x14102ca8e: sub rax, r10
    rax = v7876;

    // 0x14102ca9b: mov r9, qword ptr [rbp - 0x88]
    r9 = v2971;

    // 0x14102caa2: xor r9, r8
    r9 = v7892;

    // 0x14102caa9: mov rcx, r9
    rcx = v7903;

    // 0x14102cab0: mov r14, r9
    r14 = v7903;

    // 0x14102cadc: mov rax, r14
    rax = v7953;

    // 0x14102cadf: sub rax, r11
    rax = v7971;

    // 0x14102cae2: mov r8, r15
    r8 = v7767;

    // 0x14102caec: mov r14, r8
    r14 = v7983;

    // 0x14102caf3: sub rax, rbx
    rax = v7973;

    // 0x14102caf6: sub rax, r10
    rax = v8007;

    // 0x14102caf9: sub rax, rcx
    rax = v8015;

    // 0x14102cb09: add rsi, qword ptr [rbp - 0x140]
    rsi = v3367;

    // 0x14102cb10: add rsi, qword ptr [rbp - 0x58]
    rsi = v8041;

    // 0x14102cb14: add rsi, rbx
    rsi = v8049;

    // 0x14102cb17: add rsi, r10
    rsi = v8057;

    // 0x14102cb1a: add rsi, rcx
    rsi = v8065;

    // 0x14102cb2a: mov rax, qword ptr [rbp - 0x50]
    rax = v3289;

    // 0x14102cb34: mov r9, rax
    r9 = v8093;

    // 0x14102cb3b: add rcx, r8
    rcx = v8083;

    // 0x14102cb3e: mov r11, rcx
    r11 = v8117;

    // 0x14102cb5c: mov r8, qword ptr [rbp - 0x28]
    r8 = v3380;

    // 0x14102cb60: imul rdx, r8
    rdx = t81;

    // 0x14102cb68: sub rdx, rcx
    rdx = t82;

    // 0x14102cb75: add rax, rdx
    rax = t83;

    // 0x14102cb78: mov r13, qword ptr [rbp - 0x20]
    r13 = v6566;

    // 0x14102cb80: add rax, rcx
    rax = v8155;

    // 0x14102cb83: sub r8, rax
    r8 = t84;

    // 0x14102cb90: add r8, rsi
    r8 = t85;

    // 0x14102cb93: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7422;

    // 0x14102cb97: or rdx, qword ptr [rbp - 0x18]
    rdx = v6874;

    // 0x14102cbac: mov r10, qword ptr [rbp - 0x160]
    r10 = v4110;

    // 0x14102cbb9: sub r10, rdx
    r10 = v8263;

    // 0x14102cbbf: sub r8, rdx
    r8 = v8205;

    // 0x14102cbc2: add rdx, rax
    rdx = v8187;

    // 0x14102cbca: sub r8, r10
    r8 = v8287;

    // 0x14102cbcd: add rdx, r10
    rdx = v8295;

    // 0x14102cbdd: or r14, r9
    r14 = v8104;

    // 0x14102cbeb: add rsi, r8
    rsi = v8325;

    // 0x14102cbee: mov r10, r13
    r10 = v8181;

    // 0x14102cbf1: mov r14, qword ptr [rbp - 0x168]
    r14 = v3393;

    // 0x14102cc06: mov rax, r10
    rax = v8367;

    // 0x14102cc0c: mov rcx, rax
    rcx = v8375;

    // 0x14102cc1d: add rdx, rax
    rdx = v8384;

    // 0x14102cc20: mov r15, qword ptr [rbp - 0x170]
    r15 = v3406;

    // 0x14102cc2f: add r12, rdx
    r12 = v8388;

    // 0x14102cc32: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x14102cc3c: add rcx, r14
    rcx = v8365;

    // 0x14102cc5e: mov rax, r14
    rax = v8365;

    // 0x14102cc64: mov r11, rax
    r11 = v8464;

    // 0x14102cc67: add rdx, r8
    rdx = v8456;

    // 0x14102cc6e: add rsi, rdx
    rsi = v8471;

    // 0x14102cc89: mov rax, r10
    rax = v8367;

    // 0x14102cc8f: mov r10, rax
    r10 = v8501;

    // 0x14102cc92: add rdx, r8
    rdx = v8493;

    // 0x14102cc99: add r13, rdx
    r13 = v8508;

    // 0x14102cc9c: add r11, rax
    r11 = v8501;

    // 0x14102cca2: mov eax, dword ptr [rbp - 0x100]
    rax = t86;

    // 0x14102cca8: and al, byte ptr [rbp - 4]
    rax = t87;

    // 0x14102ccab: movzx eax, al
    rax = t88;

    // 0x14102ccae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5727;

    // 0x14102ccb2: and edi, eax
    rdi = t89;

    // 0x14102ccb4: mov al, byte ptr [rbp - 1]
    rax = t90;

    // 0x14102ccb7: and al, byte ptr [rbp - 2]
    rax = t90;

    // 0x14102ccba: and al, byte ptr [rbp - 3]
    rax = t90;

    // 0x14102ccc0: or eax, edi
    rax = t89;

    // 0x14102ccc2: mov r9, qword ptr [rbp - 0x38]
    r9 = v5080;

    // 0x14102ccd8: add rcx, r11
    rcx = v8617;

    // 0x14102cce8: mov rax, r14
    rax = v8365;

    // 0x14102ccee: mov rbx, rax
    rbx = v8641;

    // 0x14102ccff: add rdx, rax
    rdx = v8650;

    // 0x14102cd06: add r8, rdx
    r8 = v8654;

    // 0x14102cd09: sub r10, r11
    r10 = v8506;

    // 0x14102cd0c: sbb r13, rsi
    r13 = v8520;

    // 0x14102cd0f: add rbx, r10
    rbx = v8674;

    // 0x14102cd26: mov rax, rdi
    rax = v8713;

    // 0x14102cd2c: or rdx, r8
    rdx = v8731;

    // 0x14102cd2f: add rcx, rax
    rcx = v8737;

    // 0x14102cd35: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4350;

    // 0x14102cd39: mov r8, qword ptr [rbp - 0x30]
    r8 = v2827;

    // 0x14102cd4a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4864;

    // 0x14102cd55: mov r9, rsi
    r9 = v8776;

    // 0x14102cd58: or r9, rdi
    r9 = v8796;

    // 0x14102cd5f: sub r10, rax
    r10 = v8674;

    // 0x14102cd62: sbb r13, rdx
    r13 = v8682;

    // 0x14102cd65: mov rsi, r13
    rsi = v8842;

    // 0x14102cd6c: mov rdi, r10
    rdi = v8834;

    // 0x14102cd73: add rcx, rdi
    rcx = v8858;

    // 0x14102cda5: mov rax, r14
    rax = v8365;

    // 0x14102cdab: add rdx, r8
    rdx = v8898;

    // 0x14102cdb2: add r15, rdx
    r15 = v8911;

    // 0x14102cdb5: add rax, r10
    rax = v8834;

    // 0x14102cdbb: sub rax, rdi
    rax = v8931;

    // 0x14102cdbe: sbb r15, rsi
    r15 = v8939;

    // 0x14102cdcd: add rax, rcx
    rax = v8862;

    // 0x14102cdd3: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x14102cdec: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3419;

    // 0x14102cdf3: imul rax, rdi
    rax = t91;

    // 0x14102cdf7: mov r11, qword ptr [rbp - 0x180]
    r11 = v3536;

    // 0x14102cdfe: sub rax, r11
    rax = t92;

    // 0x14102ce01: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6566;

    // 0x14102ce13: imul rdx, rdi
    rdx = t93;

    // 0x14102ce17: lea rcx, [rsi + r11]
    rcx = v9030;

    // 0x14102ce1b: sub rdx, rcx
    rdx = t94;

    // 0x14102ce1e: mov r9, qword ptr [rbp - 0x18]
    r9 = v6874;

    // 0x14102ce26: add rcx, rdx
    rcx = v9052;

    // 0x14102ce29: add rdx, rsi
    rdx = v9042;

    // 0x14102ce2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x14102ce30: sub rsi, r11
    rsi = t95;

    // 0x14102ce33: add rsi, qword ptr [rbp - 0x178]
    rsi = t96;

    // 0x14102ce3e: sub rax, rdx
    rax = v9032;

    // 0x14102ce41: sub rsi, rdx
    rsi = v9094;

    // 0x14102ce44: sub rdi, rdx
    rdi = v9024;

    // 0x14102ce47: mov r8, qword ptr [rbp - 0x10]
    r8 = v7422;

    // 0x14102ce4f: add rcx, rax
    rcx = v9068;

    // 0x14102ce52: sub rsi, rax
    rsi = v9121;

    // 0x14102ce55: mov rdx, rdi
    rdx = v9129;

    // 0x14102ce58: sub rdx, r11
    rdx = t97;

    // 0x14102ce5b: sub rdx, rax
    rdx = v9161;

    // 0x14102ce68: add rsi, rax
    rsi = t98;

    // 0x14102ce6b: mov r13, qword ptr [rbp - 0x60]
    r13 = v7748;

    // 0x14102ce73: add rcx, rsi
    rcx = v9143;

    // 0x14102ce76: sub rdx, rsi
    rdx = v9169;

    // 0x14102ce79: mov r12, qword ptr [rbp - 0x88]
    r12 = v8333;

    // 0x14102ce84: add rdx, rcx
    rdx = v9193;

    // 0x14102ce95: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3432;

    // 0x14102ce9c: mov rcx, rsi
    rcx = v9236;

    // 0x14102ceb7: mov rdx, rsi
    rdx = v9236;

    // 0x14102cebe: sub rdx, rax
    rdx = v9267;

    // 0x14102cecb: add rcx, rax
    rcx = v9259;

    // 0x14102cece: add rsi, rcx
    rsi = v9236;

    // 0x14102ced1: mov r15, qword ptr [rbp - 0x80]
    r15 = v7983;

    // 0x14102ced5: mov r10, r15
    r10 = v9314;

    // 0x14102ced8: or r10, r13
    r10 = v9187;

    // 0x14102cedb: mov rdx, r10
    rdx = v9318;

    // 0x14102cede: or rdx, qword ptr [rbp - 0x50]
    rdx = v8093;

    // 0x14102cee9: add rcx, rsi
    rcx = v9306;

    // 0x14102ceec: mov rax, r14
    rax = v8998;

    // 0x14102cef3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5580;

    // 0x14102cefa: or rcx, qword ptr [rbp - 0xc0]
    rcx = t99;

    // 0x14102cf01: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5714;

    // 0x14102cf08: or r14, rcx
    r14 = t100;

    // 0x14102cf17: mov r9, qword ptr [rbp - 0x120]
    r9 = v5048;

    // 0x14102cf1e: or r14, r9
    r14 = t101;

    // 0x14102cf21: or r14, r13
    r14 = v9398;

    // 0x14102cf24: or r14, r12
    r14 = v9405;

    // 0x14102cf27: or r14, rcx
    r14 = t102;

    // 0x14102cf34: imul rcx, r14
    rcx = t103;

    // 0x14102cf42: add rdx, rcx
    rdx = t104;

    // 0x14102cf45: imul rdx, qword ptr [rbp - 0x190]
    rdx = t105;

    // 0x14102cf59: mov rsi, rcx
    rsi = v9457;

    // 0x14102cf5c: or rsi, rdx
    rsi = v9459;

    // 0x14102cf62: add rsi, rcx
    rsi = v9470;

    // 0x14102cf6c: add rcx, rdx
    rcx = v9459;

    // 0x14102cf8f: or rdx, rdi
    rdx = v9544;

    // 0x14102cf9f: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3510;

    // 0x14102cfa6: sub rdi, rdx
    rdi = v9569;

    // 0x14102cfb4: or rsi, r12
    rsi = v9592;

    // 0x14102cfb7: imul rsi, rdi
    rsi = v9571;

    // 0x14102cfbb: add rsi, rdx
    rsi = v9606;

    // 0x14102cfc8: or rcx, r9
    rcx = v9396;

    // 0x14102cfd5: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2840;

    // 0x14102d000: add rdx, rdi
    rdx = v9663;

    // 0x14102d003: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4989;

    // 0x14102d00a: add rbx, rdi
    rbx = v9663;

    // 0x14102d00d: or rcx, qword ptr [rbp - 0x28]
    rcx = v9636;

    // 0x14102d011: imul rcx, rdx
    rcx = v9665;

    // 0x14102d01f: sub rdx, rbx
    rdx = v9665;

    // 0x14102d025: add rcx, rsi
    rcx = v9690;

    // 0x14102d028: add rcx, rbx
    rcx = v9730;

    // 0x14102d03c: add rsi, rdx
    rsi = v9756;

    // 0x14102d050: imul rcx, r14
    rcx = t106;

    // 0x14102d05e: add rax, rcx
    rax = t107;

    // 0x14102d061: imul rax, qword ptr [rbp - 0xa0]
    rax = t108;

    // 0x14102d070: mov rdx, r8
    rdx = v9137;

    // 0x14102d093: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9094;

    // 0x14102d0a1: add rdx, rdi
    rdx = t109;

    // 0x14102d0a4: add rcx, r11
    rcx = v9030;

    // 0x14102d0a7: add rdx, rsi
    rdx = v9832;

    // 0x14102d0ae: add rcx, rdx
    rcx = v9840;

    // 0x14102d0b1: sub rsi, rdx
    rsi = v9824;

    // 0x14102d0be: imul r13, r11
    r13 = t110;

    // 0x14102d0c2: add r13, rsi
    r13 = v9878;

    // 0x14102d0c9: add rcx, rsi
    rcx = v9860;

    // 0x14102d0cc: sub r13, rsi
    r13 = v9882;

    // 0x14102d0cf: mov r9, qword ptr [rbp - 0x50]
    r9 = v8093;

    // 0x14102d0d7: add r13, rcx
    r13 = v9894;

    // 0x14102d0da: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6566;

    // 0x14102d0de: mov rsi, rbx
    rsi = v9924;

    // 0x14102d0e1: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3549;

    // 0x14102d108: add rcx, rdi
    rcx = v9928;

    // 0x14102d115: imul rsi, rdi
    rsi = t111;

    // 0x14102d119: add rsi, rdx
    rsi = v9956;

    // 0x14102d121: add rcx, rsi
    rcx = v9946;

    // 0x14102d124: sub rdx, rsi
    rdx = v9942;

    // 0x14102d131: imul rsi, rdi
    rsi = t112;

    // 0x14102d135: add rsi, rdx
    rsi = v9990;

    // 0x14102d13c: add rcx, rsi
    rcx = v9972;

    // 0x14102d13f: sub rdx, rsi
    rdx = v9980;

    // 0x14102d14c: imul r8, rdi
    r8 = t113;

    // 0x14102d154: add r8, rdx
    r8 = v10024;

    // 0x14102d157: add rcx, r10
    rcx = v10006;

    // 0x14102d15a: sub r8, r10
    r8 = v10032;

    // 0x14102d161: add r8, rcx
    r8 = v10040;

    // 0x14102d16e: imul rax, r14
    rax = t114;

    // 0x14102d17c: add rcx, rax
    rcx = t115;

    // 0x14102d17f: imul rcx, qword ptr [rbp - 0x1c0]
    rcx = t116;

    // 0x14102d18b: mov rdi, rbx
    rdi = v9924;

    // 0x14102d18e: mov rcx, rbx
    rcx = v9924;

    // 0x14102d191: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3575;

    // 0x14102d1a6: mov rsi, rcx
    rsi = v10105;

    // 0x14102d1b7: mov rax, rcx
    rax = v10105;

    // 0x14102d1bd: mov r9, rax
    r9 = v10121;

    // 0x14102d1c0: add rdx, rsi
    rdx = v10113;

    // 0x14102d1c3: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3588;

    // 0x14102d1ce: mov r12, rdi
    r12 = v10138;

    // 0x14102d1d5: add r12, rdx
    r12 = v10128;

    // 0x14102d1d8: mov rax, r11
    rax = v10103;

    // 0x14102d1db: add r9, r11
    r9 = v10103;

    // 0x14102d1e1: mov r11, rsi
    r11 = v10136;

    // 0x14102d1ff: mov rsi, rax
    rsi = v10184;

    // 0x14102d202: add rdx, r14
    rdx = v10178;

    // 0x14102d209: add rbx, rdx
    rbx = v10191;

    // 0x14102d224: mov rax, rcx
    rax = v10105;

    // 0x14102d22a: mov r15, rax
    r15 = v10221;

    // 0x14102d22d: add rdx, r14
    rdx = v10213;

    // 0x14102d234: add rdi, rdx
    rdi = v10228;

    // 0x14102d237: add rsi, rax
    rsi = v10221;

    // 0x14102d23d: mov rax, qword ptr [rbp - 0x90]
    rax = v8595;

    // 0x14102d24c: add r9, rsi
    r9 = v10270;

    // 0x14102d252: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x14102d259: mov rax, qword ptr [rbp - 0xa0]
    rax = v9795;

    // 0x14102d267: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3575;

    // 0x14102d26e: mov rax, rcx
    rax = v10305;

    // 0x14102d274: mov r11, rax
    r11 = v10309;

    // 0x14102d285: add rdx, rax
    rdx = v10318;

    // 0x14102d288: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3588;

    // 0x14102d293: add r10, rdx
    r10 = v10322;

    // 0x14102d296: sub r15, rsi
    r15 = v10226;

    // 0x14102d299: sbb rdi, rbx
    rdi = v10240;

    // 0x14102d29c: add r11, r15
    r11 = v10344;

    // 0x14102d2a9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8713;

    // 0x14102d2ad: mov rax, rsi
    rax = v10387;

    // 0x14102d2b7: or rdx, r10
    rdx = v10396;

    // 0x14102d2ba: add r9, rax
    r9 = v10391;

    // 0x14102d2c0: mov rsi, r15
    rsi = v10344;

    // 0x14102d2c3: sub rsi, qword ptr [rbp - 0xf8]
    rsi = v10423;

    // 0x14102d2ca: mov r10, rdi
    r10 = v10352;

    // 0x14102d2cd: sbb r10, rcx
    r10 = v10433;

    // 0x14102d2d7: add rsi, qword ptr [rbp - 0x1a8]
    rsi = v4295;

    // 0x14102d2e5: sub rsi, rax
    rsi = v10454;

    // 0x14102d2e8: sbb r10, rdx
    r10 = v10462;

    // 0x14102d2eb: mov r8, qword ptr [rbp - 0x78]
    r8 = v8796;

    // 0x14102d2f7: add r9, rsi
    r9 = v10492;

    // 0x14102d2fd: mov r8, qword ptr [rbp - 0x70]
    r8 = v8776;

    // 0x14102d301: or r8, qword ptr [rbp - 0x30]
    r8 = v8889;

    // 0x14102d305: sub r15, rax
    r15 = v10344;

    // 0x14102d308: sbb rdi, rdx
    rdi = v10352;

    // 0x14102d30b: sub r15, rsi
    r15 = v10521;

    // 0x14102d30e: sbb rdi, r10
    rdi = v10529;

    // 0x14102d319: add r15, r9
    r15 = v10496;

    // 0x14102d31f: mov rax, qword ptr [rbp - 0x48]
    rax = v10084;

    // 0x14102d32a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6566;

    // 0x14102d32e: mov r8, qword ptr [rbp - 0x28]
    r8 = v8215;

    // 0x14102d33d: or r8, qword ptr [rbp - 0x88]
    r8 = v8333;

    // 0x14102d344: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3601;

    // 0x14102d34b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6311;

    // 0x14102d352: sub rax, rsi
    rax = v10622;

    // 0x14102d359: add r8, rsi
    r8 = v10624;

    // 0x14102d360: mov r9, rdx
    r9 = v10590;

    // 0x14102d363: mov rbx, rdx
    rbx = v10590;

    // 0x14102d366: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v3614;

    // 0x14102d389: mov rax, r9
    rax = v10663;

    // 0x14102d38f: mov r11, rax
    r11 = v10677;

    // 0x14102d392: add rdx, r8
    rdx = v10669;

    // 0x14102d395: mov r8, rbx
    r8 = v10659;

    // 0x14102d398: mov r12, qword ptr [rbp - 0x138]
    r12 = v3627;

    // 0x14102d3a7: add rsi, rdx
    rsi = v10684;

    // 0x14102d3aa: add r11, r13
    r11 = v10661;

    // 0x14102d3c8: mov rax, r13
    rax = v10661;

    // 0x14102d3ce: mov r10, rax
    r10 = v10738;

    // 0x14102d3d1: add rdx, r14
    rdx = v10730;

    // 0x14102d3d8: add rbx, rdx
    rbx = v10745;

    // 0x14102d3f3: mov rax, r9
    rax = v10663;

    // 0x14102d3f9: mov r9, rax
    r9 = v10775;

    // 0x14102d3fc: add rdx, r14
    rdx = v10767;

    // 0x14102d403: add r8, rdx
    r8 = v10782;

    // 0x14102d406: add r10, rax
    r10 = v10775;

    // 0x14102d40c: mov rax, qword ptr [rbp - 0x90]
    rax = v8595;

    // 0x14102d41b: add r11, r10
    r11 = v10824;

    // 0x14102d421: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14102d448: mov rax, r13
    rax = v10661;

    // 0x14102d44e: mov rcx, rax
    rcx = v10867;

    // 0x14102d451: add rdx, r15
    rdx = v10859;

    // 0x14102d454: mov r15, qword ptr [rbp - 0x138]
    r15 = v3627;

    // 0x14102d45f: add r14, rdx
    r14 = v10874;

    // 0x14102d462: sub r9, r10
    r9 = v10780;

    // 0x14102d465: sbb r8, rbx
    r8 = v10794;

    // 0x14102d468: add rcx, r9
    rcx = v10896;

    // 0x14102d46e: mov rax, qword ptr [rbp - 0x40]
    rax = v8713;

    // 0x14102d479: or rdx, r14
    rdx = v10930;

    // 0x14102d47c: add r11, rax
    r11 = v10934;

    // 0x14102d48a: sub r9, rax
    r9 = v10896;

    // 0x14102d48d: sbb r8, rdx
    r8 = v10904;

    // 0x14102d490: mov rcx, r8
    rcx = v10981;

    // 0x14102d493: mov rax, qword ptr [rbp - 0x38]
    rax = v8816;

    // 0x14102d49f: add r11, rax
    r11 = v10997;

    // 0x14102d4a2: mov rbx, rax
    rbx = v10997;

    // 0x14102d4c0: mov rax, r13
    rax = v10661;

    // 0x14102d4c6: add rdx, rdi
    rdx = v11021;

    // 0x14102d4c9: mov rdi, r15
    rdi = v10882;

    // 0x14102d4d0: add rdi, rdx
    rdi = v11034;

    // 0x14102d4d3: add rax, r9
    rax = v10973;

    // 0x14102d4d9: sub rax, rbx
    rax = v11056;

    // 0x14102d4dc: sbb rdi, rcx
    rdi = v11064;

    // 0x14102d4df: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8889;

    // 0x14102d4eb: add rax, r11
    rax = v11001;

    // 0x14102d4f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10638;

    // 0x14102d517: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6830;

    // 0x14102d51e: add rax, rcx
    rax = t117;

    // 0x14102d521: mov r8, qword ptr [rbp - 0x18]
    r8 = v6874;

    // 0x14102d529: sub rcx, rax
    rcx = v11151;

    // 0x14102d52c: mov rdx, rcx
    rdx = v11167;

    // 0x14102d539: add rcx, rdx
    rcx = t118;

    // 0x14102d53c: mov r9, qword ptr [rbp - 0x10]
    r9 = v7422;

    // 0x14102d548: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7848;

    // 0x14102d54f: sub rdi, rdx
    rdi = v11195;

    // 0x14102d55f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7953;

    // 0x14102d566: sub rdi, rdx
    rdi = v11215;

    // 0x14102d569: mov r10, qword ptr [rbp - 0x80]
    r10 = v7983;

    // 0x14102d571: sub rdi, rsi
    rdi = v11217;

    // 0x14102d581: add rax, qword ptr [rbp - 0x140]
    rax = v3367;

    // 0x14102d588: add rax, rcx
    rax = v11249;

    // 0x14102d58b: mov r11, qword ptr [rbp - 0x50]
    r11 = v8093;

    // 0x14102d593: add rax, rsi
    rax = v11257;

    // 0x14102d5a3: add rcx, rdx
    rcx = v11281;

    // 0x14102d5b8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6419;

    // 0x14102d5db: add rdx, rsi
    rdx = v11322;

    // 0x14102d5e3: sub rsi, rdx
    rsi = v11318;

    // 0x14102d5f0: lea rdi, [rsi + rcx]
    rdi = v11344;

    // 0x14102d5f8: sub rsi, rdi
    rsi = v11336;

    // 0x14102d605: add r8, rsi
    r8 = v11360;

    // 0x14102d60c: sub rsi, r8
    rsi = v11352;

    // 0x14102d619: add r9, rsi
    r9 = v11382;

    // 0x14102d621: sub rsi, r9
    rsi = v11374;

    // 0x14102d624: add rcx, rsi
    rcx = v11344;

    // 0x14102d62b: sub rsi, rcx
    rsi = v11396;

    // 0x14102d638: add r10, rsi
    r10 = v11424;

    // 0x14102d63f: add rax, qword ptr [rbp - 0xf0]
    rax = v3471;

    // 0x14102d646: add rax, rdx
    rax = v11438;

    // 0x14102d649: add rax, rdi
    rax = v11446;

    // 0x14102d64c: add rax, r8
    rax = v11454;

    // 0x14102d64f: add rax, r9
    rax = v11462;

    // 0x14102d652: add rax, rcx
    rax = v11470;

    // 0x14102d655: add rax, r10
    rax = v11478;

    // 0x14102d670: pop rbp
    rbp = v2057;

    // 0x14043dd06: mov rsp, r12
    rsp = v10844;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8355;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9215;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9346;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9442;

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
    r9 = v9610;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9760;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10292;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9916;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10060;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10577;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11114;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v11544;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v11594;

    // 0x14001ac30: mov rdi, rcx
    rdi = v11538;

    // 0x14001ac41: mov r15, rdx
    r15 = v11811;

    // 0x14001ac48: mov rcx, rdx
    rcx = v11811;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = v11833;

    // 0x14001ac63: xor r15, rbx
    r15 = v11849;

    // 0x14001ac7e: xor r8, rax
    r8 = v11866;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v11882;

    // 0x14027c200: mov rax, rcx
    rax = v11884;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xb1b83668ae027f08;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047a253: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d4d48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d4d59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14102b985: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14102b9aa: cmp r13, rax
    *(bytes<0>*)<sym> = 0xaf08daf0512177d7;

    // 0x14102b9bd: cmp r13, rax
    *(bytes<0>*)<sym> = 0xaf08daf0512177d8;

    // 0x14102b9c3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2827;

    // 0x14102b9cf: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2840;

    // 0x14102b9ed: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14102b9f7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x14102ba7f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102ba99: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v2971;

    // 0x14102bac5: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3031;

    // 0x14102bad8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102bb07: mov dword ptr [rbp - 0x108], r10d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x14102bb24: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102bb2b: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x14102bb5b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3289;

    // 0x14102bb82: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14102bb9d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf8;
    *(uint8_t*)0x7fff001fecf6 = 0x7e;
    *(uint8_t*)0x7fff001fecf5 = 0xd6;
    *(uint8_t*)0x7fff001fecf4 = 0x9f;
    *(uint8_t*)0x7fff001fecf3 = 0x42;
    *(uint8_t*)0x7fff001fecf2 = 0x9b;
    *(uint8_t*)0x7fff001fecf1 = 0x16;
    *(uint64_t*)0x7fff001fecf0 = v3367;

    // 0x14102bba8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t203;
    *(uint8_t*)0x7fff001fee0e = t204;
    *(uint8_t*)0x7fff001fee0d = t205;
    *(uint8_t*)0x7fff001fee0c = t206;
    *(uint8_t*)0x7fff001fee0b = t207;
    *(uint8_t*)0x7fff001fee0a = t208;
    *(uint8_t*)0x7fff001fee09 = t209;
    *(uint64_t*)0x7fff001fee08 = v3380;

    // 0x14102bbb0: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3393;

    // 0x14102bbbb: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3406;

    // 0x14102bbc6: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t210;
    *(uint8_t*)0x7fff001fecae = t211;
    *(uint8_t*)0x7fff001fecad = t212;
    *(uint8_t*)0x7fff001fecac = t213;
    *(uint8_t*)0x7fff001fecab = t214;
    *(uint8_t*)0x7fff001fecaa = t215;
    *(uint8_t*)0x7fff001feca9 = t216;
    *(uint64_t*)0x7fff001feca8 = v3419;

    // 0x14102bbd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3432;

    // 0x14102bbdc: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t217;
    *(uint8_t*)0x7fff001feca6 = t218;
    *(uint8_t*)0x7fff001feca5 = t219;
    *(uint8_t*)0x7fff001feca4 = t220;
    *(uint8_t*)0x7fff001feca3 = t221;
    *(uint8_t*)0x7fff001feca2 = t222;
    *(uint8_t*)0x7fff001feca1 = t223;
    *(uint64_t*)0x7fff001feca0 = v3445;

    // 0x14102bbea: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t224;
    *(uint8_t*)0x7fff001fedd6 = t225;
    *(uint8_t*)0x7fff001fedd5 = t226;
    *(uint8_t*)0x7fff001fedd4 = t227;
    *(uint8_t*)0x7fff001fedd3 = t228;
    *(uint8_t*)0x7fff001fedd2 = t229;
    *(uint8_t*)0x7fff001fedd1 = t230;
    *(uint64_t*)0x7fff001fedd0 = v3458;

    // 0x14102bbf5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3471;

    // 0x14102bc03: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3484;

    // 0x14102bc0e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3497;

    // 0x14102bc19: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t231;
    *(uint8_t*)0x7fff001fec9e = t232;
    *(uint8_t*)0x7fff001fec9d = t233;
    *(uint8_t*)0x7fff001fec9c = t234;
    *(uint8_t*)0x7fff001fec9b = t235;
    *(uint8_t*)0x7fff001fec9a = t236;
    *(uint8_t*)0x7fff001fec99 = t237;
    *(uint64_t*)0x7fff001fec98 = v3510;

    // 0x14102bc27: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t238;
    *(uint8_t*)0x7fff001fed96 = t239;
    *(uint8_t*)0x7fff001fed95 = t240;
    *(uint8_t*)0x7fff001fed94 = t241;
    *(uint8_t*)0x7fff001fed93 = t242;
    *(uint8_t*)0x7fff001fed92 = t243;
    *(uint8_t*)0x7fff001fed91 = t244;
    *(uint64_t*)0x7fff001fed90 = v3523;

    // 0x14102bc35: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t245;
    *(uint8_t*)0x7fff001fecb6 = t246;
    *(uint8_t*)0x7fff001fecb5 = t247;
    *(uint8_t*)0x7fff001fecb4 = t248;
    *(uint8_t*)0x7fff001fecb3 = t249;
    *(uint8_t*)0x7fff001fecb2 = t250;
    *(uint8_t*)0x7fff001fecb1 = t251;
    *(uint64_t*)0x7fff001fecb0 = v3536;

    // 0x14102bc43: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t252;
    *(uint8_t*)0x7fff001fec86 = t253;
    *(uint8_t*)0x7fff001fec85 = t254;
    *(uint8_t*)0x7fff001fec84 = t255;
    *(uint8_t*)0x7fff001fec83 = t256;
    *(uint8_t*)0x7fff001fec82 = t257;
    *(uint8_t*)0x7fff001fec81 = t258;
    *(uint64_t*)0x7fff001fec80 = v3549;

    // 0x14102bc51: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t259;
    *(uint8_t*)0x7fff001fec76 = t260;
    *(uint8_t*)0x7fff001fec75 = t261;
    *(uint8_t*)0x7fff001fec74 = t262;
    *(uint8_t*)0x7fff001fec73 = t263;
    *(uint8_t*)0x7fff001fec72 = t264;
    *(uint8_t*)0x7fff001fec71 = t265;
    *(uint64_t*)0x7fff001fec70 = v3562;

    // 0x14102bc5f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3575;

    // 0x14102bc6d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3588;

    // 0x14102bc7b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t266;
    *(uint8_t*)0x7fff001fec6e = t267;
    *(uint8_t*)0x7fff001fec6d = t268;
    *(uint8_t*)0x7fff001fec6c = t269;
    *(uint8_t*)0x7fff001fec6b = t270;
    *(uint8_t*)0x7fff001fec6a = t271;
    *(uint8_t*)0x7fff001fec69 = t272;
    *(uint64_t*)0x7fff001fec68 = v3601;

    // 0x14102bc89: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3614;

    // 0x14102bc97: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3627;

    // 0x14102bd0d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102bd16: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3686;

    // 0x14102bd46: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3733;

    // 0x14102bd5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102bd9f: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102bdce: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3985;

    // 0x14102be34: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4110;

    // 0x14102be78: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3976;

    // 0x14102be8a: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x93;
    *(uint8_t*)0x7fff001fecbe = 0x4b;
    *(uint8_t*)0x7fff001fecbd = 0x2;
    *(uint8_t*)0x7fff001fecbc = 0xea;
    *(uint8_t*)0x7fff001fecbb = 0xb4;
    *(uint8_t*)0x7fff001fecba = 0x8c;
    *(uint8_t*)0x7fff001fecb9 = 0x79;
    *(uint64_t*)0x7fff001fecb8 = v4133;

    // 0x14102bea1: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x14102becc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4280;

    // 0x14102bedf: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4295;

    // 0x14102bef2: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4318;

    // 0x14102bf02: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4350;

    // 0x14102bf14: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4378;

    // 0x14102bf1b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4397;

    // 0x14102c0aa: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4825;

    // 0x14102c0bb: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4844;

    // 0x14102c0de: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4893;

    // 0x14102c0e9: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4908;

    // 0x14102c0f4: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4923;

    // 0x14102c0ff: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4938;

    // 0x14102c10a: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4953;

    // 0x14102c124: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4989;

    // 0x14102c12f: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5007;

    // 0x14102c14f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd76e486a668fa879;

    // 0x14102c155: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5048;

    // 0x14102c168: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd76e486a668fa87a;

    // 0x14102c1b6: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5080;

    // 0x14102c254: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4864;

    // 0x14102c293: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5419;

    // 0x14102c313: cmp rax, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x14102c319: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5580;

    // 0x14102c324: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t274;
    *(uint8_t*)0x7fff001fee2c = t274;

    // 0x14102c365: cmp rsi, rax
    *(bytes<0>*)<sym> = t275;

    // 0x14102c399: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5714;

    // 0x14102c3a6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5727;

    // 0x14102c3d3: mov dword ptr [rcx + r10], eax
    *(uint32_t*)0x7fff001fece0 = 0x4309c7dc;

    // 0x14102c3de: mov eax, r11d
    *(bytes<0>*)<sym> = t276;

    // 0x14102c3f3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x14102c42d: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14102c440: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5941;

    // 0x14102c44a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5958;

    // 0x14102c459: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = t278;
    *(uint32_t*)0x7fff001fed30 = t279;

    // 0x14102c45f: movzx eax, al
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x14102c462: and eax, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x14102c464: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
    *(uint64_t*)0x7fff001fee20 = v5987;

    // 0x14102c57e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6311;

    // 0x14102c5bc: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6368;

    // 0x14102c5d4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x200314ad366dab9a;

    // 0x14102c5f3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6419;

    // 0x14102c672: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6566;

    // 0x14102c694: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4ac31b67b8c61ca2;

    // 0x14102c6d8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e0e482e31f2879a;

    // 0x14102c712: mov edx, r12d
    *(bytes<0>*)<sym> = t290;

    // 0x14102c722: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcfaa794dea5849fa;

    // 0x14102c760: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t291;
    *(uint8_t*)0x7fff001fed5e = t292;
    *(uint8_t*)0x7fff001fed5d = t293;
    *(uint8_t*)0x7fff001fed5c = t294;
    *(uint8_t*)0x7fff001fed5b = t295;
    *(uint8_t*)0x7fff001fed5a = t296;
    *(uint8_t*)0x7fff001fed59 = t297;
    *(uint64_t*)0x7fff001fed58 = v6830;

    // 0x14102c775: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6874;

    // 0x14102c790: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6910;

    // 0x14102c7c4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffe00000400;

    // 0x14102c7d1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14102c914: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14102c91c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7422;

    // 0x14102ca2e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7748;

    // 0x14102ca45: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x14102ca7e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xe2;
    *(uint8_t*)0x7fff001fed66 = 0x35;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0x2;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0x15;
    *(uint8_t*)0x7fff001fed61 = 0x63;
    *(uint64_t*)0x7fff001fed60 = v7848;

    // 0x14102cad5: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xbb;
    *(uint8_t*)0x7fff001fed7e = 0xe0;
    *(uint8_t*)0x7fff001fed7d = 0x34;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0x55;
    *(uint8_t*)0x7fff001fed7a = 0x31;
    *(uint8_t*)0x7fff001fed79 = 0xe9;
    *(uint64_t*)0x7fff001fed78 = v7953;

    // 0x14102caef: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7983;

    // 0x14102cb37: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8093;

    // 0x14102cb41: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x5f;
    *(uint8_t*)0x7fff001fedde = 0x59;
    *(uint8_t*)0x7fff001feddd = 0x39;
    *(uint8_t*)0x7fff001feddc = 0xd7;
    *(uint8_t*)0x7fff001feddb = 0xca;
    *(uint8_t*)0x7fff001fedda = 0xeb;
    *(uint8_t*)0x7fff001fedd9 = 0x2d;
    *(uint64_t*)0x7fff001fedd8 = v8117;

    // 0x14102cb9b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8215;

    // 0x14102cbe0: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8333;

    // 0x14102cc39: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = 0x5f;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x39;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x2d;
    *(uint64_t*)0x7fff001fee40 = v8125;

    // 0x14102cc42: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v8355;

    // 0x14102cca2: mov eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t279;

    // 0x14102ccab: movzx eax, al
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x14102ccb2: and edi, eax
    *(bytes<0>*)<sym> = t300;

    // 0x14102ccc9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8595;

    // 0x14102cd1e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8713;

    // 0x14102cd46: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8776;

    // 0x14102cd51: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8796;

    // 0x14102cd5b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8816;

    // 0x14102cdc1: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8889;

    // 0x14102cdda: mov qword ptr [r14 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v8982;

    // 0x14102cdde: mov qword ptr [r14 + 0x18], r15
    *(uint64_t*)0x7fff001fee58 = v8990;

    // 0x14102ce3a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v9094;

    // 0x14102ce87: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
    *(uint64_t*)0x7fff001fee70 = v9215;

    // 0x14102ceef: mov qword ptr [r14 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v9346;

    // 0x14102cf4d: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t315;
    *(uint8_t*)0x7fff001fee96 = t316;
    *(uint8_t*)0x7fff001fee95 = t317;
    *(uint8_t*)0x7fff001fee94 = t318;
    *(uint8_t*)0x7fff001fee93 = t319;
    *(uint8_t*)0x7fff001fee92 = t320;
    *(uint8_t*)0x7fff001fee91 = t321;
    *(uint64_t*)0x7fff001fee90 = v9442;

    // 0x14102cf71: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102cf78: cmp rcx, rsi
    *(bytes<0>*)<sym> = v9494;

    // 0x14102cfad: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9579;

    // 0x14102cfbe: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v9610;

    // 0x14102d03f: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9760;

    // 0x14102d069: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t329;
    *(uint8_t*)0x7fff001fed96 = t330;
    *(uint8_t*)0x7fff001fed95 = t331;
    *(uint8_t*)0x7fff001fed94 = t332;
    *(uint8_t*)0x7fff001fed93 = t333;
    *(uint8_t*)0x7fff001fed92 = t334;
    *(uint8_t*)0x7fff001fed91 = t335;
    *(uint64_t*)0x7fff001fed90 = v9795;

    // 0x14102d187: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t336;
    *(uint8_t*)0x7fff001fedee = t337;
    *(uint8_t*)0x7fff001feded = t338;
    *(uint8_t*)0x7fff001fedec = t339;
    *(uint8_t*)0x7fff001fedeb = t340;
    *(uint8_t*)0x7fff001fedea = t341;
    *(uint8_t*)0x7fff001fede9 = t342;
    *(uint64_t*)0x7fff001fede8 = v10084;

    // 0x14102d260: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v10292;

    // 0x14102d2a2: mov qword ptr [r14 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
    *(uint64_t*)0x7fff001fef40 = v9916;

    // 0x14102d2d0: mov qword ptr [r14 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
    *(uint64_t*)0x7fff001fef60 = v10060;

    // 0x14102d323: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v10577;

    // 0x14102d35c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10638;

    // 0x14102d428: mov qword ptr [r12 + 0x160], r15
    *(uint64_t*)0x7fff001fefa0 = v10561;

    // 0x14102d482: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v10569;

    // 0x14102d4f5: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v11114;

    // 0x14102d4fd: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v11098;

    // 0x14102d505: mov qword ptr [r12 + 0x180], rdi
    *(uint64_t*)0x7fff001fefc0 = v11106;

    // 0x14102d5a6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11289;

    // 0x14043dd09: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14043dd0e;

    // 0x14043dd16: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14043dd1a;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v11574;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t378;
    *(uint8_t*)0x7fff001fefee = t379;
    *(uint8_t*)0x7fff001fefed = t380;
    *(uint8_t*)0x7fff001fefec = t381;
    *(uint8_t*)0x7fff001fefeb = t382;
    *(uint8_t*)0x7fff001fefea = t383;
    *(uint8_t*)0x7fff001fefe9 = t384;
    *(uint64_t*)0x7fff001fefe8 = v11550;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t385;
    *(uint8_t*)0x7fff001fefe6 = t386;
    *(uint8_t*)0x7fff001fefe5 = t387;
    *(uint8_t*)0x7fff001fefe4 = t388;
    *(uint8_t*)0x7fff001fefe3 = t389;
    *(uint8_t*)0x7fff001fefe2 = t390;
    *(uint8_t*)0x7fff001fefe1 = t391;
    *(uint64_t*)0x7fff001fefe0 = v11572;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11548;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t392;
    *(uint8_t*)0x7fff001fefd6 = t393;
    *(uint8_t*)0x7fff001fefd5 = t394;
    *(uint8_t*)0x7fff001fefd4 = t395;
    *(uint8_t*)0x7fff001fefd3 = t396;
    *(uint8_t*)0x7fff001fefd2 = t397;
    *(uint8_t*)0x7fff001fefd1 = t398;
    *(uint64_t*)0x7fff001fefd0 = v11558;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t399;
    *(uint8_t*)0x7fff001fefce = t400;
    *(uint8_t*)0x7fff001fefcd = t401;
    *(uint8_t*)0x7fff001fefcc = t402;
    *(uint8_t*)0x7fff001fefcb = t403;
    *(uint8_t*)0x7fff001fefca = t404;
    *(uint8_t*)0x7fff001fefc9 = t405;
    *(uint64_t*)0x7fff001fefc8 = v11590;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t406;
    *(uint8_t*)0x7fff001fefc6 = t407;
    *(uint8_t*)0x7fff001fefc5 = t408;
    *(uint8_t*)0x7fff001fefc4 = t409;
    *(uint8_t*)0x7fff001fefc3 = t410;
    *(uint8_t*)0x7fff001fefc2 = t411;
    *(uint8_t*)0x7fff001fefc1 = t412;
    *(uint64_t*)0x7fff001fefc0 = v11588;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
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

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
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

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xb1b83668ae027f5b;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xb1b83668ae027c7b;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v11807;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v11909;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = 0xb1;
    *(uint8_t*)0x7fff001fee7e = 0xb8;
    *(uint8_t*)0x7fff001fee7d = 0x36;
    *(uint8_t*)0x7fff001fee7c = 0x68;
    *(uint8_t*)0x7fff001fee7b = 0xae;
    *(uint8_t*)0x7fff001fee7a = 0x2;
    *(uint8_t*)0x7fff001fee79 = 0x7f;
    *(uint64_t*)0x7fff001fee78 = v11868;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11911;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v11884;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v11905;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11805;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
