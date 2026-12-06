# Devirtualized pseudocode — chain driver_140413a55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413a55` |
| seed | `0x3399267613c91120` |
| insns_emulated | `1236` |
| expected_insns | `1049` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 1252 |
| stmts after lifting | 2383 |
| constant-only writes before fold | 1533 |
| constant-only writes after fold  | 1533 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 894 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2995 - v2988)
    t2 = (v3005 + v2997)
    t3 = (v3216 - v3115)
    t4 = (v3533 - v3526)
    t5 = (v3543 + v3535)
    t6 = (v5532 ^ v5528)
    t7 = (v5534 * v5528)
    t8 = (v5545 >> 0x3c)
    t9 = (v5554 >> 0x20)
   t10 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t11 = (v5563 ^ v5541)
   t12 = (v5578 * v5528)
   t13 = (v5591 ^ v5589)
   t14 = (v5593 * v5589)
   t15 = (v5604 >> 0x3c)
   t16 = (v5613 >> 0x20)
   t17 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t18 = (v5622 ^ v5600)
   t19 = (v5629 * v5589)
   t20 = (v5636 ^ v5585)
   t21 = (v5647 ^ v5640)
   t22 = (v5658 ^ v5656)
   t23 = (v5660 * v5656)
   t24 = (v5671 >> 0x3c)
   t25 = (v5680 >> 0x20)
   t26 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t27 = (v5689 ^ v5667)
   t28 = (v5696 * v5656)
   t29 = (v5703 ^ v5585)
   t30 = (v5716 ^ v5714)
   t31 = (v5720 * v5714)
   t32 = (v5731 >> 0x3c)
   t33 = (v5740 >> 0x20)
   t34 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
   t35 = (v5756 ^ v5707)
   t36 = (v5758 | v5649)
   t37 = (v5749 ^ v5727)
   t38 = (v5772 * v5714)
   t39 = (v5779 ^ v5585)
   t40 = (v5790 ^ v5783)
   t41 = (v5792 | v5765)
   t42 = concat(0x0, ((v5853 == 1) ? 0x1 : 0x0))
   t43 = (v5861 ^ v5859)
   t44 = (v5863 * v5859)
   t45 = (v5874 >> 0x3c)
   t46 = (v5883 >> 0x20)
   t47 = (v5885 >> (zext<64>(extract<7:0>(v5876)) & 0x3f))
   t48 = concat(extract<63:8>(v5783), 0x78)
   t49 = (v5892 ^ v5870)
   t50 = (v5925 * v5859)
   t51 = (v5932 ^ v5585)
   t52 = (v5954 - v5570)
   t53 = (v5972 + v5964)
   t54 = (v6013 ^ v6009)
   t55 = (v6015 * v6009)
   t56 = (v6026 >> 0x3c)
   t57 = (v6035 >> 0x20)
   t58 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
   t59 = (v6044 ^ v6022)
   t60 = (v6066 * v6009)
   t61 = (v6079 ^ v6077)
   t62 = (v6081 * v6077)
   t63 = (v6092 >> 0x3c)
   t64 = (v6101 >> 0x20)
   t65 = (v6103 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
   t66 = (v6110 ^ v6088)
   t67 = (v6117 * v6077)
   t68 = (v6124 ^ v6073)
   t69 = (v6137 ^ v6135)
   t70 = (v6139 * v6135)
   t71 = (v6150 >> 0x3c)
   t72 = (v6159 >> 0x20)
   t73 = (v6161 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
   t74 = (v6175 ^ v6128)
   t75 = (v6168 ^ v6146)
   t76 = (v6184 * v6135)
   t77 = (v6191 ^ v6073)
   t78 = (v6202 ^ v6195)
   t79 = (v6204 | v6177)
   t80 = (v6220 ^ v6218)
   t81 = (v6222 * v6218)
   t82 = (v6233 >> 0x3c)
   t83 = (v6242 >> 0x20)
   t84 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
   t85 = (v6251 ^ v6229)
   t86 = (v6258 * v6218)
   t87 = (v6265 ^ v6073)
   t88 = (v6276 ^ v6269)
   t89 = (v6278 | v6211)
   t90 = concat(0x0, ((v6367 == 1) ? 0x1 : 0x0))
   t91 = (v6393 ^ v6391)
   t92 = (v6395 * v6391)
   t93 = (v6406 >> 0x3c)
   t94 = (v6415 >> 0x20)
   t95 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
   t96 = (v6424 ^ v6402)
   t97 = (v6431 * v6391)
   t98 = (v6438 ^ v6073)
   t99 = (v6442 - v5570)
  t100 = (v6481 + v6473)
  t101 = (v6520 ^ v6516)
  t102 = (v6522 * v6516)
  t103 = (v6533 >> 0x3c)
  t104 = (v6542 >> 0x20)
  t105 = (v6544 >> (zext<64>(extract<7:0>(v6535)) & 0x3f))
  t106 = (v6551 ^ v6529)
  t107 = (v6568 * v6516)
  t108 = (v6581 ^ v6579)
  t109 = (v6583 * v6579)
  t110 = (v6594 >> 0x3c)
  t111 = (v6603 >> 0x20)
  t112 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
  t113 = (v6612 ^ v6590)
  t114 = (v6619 * v6579)
  t115 = (v6626 ^ v6575)
  t116 = (v6639 ^ v6637)
  t117 = (v6641 * v6637)
  t118 = (v6652 >> 0x3c)
  t119 = (v6661 >> 0x20)
  t120 = (v6663 >> (zext<64>(extract<7:0>(v6654)) & 0x3f))
  t121 = (v6677 ^ v6630)
  t122 = (v6670 ^ v6648)
  t123 = (v6686 * v6637)
  t124 = (v6693 ^ v6575)
  t125 = (v6704 ^ v6697)
  t126 = (v6706 | v6679)
  t127 = concat(0x935f07, ((v6735 == 1) ? 0x1 : 0x0))
  t128 = (v6741 ^ v6739)
  t129 = (v6743 * v6739)
  t130 = (v6754 >> 0x3c)
  t131 = (v6763 >> 0x20)
  t132 = (v6765 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t133 = (v6772 ^ v6750)
  t134 = (v6786 * v6739)
  t135 = (v6793 ^ v6575)
  t136 = concat(0x0, ((v6819 == 1) ? 0x1 : 0x0))
  t137 = (v6518 ^ v6823)
  t138 = (v6825 * v6823)
  t139 = (v6836 >> 0x3c)
  t140 = (v6845 >> 0x20)
  t141 = (v6847 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t142 = (v6854 ^ v6832)
  t143 = (v6870 * v6823)
  t144 = (v6877 ^ v6575)
  t145 = (v6881 - v5570)
  t146 = (v6936 + v6928)
  t147 = (v7207 - v7199)
  t148 = (v7217 + v7209)
  t149 = (v7298 - v7296)
  t150 = (v7312 - v7296)
  t151 = (v7367 - v7374)
  t152 = (v7384 + v7376)
  t153 = (v7402 - v7374)
  t154 = (v7409 - v7396)
  t155 = (v7425 + v7417)
  t156 = (v7437 + v7396)
  t157 = (v7374 + v7441)
  t158 = -(v7441)
  t159 = (v7553 - v7555)
  t160 = (v7587 - v7581)
  t161 = (v7607 + v7555)
  t162 = (v7640 - v7296)
  t163 = (v7663 + v7655)
  t164 = (v7764 + v5936)
  t165 = (v7804 + v7796)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2051)
  t202 = extract<55:48>(v2051)
  t203 = extract<47:40>(v2051)
  t204 = extract<39:32>(v2051)
  t205 = extract<31:24>(v2051)
  t206 = extract<23:16>(v2051)
  t207 = extract<15:8>(v2051)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v2403)
  t230 = extract<55:48>(v2403)
  t231 = extract<47:40>(v2403)
  t232 = extract<39:32>(v2403)
  t233 = extract<31:24>(v2403)
  t234 = extract<23:16>(v2403)
  t235 = extract<15:8>(v2403)
  t236 = extract<63:56>(v2059)
  t237 = extract<55:48>(v2059)
  t238 = extract<47:40>(v2059)
  t239 = extract<39:32>(v2059)
  t240 = extract<31:24>(v2059)
  t241 = extract<23:16>(v2059)
  t242 = extract<15:8>(v2059)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2805)
  t251 = extract<55:48>(v2805)
  t252 = extract<47:40>(v2805)
  t253 = extract<39:32>(v2805)
  t254 = extract<31:24>(v2805)
  t255 = extract<23:16>(v2805)
  t256 = extract<15:8>(v2805)
  t257 = extract<63:56>(v3050)
  t258 = extract<55:48>(v3050)
  t259 = extract<47:40>(v3050)
  t260 = extract<39:32>(v3050)
  t261 = extract<31:24>(v3050)
  t262 = extract<23:16>(v3050)
  t263 = extract<15:8>(v3050)
  t264 = extract<63:56>(v3063)
  t265 = extract<55:48>(v3063)
  t266 = extract<47:40>(v3063)
  t267 = extract<39:32>(v3063)
  t268 = extract<31:24>(v3063)
  t269 = extract<23:16>(v3063)
  t270 = extract<15:8>(v3063)
  t271 = extract<63:56>(v3089)
  t272 = extract<55:48>(v3089)
  t273 = extract<47:40>(v3089)
  t274 = extract<39:32>(v3089)
  t275 = extract<31:24>(v3089)
  t276 = extract<23:16>(v3089)
  t277 = extract<15:8>(v3089)
  t278 = extract<63:56>(v3117)
  t279 = extract<55:48>(v3117)
  t280 = extract<47:40>(v3117)
  t281 = extract<39:32>(v3117)
  t282 = extract<31:24>(v3117)
  t283 = extract<23:16>(v3117)
  t284 = extract<15:8>(v3117)
  t285 = extract<63:56>(v3115)
  t286 = extract<55:48>(v3115)
  t287 = extract<47:40>(v3115)
  t288 = extract<39:32>(v3115)
  t289 = extract<31:24>(v3115)
  t290 = extract<23:16>(v3115)
  t291 = extract<15:8>(v3115)
  t292 = extract<63:56>(v5936)
  t293 = extract<55:48>(v5936)
  t294 = extract<47:40>(v5936)
  t295 = extract<39:32>(v5936)
  t296 = extract<31:24>(v5936)
  t297 = extract<23:16>(v5936)
  t298 = extract<15:8>(v5936)
  t299 = (v6797 - v6804)
  t300 = extract<63:56>(v7346)
  t301 = extract<55:48>(v7346)
  t302 = extract<47:40>(v7346)
  t303 = extract<39:32>(v7346)
  t304 = extract<31:24>(v7346)
  t305 = extract<23:16>(v7346)
  t306 = extract<15:8>(v7346)
  t307 = extract<63:56>(v7469)
  t308 = extract<55:48>(v7469)
  t309 = extract<47:40>(v7469)
  t310 = extract<39:32>(v7469)
  t311 = extract<31:24>(v7469)
  t312 = extract<23:16>(v7469)
  t313 = extract<15:8>(v7469)
  t314 = extract<63:56>(v7615)
  t315 = extract<55:48>(v7615)
  t316 = extract<47:40>(v7615)
  t317 = extract<39:32>(v7615)
  t318 = extract<31:24>(v7615)
  t319 = extract<23:16>(v7615)
  t320 = extract<15:8>(v7615)
  t321 = extract<63:56>(v7685)
  t322 = extract<55:48>(v7685)
  t323 = extract<47:40>(v7685)
  t324 = extract<39:32>(v7685)
  t325 = extract<31:24>(v7685)
  t326 = extract<23:16>(v7685)
  t327 = extract<15:8>(v7685)
  t328 = extract<63:56>(v8095)
  t329 = extract<55:48>(v8095)
  t330 = extract<47:40>(v8095)
  t331 = extract<39:32>(v8095)
  t332 = extract<31:24>(v8095)
  t333 = extract<23:16>(v8095)
  t334 = extract<15:8>(v8095)
  t335 = extract<63:56>(v8071)
  t336 = extract<55:48>(v8071)
  t337 = extract<47:40>(v8071)
  t338 = extract<39:32>(v8071)
  t339 = extract<31:24>(v8071)
  t340 = extract<23:16>(v8071)
  t341 = extract<15:8>(v8071)
  t342 = extract<63:56>(v8093)
  t343 = extract<55:48>(v8093)
  t344 = extract<47:40>(v8093)
  t345 = extract<39:32>(v8093)
  t346 = extract<31:24>(v8093)
  t347 = extract<23:16>(v8093)
  t348 = extract<15:8>(v8093)
  t349 = extract<63:56>(v8079)
  t350 = extract<55:48>(v8079)
  t351 = extract<47:40>(v8079)
  t352 = extract<39:32>(v8079)
  t353 = extract<31:24>(v8079)
  t354 = extract<23:16>(v8079)
  t355 = extract<15:8>(v8079)
  t356 = extract<63:56>(v8111)
  t357 = extract<55:48>(v8111)
  t358 = extract<47:40>(v8111)
  t359 = extract<39:32>(v8111)
  t360 = extract<31:24>(v8111)
  t361 = extract<23:16>(v8111)
  t362 = extract<15:8>(v8111)
  t363 = extract<63:56>(v8101)
  t364 = extract<55:48>(v8101)
  t365 = extract<47:40>(v8101)
  t366 = extract<39:32>(v8101)
  t367 = extract<31:24>(v8101)
  t368 = extract<23:16>(v8101)
  t369 = extract<15:8>(v8101)
  t370 = extract<63:56>(v8109)
  t371 = extract<55:48>(v8109)
  t372 = extract<47:40>(v8109)
  t373 = extract<39:32>(v8109)
  t374 = extract<31:24>(v8109)
  t375 = extract<23:16>(v8109)
  t376 = extract<15:8>(v8109)
  t377 = extract<63:56>(v8115)
  t378 = extract<55:48>(v8115)
  t379 = extract<47:40>(v8115)
  t380 = extract<39:32>(v8115)
  t381 = extract<31:24>(v8115)
  t382 = extract<23:16>(v8115)
  t383 = extract<15:8>(v8115)
  t384 = extract<63:56>(v8241)
  t385 = extract<55:48>(v8241)
  t386 = extract<47:40>(v8241)
  t387 = extract<39:32>(v8241)
  t388 = extract<31:24>(v8241)
  t389 = extract<23:16>(v8241)
  t390 = extract<15:8>(v8241)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005fc9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aab6fb: mov rbp, rsp
    rbp = v2783;

    // 0x142aab705: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142aab711: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142aab719: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x142aab759: mov r14, rcx
    r14 = v2864;

    // 0x142aab75c: mov r9, rcx
    r9 = v2864;

    // 0x142aab762: mov rcx, r14
    rcx = v2870;

    // 0x142aab775: imul rdx, rsi
    rdx = v2890;

    // 0x142aab78c: mov r15, rdi
    r15 = v2919;

    // 0x142aab7b9: add rax, rdi
    rax = v2970;

    // 0x142aab7c9: mov rdx, r8
    rdx = v2805;

    // 0x142aab7cc: sub rdx, rcx
    rdx = t1;

    // 0x142aab7d9: add rdi, rdx
    rdi = t2;

    // 0x142aab7e9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142aab7f8: add rdx, rdi
    rdx = v3017;

    // 0x142aab7fb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142aab807: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142aab810: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142aab81c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142aab82b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142aab837: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142aab83f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142aab84e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142aab878: mov rcx, r14
    rcx = v2870;

    // 0x142aab88b: imul rdx, rsi
    rdx = v3177;

    // 0x142aab899: mov rcx, r9
    rcx = v2868;

    // 0x142aab89c: sub rcx, rbx
    rcx = t3;

    // 0x142aab8bd: mov rax, qword ptr [rdx + rax]
    rax = v3042;

    // 0x142aab8d5: mov rax, r8
    rax = v3076;

    // 0x142aab8fb: imul r8, rsi
    r8 = v3306;

    // 0x142aab8ff: mov rdx, r14
    rdx = v2870;

    // 0x142aab923: add rdi, r9
    rdi = v3354;

    // 0x142aab95e: mov rdi, r14
    rdi = v2870;

    // 0x142aab985: sub rdi, r8
    rdi = v3470;

    // 0x142aab998: add rcx, r8
    rcx = v3496;

    // 0x142aab99f: add rcx, r9
    rcx = v3504;

    // 0x142aab9af: mov r8, rbx
    r8 = v3115;

    // 0x142aab9b2: sub r8, rdi
    r8 = t4;

    // 0x142aab9bf: add r9, r8
    r9 = t5;

    // 0x142aab9d3: add r8, r9
    r8 = v3555;

    // 0x142aab9f1: mov rcx, r14
    rcx = v2870;

    // 0x142aaba15: mov r9, rcx
    r9 = v3623;

    // 0x142aaba1b: sub r9, r8
    r9 = v3632;

    // 0x142aaba2e: add rdi, r8
    rdi = v3658;

    // 0x142aaba35: add rdi, rbx
    rdi = v3666;

    // 0x142aaba73: mov rbx, rdx
    rbx = v3688;

    // 0x142aaba7d: add r9, r8
    r9 = v3728;

    // 0x142aaba80: mov rdx, r8
    rdx = v3728;

    // 0x142aabaa5: mov r8, r14
    r8 = v2870;

    // 0x142aabacf: sub r8, r9
    r8 = v3833;

    // 0x142aabae2: add rdi, r9
    rdi = v3859;

    // 0x142aabaed: add rdi, rax
    rdi = v3867;

    // 0x142aabb12: add rax, rdx
    rax = v3757;

    // 0x142aabb30: mov rax, r14
    rax = v2870;

    // 0x142aabb4a: add r8, rcx
    r8 = v4004;

    // 0x142aabb57: mov rdx, r13
    rdx = v3411;

    // 0x142aabb5a: mov rdi, r13
    rdi = v3411;

    // 0x142aabb5d: xor rdi, rax
    rdi = v4020;

    // 0x142aabb64: mov rcx, rdi
    rcx = v4033;

    // 0x142aabb6b: mov r9, rdi
    r9 = v4033;

    // 0x142aabb7f: mov r15, r13
    r15 = v3411;

    // 0x142aabb82: xor r15, rbx
    r15 = v4062;

    // 0x142aabb89: mov rcx, r15
    rcx = v4073;

    // 0x142aabb97: mov r12, r15
    r12 = v4073;

    // 0x142aabbf5: mov r12, r13
    r12 = v3411;

    // 0x142aabbfc: xor r12, rdi
    r12 = v4207;

    // 0x142aabc03: mov rcx, r12
    rcx = v4229;

    // 0x142aabc0a: mov r13, r12
    r13 = v4229;

    // 0x142aabc48: mov r12, rdx
    r12 = v4022;

    // 0x142aabc4b: xor r12, rdi
    r12 = v4319;

    // 0x142aabc52: mov rcx, r12
    rcx = v4330;

    // 0x142aabc59: mov r13, r12
    r13 = v4330;

    // 0x142aabcbd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x142aabcc7: mov r13, rax
    r13 = v4465;

    // 0x142aabcff: sub r11, rcx
    r11 = v4526;

    // 0x142aabd12: add r8, rcx
    r8 = v4552;

    // 0x142aabd15: mov rax, qword ptr [rbp - 0x20]
    rax = v2921;

    // 0x142aabd1d: add r8, rbx
    r8 = v4560;

    // 0x142aabd5f: mov r10, rdx
    r10 = v4639;

    // 0x142aabd66: mov rdx, rax
    rdx = v4568;

    // 0x142aabd73: mov rax, qword ptr [rbp - 0x70]
    rax = v3102;

    // 0x142aabd77: mov r14, rax
    r14 = v4657;

    // 0x142aabd7a: xor r14, rsi
    r14 = v4655;

    // 0x142aabd81: mov rcx, r14
    rcx = v4668;

    // 0x142aabd88: mov rbx, r14
    rbx = v4668;

    // 0x142aabd92: add r10, r11
    r10 = v4647;

    // 0x142aabdaa: mov r14, rax
    r14 = v4657;

    // 0x142aabdad: xor r14, rsi
    r14 = v4727;

    // 0x142aabdb4: mov rcx, r14
    rcx = v4738;

    // 0x142aabdbb: mov r11, r14
    r11 = v4738;

    // 0x142aabde6: mov r15, rax
    r15 = v4657;

    // 0x142aabde9: xor r15, r14
    r15 = v4795;

    // 0x142aabdf0: mov rcx, r15
    rcx = v4806;

    // 0x142aabdf7: mov rbx, r15
    rbx = v4806;

    // 0x142aabe15: mov r15, rax
    r15 = v4657;

    // 0x142aabe18: mov r10, rax
    r10 = v4657;

    // 0x142aabe1b: xor r15, r14
    r15 = v4853;

    // 0x142aabe22: mov rcx, r15
    rcx = v4866;

    // 0x142aabe29: mov r12, r15
    r12 = v4866;

    // 0x142aabe57: mov r12, r13
    r12 = v4473;

    // 0x142aabe68: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2820;

    // 0x142aabe87: mov rax, r10
    rax = v4857;

    // 0x142aabe8a: xor rax, r15
    rax = v4986;

    // 0x142aabe91: mov rcx, rax
    rcx = v4997;

    // 0x142aabe98: mov r13, rax
    r13 = v4997;

    // 0x142aabec7: mov r14, rax
    r14 = v5065;

    // 0x142aabecc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2862;

    // 0x142aabed2: mov r13, rax
    r13 = v5075;

    // 0x142aabeea: mov r10, qword ptr [rbp - 0x58]
    r10 = v3415;

    // 0x142aabeee: mov rdi, r10
    rdi = v5106;

    // 0x142aabef1: xor rdi, rax
    rdi = v5104;

    // 0x142aabef8: mov rcx, rdi
    rcx = v5117;

    // 0x142aabeff: mov r11, rdi
    r11 = v5117;

    // 0x142aabf1d: mov rdi, r10
    rdi = v5106;

    // 0x142aabf20: xor rdi, rdx
    rdi = v5164;

    // 0x142aabf27: mov rcx, rdi
    rcx = v5175;

    // 0x142aabf2e: mov rax, rdi
    rax = v5175;

    // 0x142aabf59: mov rbx, r10
    rbx = v5106;

    // 0x142aabf5c: xor rbx, rdx
    rbx = v5231;

    // 0x142aabf63: mov rcx, rbx
    rcx = v5242;

    // 0x142aabf6a: mov r11, rbx
    r11 = v5242;

    // 0x142aabf71: shr r11, cl
    r11 = v5257;

    // 0x142aabf88: mov rbx, r10
    rbx = v5106;

    // 0x142aabf8b: xor rbx, rdx
    rbx = v5289;

    // 0x142aabf92: mov rcx, rbx
    rcx = v5300;

    // 0x142aabf99: mov r15, rbx
    r15 = v5300;

    // 0x142aabfdb: sub rax, r14
    rax = v5372;

    // 0x142aabfe4: imul rax, r13
    rax = v5393;

    // 0x142aabff9: mov rsi, rcx
    rsi = v5420;

    // 0x142aac00a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3411;

    // 0x142aac00e: xor r10, rdx
    r10 = v5440;

    // 0x142aac015: mov rcx, r10
    rcx = v5451;

    // 0x142aac01c: mov rdi, r10
    rdi = v5451;

    // 0x142aac030: add rax, r14
    rax = v5401;

    // 0x142aac051: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3063;

    // 0x142aac055: mov r9, rsi
    r9 = v5530;

    // 0x142aac058: xor r9, rdi
    r9 = t6;

    // 0x142aac05b: imul r9, rdi
    r9 = t7;

    // 0x142aac05f: mov rcx, r9
    rcx = v5541;

    // 0x142aac062: shr rcx, 0x3c
    rcx = t8;

    // 0x142aac066: mov rdx, r9
    rdx = v5541;

    // 0x142aac069: shr rdx, 0x20
    rdx = t9;

    // 0x142aac06d: shr rdx, cl
    rdx = t10;

    // 0x142aac070: add r10, rax
    r10 = v5498;

    // 0x142aac073: xor rdx, r9
    rdx = t11;

    // 0x142aac076: imul rdx, rdi
    rdx = t12;

    // 0x142aac084: mov rdi, rsi
    rdi = v5530;

    // 0x142aac087: xor rdi, rax
    rdi = t13;

    // 0x142aac08a: imul rdi, rax
    rdi = t14;

    // 0x142aac08e: mov rcx, rdi
    rcx = v5600;

    // 0x142aac091: shr rcx, 0x3c
    rcx = t15;

    // 0x142aac095: mov r9, rdi
    r9 = v5600;

    // 0x142aac098: shr r9, 0x20
    r9 = t16;

    // 0x142aac09c: shr r9, cl
    r9 = t17;

    // 0x142aac09f: xor r9, rdi
    r9 = t18;

    // 0x142aac0a2: imul r9, rax
    r9 = t19;

    // 0x142aac0a6: xor r9, rdx
    r9 = t20;

    // 0x142aac0b3: xor rax, r9
    rax = t21;

    // 0x142aac0c0: mov r11, rsi
    r11 = v5530;

    // 0x142aac0c3: xor r11, r9
    r11 = t22;

    // 0x142aac0c6: imul r11, r9
    r11 = t23;

    // 0x142aac0ca: mov rcx, r11
    rcx = v5667;

    // 0x142aac0cd: shr rcx, 0x3c
    rcx = t24;

    // 0x142aac0d1: mov rdi, r11
    rdi = v5667;

    // 0x142aac0d4: shr rdi, 0x20
    rdi = t25;

    // 0x142aac0d8: shr rdi, cl
    rdi = t26;

    // 0x142aac0db: xor rdi, r11
    rdi = t27;

    // 0x142aac0de: imul rdi, r9
    rdi = t28;

    // 0x142aac0e2: xor rdi, rdx
    rdi = t29;

    // 0x142aac0ef: mov r11, rsi
    r11 = v5530;

    // 0x142aac0f2: mov rbx, rsi
    rbx = v5530;

    // 0x142aac0f5: xor r11, r9
    r11 = t30;

    // 0x142aac0f8: imul r11, r9
    r11 = t31;

    // 0x142aac0fc: mov rcx, r11
    rcx = v5727;

    // 0x142aac0ff: shr rcx, 0x3c
    rcx = t32;

    // 0x142aac103: mov r15, r11
    r15 = v5727;

    // 0x142aac106: shr r15, 0x20
    r15 = t33;

    // 0x142aac10a: shr r15, cl
    r15 = t34;

    // 0x142aac117: xor rcx, rdi
    rcx = t35;

    // 0x142aac11a: or rcx, rax
    rcx = t36;

    // 0x142aac11d: xor r15, r11
    r15 = t37;

    // 0x142aac120: imul r15, r9
    r15 = t38;

    // 0x142aac124: xor r15, rdx
    r15 = t39;

    // 0x142aac131: xor rax, r15
    rax = t40;

    // 0x142aac134: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x142aac13a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3243;

    // 0x142aac15a: mov r14, r11
    r14 = v5835;

    // 0x142aac15f: or rax, rcx
    rax = t41;

    // 0x142aac162: sete dil
    rdi = t42;

    // 0x142aac166: mov r11, rdi
    r11 = v5855;

    // 0x142aac173: mov rdi, rbx
    rdi = v5718;

    // 0x142aac176: xor rdi, rax
    rdi = t43;

    // 0x142aac179: imul rdi, rax
    rdi = t44;

    // 0x142aac17d: mov rcx, rdi
    rcx = v5870;

    // 0x142aac180: shr rcx, 0x3c
    rcx = t45;

    // 0x142aac184: mov rbx, rdi
    rbx = v5870;

    // 0x142aac187: shr rbx, 0x20
    rbx = t46;

    // 0x142aac18b: shr rbx, cl
    rbx = t47;

    // 0x142aac195: mov r15b, byte ptr [rbp - 0x40]
    r15 = t48;

    // 0x142aac1a4: xor rbx, rdi
    rbx = t49;

    // 0x142aac1a7: imul rbx, rax
    rbx = t50;

    // 0x142aac1ab: xor rbx, rdx
    rbx = t51;

    // 0x142aac1b2: mov rax, rbx
    rax = v5936;

    // 0x142aac1b5: sub rax, r10
    rax = t52;

    // 0x142aac1b8: sub rax, r14
    rax = v5956;

    // 0x142aac1c5: add r15, rax
    r15 = t53;

    // 0x142aac1db: mov rbx, rsi
    rbx = v5799;

    // 0x142aac1e1: mov r11, rcx
    r11 = v6005;

    // 0x142aac1ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2805;

    // 0x142aac1f2: mov rdi, rsi
    rdi = v6011;

    // 0x142aac1f5: xor rdi, rax
    rdi = t54;

    // 0x142aac1f8: imul rdi, rax
    rdi = t55;

    // 0x142aac1fc: mov rcx, rdi
    rcx = v6022;

    // 0x142aac1ff: shr rcx, 0x3c
    rcx = t56;

    // 0x142aac203: mov rdx, rdi
    rdx = v6022;

    // 0x142aac206: shr rdx, 0x20
    rdx = t57;

    // 0x142aac20a: shr rdx, cl
    rdx = t58;

    // 0x142aac217: mov r9, qword ptr [rbp - 0x38]
    r9 = v4697;

    // 0x142aac21f: xor rdx, rdi
    rdx = t59;

    // 0x142aac222: imul rdx, rax
    rdx = t60;

    // 0x142aac230: mov rdi, rsi
    rdi = v6011;

    // 0x142aac233: xor rdi, rax
    rdi = t61;

    // 0x142aac236: imul rdi, rax
    rdi = t62;

    // 0x142aac23a: mov rcx, rdi
    rcx = v6088;

    // 0x142aac23d: shr rcx, 0x3c
    rcx = t63;

    // 0x142aac241: mov r8, rdi
    r8 = v6088;

    // 0x142aac244: shr r8, 0x20
    r8 = t64;

    // 0x142aac248: shr r8, cl
    r8 = t65;

    // 0x142aac24b: xor r8, rdi
    r8 = t66;

    // 0x142aac24e: imul r8, rax
    r8 = t67;

    // 0x142aac252: xor r8, rdx
    r8 = t68;

    // 0x142aac25f: mov rdi, rsi
    rdi = v6011;

    // 0x142aac262: xor rdi, rax
    rdi = t69;

    // 0x142aac265: imul rdi, rax
    rdi = t70;

    // 0x142aac269: mov rcx, rdi
    rcx = v6146;

    // 0x142aac26c: shr rcx, 0x3c
    rcx = t71;

    // 0x142aac270: mov r9, rdi
    r9 = v6146;

    // 0x142aac273: shr r9, 0x20
    r9 = t72;

    // 0x142aac277: shr r9, cl
    r9 = t73;

    // 0x142aac284: xor rcx, r8
    rcx = t74;

    // 0x142aac287: xor r9, rdi
    r9 = t75;

    // 0x142aac28a: imul r9, rax
    r9 = t76;

    // 0x142aac28e: xor r9, rdx
    r9 = t77;

    // 0x142aac29b: xor rax, r9
    rax = t78;

    // 0x142aac29e: or rax, rcx
    rax = t79;

    // 0x142aac2ab: mov r8, rsi
    r8 = v6011;

    // 0x142aac2ae: xor r8, rdi
    r8 = t80;

    // 0x142aac2b1: imul r8, rdi
    r8 = t81;

    // 0x142aac2b5: mov rcx, r8
    rcx = v6229;

    // 0x142aac2b8: shr rcx, 0x3c
    rcx = t82;

    // 0x142aac2bc: mov r9, r8
    r9 = v6229;

    // 0x142aac2bf: shr r9, 0x20
    r9 = t83;

    // 0x142aac2c3: shr r9, cl
    r9 = t84;

    // 0x142aac2c6: xor r9, r8
    r9 = t85;

    // 0x142aac2c9: imul r9, rdi
    r9 = t86;

    // 0x142aac2cd: xor r9, rdx
    r9 = t87;

    // 0x142aac2da: xor rcx, r9
    rcx = t88;

    // 0x142aac2dd: mov r9, rbx
    r9 = v6003;

    // 0x142aac2f8: add r8, r10
    r8 = v5570;

    // 0x142aac316: or rcx, rax
    rcx = t89;

    // 0x142aac319: sete dil
    rdi = t90;

    // 0x142aac320: mov r13, r11
    r13 = v6371;

    // 0x142aac331: mov rdi, rsi
    rdi = v6011;

    // 0x142aac334: xor rdi, rax
    rdi = t91;

    // 0x142aac337: imul rdi, rax
    rdi = t92;

    // 0x142aac33b: mov rcx, rdi
    rcx = v6402;

    // 0x142aac33e: shr rcx, 0x3c
    rcx = t93;

    // 0x142aac342: mov r12, rdi
    r12 = v6402;

    // 0x142aac345: shr r12, 0x20
    r12 = t94;

    // 0x142aac349: shr r12, cl
    r12 = t95;

    // 0x142aac34c: xor r12, rdi
    r12 = t96;

    // 0x142aac34f: imul r12, rax
    r12 = t97;

    // 0x142aac353: xor r12, rdx
    r12 = t98;

    // 0x142aac356: sub r12, r10
    r12 = t99;

    // 0x142aac359: sub r12, r14
    r12 = v6449;

    // 0x142aac35c: sub r12, r15
    r12 = v6457;

    // 0x142aac35f: sub r12, rbx
    r12 = v6465;

    // 0x142aac36c: add r11, r12
    r11 = t100;

    // 0x142aac37e: add r8, rax
    r8 = v6320;

    // 0x142aac38b: mov r14, qword ptr [rbp - 0x88]
    r14 = v3117;

    // 0x142aac392: mov r12, r14
    r12 = v6518;

    // 0x142aac395: xor r12, rax
    r12 = t101;

    // 0x142aac398: imul r12, rax
    r12 = t102;

    // 0x142aac39c: mov rcx, r12
    rcx = v6529;

    // 0x142aac39f: shr rcx, 0x3c
    rcx = t103;

    // 0x142aac3a3: mov rdx, r12
    rdx = v6529;

    // 0x142aac3a6: shr rdx, 0x20
    rdx = t104;

    // 0x142aac3aa: shr rdx, cl
    rdx = t105;

    // 0x142aac3ba: xor rdx, r12
    rdx = t106;

    // 0x142aac3bd: imul rdx, rax
    rdx = t107;

    // 0x142aac3cb: mov r8, r14
    r8 = v6518;

    // 0x142aac3ce: xor r8, rax
    r8 = t108;

    // 0x142aac3d1: imul r8, rax
    r8 = t109;

    // 0x142aac3d5: mov rcx, r8
    rcx = v6590;

    // 0x142aac3d8: shr rcx, 0x3c
    rcx = t110;

    // 0x142aac3dc: mov r12, r8
    r12 = v6590;

    // 0x142aac3df: shr r12, 0x20
    r12 = t111;

    // 0x142aac3e3: shr r12, cl
    r12 = t112;

    // 0x142aac3e6: xor r12, r8
    r12 = t113;

    // 0x142aac3e9: imul r12, rax
    r12 = t114;

    // 0x142aac3ed: xor r12, rdx
    r12 = t115;

    // 0x142aac3fa: mov rax, r14
    rax = v6518;

    // 0x142aac3fd: xor rax, rsi
    rax = t116;

    // 0x142aac400: imul rax, rsi
    rax = t117;

    // 0x142aac404: mov rcx, rax
    rcx = v6648;

    // 0x142aac407: shr rcx, 0x3c
    rcx = t118;

    // 0x142aac40b: mov r8, rax
    r8 = v6648;

    // 0x142aac40e: shr r8, 0x20
    r8 = t119;

    // 0x142aac412: shr r8, cl
    r8 = t120;

    // 0x142aac41f: xor rcx, r12
    rcx = t121;

    // 0x142aac422: xor r8, rax
    r8 = t122;

    // 0x142aac425: imul r8, rsi
    r8 = t123;

    // 0x142aac429: xor r8, rdx
    r8 = t124;

    // 0x142aac436: xor rax, r8
    rax = t125;

    // 0x142aac43c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2921;

    // 0x142aac44b: or rax, rcx
    rax = t126;

    // 0x142aac44e: sete sil
    rsi = t127;

    // 0x142aac45c: mov rax, r14
    rax = v6518;

    // 0x142aac45f: xor rax, r9
    rax = t128;

    // 0x142aac462: imul rax, r9
    rax = t129;

    // 0x142aac466: mov rcx, rax
    rcx = v6750;

    // 0x142aac469: shr rcx, 0x3c
    rcx = t130;

    // 0x142aac46d: mov r8, rax
    r8 = v6750;

    // 0x142aac470: shr r8, 0x20
    r8 = t131;

    // 0x142aac474: shr r8, cl
    r8 = t132;

    // 0x142aac47a: xor r8, rax
    r8 = t133;

    // 0x142aac47d: imul r8, r9
    r8 = t134;

    // 0x142aac481: xor r8, rdx
    r8 = t135;

    // 0x142aac494: sete r9b
    r9 = t136;

    // 0x142aac4a2: xor r14, rdi
    r14 = t137;

    // 0x142aac4a5: imul r14, rdi
    r14 = t138;

    // 0x142aac4a9: mov rcx, r14
    rcx = v6832;

    // 0x142aac4ac: shr rcx, 0x3c
    rcx = t139;

    // 0x142aac4b0: mov r8, r14
    r8 = v6832;

    // 0x142aac4b3: shr r8, 0x20
    r8 = t140;

    // 0x142aac4b7: shr r8, cl
    r8 = t141;

    // 0x142aac4c1: xor r8, r14
    r8 = t142;

    // 0x142aac4c4: imul r8, rdi
    r8 = t143;

    // 0x142aac4c8: xor r8, rdx
    r8 = t144;

    // 0x142aac4cb: sub r8, r10
    r8 = t145;

    // 0x142aac4ce: sub r8, qword ptr [rbp - 0xa0]
    r8 = v6888;

    // 0x142aac4d5: sub r8, r15
    r8 = v6896;

    // 0x142aac4d8: sub r8, rbx
    r8 = v6904;

    // 0x142aac4db: sub r8, r11
    r8 = v6912;

    // 0x142aac4de: sub r8, r13
    r8 = v6920;

    // 0x142aac4eb: add rax, r8
    rax = t146;

    // 0x142aac4f5: add r10, qword ptr [rbp - 0xb0]
    r10 = v6946;

    // 0x142aac4fc: add r10, qword ptr [rbp - 0xa8]
    r10 = v6954;

    // 0x142aac503: add r10, r13
    r10 = v6962;

    // 0x142aac517: add rcx, rax
    rcx = v6980;

    // 0x142aac51a: mov r13, rcx
    r13 = v6992;

    // 0x142aac521: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4285;

    // 0x142aac528: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4185;

    // 0x142aac52f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2820;

    // 0x142aac538: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3050;

    // 0x142aac53f: mov r15, qword ptr [rbp - 0x58]
    r15 = v3415;

    // 0x142aac543: sub r8, r15
    r8 = v7028;

    // 0x142aac546: mov rax, qword ptr [rbp - 0x28]
    rax = v5822;

    // 0x142aac54a: mov r11, qword ptr [rbp - 0x38]
    r11 = v6338;

    // 0x142aac54e: or rax, r11
    rax = v7042;

    // 0x142aac551: or rax, qword ptr [rbp - 0x18]
    rax = v5907;

    // 0x142aac555: or rax, qword ptr [rbp - 0x10]
    rax = v6371;

    // 0x142aac560: or rcx, qword ptr [rbp - 0xc0]
    rcx = v4386;

    // 0x142aac56a: or r9, r12
    r9 = v6724;

    // 0x142aac578: mov r14, rax
    r14 = v7058;

    // 0x142aac57b: or r14, rdi
    r14 = v7111;

    // 0x142aac582: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4465;

    // 0x142aac586: sub rsi, r15
    rsi = v7126;

    // 0x142aac589: sub rsi, r8
    rsi = v7128;

    // 0x142aac58c: add r8, r15
    r8 = v7030;

    // 0x142aac593: add rsi, r8
    rsi = v7144;

    // 0x142aac596: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x142aac5b3: mov r15, r10
    r15 = v7022;

    // 0x142aac5ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3063;

    // 0x142aac5be: sub rsi, r8
    rsi = t147;

    // 0x142aac5cb: add r10, rsi
    r10 = t148;

    // 0x142aac5ce: mov rsi, rax
    rsi = v7058;

    // 0x142aac5d1: or rsi, r9
    rsi = v7083;

    // 0x142aac5d4: or rdi, rsi
    rdi = v7229;

    // 0x142aac5e8: add r10, rdi
    r10 = v7249;

    // 0x142aac5f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6371;

    // 0x142aac5f4: or rdx, r11
    rdx = v7042;

    // 0x142aac5fb: mov r11, qword ptr [rbp - 0x80]
    r11 = v2805;

    // 0x142aac5ff: mov r10, qword ptr [rbp - 0x108]
    r10 = v3130;

    // 0x142aac606: sub r10, r11
    r10 = t149;

    // 0x142aac60d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3117;

    // 0x142aac614: sub r8, r11
    r8 = t150;

    // 0x142aac617: mov rdi, r8
    rdi = v7314;

    // 0x142aac61a: mov rbx, r8
    rbx = v7314;

    // 0x142aac61d: sub rdi, r10
    rdi = v7322;

    // 0x142aac620: add r10, r11
    r10 = v7296;

    // 0x142aac627: add rdi, r10
    rdi = v7334;

    // 0x142aac63f: mov r13, qword ptr [rbp - 0x110]
    r13 = v3089;

    // 0x142aac646: sub rdi, r13
    rdi = t151;

    // 0x142aac653: add r8, rdi
    r8 = t152;

    // 0x142aac656: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5075;

    // 0x142aac65a: imul r8, rdx
    r8 = v7386;

    // 0x142aac66b: sub rdi, r13
    rdi = t153;

    // 0x142aac66e: sub rdi, r8
    rdi = t154;

    // 0x142aac67b: add r10, rdi
    r10 = t155;

    // 0x142aac67e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5420;

    // 0x142aac682: imul r10, rcx
    r10 = v7427;

    // 0x142aac686: add r10, r8
    r10 = t156;

    // 0x142aac689: add r13, r10
    r13 = t157;

    // 0x142aac68c: neg r10
    r10 = t158;

    // 0x142aac693: add r10, r13
    r10 = v7449;

    // 0x142aac69e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3102;

    // 0x142aac6ba: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3927;

    // 0x142aac6c1: sub rdi, rsi
    rdi = v7512;

    // 0x142aac6c4: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3728;

    // 0x142aac6cf: add rsi, rdi
    rsi = v7530;

    // 0x142aac6da: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3115;

    // 0x142aac6e1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3247;

    // 0x142aac6e8: sub rsi, rdi
    rsi = t159;

    // 0x142aac6eb: or rax, rdx
    rax = v7394;

    // 0x142aac6f1: mov r13, rcx
    r13 = v7435;

    // 0x142aac6f4: imul rax, rsi
    rax = v7557;

    // 0x142aac6f8: mov r8, qword ptr [rbp - 0x78]
    r8 = v4465;

    // 0x142aac6ff: sub r8, rax
    r8 = t160;

    // 0x142aac706: add r8, rax
    r8 = v7581;

    // 0x142aac709: add r8, rdi
    r8 = t161;

    // 0x142aac725: sub rax, r11
    rax = t162;

    // 0x142aac728: sub rax, rbx
    rax = v7647;

    // 0x142aac735: add rsi, rax
    rsi = t163;

    // 0x142aac73c: add rsi, rbx
    rsi = v7634;

    // 0x142aac73f: add rsi, r11
    rsi = v7296;

    // 0x142aac757: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3415;

    // 0x142aac75b: sub rdx, rbx
    rdx = v7706;

    // 0x142aac778: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3025;

    // 0x142aac77f: mov r11, qword ptr [rbp - 0x60]
    r11 = v3076;

    // 0x142aac7a3: add rdi, qword ptr [rbp - 0x40]
    rdi = t164;

    // 0x142aac7a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5822;

    // 0x142aac7af: sub rdi, r8
    rdi = v7782;

    // 0x142aac7bc: add r10, rdi
    r10 = t165;

    // 0x142aac7bf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5907;

    // 0x142aac7c7: or rdi, rcx
    rdi = v7790;

    // 0x142aac7ce: add rax, rbx
    rax = v7713;

    // 0x142aac7d9: add r8, rdx
    r8 = v7735;

    // 0x142aac7e9: add rax, r10
    rax = v7860;

    // 0x142aac7f4: add rsi, qword ptr [rbp - 0xb8]
    rsi = v7756;

    // 0x142aac811: imul rax, r13
    rax = v7913;

    // 0x142aac81f: imul r13, rdx
    r13 = v7919;

    // 0x142aac834: sub r13, rdx
    r13 = v7921;

    // 0x142aac849: sub r13, rsi
    r13 = v7939;

    // 0x142aac860: add rax, rdx
    rax = v7983;

    // 0x142aac863: add rax, rsi
    rax = v7991;

    // 0x142aac866: add rax, rdi
    rax = v7999;

    // 0x142aac881: pop rbp
    rbp = v2057;

    // 0x14041f919: mov rsp, r12
    rsp = v7164;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7156;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7257;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7346;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7469;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7534;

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
    rdi = v7615;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7685;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8089;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8065;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8059;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3567;

    // 0x1401c0824: mov r8, rbx
    r8 = v8260;

    // 0x1401c082b: mov r13, r8
    r13 = v8270;

    // 0x1401c0832: mov rcx, r8
    rcx = v8270;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x23c34600;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8352;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8387;

    // 0x14014ff78: mov rsi, r8
    rsi = v8424;

    // 0x14014ff7b: mov rax, rcx
    rax = v8403;

    // 0x14014ff88: mov r10, rsi
    r10 = v8494;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8502;

    // 0x14014ff96: mov rcx, r10
    rcx = v8502;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8370;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8396;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8558;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8621;

    // 0x140097d94: mov rax, rcx
    rax = v8598;

    // 0x140097da1: mov r10, rcx
    r10 = v8598;

    // 0x140097da8: mov rsi, r10
    rsi = v8679;

    // 0x140097daf: mov rcx, r10
    rcx = v8679;

    // 0x140097db6: shr rsi, cl
    rsi = v8685;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8734;

    // 0x140097e1c: mov rax, r10
    rax = v8771;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t180;
    *(uint8_t*)0x7fff001fee96 = t181;
    *(uint8_t*)0x7fff001fee95 = t182;
    *(uint8_t*)0x7fff001fee94 = t183;
    *(uint8_t*)0x7fff001fee93 = t184;
    *(uint8_t*)0x7fff001fee92 = t185;
    *(uint8_t*)0x7fff001fee91 = t186;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t187;
    *(uint8_t*)0x7fff001feece = t188;
    *(uint8_t*)0x7fff001feecd = t189;
    *(uint8_t*)0x7fff001feecc = t190;
    *(uint8_t*)0x7fff001feecb = t191;
    *(uint8_t*)0x7fff001feeca = t192;
    *(uint8_t*)0x7fff001feec9 = t193;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001fef2f = t201;
    *(uint8_t*)0x7fff001fef2e = t202;
    *(uint8_t*)0x7fff001fef2d = t203;
    *(uint8_t*)0x7fff001fef2c = t204;
    *(uint8_t*)0x7fff001fef2b = t205;
    *(uint8_t*)0x7fff001fef2a = t206;
    *(uint8_t*)0x7fff001fef29 = t207;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t208;
    *(uint8_t*)0x7fff001fef3e = t209;
    *(uint8_t*)0x7fff001fef3d = t210;
    *(uint8_t*)0x7fff001fef3c = t211;
    *(uint8_t*)0x7fff001fef3b = t212;
    *(uint8_t*)0x7fff001fef3a = t213;
    *(uint8_t*)0x7fff001fef39 = t214;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t215;
    *(uint8_t*)0x7fff001fef46 = t216;
    *(uint8_t*)0x7fff001fef45 = t217;
    *(uint8_t*)0x7fff001fef44 = t218;
    *(uint8_t*)0x7fff001fef43 = t219;
    *(uint8_t*)0x7fff001fef42 = t220;
    *(uint8_t*)0x7fff001fef41 = t221;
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
    *(uint8_t*)0x7fff001fef67 = t222;
    *(uint8_t*)0x7fff001fef66 = t223;
    *(uint8_t*)0x7fff001fef65 = t224;
    *(uint8_t*)0x7fff001fef64 = t225;
    *(uint8_t*)0x7fff001fef63 = t226;
    *(uint8_t*)0x7fff001fef62 = t227;
    *(uint8_t*)0x7fff001fef61 = t228;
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
    *(uint8_t*)0x7fff001fef97 = t229;
    *(uint8_t*)0x7fff001fef96 = t230;
    *(uint8_t*)0x7fff001fef95 = t231;
    *(uint8_t*)0x7fff001fef94 = t232;
    *(uint8_t*)0x7fff001fef93 = t233;
    *(uint8_t*)0x7fff001fef92 = t234;
    *(uint8_t*)0x7fff001fef91 = t235;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t236;
    *(uint8_t*)0x7fff001fef9e = t237;
    *(uint8_t*)0x7fff001fef9d = t238;
    *(uint8_t*)0x7fff001fef9c = t239;
    *(uint8_t*)0x7fff001fef9b = t240;
    *(uint8_t*)0x7fff001fef9a = t241;
    *(uint8_t*)0x7fff001fef99 = t242;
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
    *(uint8_t*)0x7fff001fefb7 = t243;
    *(uint8_t*)0x7fff001fefb6 = t244;
    *(uint8_t*)0x7fff001fefb5 = t245;
    *(uint8_t*)0x7fff001fefb4 = t246;
    *(uint8_t*)0x7fff001fefb3 = t247;
    *(uint8_t*)0x7fff001fefb2 = t248;
    *(uint8_t*)0x7fff001fefb1 = t249;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140413a6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005fcae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005fcbc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14005fcd1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142aab6fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aab70d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142aab738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb834e1458566869;

    // 0x142aab73b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142aab74b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb834e145856686a;

    // 0x142aab785: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9af28566210b370e;

    // 0x142aab7ed: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x39;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0x98;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0xec;
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x142aab800: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t257;
    *(uint8_t*)0x7fff001fed3e = t258;
    *(uint8_t*)0x7fff001fed3d = t259;
    *(uint8_t*)0x7fff001fed3c = t260;
    *(uint8_t*)0x7fff001fed3b = t261;
    *(uint8_t*)0x7fff001fed3a = t262;
    *(uint8_t*)0x7fff001fed39 = t263;
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x142aab80c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t264;
    *(uint8_t*)0x7fff001fedce = t265;
    *(uint8_t*)0x7fff001fedcd = t266;
    *(uint8_t*)0x7fff001fedcc = t267;
    *(uint8_t*)0x7fff001fedcb = t268;
    *(uint8_t*)0x7fff001fedca = t269;
    *(uint8_t*)0x7fff001fedc9 = t270;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x142aab818: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3076;

    // 0x142aab824: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v3089;

    // 0x142aab833: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x142aab847: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t278;
    *(uint8_t*)0x7fff001fedae = t279;
    *(uint8_t*)0x7fff001fedad = t280;
    *(uint8_t*)0x7fff001fedac = t281;
    *(uint8_t*)0x7fff001fedab = t282;
    *(uint8_t*)0x7fff001fedaa = t283;
    *(uint8_t*)0x7fff001feda9 = t284;
    *(uint64_t*)0x7fff001feda8 = v3117;

    // 0x142aab856: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x84;
    *(uint8_t*)0x7fff001fed2e = 0xa;
    *(uint8_t*)0x7fff001fed2d = 0x8f;
    *(uint8_t*)0x7fff001fed2c = 0x94;
    *(uint8_t*)0x7fff001fed2b = 0x16;
    *(uint8_t*)0x7fff001fed2a = 0xda;
    *(uint8_t*)0x7fff001fed29 = 0x76;
    *(uint64_t*)0x7fff001fed28 = v3130;

    // 0x142aab867: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x91;
    *(uint8_t*)0x7fff001fed9d = 0xb2;
    *(uint8_t*)0x7fff001fed9c = 0x26;
    *(uint8_t*)0x7fff001fed9b = 0x25;
    *(uint8_t*)0x7fff001fed9a = 0xf0;
    *(uint8_t*)0x7fff001fed99 = 0x10;
    *(uint64_t*)0x7fff001fed98 = v3042;

    // 0x142aab88f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2862;

    // 0x142aab8ac: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe7408695a2ade4e8;

    // 0x142aab8c1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd4;
    *(uint8_t*)0x7fff001fed1e = 0x91;
    *(uint8_t*)0x7fff001fed1d = 0xb2;
    *(uint8_t*)0x7fff001fed1c = 0x26;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0x10;
    *(uint64_t*)0x7fff001fed18 = v3247;

    // 0x142aab91b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3243;

    // 0x142aab933: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t285;
    *(uint8_t*)0x7fff001fed36 = t286;
    *(uint8_t*)0x7fff001fed35 = t287;
    *(uint8_t*)0x7fff001fed34 = t288;
    *(uint8_t*)0x7fff001fed33 = t289;
    *(uint8_t*)0x7fff001fed32 = t290;
    *(uint8_t*)0x7fff001fed31 = t291;
    *(uint64_t*)0x7fff001fed30 = v3115;

    // 0x142aab94d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3415;

    // 0x142aab9e0: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3567;

    // 0x142aaba76: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x31;
    *(uint8_t*)0x7fff001fed56 = 0xa6;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0xf3;
    *(uint8_t*)0x7fff001fed53 = 0xc5;
    *(uint8_t*)0x7fff001fed52 = 0xd6;
    *(uint8_t*)0x7fff001fed51 = 0x9c;
    *(uint64_t*)0x7fff001fed50 = v3688;

    // 0x142aaba83: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3728;

    // 0x142aaba94: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3749;

    // 0x142aabae5: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x142aabaf3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x142aabb07: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xa8;
    *(uint8_t*)0x7fff001fed4e = 0x40;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0x71;
    *(uint8_t*)0x7fff001fed4b = 0x6e;
    *(uint8_t*)0x7fff001fed4a = 0xc8;
    *(uint8_t*)0x7fff001fed49 = 0xaa;
    *(uint64_t*)0x7fff001fed48 = v3927;

    // 0x142aabb1f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3950;

    // 0x142aabb90: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x142aabbde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4185;

    // 0x142aabbf8: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3411;

    // 0x142aabc2d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4285;

    // 0x142aabc3a: mov dword ptr [rbp - 0x48], r11d
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142aabc7c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4386;

    // 0x142aabca2: mov dword ptr [rbx + r8], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0xea;
    *(uint8_t*)0x7fff001ff020 = 0x60;
    *(uint32_t*)0x7fff001ff020 = 0xea60;

    // 0x142aabcca: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x57;
    *(uint8_t*)0x7fff001fedbe = 0x41;
    *(uint8_t*)0x7fff001fedbd = 0x19;
    *(uint8_t*)0x7fff001fedbc = 0x6d;
    *(uint8_t*)0x7fff001fedbb = 0x2f;
    *(uint8_t*)0x7fff001fedba = 0x78;
    *(uint8_t*)0x7fff001fedb9 = 0x33;
    *(uint64_t*)0x7fff001fedb8 = v4465;

    // 0x142aabd2a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x61;
    *(uint8_t*)0x7fff001fede6 = 0x8e;
    *(uint8_t*)0x7fff001fede5 = 0x74;
    *(uint8_t*)0x7fff001fede4 = 0xc0;
    *(uint8_t*)0x7fff001fede3 = 0x93;
    *(uint8_t*)0x7fff001fede2 = 0x5f;
    *(uint8_t*)0x7fff001fede1 = 0x7;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x142aabd95: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4697;

    // 0x142aabeb6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x291685c1afc47ecb;

    // 0x142aabed5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5075;

    // 0x142aabfd4: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5069;

    // 0x142aabff3: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142aabffc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5420;

    // 0x142aac152: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5822;

    // 0x142aac1a0: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5907;

    // 0x142aac1ae: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t292;
    *(uint8_t*)0x7fff001fedf6 = t293;
    *(uint8_t*)0x7fff001fedf5 = t294;
    *(uint8_t*)0x7fff001fedf4 = t295;
    *(uint8_t*)0x7fff001fedf3 = t296;
    *(uint8_t*)0x7fff001fedf2 = t297;
    *(uint8_t*)0x7fff001fedf1 = t298;
    *(uint64_t*)0x7fff001fedf0 = v5936;

    // 0x142aac1d8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa42bd7d05be4aee2;

    // 0x142aac21b: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6053;

    // 0x142aac2e6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5839;

    // 0x142aac2f1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6307;

    // 0x142aac30c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6338;

    // 0x142aac323: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6371;

    // 0x142aac377: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6495;

    // 0x142aac491: cmp r8, rax
    *(bytes<0>*)<sym> = t299;

    // 0x142aac51d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x88;
    *(uint8_t*)0x7fff001fee16 = 0x78;
    *(uint8_t*)0x7fff001fee15 = 0x29;
    *(uint8_t*)0x7fff001fee14 = 0xfc;
    *(uint8_t*)0x7fff001fee13 = 0x8e;
    *(uint8_t*)0x7fff001fee12 = 0xbc;
    *(uint8_t*)0x7fff001fee11 = 0xc1;
    *(uint64_t*)0x7fff001fee10 = v6992;

    // 0x142aac59d: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x88;
    *(uint8_t*)0x7fff001fee46 = 0x78;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0x8e;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v7000;

    // 0x142aac5a1: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7156;

    // 0x142aac5eb: mov qword ptr [r12 + 0x30], r10
    *(uint64_t*)0x7fff001fee70 = v7257;

    // 0x142aac5f7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7278;

    // 0x142aac62a: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
    *(uint64_t*)0x7fff001feec8 = v7346;

    // 0x142aac696: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v7469;

    // 0x142aac6d2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7534;

    // 0x142aac70c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
    *(uint64_t*)0x7fff001fef98 = v7615;

    // 0x142aac742: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
    *(uint64_t*)0x7fff001fefb0 = v7685;

    // 0x142aac7d1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7831;

    // 0x142aac7ec: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7868;

    // 0x142aac7fb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7887;

    // 0x14041f91c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14041f921;

    // 0x14041f929: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14041f92d;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t328;
    *(uint8_t*)0x7fff001feff6 = t329;
    *(uint8_t*)0x7fff001feff5 = t330;
    *(uint8_t*)0x7fff001feff4 = t331;
    *(uint8_t*)0x7fff001feff3 = t332;
    *(uint8_t*)0x7fff001feff2 = t333;
    *(uint8_t*)0x7fff001feff1 = t334;
    *(uint64_t*)0x7fff001feff0 = v8095;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t335;
    *(uint8_t*)0x7fff001fefee = t336;
    *(uint8_t*)0x7fff001fefed = t337;
    *(uint8_t*)0x7fff001fefec = t338;
    *(uint8_t*)0x7fff001fefeb = t339;
    *(uint8_t*)0x7fff001fefea = t340;
    *(uint8_t*)0x7fff001fefe9 = t341;
    *(uint64_t*)0x7fff001fefe8 = v8071;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t342;
    *(uint8_t*)0x7fff001fefe6 = t343;
    *(uint8_t*)0x7fff001fefe5 = t344;
    *(uint8_t*)0x7fff001fefe4 = t345;
    *(uint8_t*)0x7fff001fefe3 = t346;
    *(uint8_t*)0x7fff001fefe2 = t347;
    *(uint8_t*)0x7fff001fefe1 = t348;
    *(uint64_t*)0x7fff001fefe0 = v8093;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8069;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t349;
    *(uint8_t*)0x7fff001fefd6 = t350;
    *(uint8_t*)0x7fff001fefd5 = t351;
    *(uint8_t*)0x7fff001fefd4 = t352;
    *(uint8_t*)0x7fff001fefd3 = t353;
    *(uint8_t*)0x7fff001fefd2 = t354;
    *(uint8_t*)0x7fff001fefd1 = t355;
    *(uint64_t*)0x7fff001fefd0 = v8079;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t356;
    *(uint8_t*)0x7fff001fefce = t357;
    *(uint8_t*)0x7fff001fefcd = t358;
    *(uint8_t*)0x7fff001fefcc = t359;
    *(uint8_t*)0x7fff001fefcb = t360;
    *(uint8_t*)0x7fff001fefca = t361;
    *(uint8_t*)0x7fff001fefc9 = t362;
    *(uint64_t*)0x7fff001fefc8 = v8111;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t363;
    *(uint8_t*)0x7fff001fefc6 = t364;
    *(uint8_t*)0x7fff001fefc5 = t365;
    *(uint8_t*)0x7fff001fefc4 = t366;
    *(uint8_t*)0x7fff001fefc3 = t367;
    *(uint8_t*)0x7fff001fefc2 = t368;
    *(uint8_t*)0x7fff001fefc1 = t369;
    *(uint64_t*)0x7fff001fefc0 = v8101;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v8109;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t377;
    *(uint8_t*)0x7fff001fef16 = t378;
    *(uint8_t*)0x7fff001fef15 = t379;
    *(uint8_t*)0x7fff001fef14 = t380;
    *(uint8_t*)0x7fff001fef13 = t381;
    *(uint8_t*)0x7fff001fef12 = t382;
    *(uint8_t*)0x7fff001fef11 = t383;
    *(uint64_t*)0x7fff001fef10 = v8115;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x23;
    *(uint8_t*)0x7fff001feed2 = 0xc3;
    *(uint8_t*)0x7fff001feed1 = 0x46;
    *(uint64_t*)0x7fff001feed0 = v8332;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x16;
    *(uint8_t*)0x7fff001feec9 = 0xbc;
    *(uint64_t*)0x7fff001feec8 = v8243;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
    *(uint64_t*)0x7fff001feec0 = v8241;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v8260;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v8494;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8531;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v8544;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
