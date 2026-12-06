# Devirtualized pseudocode — chain driver_14038f595

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f595` |
| seed | `0x846ca857c686b916` |
| insns_emulated | `10000` |
| expected_insns | `1083` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x452e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1016 |
| raw mem_writes | 18925 |
| stmts after lifting | 19941 |
| constant-only writes before fold | 19071 |
| constant-only writes after fold  | 19071 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 18380 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x67
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4530
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v2994 - v2818)
    t3 = (v4333 ^ v4331)
    t4 = (v4335 * v4331)
    t5 = (v4346 >> 0x3c)
    t6 = (v4355 >> 0x20)
    t7 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
    t8 = (v4373 ^ v4371)
    t9 = (v4375 * v4371)
   t10 = (v4386 >> 0x3c)
   t11 = (v4395 >> 0x20)
   t12 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t13 = (v4364 ^ v4342)
   t14 = (v4411 * v4331)
   t15 = (v4404 ^ v4382)
   t16 = (v4422 * v4371)
   t17 = (v4429 ^ v4418)
   t18 = (v4440 ^ v4433)
   t19 = (v4451 ^ v4449)
   t20 = (v4453 * v4449)
   t21 = (v4464 >> 0x3c)
   t22 = (v4473 >> 0x20)
   t23 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t24 = (v4482 ^ v4460)
   t25 = (v4489 * v4449)
   t26 = (v4496 ^ v4418)
   t27 = (v4507 ^ v4500)
   t28 = (v4518 ^ v4516)
   t29 = (v4520 * v4516)
   t30 = (v4531 >> 0x3c)
   t31 = (v4540 >> 0x20)
   t32 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t33 = (v4509 | v4442)
   t34 = (v4549 ^ v4527)
   t35 = (v4563 * v4516)
   t36 = (v4570 ^ v4418)
   t37 = (v4581 ^ v4574)
   t38 = (v4583 | v4556)
   t39 = concat(0x0, ((v4635 == 1) ? 0x1 : 0x0))
   t40 = (v4663 ^ v4661)
   t41 = (v4665 * v4661)
   t42 = (v4676 >> 0x3c)
   t43 = (v4685 >> 0x20)
   t44 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
   t45 = (v4694 ^ v4672)
   t46 = (v4701 * v4661)
   t47 = (v4708 ^ v4418)
   t48 = (v4712 - v4323)
   t49 = (v4735 + v4727)
   t50 = (v4747 ^ v4745)
   t51 = (v4749 * v4745)
   t52 = (v4760 >> 0x3c)
   t53 = (v4769 >> 0x20)
   t54 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t55 = (v4778 ^ v4756)
   t56 = (v4794 ^ v4792)
   t57 = (v4796 * v4792)
   t58 = (v4807 >> 0x3c)
   t59 = (v4816 >> 0x20)
   t60 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t61 = (v4785 * v4745)
   t62 = (v4825 ^ v4803)
   t63 = (v4836 * v4792)
   t64 = (v4843 ^ v4832)
   t65 = (v4856 ^ v4854)
   t66 = (v4858 * v4854)
   t67 = (v4869 >> 0x3c)
   t68 = (v4878 >> 0x20)
   t69 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t70 = (v4894 ^ v4847)
   t71 = (v4887 ^ v4865)
   t72 = (v4903 * v4854)
   t73 = (v4910 ^ v4832)
   t74 = (v4921 ^ v4914)
   t75 = (v4923 | v4896)
   t76 = (v4939 ^ v4937)
   t77 = (v4941 * v4937)
   t78 = (v4952 >> 0x3c)
   t79 = (v4961 >> 0x20)
   t80 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t81 = (v4970 ^ v4948)
   t82 = (v4977 * v4937)
   t83 = (v4984 ^ v4832)
   t84 = (v4995 ^ v4988)
   t85 = (v4997 | v4930)
   t86 = concat(0x0, ((v5068 == 1) ? 0x1 : 0x0))
   t87 = (v3061 ^ v5074)
   t88 = (v5076 * v5074)
   t89 = (v5087 >> 0x3c)
   t90 = (v5096 >> 0x20)
   t91 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t92 = (v5105 ^ v5083)
   t93 = (v5119 * v5074)
   t94 = (v5126 ^ v4832)
   t95 = (v5148 - v4323)
   t96 = (v5182 + v5174)
   t97 = (v5327 - v5265)
   t98 = (v5329 - v5287)
   t99 = (v5350 + v5358)
  t100 = (v5581 - v5579)
  t101 = (v5591 + v5583)
  t102 = (v5579 + v5601)
  t103 = (v5613 - v5605)
  t104 = -(v5635)
  t105 = (v5675 - v5623)
  t106 = (v5728 + v5720)
  t107 = (v5781 - v5774)
  t108 = (v5791 + v5783)
  t109 = (v5849 + v5843)
  t110 = (v5885 - v5878)
  t111 = (v5895 + v5887)
  t112 = (v6021 & v6006)
  t113 = (v6019 >> 0x1f)
  t114 = (v6044 & v6006)
  t115 = (v6391 >> 0x3e)
  t116 = (v6625 & v6621)
  t117 = (v6661 >> 0x15)
  t118 = (v6663 & v6621)
  t119 = zext<?>(v6773)
  t120 = zext<?>(v6783)
  t121 = zext<?>(v6857)
  t122 = zext<?>(v6860)
  t123 = zext<?>(v6868)
  t124 = zext<?>(v6876)
  t125 = (v6897 >> 0x18)
  t126 = zext<?>(v6906)
  t127 = zext<?>(v6909)
  t128 = zext<?>(v6943)
  t129 = (v6976 >> 0x2a)
  t130 = zext<?>(v6987)
  t131 = zext<?>(v6990)
  t132 = zext<?>(v7002)
  t133 = zext<?>(v7005)
  t134 = zext<?>(v7037)
  t135 = (v7233 >> 0x17)
  t136 = (v7269 << 0x18)
  t137 = (v7286 | v7279)
  t138 = (v7295 >> 0x2f)
  t139 = zext<?>(v7322)
  t140 = zext<?>(v7338)
  t141 = (v7346 >> 0x30)
  t142 = zext<?>(v7558)
  t143 = (v7583 & v7288)
  t144 = (v7575 << 0x30)
  t145 = (v7585 - v7599)
  t146 = (v7601 + v7592)
  t147 = (v7617 - v7619)
  t148 = (v7691 - v7599)
  t149 = (v7704 + v7716)
  t150 = (v7728 - v7720)
  t151 = (v7609 - v7748)
  t152 = (v7875 - v7873)
  t153 = (v7877 - v7885)
  t154 = (v7873 - v7720)
  t155 = (v7925 + v7866)
  t156 = (v7982 + v7974)
  t157 = (v8064 - v5265)
  t158 = (v8066 + v8074)
  t159 = (v8091 + v5483)
  t160 = (v8116 + v7887)
  t161 = (v8132 + v8126)
  t162 = (v8204 - v8202)
  t163 = (v8214 + v8206)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2805)
  t249 = extract<55:48>(v2805)
  t250 = extract<47:40>(v2805)
  t251 = extract<39:32>(v2805)
  t252 = extract<31:24>(v2805)
  t253 = extract<23:16>(v2805)
  t254 = extract<15:8>(v2805)
  t255 = extract<63:56>(v2818)
  t256 = extract<55:48>(v2818)
  t257 = extract<47:40>(v2818)
  t258 = extract<39:32>(v2818)
  t259 = extract<31:24>(v2818)
  t260 = extract<23:16>(v2818)
  t261 = extract<15:8>(v2818)
  t262 = extract<63:56>(v3035)
  t263 = extract<55:48>(v3035)
  t264 = extract<47:40>(v3035)
  t265 = extract<39:32>(v3035)
  t266 = extract<31:24>(v3035)
  t267 = extract<23:16>(v3035)
  t268 = extract<15:8>(v3035)
  t269 = extract<63:56>(v3048)
  t270 = extract<55:48>(v3048)
  t271 = extract<47:40>(v3048)
  t272 = extract<39:32>(v3048)
  t273 = extract<31:24>(v3048)
  t274 = extract<23:16>(v3048)
  t275 = extract<15:8>(v3048)
  t276 = extract<63:56>(v3078)
  t277 = extract<55:48>(v3078)
  t278 = extract<47:40>(v3078)
  t279 = extract<39:32>(v3078)
  t280 = extract<31:24>(v3078)
  t281 = extract<23:16>(v3078)
  t282 = extract<15:8>(v3078)
  t283 = extract<63:56>(v3093)
  t284 = extract<55:48>(v3093)
  t285 = extract<47:40>(v3093)
  t286 = extract<39:32>(v3093)
  t287 = extract<31:24>(v3093)
  t288 = extract<23:16>(v3093)
  t289 = extract<15:8>(v3093)
  t290 = extract<63:56>(v3106)
  t291 = extract<55:48>(v3106)
  t292 = extract<47:40>(v3106)
  t293 = extract<39:32>(v3106)
  t294 = extract<31:24>(v3106)
  t295 = extract<23:16>(v3106)
  t296 = extract<15:8>(v3106)
  t297 = extract<63:56>(v3119)
  t298 = extract<55:48>(v3119)
  t299 = extract<47:40>(v3119)
  t300 = extract<39:32>(v3119)
  t301 = extract<31:24>(v3119)
  t302 = extract<23:16>(v3119)
  t303 = extract<15:8>(v3119)
  t304 = extract<63:56>(v3132)
  t305 = extract<55:48>(v3132)
  t306 = extract<47:40>(v3132)
  t307 = extract<39:32>(v3132)
  t308 = extract<31:24>(v3132)
  t309 = extract<23:16>(v3132)
  t310 = extract<15:8>(v3132)
  t311 = extract<63:56>(v5130)
  t312 = extract<55:48>(v5130)
  t313 = extract<47:40>(v5130)
  t314 = extract<39:32>(v5130)
  t315 = extract<31:24>(v5130)
  t316 = extract<23:16>(v5130)
  t317 = extract<15:8>(v5130)
  t318 = extract<63:56>(v5753)
  t319 = extract<55:48>(v5753)
  t320 = extract<47:40>(v5753)
  t321 = extract<39:32>(v5753)
  t322 = extract<31:24>(v5753)
  t323 = extract<23:16>(v5753)
  t324 = extract<15:8>(v5753)
  t325 = extract<63:56>(v5857)
  t326 = extract<55:48>(v5857)
  t327 = extract<47:40>(v5857)
  t328 = extract<39:32>(v5857)
  t329 = extract<31:24>(v5857)
  t330 = extract<23:16>(v5857)
  t331 = extract<15:8>(v5857)
  t332 = extract<31:0>(v6771)
  t333 = (v6857 & 0xffffff)
  t334 = (v6783 & 0xffffff)
  t335 = extract<63:56>(v6877)
  t336 = extract<55:48>(v6877)
  t337 = extract<47:40>(v6877)
  t338 = extract<39:32>(v6877)
  t339 = extract<31:24>(v6876)
  t340 = extract<23:16>(v6876)
  t341 = extract<15:8>(v6876)
  t342 = extract<31:0>(v6899)
  t343 = (v6906 & 0xffffff)
  t344 = extract<31:24>(v6909)
  t345 = extract<23:16>(v6909)
  t346 = extract<15:8>(v6909)
  t347 = extract<31:0>(v6978)
  t348 = (v6987 & 0x1fffff)
  t349 = (v7002 >> 0x15)
  t350 = extract<31:0>(v6670)
  t351 = (v6943 & 0xffffff)
  t352 = extract<63:56>(v7479)
  t353 = extract<55:48>(v7479)
  t354 = extract<47:40>(v7479)
  t355 = extract<39:32>(v7479)
  t356 = extract<31:24>(v7479)
  t357 = extract<23:16>(v7479)
  t358 = extract<15:8>(v7479)
  t359 = extract<63:56>(v7492)
  t360 = extract<55:48>(v7492)
  t361 = extract<47:40>(v7492)
  t362 = extract<39:32>(v7492)
  t363 = extract<31:24>(v7492)
  t364 = extract<23:16>(v7492)
  t365 = extract<15:8>(v7492)
  t366 = extract<31:0>(v7348)
  t367 = extract<63:56>(v7691)
  t368 = extract<55:48>(v7691)
  t369 = extract<47:40>(v7691)
  t370 = extract<39:32>(v7691)
  t371 = extract<31:24>(v7691)
  t372 = extract<23:16>(v7691)
  t373 = extract<15:8>(v7691)
  t374 = extract<63:56>(v7887)
  t375 = extract<55:48>(v7887)
  t376 = extract<47:40>(v7887)
  t377 = extract<39:32>(v7887)
  t378 = extract<31:24>(v7887)
  t379 = extract<23:16>(v7887)
  t380 = extract<15:8>(v7887)
  t381 = extract<63:56>(v8095)
  t382 = extract<55:48>(v8095)
  t383 = extract<47:40>(v8095)
  t384 = extract<39:32>(v8095)
  t385 = extract<31:24>(v8095)
  t386 = extract<23:16>(v8095)
  t387 = extract<15:8>(v8095)
  t388 = extract<63:56>(v8140)
  t389 = extract<55:48>(v8140)
  t390 = extract<47:40>(v8140)
  t391 = extract<39:32>(v8140)
  t392 = extract<31:24>(v8140)
  t393 = extract<23:16>(v8140)
  t394 = extract<15:8>(v8140)
  t395 = extract<63:56>(v8183)
  t396 = extract<55:48>(v8183)
  t397 = extract<47:40>(v8183)
  t398 = extract<39:32>(v8183)
  t399 = extract<31:24>(v8183)
  t400 = extract<23:16>(v8183)
  t401 = extract<15:8>(v8183)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421276cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ac1eb3: mov rbp, rsp
    rbp = v2770;

    // 0x140ac1ebd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ac1ec8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ac1ed1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140ac1ed9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140ac1ee8: sub rax, rdi
    rax = t1;

    // 0x140ac1f18: mov rbx, rsi
    rbx = v2879;

    // 0x140ac1f46: mov rcx, rsi
    rcx = v2919;

    // 0x140ac1f49: or rcx, rbx
    rcx = v2881;

    // 0x140ac1f7b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ac1f87: sub rax, rdi
    rax = t2;

    // 0x140ac1f8a: sub rax, rcx
    rax = v3007;

    // 0x140ac1f8d: add rcx, rdi
    rcx = v2818;

    // 0x140ac1f94: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140ac1f9d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ac1fa6: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140ac1fae: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ac1fbd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ac1fc5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140ac1fd1: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140ac1fd9: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140ac1fe8: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140ac1ff4: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140ac2000: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140ac202a: mov r15, r14
    r15 = v2820;

    // 0x140ac2041: imul rdi, r9
    rdi = v3188;

    // 0x140ac2079: sub rax, rcx
    rax = v3248;

    // 0x140ac208c: add rdi, rcx
    rdi = v3274;

    // 0x140ac2097: add rdi, r14
    rdi = v3282;

    // 0x140ac20ab: mov rdi, r15
    rdi = v3165;

    // 0x140ac20b8: mov r14, rsi
    r14 = v3145;

    // 0x140ac20d5: mov r14, rcx
    r14 = v3377;

    // 0x140ac20d8: imul r14, r9
    r14 = v3385;

    // 0x140ac2110: sub rcx, r12
    rcx = v3437;

    // 0x140ac2113: add rax, r12
    rax = v3453;

    // 0x140ac2127: add rdx, rcx
    rdx = v3491;

    // 0x140ac213b: mov r15, r13
    r15 = v3091;

    // 0x140ac213e: xor r15, rdx
    r15 = v3514;

    // 0x140ac2145: mov rcx, r15
    rcx = v3525;

    // 0x140ac214c: mov r14, r15
    r14 = v3525;

    // 0x140ac2160: mov rax, r13
    rax = v3091;

    // 0x140ac2163: mov r10, r13
    r10 = v3091;

    // 0x140ac2166: xor rax, r12
    rax = v3554;

    // 0x140ac216d: mov rcx, rax
    rcx = v3567;

    // 0x140ac2174: mov r13, rax
    r13 = v3567;

    // 0x140ac21a6: mov r15, r10
    r15 = v3558;

    // 0x140ac21a9: xor r15, rdx
    r15 = v3635;

    // 0x140ac21b0: mov rcx, r15
    rcx = v3646;

    // 0x140ac21b7: mov r12, r15
    r12 = v3646;

    // 0x140ac21e2: mov r12, r10
    r12 = v3558;

    // 0x140ac21e9: xor r12, r15
    r12 = v3702;

    // 0x140ac21f0: mov rcx, r12
    rcx = v3724;

    // 0x140ac21f7: mov r13, r12
    r13 = v3724;

    // 0x140ac222c: mov r12, r10
    r12 = v3558;

    // 0x140ac222f: xor r12, rdx
    r12 = v3796;

    // 0x140ac2236: mov rcx, r12
    rcx = v3807;

    // 0x140ac223d: mov r13, r12
    r13 = v3807;

    // 0x140ac227a: mov r12, rsi
    r12 = v3145;

    // 0x140ac227d: xor r12, r15
    r12 = v3886;

    // 0x140ac2284: mov rcx, r12
    rcx = v3897;

    // 0x140ac228b: mov r14, r12
    r14 = v3897;

    // 0x140ac229f: mov r10, rsi
    r10 = v3145;

    // 0x140ac22a2: xor r10, rdx
    r10 = v3926;

    // 0x140ac22a9: mov rcx, r10
    rcx = v3937;

    // 0x140ac22b0: mov r13, r10
    r13 = v3937;

    // 0x140ac22b7: shr r13, cl
    r13 = v3952;

    // 0x140ac22e2: mov r10, rsi
    r10 = v3145;

    // 0x140ac22e5: xor r10, rdx
    r10 = v4004;

    // 0x140ac22ec: mov rcx, r10
    rcx = v4015;

    // 0x140ac22f3: mov r15, r10
    r15 = v4015;

    // 0x140ac2318: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3165;

    // 0x140ac2333: sub r15, rdi
    r15 = v4097;

    // 0x140ac2336: imul r15, rax
    r15 = v4099;

    // 0x140ac234a: mov r12, rsi
    r12 = v3145;

    // 0x140ac234d: xor r12, r10
    r12 = v4120;

    // 0x140ac2354: mov rcx, r12
    rcx = v4131;

    // 0x140ac235b: mov r13, r12
    r13 = v4131;

    // 0x140ac2384: mov r12, rax
    r12 = v4202;

    // 0x140ac2391: xor rsi, rdx
    rsi = v4206;

    // 0x140ac2398: mov rcx, rsi
    rcx = v4215;

    // 0x140ac239f: mov rax, rsi
    rax = v4215;

    // 0x140ac23c5: add r15, rdi
    r15 = v4107;

    // 0x140ac23dc: add r10, r15
    r10 = v4293;

    // 0x140ac23e9: mov r14, r11
    r14 = v3061;

    // 0x140ac23ec: xor r14, rax
    r14 = t3;

    // 0x140ac23ef: imul r14, rax
    r14 = t4;

    // 0x140ac23f3: mov rcx, r14
    rcx = v4342;

    // 0x140ac23f6: shr rcx, 0x3c
    rcx = t5;

    // 0x140ac23fa: mov r9, r14
    r9 = v4342;

    // 0x140ac23fd: shr r9, 0x20
    r9 = t6;

    // 0x140ac2401: shr r9, cl
    r9 = t7;

    // 0x140ac240e: mov rsi, r11
    rsi = v3061;

    // 0x140ac2411: xor rsi, rdx
    rsi = t8;

    // 0x140ac2414: imul rsi, rdx
    rsi = t9;

    // 0x140ac2418: mov rcx, rsi
    rcx = v4382;

    // 0x140ac241b: shr rcx, 0x3c
    rcx = t10;

    // 0x140ac241f: mov r15, rsi
    r15 = v4382;

    // 0x140ac2422: shr r15, 0x20
    r15 = t11;

    // 0x140ac2426: shr r15, cl
    r15 = t12;

    // 0x140ac2429: xor r9, r14
    r9 = t13;

    // 0x140ac242c: imul r9, rax
    r9 = t14;

    // 0x140ac2430: xor r15, rsi
    r15 = t15;

    // 0x140ac2433: imul r15, rdx
    r15 = t16;

    // 0x140ac2437: xor r15, r9
    r15 = t17;

    // 0x140ac2444: xor rax, r15
    rax = t18;

    // 0x140ac2451: mov rsi, r11
    rsi = v3061;

    // 0x140ac2454: xor rsi, rdx
    rsi = t19;

    // 0x140ac2457: imul rsi, rdx
    rsi = t20;

    // 0x140ac245b: mov rcx, rsi
    rcx = v4460;

    // 0x140ac245e: shr rcx, 0x3c
    rcx = t21;

    // 0x140ac2462: mov r15, rsi
    r15 = v4460;

    // 0x140ac2465: shr r15, 0x20
    r15 = t22;

    // 0x140ac2469: shr r15, cl
    r15 = t23;

    // 0x140ac246c: xor r15, rsi
    r15 = t24;

    // 0x140ac246f: imul r15, rdx
    r15 = t25;

    // 0x140ac2473: xor r15, r9
    r15 = t26;

    // 0x140ac2480: xor r14, r15
    r14 = t27;

    // 0x140ac248d: mov rsi, r11
    rsi = v3061;

    // 0x140ac2490: xor rsi, rdx
    rsi = t28;

    // 0x140ac2493: imul rsi, rdx
    rsi = t29;

    // 0x140ac2497: mov rcx, rsi
    rcx = v4527;

    // 0x140ac249a: shr rcx, 0x3c
    rcx = t30;

    // 0x140ac249e: mov r15, rsi
    r15 = v4527;

    // 0x140ac24a1: shr r15, 0x20
    r15 = t31;

    // 0x140ac24a5: shr r15, cl
    r15 = t32;

    // 0x140ac24a8: or r14, rax
    r14 = t33;

    // 0x140ac24ab: xor r15, rsi
    r15 = t34;

    // 0x140ac24ae: imul r15, rdx
    r15 = t35;

    // 0x140ac24b2: xor r15, r9
    r15 = t36;

    // 0x140ac24bf: xor rcx, r15
    rcx = t37;

    // 0x140ac24c2: mov rax, rbx
    rax = v2881;

    // 0x140ac24c7: mov rbx, r8
    rbx = v4075;

    // 0x140ac24e7: or rcx, r14
    rcx = t38;

    // 0x140ac24ef: sete cl
    rcx = t39;

    // 0x140ac24f4: mov rax, rcx
    rax = v4641;

    // 0x140ac2508: mov rsi, r11
    rsi = v3061;

    // 0x140ac250b: xor rsi, rdx
    rsi = t40;

    // 0x140ac250e: imul rsi, rdx
    rsi = t41;

    // 0x140ac2512: mov rcx, rsi
    rcx = v4672;

    // 0x140ac2515: shr rcx, 0x3c
    rcx = t42;

    // 0x140ac2519: mov r14, rsi
    r14 = v4672;

    // 0x140ac251c: shr r14, 0x20
    r14 = t43;

    // 0x140ac2520: shr r14, cl
    r14 = t44;

    // 0x140ac2523: xor r14, rsi
    r14 = t45;

    // 0x140ac2526: imul r14, rdx
    r14 = t46;

    // 0x140ac252a: xor r14, r9
    r14 = t47;

    // 0x140ac252d: sub r14, r10
    r14 = t48;

    // 0x140ac2530: sub r14, rdi
    r14 = v4719;

    // 0x140ac253d: add r8, r14
    r8 = t49;

    // 0x140ac254a: mov rdx, r11
    rdx = v3061;

    // 0x140ac254d: xor rdx, r14
    rdx = t50;

    // 0x140ac2550: imul rdx, r14
    rdx = t51;

    // 0x140ac2554: mov rcx, rdx
    rcx = v4756;

    // 0x140ac2557: shr rcx, 0x3c
    rcx = t52;

    // 0x140ac255b: mov r9, rdx
    r9 = v4756;

    // 0x140ac255e: shr r9, 0x20
    r9 = t53;

    // 0x140ac2562: shr r9, cl
    r9 = t54;

    // 0x140ac2565: xor r9, rdx
    r9 = t55;

    // 0x140ac2572: mov rsi, r11
    rsi = v3061;

    // 0x140ac2575: xor rsi, rdx
    rsi = t56;

    // 0x140ac2578: imul rsi, rdx
    rsi = t57;

    // 0x140ac257c: mov rcx, rsi
    rcx = v4803;

    // 0x140ac257f: shr rcx, 0x3c
    rcx = t58;

    // 0x140ac2583: mov r15, rsi
    r15 = v4803;

    // 0x140ac2586: shr r15, 0x20
    r15 = t59;

    // 0x140ac258a: shr r15, cl
    r15 = t60;

    // 0x140ac258d: imul r9, r14
    r9 = t61;

    // 0x140ac2591: xor r15, rsi
    r15 = t62;

    // 0x140ac2594: imul r15, rdx
    r15 = t63;

    // 0x140ac2598: xor r15, r9
    r15 = t64;

    // 0x140ac25a5: mov rsi, r11
    rsi = v3061;

    // 0x140ac25a8: xor rsi, rdx
    rsi = t65;

    // 0x140ac25ab: imul rsi, rdx
    rsi = t66;

    // 0x140ac25af: mov rcx, rsi
    rcx = v4865;

    // 0x140ac25b2: shr rcx, 0x3c
    rcx = t67;

    // 0x140ac25b6: mov r14, rsi
    r14 = v4865;

    // 0x140ac25b9: shr r14, 0x20
    r14 = t68;

    // 0x140ac25bd: shr r14, cl
    r14 = t69;

    // 0x140ac25ca: xor rcx, r15
    rcx = t70;

    // 0x140ac25cd: xor r14, rsi
    r14 = t71;

    // 0x140ac25d0: imul r14, rdx
    r14 = t72;

    // 0x140ac25d4: xor r14, r9
    r14 = t73;

    // 0x140ac25e1: xor r12, r14
    r12 = t74;

    // 0x140ac25e4: or r12, rcx
    r12 = t75;

    // 0x140ac25f1: mov rsi, r11
    rsi = v3061;

    // 0x140ac25f4: xor rsi, rdx
    rsi = t76;

    // 0x140ac25f7: imul rsi, rdx
    rsi = t77;

    // 0x140ac25fb: mov rcx, rsi
    rcx = v4948;

    // 0x140ac25fe: shr rcx, 0x3c
    rcx = t78;

    // 0x140ac2602: mov r14, rsi
    r14 = v4948;

    // 0x140ac2605: shr r14, 0x20
    r14 = t79;

    // 0x140ac2609: shr r14, cl
    r14 = t80;

    // 0x140ac260c: xor r14, rsi
    r14 = t81;

    // 0x140ac260f: imul r14, rdx
    r14 = t82;

    // 0x140ac2613: xor r14, r9
    r14 = t83;

    // 0x140ac2620: xor rcx, r14
    rcx = t84;

    // 0x140ac2627: mov rax, qword ptr [rbp - 0x28]
    rax = v2992;

    // 0x140ac2633: add r14, r10
    r14 = v4323;

    // 0x140ac2654: or rcx, r12
    rcx = t85;

    // 0x140ac2657: sete dl
    rdx = t86;

    // 0x140ac265a: mov rsi, rdx
    rsi = v5070;

    // 0x140ac2667: xor r11, rdx
    r11 = t87;

    // 0x140ac266a: imul r11, rdx
    r11 = t88;

    // 0x140ac266e: mov rcx, r11
    rcx = v5083;

    // 0x140ac2671: shr rcx, 0x3c
    rcx = t89;

    // 0x140ac2675: mov r12, r11
    r12 = v5083;

    // 0x140ac2678: shr r12, 0x20
    r12 = t90;

    // 0x140ac267c: shr r12, cl
    r12 = t91;

    // 0x140ac2681: xor r12, r11
    r12 = t92;

    // 0x140ac2684: imul r12, rdx
    r12 = t93;

    // 0x140ac2688: xor r12, r9
    r12 = t94;

    // 0x140ac2692: mov rcx, r12
    rcx = v5130;

    // 0x140ac2695: sub rcx, r10
    rcx = t95;

    // 0x140ac2698: sub rcx, rdi
    rcx = v5150;

    // 0x140ac269b: sub rcx, r8
    rcx = v5158;

    // 0x140ac269e: sub rcx, r15
    rcx = v5166;

    // 0x140ac26ab: add rax, rcx
    rax = t96;

    // 0x140ac26b5: add r14, r15
    r14 = v5192;

    // 0x140ac26c9: mov r10, rsi
    r10 = v5112;

    // 0x140ac26cc: add rcx, rax
    rcx = v5210;

    // 0x140ac26f0: mov r14, rbx
    r14 = v4594;

    // 0x140ac26f3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3063;

    // 0x140ac270e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4079;

    // 0x140ac2712: imul r12, r8
    r12 = v5277;

    // 0x140ac272d: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140ac2731: sub r11, rsi
    r11 = t97;

    // 0x140ac2734: mov r15, rsi
    r15 = v5265;

    // 0x140ac273e: sub r11, r12
    r11 = t98;

    // 0x140ac274b: add r11, rax
    r11 = t99;

    // 0x140ac274e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4246;

    // 0x140ac2752: mov rax, rdi
    rax = v5368;

    // 0x140ac2759: sub rdx, rax
    rdx = v5319;

    // 0x140ac2769: mov r9, qword ptr [rbp - 0x90]
    r9 = v4613;

    // 0x140ac2774: sub r11, rax
    r11 = v5360;

    // 0x140ac2777: sub r11, rcx
    r11 = v5400;

    // 0x140ac277a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4641;

    // 0x140ac2798: sub rdx, rax
    rdx = v5439;

    // 0x140ac279b: sub rdx, rcx
    rdx = v5447;

    // 0x140ac279e: sub rdx, r11
    rdx = v5455;

    // 0x140ac27c2: add r12, rax
    r12 = v5502;

    // 0x140ac27c5: add r12, rcx
    r12 = v5510;

    // 0x140ac27c8: add r12, r11
    r12 = v5518;

    // 0x140ac27cb: mov rax, r10
    rax = v5222;

    // 0x140ac27d5: or rax, r13
    rax = v5039;

    // 0x140ac27dc: mov r11, rax
    r11 = v5547;

    // 0x140ac27df: add r12, rsi
    r12 = v5526;

    // 0x140ac27e9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3106;

    // 0x140ac27ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3158;

    // 0x140ac27f1: sub rdx, rcx
    rdx = t100;

    // 0x140ac27fe: add rax, rdx
    rax = t101;

    // 0x140ac2801: imul rax, r8
    rax = v5593;

    // 0x140ac2805: add rcx, rax
    rcx = t102;

    // 0x140ac2808: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3035;

    // 0x140ac280c: sub rdx, rcx
    rdx = t103;

    // 0x140ac280f: mov r8, rcx
    r8 = v5605;

    // 0x140ac2812: mov rcx, rdi
    rcx = v5368;

    // 0x140ac2815: mov r15, rdi
    r15 = v5368;

    // 0x140ac281c: mov rdi, rdx
    rdi = v5615;

    // 0x140ac281f: add rax, rcx
    rax = v5601;

    // 0x140ac2822: neg rax
    rax = t104;

    // 0x140ac282d: sub rdi, rdx
    rdi = v5633;

    // 0x140ac2830: add rdx, r8
    rdx = v5623;

    // 0x140ac2840: sub rsi, r8
    rsi = t105;

    // 0x140ac2843: sub rsi, rcx
    rsi = v5682;

    // 0x140ac2846: sub rsi, rax
    rsi = v5690;

    // 0x140ac2849: mov rax, rdi
    rax = v5657;

    // 0x140ac2850: add rdx, rax
    rdx = v5665;

    // 0x140ac2853: sub rsi, rax
    rsi = v5698;

    // 0x140ac2860: add rax, rsi
    rax = t106;

    // 0x140ac286e: add rax, rdx
    rax = v5712;

    // 0x140ac2882: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3048;

    // 0x140ac2886: sub rdx, rax
    rdx = t107;

    // 0x140ac2893: add rcx, rdx
    rcx = t108;

    // 0x140ac28a1: mov rdx, qword ptr [rbp - 8]
    rdx = v2962;

    // 0x140ac28a5: or rdx, rsi
    rdx = v5814;

    // 0x140ac28a8: mov rdi, rsi
    rdi = v5807;

    // 0x140ac28af: or rdx, r10
    rdx = v5816;

    // 0x140ac28b2: imul rdx, rcx
    rdx = v5793;

    // 0x140ac28c3: add rcx, rdx
    rcx = t109;

    // 0x140ac28d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3078;

    // 0x140ac28db: sub rsi, rcx
    rsi = t110;

    // 0x140ac28e8: add rdx, rsi
    rdx = t111;

    // 0x140ac28eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2919;

    // 0x140ac28ef: or rsi, rdi
    rsi = v5823;

    // 0x140ac28f2: or rsi, r9
    rsi = v5394;

    // 0x140ac28f5: or rsi, rbx
    rsi = v5416;

    // 0x140ac28f8: or rsi, r15
    rsi = v5627;

    // 0x140ac2902: sub rax, rsi
    rax = v5939;

    // 0x140ac2912: add rsi, rcx
    rsi = v5878;

    // 0x140ac2926: add rax, rdx
    rax = v5983;

    // 0x140ac2932: mov r15, qword ptr [rbp - 0x18]
    r15 = v3558;

    // 0x140ac2936: mov r8, r15
    r8 = v6008;

    // 0x140ac293c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3119;

    // 0x140ac2940: mov rdi, r14
    rdi = v6019;

    // 0x140ac2943: and rdi, rcx
    rdi = t112;

    // 0x140ac294d: shr r14, 0x1f
    r14 = t113;

    // 0x140ac2951: and r14, rcx
    r14 = t114;

    // 0x140ac2954: mov rax, rdi
    rax = v6023;

    // 0x140ac295f: mov rsi, rdi
    rsi = v6023;

    // 0x140ac2966: mov r11, rsi
    r11 = v6077;

    // 0x140ac296d: add r11, rax
    r11 = v6060;

    // 0x140ac2974: mov rcx, r8
    rcx = v6098;

    // 0x140ac297b: add rcx, r11
    rcx = v6090;

    // 0x140ac297e: mov rax, r11
    rax = v6090;

    // 0x140ac29be: mov r9, rcx
    r9 = v6111;

    // 0x140ac29cf: mov r12, rcx
    r12 = v6111;

    // 0x140ac2a11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3558;

    // 0x140ac2a15: mov rax, rdx
    rax = v6353;

    // 0x140ac2a1f: mov rdi, r11
    rdi = v6141;

    // 0x140ac2a2e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2a32: shr r15, 0x3e
    r15 = t115;

    // 0x140ac2a3c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6123;

    // 0x140ac2aac: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2ab0: mov rbx, r15
    rbx = v6623;

    // 0x140ac2ab3: and rbx, rax
    rbx = t116;

    // 0x140ac2ab6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3558;

    // 0x140ac2aba: mov r12, rdi
    r12 = v6634;

    // 0x140ac2ac0: mov r14, rdi
    r14 = v6634;

    // 0x140ac2aca: mov r8, r15
    r8 = v6623;

    // 0x140ac2acd: shr r8, 0x15
    r8 = t117;

    // 0x140ac2ad1: and r8, rax
    r8 = t118;

    // 0x140ac2ad4: mov rax, rbx
    rax = v6627;

    // 0x140ac2adb: mov rdx, rax
    rdx = v6679;

    // 0x140ac2ae5: mov r13, rbx
    r13 = v6627;

    // 0x140ac2aec: mov rax, r13
    rax = v6698;

    // 0x140ac2af3: mov r11, r8
    r11 = v6670;

    // 0x140ac2afa: mov rcx, r11
    rcx = v6713;

    // 0x140ac2b01: add rcx, rdx
    rcx = v6683;

    // 0x140ac2b04: mov rdx, rcx
    rdx = v6726;

    // 0x140ac2b07: add rcx, rax
    rcx = v6704;

    // 0x140ac2b21: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x140ac2b25: mov eax, edx
    rax = t119;

    // 0x140ac2b29: add ecx, edx
    rcx = t120;

    // 0x140ac2b2d: mov esi, ecx
    rsi = t120;

    // 0x140ac2b2f: sub ecx, eax
    rcx = t120;

    // 0x140ac2b31: mov r10, qword ptr [rbp - 0x38]
    r10 = v4246;

    // 0x140ac2b35: or r10, qword ptr [rbp - 0x78]
    r10 = v4079;

    // 0x140ac2b39: mov rax, rdi
    rax = v6634;

    // 0x140ac2b44: imul r10, rax
    r10 = v6821;

    // 0x140ac2b52: mov eax, edx
    rax = t121;

    // 0x140ac2b54: and eax, r10d
    rax = t122;

    // 0x140ac2b57: and esi, r10d
    rsi = t123;

    // 0x140ac2b5a: and ecx, r10d
    rcx = t124;

    // 0x140ac2b69: mov r10, rdx
    r10 = v6771;

    // 0x140ac2b6c: shr r10, 0x18
    r10 = t125;

    // 0x140ac2b70: mov edx, r10d
    rdx = t126;

    // 0x140ac2b73: and edx, edi
    rdx = t127;

    // 0x140ac2b88: add r10d, eax
    r10 = t128;

    // 0x140ac2b98: mov rdx, r15
    rdx = v6623;

    // 0x140ac2b9b: shr rdx, 0x2a
    rdx = t129;

    // 0x140ac2ba4: mov ecx, edx
    rcx = t130;

    // 0x140ac2ba6: and ecx, esi
    rcx = t131;

    // 0x140ac2bac: mov ecx, edx
    rcx = t132;

    // 0x140ac2bae: shr ecx, 0x15
    rcx = t133;

    // 0x140ac2bb1: mov rax, qword ptr [rbp - 0x18]
    rax = v3558;

    // 0x140ac2bc1: mov edi, r8d
    rdi = t134;

    // 0x140ac2bd7: mov rsi, r9
    rsi = v6764;

    // 0x140ac2be8: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6746;

    // 0x140ac2c2a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x140ac2c2e: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c31: shr rcx, 0x17
    rcx = t135;

    // 0x140ac2c42: mov ecx, r10d
    rcx = t128;

    // 0x140ac2c45: sub ecx, r9d
    rcx = t128;

    // 0x140ac2c48: add ecx, esi
    rcx = t128;

    // 0x140ac2c4a: mov edx, ecx
    rdx = t128;

    // 0x140ac2c4c: shl rcx, 0x18
    rcx = t136;

    // 0x140ac2c50: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6877;

    // 0x140ac2c57: or r15, rcx
    r15 = t137;

    // 0x140ac2c5a: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c5d: shr rcx, 0x2f
    rcx = t138;

    // 0x140ac2c6e: and edx, ecx
    rdx = t139;

    // 0x140ac2c70: add r10d, esi
    r10 = t128;

    // 0x140ac2c73: and r10d, ecx
    r10 = t140;

    // 0x140ac2c76: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c79: shr rcx, 0x30
    rcx = t141;

    // 0x140ac2c95: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3305;

    // 0x140ac2c9c: mov r14, qword ptr [rbp - 0x120]
    r14 = v3495;

    // 0x140ac2cc6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x140ac2ccd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5224;

    // 0x140ac2cd7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5560;

    // 0x140ac2ce2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5753;

    // 0x140ac2cea: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5857;

    // 0x140ac2cf2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5987;

    // 0x140ac2d14: add r8d, ecx
    r8 = t142;

    // 0x140ac2d17: add r8d, ebx
    r8 = t142;

    // 0x140ac2d1a: sub r8d, edx
    r8 = t142;

    // 0x140ac2d27: and rsi, r15
    rsi = t143;

    // 0x140ac2d2a: shl r8, 0x30
    r8 = t144;

    // 0x140ac2d2e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6603;

    // 0x140ac2d32: sub rsi, rdi
    rsi = t145;

    // 0x140ac2d35: add rsi, r8
    rsi = t146;

    // 0x140ac2d38: mov rdx, rsi
    rdx = v7609;

    // 0x140ac2d3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6840;

    // 0x140ac2d3f: sub rdx, rcx
    rdx = t147;

    // 0x140ac2d42: mov rax, qword ptr [rbp - 8]
    rax = v6821;

    // 0x140ac2d4c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4613;

    // 0x140ac2d57: add rcx, rdx
    rcx = v7649;

    // 0x140ac2d5e: sub rax, rdx
    rax = v7631;

    // 0x140ac2d65: mov r8, qword ptr [rbp - 0x130]
    r8 = v3093;

    // 0x140ac2d70: mov rdx, rdi
    rdx = v7599;

    // 0x140ac2d73: sub r8, rdi
    r8 = t148;

    // 0x140ac2d76: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4079;

    // 0x140ac2d7a: imul r8, rbx
    r8 = v7706;

    // 0x140ac2d7e: add rdx, r8
    rdx = t149;

    // 0x140ac2d81: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3132;

    // 0x140ac2d85: sub rcx, rdx
    rcx = t150;

    // 0x140ac2d88: mov r13, rcx
    r13 = v7730;

    // 0x140ac2d8b: mov rax, qword ptr [rbp - 0x38]
    rax = v4246;

    // 0x140ac2d93: mov rdi, r8
    rdi = v7716;

    // 0x140ac2d96: add rdi, r13
    rdi = v7746;

    // 0x140ac2d99: sub rsi, rdi
    rsi = t151;

    // 0x140ac2dbc: add rdi, r8
    rdi = v7774;

    // 0x140ac2dbf: imul rdi, rbx
    rdi = v7776;

    // 0x140ac2dd7: sub r8, r9
    r8 = v7788;

    // 0x140ac2deb: or r10, rbx
    r10 = v7714;

    // 0x140ac2dee: mov r14, qword ptr [rbp - 0x140]
    r14 = v2849;

    // 0x140ac2df5: or r14, qword ptr [rbp - 0x70]
    r14 = v7839;

    // 0x140ac2df9: sub rcx, r13
    rcx = v7730;

    // 0x140ac2dfc: sub rcx, rsi
    rcx = v7848;

    // 0x140ac2e10: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3063;

    // 0x140ac2e17: mov rax, r12
    rax = v7231;

    // 0x140ac2e1a: sub rax, r15
    rax = t152;

    // 0x140ac2e1d: mov r12, qword ptr [rbp - 0x28]
    r12 = v5293;

    // 0x140ac2e21: sub rax, r12
    rax = t153;

    // 0x140ac2e2f: sub r15, rdx
    r15 = t154;

    // 0x140ac2e32: add r15, rbx
    r15 = t155;

    // 0x140ac2e35: mov r12, qword ptr [rbp - 0x98]
    r12 = v4641;

    // 0x140ac2e44: sub r15, r13
    r15 = v7933;

    // 0x140ac2e47: sub r15, rcx
    r15 = v7958;

    // 0x140ac2e4a: sub r15, rsi
    r15 = v7966;

    // 0x140ac2e57: add rbx, r15
    rbx = t156;

    // 0x140ac2e5a: or r10, r12
    r10 = v7832;

    // 0x140ac2e5d: mov rax, qword ptr [rbp - 0xf0]
    rax = v5558;

    // 0x140ac2e64: or r10, rax
    r10 = v7992;

    // 0x140ac2e67: or r14, r12
    r14 = v7841;

    // 0x140ac2e6a: or r14, rax
    r14 = v8008;

    // 0x140ac2e6d: mov r15, r14
    r15 = v8015;

    // 0x140ac2e74: mov r14, rax
    r14 = v7999;

    // 0x140ac2e77: or r14, r12
    r14 = v7941;

    // 0x140ac2e7a: mov rax, qword ptr [rbp - 8]
    rax = v7672;

    // 0x140ac2e82: add rax, qword ptr [rbp - 0x30]
    rax = v7653;

    // 0x140ac2e86: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x140ac2e94: mov rax, qword ptr [rbp - 0x18]
    rax = v7691;

    // 0x140ac2e98: sub rax, qword ptr [rbp - 0x100]
    rax = t157;

    // 0x140ac2ea9: add rax, r14
    rax = t158;

    // 0x140ac2eac: or r10, qword ptr [rbp - 0x38]
    r10 = v8001;

    // 0x140ac2eb0: imul r10, rax
    r10 = v8076;

    // 0x140ac2eb4: add r10, qword ptr [rbp - 0x60]
    r10 = t159;

    // 0x140ac2eb8: mov r14, rcx
    r14 = v8051;

    // 0x140ac2ecc: add rcx, qword ptr [rbp - 0x40]
    rcx = t160;

    // 0x140ac2ed0: imul r15, rcx
    r15 = v8118;

    // 0x140ac2ee2: add rcx, r15
    rcx = t161;

    // 0x140ac2eec: add rdx, r13
    rdx = v7720;

    // 0x140ac2eef: add rdx, rsi
    rdx = v8159;

    // 0x140ac2ef2: add rdx, qword ptr [rbp - 0x80]
    rdx = v8167;

    // 0x140ac2ef6: add rdx, rbx
    rdx = v8175;

    // 0x140ac2f00: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4275;

    // 0x140ac2f07: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5130;

    // 0x140ac2f0e: sub rdx, rcx
    rdx = t162;

    // 0x140ac2f1b: add rax, rdx
    rax = t163;

    // 0x140ac2f25: mov rdx, rcx
    rdx = v8224;

    // 0x140ac2f35: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5222;

    // 0x140ac2f40: add rcx, rax
    rcx = v8236;

    // 0x140ac2f5c: sub r8, r11
    r8 = v7810;

    // 0x140ac2f70: sub r8, rcx
    r8 = v8275;

    // 0x140ac2f88: sub r8, rdx
    r8 = v8297;

    // 0x140ac2f9c: add rax, qword ptr [rbp - 0x138]
    rax = v3076;

    // 0x140ac2fa6: add rax, r9
    rax = v8349;

    // 0x140ac2fa9: add rax, r11
    rax = v8357;

    // 0x140ac2fac: add rax, rcx
    rax = v8365;

    // 0x140ac2faf: add rax, rdx
    rax = v8373;

    // 0x140ac2fb2: add rax, rsi
    rax = v8381;

    // 0x140ac2fc9: mov r12, r14
    r12 = v8103;

    // 0x140ac2fd3: pop rbp
    rbp = v2057;

    // 0x1403926eb: mov rsp, r12
    rsp = v8415;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7466;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7479;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7492;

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
    r9 = v7505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8043;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8095;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8140;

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
    rdx = v8183;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403926fb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x14038f5ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421276dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421276ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ac1eb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ac1ec1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xbc;
    *(uint8_t*)0x7fff001fed6e = 0x3d;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0x98;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0xd8;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140ac1ecd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t248;
    *(uint8_t*)0x7fff001fedd6 = t249;
    *(uint8_t*)0x7fff001fedd5 = t250;
    *(uint8_t*)0x7fff001fedd4 = t251;
    *(uint8_t*)0x7fff001fedd3 = t252;
    *(uint8_t*)0x7fff001fedd2 = t253;
    *(uint8_t*)0x7fff001fedd1 = t254;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140ac1ef7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd60dd7c4eeeba9a9;

    // 0x140ac1efe: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2849;

    // 0x140ac1f11: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd60dd7c4eeeba9aa;

    // 0x140ac1f28: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c1081b10282fc;

    // 0x140ac1f3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c1081b10282fb;

    // 0x140ac1f42: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x140ac1f5c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb3557c6f82f780c9;

    // 0x140ac1f63: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x140ac1f74: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb3557c6f82f780ca;

    // 0x140ac1f83: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t255;
    *(uint8_t*)0x7fff001fedf6 = t256;
    *(uint8_t*)0x7fff001fedf5 = t257;
    *(uint8_t*)0x7fff001fedf4 = t258;
    *(uint8_t*)0x7fff001fedf3 = t259;
    *(uint8_t*)0x7fff001fedf2 = t260;
    *(uint8_t*)0x7fff001fedf1 = t261;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x140ac1f99: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t262;
    *(uint8_t*)0x7fff001fedce = t263;
    *(uint8_t*)0x7fff001fedcd = t264;
    *(uint8_t*)0x7fff001fedcc = t265;
    *(uint8_t*)0x7fff001fedcb = t266;
    *(uint8_t*)0x7fff001fedca = t267;
    *(uint8_t*)0x7fff001fedc9 = t268;
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x140ac1fa2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t269;
    *(uint8_t*)0x7fff001fedc6 = t270;
    *(uint8_t*)0x7fff001fedc5 = t271;
    *(uint8_t*)0x7fff001fedc4 = t272;
    *(uint8_t*)0x7fff001fedc3 = t273;
    *(uint8_t*)0x7fff001fedc2 = t274;
    *(uint8_t*)0x7fff001fedc1 = t275;
    *(uint64_t*)0x7fff001fedc0 = v3048;

    // 0x140ac1fb6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x140ac1fcd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
    *(uint64_t*)0x7fff001fee20 = v3078;

    // 0x140ac1fe1: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t283;
    *(uint8_t*)0x7fff001fed06 = t284;
    *(uint8_t*)0x7fff001fed05 = t285;
    *(uint8_t*)0x7fff001fed04 = t286;
    *(uint8_t*)0x7fff001fed03 = t287;
    *(uint8_t*)0x7fff001fed02 = t288;
    *(uint8_t*)0x7fff001fed01 = t289;
    *(uint64_t*)0x7fff001fed00 = v3093;

    // 0x140ac1ff0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t290;
    *(uint8_t*)0x7fff001fedde = t291;
    *(uint8_t*)0x7fff001feddd = t292;
    *(uint8_t*)0x7fff001feddc = t293;
    *(uint8_t*)0x7fff001feddb = t294;
    *(uint8_t*)0x7fff001fedda = t295;
    *(uint8_t*)0x7fff001fedd9 = t296;
    *(uint64_t*)0x7fff001fedd8 = v3106;

    // 0x140ac1ffc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t297;
    *(uint8_t*)0x7fff001fee06 = t298;
    *(uint8_t*)0x7fff001fee05 = t299;
    *(uint8_t*)0x7fff001fee04 = t300;
    *(uint8_t*)0x7fff001fee03 = t301;
    *(uint8_t*)0x7fff001fee02 = t302;
    *(uint8_t*)0x7fff001fee01 = t303;
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x140ac2008: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t304;
    *(uint8_t*)0x7fff001fedb6 = t305;
    *(uint8_t*)0x7fff001fedb5 = t306;
    *(uint8_t*)0x7fff001fedb4 = t307;
    *(uint8_t*)0x7fff001fedb3 = t308;
    *(uint8_t*)0x7fff001fedb2 = t309;
    *(uint8_t*)0x7fff001fedb1 = t310;
    *(uint64_t*)0x7fff001fedb0 = v3132;

    // 0x140ac202d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3158;

    // 0x140ac208f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2992;

    // 0x140ac209a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xcc;
    *(uint8_t*)0x7fff001fed0e = 0xe;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0x47;
    *(uint8_t*)0x7fff001fed0b = 0x95;
    *(uint8_t*)0x7fff001fed0a = 0xf6;
    *(uint8_t*)0x7fff001fed09 = 0x7d;
    *(uint64_t*)0x7fff001fed08 = v3305;

    // 0x140ac20ae: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x9f;
    *(uint8_t*)0x7fff001fed96 = 0x17;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0x37;
    *(uint8_t*)0x7fff001fed93 = 0x9e;
    *(uint8_t*)0x7fff001fed92 = 0x60;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v3165;

    // 0x140ac20bb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x140ac20ef: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140ac212a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3495;

    // 0x140ac21e5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3558;

    // 0x140ac225b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x20344824982101a2;

    // 0x140ac2269: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3868;

    // 0x140ac2325: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4079;

    // 0x140ac237e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x11291468005ce0ca;

    // 0x140ac23b0: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4246;

    // 0x140ac23be: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe8;
    *(uint8_t*)0x7fff001fed1e = 0x50;
    *(uint8_t*)0x7fff001fed1d = 0xd2;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0xa9;
    *(uint8_t*)0x7fff001fed19 = 0x32;
    *(uint64_t*)0x7fff001fed18 = v4275;

    // 0x140ac24dc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4613;

    // 0x140ac24f7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4641;

    // 0x140ac264b: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5039;

    // 0x140ac268b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v5130;

    // 0x140ac26cf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xfa;
    *(uint8_t*)0x7fff001fed8e = 0xb7;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0xe7;
    *(uint8_t*)0x7fff001fed8b = 0x88;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v5224;

    // 0x140ac2723: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5293;

    // 0x140ac2737: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb;
    *(uint8_t*)0x7fff001fed36 = 0x62;
    *(uint8_t*)0x7fff001fed35 = 0x6d;
    *(uint8_t*)0x7fff001fed34 = 0x97;
    *(uint8_t*)0x7fff001fed33 = 0xc1;
    *(uint8_t*)0x7fff001fed32 = 0xe4;
    *(uint8_t*)0x7fff001fed31 = 0x32;
    *(uint64_t*)0x7fff001fed30 = v5265;

    // 0x140ac27bb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x19;
    *(uint8_t*)0x7fff001fedd6 = 0x69;
    *(uint8_t*)0x7fff001fedd5 = 0x77;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0xd4;
    *(uint8_t*)0x7fff001fedd2 = 0x2e;
    *(uint8_t*)0x7fff001fedd1 = 0x18;
    *(uint64_t*)0x7fff001fedd0 = v5483;

    // 0x140ac27ce: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5222;

    // 0x140ac27e2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5560;

    // 0x140ac2863: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5558;

    // 0x140ac2871: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t318;
    *(uint8_t*)0x7fff001fedce = t319;
    *(uint8_t*)0x7fff001fedcd = t320;
    *(uint8_t*)0x7fff001fedcc = t321;
    *(uint8_t*)0x7fff001fedcb = t322;
    *(uint8_t*)0x7fff001fedca = t323;
    *(uint8_t*)0x7fff001fedc9 = t324;
    *(uint64_t*)0x7fff001fedc8 = v5753;

    // 0x140ac28ab: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5807;

    // 0x140ac28c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t325;
    *(uint8_t*)0x7fff001fedde = t326;
    *(uint8_t*)0x7fff001feddd = t327;
    *(uint8_t*)0x7fff001feddc = t328;
    *(uint8_t*)0x7fff001feddb = t329;
    *(uint8_t*)0x7fff001fedda = t330;
    *(uint8_t*)0x7fff001fedd9 = t331;
    *(uint64_t*)0x7fff001fedd8 = v5857;

    // 0x140ac2929: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5987;

    // 0x140ac295b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6060;

    // 0x140ac298e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6123;

    // 0x140ac29cb: mov dword ptr [rbp - 8], r12d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140ac29e0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac29e6: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3725e9;

    // 0x140ac2a03: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6317;

    // 0x140ac2a40: cmp qword ptr [rbp - 0x10], rdx
    *(bytes<0>*)<sym> = v6060;

    // 0x140ac2a53: cmp r11, rdx
    *(bytes<0>*)<sym> = v6141;

    // 0x140ac2a72: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2a7f: cmp r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x24ef8b;

    // 0x140ac2aa3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x99;
    *(uint8_t*)0x7fff001fee26 = 0x5e;
    *(uint8_t*)0x7fff001fee25 = 0xc9;
    *(uint8_t*)0x7fff001fee24 = 0x3b;
    *(uint8_t*)0x7fff001fee23 = 0xe2;
    *(uint8_t*)0x7fff001fee22 = 0xf7;
    *(uint8_t*)0x7fff001fee21 = 0x25;
    *(uint64_t*)0x7fff001fee20 = v6603;

    // 0x140ac2ade: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6679;

    // 0x140ac2b17: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6746;

    // 0x140ac2b25: mov eax, edx
    *(bytes<0>*)<sym> = t332;

    // 0x140ac2b29: add ecx, edx
    *(bytes<0>*)<sym> = t332;

    // 0x140ac2b40: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6821;

    // 0x140ac2b48: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x66;
    *(uint8_t*)0x7fff001fee16 = 0xa1;
    *(uint8_t*)0x7fff001fee15 = 0x36;
    *(uint8_t*)0x7fff001fee14 = 0xc4;
    *(uint8_t*)0x7fff001fee13 = 0x1d;
    *(uint8_t*)0x7fff001fee12 = 0x8;
    *(uint8_t*)0x7fff001fee11 = 0xda;
    *(uint64_t*)0x7fff001fee10 = v6840;

    // 0x140ac2b52: mov eax, edx
    *(bytes<0>*)<sym> = t332;

    // 0x140ac2b54: and eax, r10d
    *(bytes<0>*)<sym> = t333;

    // 0x140ac2b57: and esi, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x140ac2b5a: and ecx, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x140ac2b62: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t335;
    *(uint8_t*)0x7fff001fed56 = t336;
    *(uint8_t*)0x7fff001fed55 = t337;
    *(uint8_t*)0x7fff001fed54 = t338;
    *(uint8_t*)0x7fff001fed53 = t339;
    *(uint8_t*)0x7fff001fed52 = t340;
    *(uint8_t*)0x7fff001fed51 = t341;
    *(uint64_t*)0x7fff001fed50 = v6877;

    // 0x140ac2b70: mov edx, r10d
    *(bytes<0>*)<sym> = t342;

    // 0x140ac2b73: and edx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x140ac2b75: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t344;
    *(uint8_t*)0x7fff001fedea = t345;
    *(uint8_t*)0x7fff001fede9 = t346;
    *(uint32_t*)0x7fff001fede8 = v6909;

    // 0x140ac2b78: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b82: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140ac2b88: add r10d, eax
    *(bytes<0>*)<sym> = t342;

    // 0x140ac2b8d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b92: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x140ac2ba4: mov ecx, edx
    *(bytes<0>*)<sym> = t347;

    // 0x140ac2ba6: and ecx, esi
    *(bytes<0>*)<sym> = t348;

    // 0x140ac2bac: mov ecx, edx
    *(bytes<0>*)<sym> = t347;

    // 0x140ac2bae: shr ecx, 0x15
    *(bytes<0>*)<sym> = t349;

    // 0x140ac2bc1: mov edi, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x140ac2bef: cmp qword ptr [rbp - 0xd8], r14
    *(bytes<0>*)<sym> = v6679;

    // 0x140ac2c0f: cmp r9, r14
    *(bytes<0>*)<sym> = v6764;

    // 0x140ac2c6e: and edx, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x140ac2c73: and r10d, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x140ac2c83: cmp dword ptr [rbp - 0x48], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2ca3: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7383;

    // 0x140ac2cb3: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cc3: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cd4: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0xdf;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0x88;
    *(uint8_t*)0x7fff001fee42 = 0x55;
    *(uint8_t*)0x7fff001fee41 = 0xfd;
    *(uint64_t*)0x7fff001fee40 = v7453;

    // 0x140ac2cde: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7466;

    // 0x140ac2ce6: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v7479;

    // 0x140ac2cee: mov qword ptr [rdx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v7492;

    // 0x140ac2cf6: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7505;

    // 0x140ac2d03: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2d14: add r8d, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x140ac2d5a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7653;

    // 0x140ac2d61: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7672;

    // 0x140ac2d6c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t367;
    *(uint8_t*)0x7fff001fee1e = t368;
    *(uint8_t*)0x7fff001fee1d = t369;
    *(uint8_t*)0x7fff001fee1c = t370;
    *(uint8_t*)0x7fff001fee1b = t371;
    *(uint8_t*)0x7fff001fee1a = t372;
    *(uint8_t*)0x7fff001fee19 = t373;
    *(uint64_t*)0x7fff001fee18 = v7691;

    // 0x140ac2e24: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t374;
    *(uint8_t*)0x7fff001fedf6 = t375;
    *(uint8_t*)0x7fff001fedf5 = t376;
    *(uint8_t*)0x7fff001fedf4 = t377;
    *(uint8_t*)0x7fff001fedf3 = t378;
    *(uint8_t*)0x7fff001fedf2 = t379;
    *(uint8_t*)0x7fff001fedf1 = t380;
    *(uint64_t*)0x7fff001fedf0 = v7887;

    // 0x140ac2e2b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0xf4;
    *(uint8_t*)0x7fff001fee0e = 0x98;
    *(uint8_t*)0x7fff001fee0d = 0x4d;
    *(uint8_t*)0x7fff001fee0c = 0x73;
    *(uint8_t*)0x7fff001fee0b = 0x4d;
    *(uint8_t*)0x7fff001fee0a = 0xa5;
    *(uint8_t*)0x7fff001fee09 = 0xb9;
    *(uint64_t*)0x7fff001fee08 = v7906;

    // 0x140ac2e40: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7943;

    // 0x140ac2e8d: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8043;

    // 0x140ac2ebb: mov qword ptr [rcx + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v8095;

    // 0x140ac2ee5: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t388;
    *(uint8_t*)0x7fff001fef66 = t389;
    *(uint8_t*)0x7fff001fef65 = t390;
    *(uint8_t*)0x7fff001fef64 = t391;
    *(uint8_t*)0x7fff001fef63 = t392;
    *(uint8_t*)0x7fff001fef62 = t393;
    *(uint8_t*)0x7fff001fef61 = t394;
    *(uint64_t*)0x7fff001fef60 = v8140;

    // 0x140ac2ef9: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
    *(uint64_t*)0x7fff001fefb0 = v8183;

    // 0x140ac2f43: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0xb1;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0xe1;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0xec;
    *(uint8_t*)0x7fff001fefd9 = 0x59;
    *(uint64_t*)0x7fff001fefd8 = v8250;

    // 0x1403926ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1403926f3;

    // 0x1403926fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1403926ff;

    // 0x452e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
