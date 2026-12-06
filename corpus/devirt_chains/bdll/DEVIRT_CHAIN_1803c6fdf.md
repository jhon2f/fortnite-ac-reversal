# Devirtualized pseudocode — chain bdll_1803c6fdf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c6fdf` |
| seed | `0xa82c08f4141b8168` |
| insns_emulated | `3549` |
| expected_insns | `824` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8e625104a1544a37` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 824 |
| raw mem_writes | 6554 |
| stmts after lifting | 2282 |
| constant-only writes before fold | 1420 |
| constant-only writes after fold  | 1420 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3e63baeea790ef0b
   rdx = 0x16d5a6de80000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x8e625104a1544a39
```

## CSE common sub-expressions

```
    t1 = (v3704 + v3685)
    t2 = (v3725 & v3637)
    t3 = concat(extract<63:8>(v3727), 0x0)
    t4 = (v3977 ^ v3975)
    t5 = (v3979 * v3975)
    t6 = (v3990 >> 0x3c)
    t7 = (v3999 >> 0x20)
    t8 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
    t9 = (v4008 ^ v3986)
   t10 = (v4036 * v3975)
   t11 = (v4060 ^ v4058)
   t12 = (v4062 * v4058)
   t13 = (v4073 >> 0x3c)
   t14 = (v4082 >> 0x20)
   t15 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t16 = (v4100 ^ v4098)
   t17 = (v4102 * v4098)
   t18 = (v4113 >> 0x3c)
   t19 = (v4122 >> 0x20)
   t20 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t21 = (v4091 ^ v4069)
   t22 = (v4138 * v4058)
   t23 = (v4131 ^ v4109)
   t24 = (v4149 * v4098)
   t25 = (v4156 ^ v4145)
   t26 = (v4167 ^ v4160)
   t27 = (v4178 ^ v4176)
   t28 = (v4180 * v4176)
   t29 = (v4191 >> 0x3c)
   t30 = (v4200 >> 0x20)
   t31 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t32 = (v4209 ^ v4187)
   t33 = (v4216 * v4176)
   t34 = (v4223 ^ v4145)
   t35 = (v4234 ^ v4227)
   t36 = (v4243 + v2247)
   t37 = (v4500 ^ v4145)
   t38 = (v4520 + v4502)
   t39 = (v4236 | v4169)
   t40 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t41 = (v3973 ^ v4750)
   t42 = (v4752 * v4750)
   t43 = (v4763 >> 0x3c)
   t44 = (v4772 >> 0x20)
   t45 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t46 = (v4781 ^ v4759)
   t47 = (v4806 * v4750)
   t48 = (v4813 ^ v4145)
   t49 = concat(0x0, ((v4832 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4838)
   t51 = (v4522 * v4839)
   t52 = (v5108 - v4857)
   t53 = (v5118 + v4857)
   t54 = (v5305 - v5297)
   t55 = (v5315 + v5307)
   t56 = (v5436 - v5390)
   t57 = (v5463 - v5390)
   t58 = (v5465 - v5459)
   t59 = (v5519 + v5473)
   t60 = (v5587 + v5390)
   t61 = (v5597 - v5390)
   t62 = (v5599 - v5459)
   t63 = (v5623 - v5589)
   t64 = (v5615 - v5633)
   t65 = (v5645 + v5637)
   t66 = (v5589 + v4544)
   t67 = (v5655 + v5633)
   t68 = (v5671 + v5663)
   t69 = (v5726 - v5728)
   t70 = (v5809 - v5779)
   t71 = (v5844 - v5842)
   t72 = (v5910 - v5908)
   t73 = (v5943 - v5728)
   t74 = (v5991 - v4369)
   t75 = (v6001 + v5993)
   t76 = (v6034 - v4427)
   t77 = (v6044 + v6036)
   t78 = (v6491 + v4502)
   t79 = (v6493 * v6501)
   t80 = (v6507 - v6503)
   t81 = (v6519 + v6503)
   t82 = (v5290 - v6523)
   t83 = (v6539 + v6531)
   t84 = (v6555 - v6523)
   t85 = (v5409 - v6523)
   t86 = (v6587 - v6575)
   t87 = (v6603 + v6595)
   t88 = (v5540 - v6523)
   t89 = (v6627 - v6575)
   t90 = (v6651 + v6643)
   t91 = (v6523 + v4544)
   t92 = (v6669 + v6575)
   t93 = (v6693 + v6685)
   t94 = (v6728 * v6501)
   t95 = (v6734 * v6501)
   t96 = (v6740 + v6736)
   t97 = (v6736 - v6750)
   t98 = (v6762 + v6754)
   t99 = (v6793 + v6785)
  t100 = (v6785 - v6803)
  t101 = (v6815 + v6807)
  t102 = (v6807 - v6825)
  t103 = (v6837 + v6829)
  t104 = (v6730 + v3614)
  t105 = (v6851 + v6750)
  t106 = (v6867 + v6803)
  t107 = (v6875 + v6825)
  t108 = (v6899 + v6891)
  t109 = (v6901 + v5687)
  t110 = (v7139 * v7137)
  t111 = (v7145 >> 0x20)
  t112 = (v7154 >> 0x3c)
  t113 = (v7147 >> (zext<64>(extract<7:0>(v7156)) & 0x3f))
  t114 = (v7163 ^ v7141)
  t115 = (v7172 * v7137)
  t116 = (v7179 ^ v6973)
  t117 = (v7201 | v6961)
  t118 = (v7170 * v7194)
  t119 = (v7262 ^ v7135)
  t120 = (v7229 | v7266)
  t121 = (v7280 * v7194)
  t122 = (v7286 ^ v7282)
  t123 = (v7133 * v7194)
  t124 = (v7295 ^ v7131)
  t125 = zext<?>(v7317)
  t126 = (((~(v7356) & ~(v7360)) == 1) ? v7273 : v7346)
  t127 = (v7364 + v7299)
  t128 = zext<?>(v7368)
  t129 = (v7366 << (zext<64>(extract<7:0>(v7299)) & 0x3f))
  t130 = (v7378 * v7194)
  t131 = (v7384 ^ v6973)
  t132 = (v7386 ^ v7380)
  t133 = (v7400 * v7194)
  t134 = (v7406 - v7402)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v3706)
  t220 = extract<55:48>(v3706)
  t221 = extract<47:40>(v3706)
  t222 = extract<39:32>(v3706)
  t223 = extract<31:24>(v3706)
  t224 = extract<23:16>(v3706)
  t225 = extract<15:8>(v3706)
  t226 = extract<63:56>(v3727)
  t227 = extract<55:48>(v3727)
  t228 = extract<47:40>(v3727)
  t229 = extract<39:32>(v3727)
  t230 = extract<31:24>(v3727)
  t231 = extract<23:16>(v3727)
  t232 = extract<15:8>(v3727)
  t233 = extract<63:56>(v4043)
  t234 = extract<55:48>(v4043)
  t235 = extract<47:40>(v4043)
  t236 = extract<39:32>(v4043)
  t237 = extract<31:24>(v4043)
  t238 = extract<23:16>(v4043)
  t239 = extract<15:8>(v4043)
  t240 = extract<63:56>(v4245)
  t241 = extract<55:48>(v4245)
  t242 = extract<47:40>(v4245)
  t243 = extract<39:32>(v4245)
  t244 = extract<31:24>(v4245)
  t245 = extract<23:16>(v4245)
  t246 = extract<15:8>(v4245)
  t247 = extract<63:56>(v4502)
  t248 = extract<55:48>(v4502)
  t249 = extract<47:40>(v4502)
  t250 = extract<39:32>(v4502)
  t251 = extract<31:24>(v4502)
  t252 = extract<23:16>(v4502)
  t253 = extract<15:8>(v4502)
  t254 = extract<63:56>(v4557)
  t255 = extract<55:48>(v4557)
  t256 = extract<47:40>(v4557)
  t257 = extract<39:32>(v4557)
  t258 = extract<31:24>(v4557)
  t259 = extract<23:16>(v4557)
  t260 = extract<15:8>(v4557)
  t261 = extract<63:56>(v4570)
  t262 = extract<55:48>(v4570)
  t263 = extract<47:40>(v4570)
  t264 = extract<39:32>(v4570)
  t265 = extract<31:24>(v4570)
  t266 = extract<23:16>(v4570)
  t267 = extract<15:8>(v4570)
  t268 = extract<63:56>(v4583)
  t269 = extract<55:48>(v4583)
  t270 = extract<47:40>(v4583)
  t271 = extract<39:32>(v4583)
  t272 = extract<31:24>(v4583)
  t273 = extract<23:16>(v4583)
  t274 = extract<15:8>(v4583)
  t275 = extract<63:56>(v4596)
  t276 = extract<55:48>(v4596)
  t277 = extract<47:40>(v4596)
  t278 = extract<39:32>(v4596)
  t279 = extract<31:24>(v4596)
  t280 = extract<23:16>(v4596)
  t281 = extract<15:8>(v4596)
  t282 = extract<63:56>(v4609)
  t283 = extract<55:48>(v4609)
  t284 = extract<47:40>(v4609)
  t285 = extract<39:32>(v4609)
  t286 = extract<31:24>(v4609)
  t287 = extract<23:16>(v4609)
  t288 = extract<15:8>(v4609)
  t289 = extract<63:56>(v4622)
  t290 = extract<55:48>(v4622)
  t291 = extract<47:40>(v4622)
  t292 = extract<39:32>(v4622)
  t293 = extract<31:24>(v4622)
  t294 = extract<23:16>(v4622)
  t295 = extract<15:8>(v4622)
  t296 = (v4817 - v4824)
  t297 = (extract<31:0>(v4836) & extract<31:0>(v4748))
  t298 = extract<63:56>(v4839)
  t299 = extract<55:48>(v4839)
  t300 = extract<47:40>(v4839)
  t301 = extract<39:32>(v4839)
  t302 = extract<31:24>(v4838)
  t303 = extract<23:16>(v4838)
  t304 = extract<15:8>(v4838)
  t305 = extract<63:56>(v5687)
  t306 = extract<55:48>(v5687)
  t307 = extract<47:40>(v5687)
  t308 = extract<39:32>(v5687)
  t309 = extract<31:24>(v5687)
  t310 = extract<23:16>(v5687)
  t311 = extract<15:8>(v5687)
  t312 = extract<63:56>(v5858)
  t313 = extract<55:48>(v5858)
  t314 = extract<47:40>(v5858)
  t315 = extract<39:32>(v5858)
  t316 = extract<31:24>(v5858)
  t317 = extract<23:16>(v5858)
  t318 = extract<15:8>(v5858)
  t319 = extract<63:56>(v5924)
  t320 = extract<55:48>(v5924)
  t321 = extract<47:40>(v5924)
  t322 = extract<39:32>(v5924)
  t323 = extract<31:24>(v5924)
  t324 = extract<23:16>(v5924)
  t325 = extract<15:8>(v5924)
  t326 = extract<63:56>(v6709)
  t327 = extract<55:48>(v6709)
  t328 = extract<47:40>(v6709)
  t329 = extract<39:32>(v6709)
  t330 = extract<31:24>(v6709)
  t331 = extract<23:16>(v6709)
  t332 = extract<15:8>(v6709)
  t333 = extract<63:56>(v6967)
  t334 = extract<55:48>(v6967)
  t335 = extract<47:40>(v6967)
  t336 = extract<39:32>(v6967)
  t337 = extract<31:24>(v6967)
  t338 = extract<23:16>(v6967)
  t339 = extract<15:8>(v6967)
  t340 = extract<63:56>(v6971)
  t341 = extract<55:48>(v6971)
  t342 = extract<47:40>(v6971)
  t343 = extract<39:32>(v6971)
  t344 = extract<31:24>(v6971)
  t345 = extract<23:16>(v6971)
  t346 = extract<15:8>(v6971)
  t347 = extract<63:56>(v6945)
  t348 = extract<55:48>(v6945)
  t349 = extract<47:40>(v6945)
  t350 = extract<39:32>(v6945)
  t351 = extract<31:24>(v6945)
  t352 = extract<23:16>(v6945)
  t353 = extract<15:8>(v6945)
  t354 = extract<63:56>(v7001)
  t355 = extract<55:48>(v7001)
  t356 = extract<47:40>(v7001)
  t357 = extract<39:32>(v7001)
  t358 = extract<31:24>(v7001)
  t359 = extract<23:16>(v7001)
  t360 = extract<15:8>(v7001)
  t361 = extract<63:56>(v6973)
  t362 = extract<55:48>(v6973)
  t363 = extract<47:40>(v6973)
  t364 = extract<39:32>(v6973)
  t365 = extract<31:24>(v6973)
  t366 = extract<23:16>(v6973)
  t367 = extract<15:8>(v6973)
  t368 = (v7273 - v7288)
  t369 = extract<31:0>(v7299)
  t370 = -(v7329)
  t371 = extract<7:0>(v7402)
  t372 = (0x2 * extract<7:0>(v7402))
  t373 = (0x3 * extract<7:0>(v7402))
  t374 = (0x4 * extract<7:0>(v7402))
  t375 = (0x5 * extract<7:0>(v7402))
  t376 = (0x6 * extract<7:0>(v7402))
  t377 = (0x7 * extract<7:0>(v7402))
  t378 = (0x8 * extract<7:0>(v7402))
  t379 = (0x9 * extract<7:0>(v7402))
  t380 = (0xa * extract<7:0>(v7402))
  t381 = (0xb * extract<7:0>(v7402))
  t382 = (0xc * extract<7:0>(v7402))
  t383 = (0xd * extract<7:0>(v7402))
  t384 = (0xe * extract<7:0>(v7402))
  t385 = (0xf * extract<7:0>(v7402))
  t386 = (0x10 * extract<7:0>(v7402))
  t387 = (0x11 * extract<7:0>(v7402))
  t388 = (0x12 * extract<7:0>(v7402))
  t389 = (0x13 * extract<7:0>(v7402))
  t390 = (0x14 * extract<7:0>(v7402))
  t391 = (0x15 * extract<7:0>(v7402))
  t392 = (0x16 * extract<7:0>(v7402))
  t393 = (0x17 * extract<7:0>(v7402))
  t394 = (0x18 * extract<7:0>(v7402))
  t395 = (0x19 * extract<7:0>(v7402))
  t396 = (0x1a * extract<7:0>(v7402))
  t397 = (0x1b * extract<7:0>(v7402))
  t398 = (0x1c * extract<7:0>(v7402))
  t399 = (0x1d * extract<7:0>(v7402))
  t400 = (0x1e * extract<7:0>(v7402))
  t401 = (0x1f * extract<7:0>(v7402))
  t402 = (0x20 * extract<7:0>(v7402))
  t403 = (0x21 * extract<7:0>(v7402))
  t404 = (0x22 * extract<7:0>(v7402))
  t405 = (0x23 * extract<7:0>(v7402))
  t406 = (0x24 * extract<7:0>(v7402))
  t407 = (0x25 * extract<7:0>(v7402))
  t408 = (0x26 * extract<7:0>(v7402))
  t409 = (0x27 * extract<7:0>(v7402))
  t410 = (0x28 * extract<7:0>(v7402))
  t411 = (0x29 * extract<7:0>(v7402))
  t412 = (0x2a * extract<7:0>(v7402))
  t413 = (0x2b * extract<7:0>(v7402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f00d80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809c9e81: mov rbp, rsp
    rbp = v2770;

    // 0x1809c9e8b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1809c9e97: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1809c9e9f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809c9eca: mov rsi, rdx
    rsi = v2840;

    // 0x1809c9ef8: imul rcx, rsi
    rcx = v2884;

    // 0x1809c9efc: mov r13, rsi
    r13 = v2842;

    // 0x1809c9f26: mov rsi, rbx
    rsi = v2805;

    // 0x1809c9f29: xor rsi, rdx
    rsi = v2936;

    // 0x1809c9f30: mov rcx, rsi
    rcx = v2947;

    // 0x1809c9f37: mov rax, rsi
    rax = v2947;

    // 0x1809c9f52: mov rdi, rbx
    rdi = v2805;

    // 0x1809c9f55: xor rdi, rdx
    rdi = v2987;

    // 0x1809c9f5c: mov rcx, rdi
    rcx = v2998;

    // 0x1809c9f63: mov r8, rdi
    r8 = v2998;

    // 0x1809c9f77: mov r11, rbx
    r11 = v2805;

    // 0x1809c9f7a: xor r11, r10
    r11 = v3027;

    // 0x1809c9f81: mov rcx, r11
    rcx = v3038;

    // 0x1809c9f88: mov rsi, r11
    rsi = v3038;

    // 0x1809c9faa: mov rdi, rbx
    rdi = v2805;

    // 0x1809c9fad: xor rdi, rdx
    rdi = v3089;

    // 0x1809c9fb4: mov rcx, rdi
    rcx = v3100;

    // 0x1809c9fbb: mov r10, rdi
    r10 = v3100;

    // 0x1809ca026: mov rdx, rbx
    rdx = v2805;

    // 0x1809ca029: mov r11, rbx
    r11 = v2805;

    // 0x1809ca02c: xor r11, r10
    r11 = v3250;

    // 0x1809ca033: mov rcx, r11
    rcx = v3263;

    // 0x1809ca03a: mov r8, r11
    r8 = v3263;

    // 0x1809ca055: mov r11, rbx
    r11 = v2805;

    // 0x1809ca058: xor r11, r10
    r11 = v3303;

    // 0x1809ca05f: mov rcx, r11
    rcx = v3314;

    // 0x1809ca066: mov rsi, r11
    rsi = v3314;

    // 0x1809ca0a5: mov r10, rdx
    r10 = v3252;

    // 0x1809ca0af: xor r10, r8
    r10 = v3411;

    // 0x1809ca0b6: mov rcx, r10
    rcx = v3433;

    // 0x1809ca0bd: mov r11, r10
    r11 = v3433;

    // 0x1809ca0f2: xor rdx, r8
    rdx = v3507;

    // 0x1809ca0f9: mov rcx, rdx
    rcx = v3516;

    // 0x1809ca100: mov r11, rdx
    r11 = v3516;

    // 0x1809ca13d: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1809ca181: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1809ca186: add rcx, rax
    rcx = t1;

    // 0x1809ca190: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1809ca198: and rax, rdx
    rax = t2;

    // 0x1809ca1ad: mov rcx, rsi
    rcx = v3665;

    // 0x1809ca1b0: or rcx, r8
    rcx = v3745;

    // 0x1809ca1b6: mov al, byte ptr [rbp - 0x18]
    rax = t3;

    // 0x1809ca1c9: or rdx, rcx
    rdx = v3760;

    // 0x1809ca1dd: imul rax, rdx
    rax = v3821;

    // 0x1809ca1ff: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2855;

    // 0x1809ca213: mov r11, rdx
    r11 = v3869;

    // 0x1809ca250: mov r13, rdx
    r13 = v3925;

    // 0x1809ca270: mov rbx, rcx
    rbx = v3954;

    // 0x1809ca280: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1809ca28f: mov rsi, r9
    rsi = v3973;

    // 0x1809ca292: xor rsi, rdx
    rsi = t4;

    // 0x1809ca295: imul rsi, rdx
    rsi = t5;

    // 0x1809ca299: mov rcx, rsi
    rcx = v3986;

    // 0x1809ca29c: shr rcx, 0x3c
    rcx = t6;

    // 0x1809ca2a0: mov rdi, rsi
    rdi = v3986;

    // 0x1809ca2a3: shr rdi, 0x20
    rdi = t7;

    // 0x1809ca2a7: shr rdi, cl
    rdi = t8;

    // 0x1809ca2bb: xor rdi, rsi
    rdi = t9;

    // 0x1809ca2be: imul rdi, rdx
    rdi = t10;

    // 0x1809ca2d0: mov rsi, r9
    rsi = v3973;

    // 0x1809ca2d3: xor rsi, rax
    rsi = t11;

    // 0x1809ca2d6: imul rsi, rax
    rsi = t12;

    // 0x1809ca2da: mov rcx, rsi
    rcx = v4069;

    // 0x1809ca2dd: shr rcx, 0x3c
    rcx = t13;

    // 0x1809ca2e1: mov rdi, rsi
    rdi = v4069;

    // 0x1809ca2e4: shr rdi, 0x20
    rdi = t14;

    // 0x1809ca2e8: shr rdi, cl
    rdi = t15;

    // 0x1809ca2f5: mov r15, r9
    r15 = v3973;

    // 0x1809ca2f8: xor r15, rdx
    r15 = t16;

    // 0x1809ca2fb: imul r15, rdx
    r15 = t17;

    // 0x1809ca2ff: mov rcx, r15
    rcx = v4109;

    // 0x1809ca302: shr rcx, 0x3c
    rcx = t18;

    // 0x1809ca306: mov r8, r15
    r8 = v4109;

    // 0x1809ca309: shr r8, 0x20
    r8 = t19;

    // 0x1809ca30d: shr r8, cl
    r8 = t20;

    // 0x1809ca310: xor rdi, rsi
    rdi = t21;

    // 0x1809ca313: imul rdi, rax
    rdi = t22;

    // 0x1809ca317: xor r8, r15
    r8 = t23;

    // 0x1809ca31a: imul r8, rdx
    r8 = t24;

    // 0x1809ca31e: xor r8, rdi
    r8 = t25;

    // 0x1809ca32b: xor r15, r8
    r15 = t26;

    // 0x1809ca338: mov rdx, r9
    rdx = v3973;

    // 0x1809ca33b: xor rdx, rax
    rdx = t27;

    // 0x1809ca33e: imul rdx, rax
    rdx = t28;

    // 0x1809ca342: mov rcx, rdx
    rcx = v4187;

    // 0x1809ca345: shr rcx, 0x3c
    rcx = t29;

    // 0x1809ca349: mov rsi, rdx
    rsi = v4187;

    // 0x1809ca34c: shr rsi, 0x20
    rsi = t30;

    // 0x1809ca350: shr rsi, cl
    rsi = t31;

    // 0x1809ca353: xor rsi, rdx
    rsi = t32;

    // 0x1809ca356: imul rsi, rax
    rsi = t33;

    // 0x1809ca35a: xor rsi, rdi
    rsi = t34;

    // 0x1809ca367: xor rdx, rsi
    rdx = t35;

    // 0x1809ca36a: mov rax, qword ptr [rbp - 0x70]
    rax = v3685;

    // 0x1809ca36e: add rax, qword ptr [r12 + 0xf0]
    rax = t36;

    // 0x1809ca37a: mov rax, qword ptr [rbp - 0x18]
    rax = v3829;

    // 0x1809ca38b: mov rax, qword ptr [rbp - 0x30]
    rax = v2896;

    // 0x1809ca38f: imul r11, rax
    r11 = v3877;

    // 0x1809ca3c6: mov rcx, rsi
    rcx = v4328;

    // 0x1809ca3d3: imul rcx, rax
    rcx = v4351;

    // 0x1809ca3d7: imul r10, rax
    r10 = v3898;

    // 0x1809ca403: imul r13, rax
    r13 = v3933;

    // 0x1809ca40b: mov rsi, rax
    rsi = v4281;

    // 0x1809ca42f: mov r8, rax
    r8 = v4447;

    // 0x1809ca446: imul rbx, rsi
    rbx = v3962;

    // 0x1809ca44e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4043;

    // 0x1809ca452: xor rsi, rdi
    rsi = t37;

    // 0x1809ca463: add r13, rsi
    r13 = t38;

    // 0x1809ca468: or rdx, r15
    rdx = t39;

    // 0x1809ca46b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1809ca473: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1809ca47f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1809ca48e: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1809ca49d: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1809ca4ac: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809ca4bb: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1809ca50d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2892;

    // 0x1809ca516: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4283;

    // 0x1809ca532: mov r15, rdx
    r15 = v4687;

    // 0x1809ca535: sete bl
    rbx = t40;

    // 0x1809ca542: xor r9, rdx
    r9 = t41;

    // 0x1809ca545: imul r9, rdx
    r9 = t42;

    // 0x1809ca549: mov rcx, r9
    rcx = v4759;

    // 0x1809ca54c: shr rcx, 0x3c
    rcx = t43;

    // 0x1809ca550: mov r10, r9
    r10 = v4759;

    // 0x1809ca553: shr r10, 0x20
    r10 = t44;

    // 0x1809ca557: shr r10, cl
    r10 = t45;

    // 0x1809ca55a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4408;

    // 0x1809ca567: xor r10, r9
    r10 = t46;

    // 0x1809ca56a: imul r10, rdx
    r10 = t47;

    // 0x1809ca56e: xor r10, rdi
    r10 = t48;

    // 0x1809ca583: sete al
    rax = t49;

    // 0x1809ca586: and eax, ebx
    rax = t50;

    // 0x1809ca58c: imul r13, rax
    r13 = t51;

    // 0x1809ca59c: mov rbx, r14
    rbx = v2807;

    // 0x1809ca5af: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3252;

    // 0x1809ca5b6: mov rdi, r14
    rdi = v4884;

    // 0x1809ca5b9: xor rdi, rsi
    rdi = v4882;

    // 0x1809ca5c0: mov rcx, rdi
    rcx = v4895;

    // 0x1809ca5c7: mov rax, rdi
    rax = v4895;

    // 0x1809ca5ce: shr rax, cl
    rax = v4910;

    // 0x1809ca5d1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4017;

    // 0x1809ca5d5: mov r8, qword ptr [rbp - 0x40]
    r8 = v4485;

    // 0x1809ca5ee: mov rdi, r14
    rdi = v4884;

    // 0x1809ca5f1: mov r8, r14
    r8 = v4884;

    // 0x1809ca5f4: xor rdi, rsi
    rdi = v4950;

    // 0x1809ca5fb: mov rcx, rdi
    rcx = v4963;

    // 0x1809ca602: mov r9, rdi
    r9 = v4963;

    // 0x1809ca62d: mov r9, r14
    r9 = v4884;

    // 0x1809ca630: xor r9, rdi
    r9 = v5019;

    // 0x1809ca637: mov rcx, r9
    rcx = v5030;

    // 0x1809ca63e: mov r10, r9
    r10 = v5030;

    // 0x1809ca662: mov r11, rbx
    r11 = v4870;

    // 0x1809ca676: sub rdi, r13
    rdi = t52;

    // 0x1809ca679: imul rdi, r9
    rdi = v5110;

    // 0x1809ca68d: mov r9, r14
    r9 = v4884;

    // 0x1809ca690: xor r9, rsi
    r9 = v5131;

    // 0x1809ca697: mov rcx, r9
    rcx = v5142;

    // 0x1809ca69e: mov r10, r9
    r10 = v5142;

    // 0x1809ca6c7: mov r9, rsi
    r9 = v5213;

    // 0x1809ca6d4: mov r10, r14
    r10 = v4884;

    // 0x1809ca6d7: xor r10, rsi
    r10 = v5217;

    // 0x1809ca6de: mov rcx, r10
    rcx = v5228;

    // 0x1809ca6e5: mov r15, r12
    r15 = v2673;

    // 0x1809ca6e8: mov r12, r10
    r12 = v5228;

    // 0x1809ca706: add rdi, r13
    rdi = t53;

    // 0x1809ca709: mov rax, r12
    rax = v5290;

    // 0x1809ca70c: sub rax, rdi
    rax = t54;

    // 0x1809ca719: add rdx, rax
    rdx = t55;

    // 0x1809ca72d: mov r13, r11
    r13 = v5088;

    // 0x1809ca741: mov r10, r8
    r10 = v4954;

    // 0x1809ca744: xor r10, rsi
    r10 = v5350;

    // 0x1809ca74b: mov rcx, r10
    rcx = v5361;

    // 0x1809ca752: mov r9, r10
    r9 = v5361;

    // 0x1809ca75c: add rdx, rdi
    rdx = v5297;

    // 0x1809ca781: sub rdi, rdx
    rdi = t56;

    // 0x1809ca78b: imul rdi, rax
    rdi = v5438;

    // 0x1809ca78f: mov r10, r9
    r10 = v5409;

    // 0x1809ca792: sub r10, rdx
    r10 = t57;

    // 0x1809ca795: sub r10, rdi
    r10 = t58;

    // 0x1809ca7a2: xor r8, r11
    r8 = v5481;

    // 0x1809ca7a9: mov rcx, r8
    rcx = v5490;

    // 0x1809ca7b0: mov rsi, r8
    rsi = v5490;

    // 0x1809ca7c4: add rcx, r10
    rcx = t59;

    // 0x1809ca7ec: lea r11, [rdi + rcx]
    r11 = v5459;

    // 0x1809ca7f0: add r11, rdx
    r11 = t60;

    // 0x1809ca7f3: mov rbx, rsi
    rbx = v5540;

    // 0x1809ca7f6: sub rbx, rdx
    rbx = t61;

    // 0x1809ca7f9: sub rbx, rdi
    rbx = t62;

    // 0x1809ca7fc: sub rbx, rcx
    rbx = v5607;

    // 0x1809ca809: sub rcx, r11
    rcx = t63;

    // 0x1809ca80c: imul rcx, qword ptr [rbp - 0x98]
    rcx = v5625;

    // 0x1809ca814: sub rbx, rcx
    rbx = t64;

    // 0x1809ca821: add rdx, rbx
    rdx = t65;

    // 0x1809ca824: add r11, qword ptr [rbp - 0x28]
    r11 = t66;

    // 0x1809ca828: add r11, rcx
    r11 = t67;

    // 0x1809ca835: add rax, r11
    rax = t68;

    // 0x1809ca838: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3665;

    // 0x1809ca843: add rax, rdx
    rax = v5673;

    // 0x1809ca853: mov r11, qword ptr [rbp - 0x138]
    r11 = v3706;

    // 0x1809ca85a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4300;

    // 0x1809ca861: sub r11, r8
    r11 = t69;

    // 0x1809ca86a: mov rdx, rdi
    rdx = v5740;

    // 0x1809ca86d: or rdx, rcx
    rdx = v5681;

    // 0x1809ca87d: mov r10, qword ptr [rbp - 0x148]
    r10 = v3637;

    // 0x1809ca887: mov rcx, r11
    rcx = v5756;

    // 0x1809ca88a: mov rax, qword ptr [rbp - 0xe0]
    rax = v4328;

    // 0x1809ca891: add rcx, rax
    rcx = v5788;

    // 0x1809ca898: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4557;

    // 0x1809ca89f: sub rcx, r10
    rcx = t70;

    // 0x1809ca8a6: add rcx, r10
    rcx = v5779;

    // 0x1809ca8ad: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3727;

    // 0x1809ca8b4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4570;

    // 0x1809ca8bb: sub r10, rcx
    r10 = t71;

    // 0x1809ca8c2: add r10, rcx
    r10 = v5842;

    // 0x1809ca8d6: imul rcx, qword ptr [rbp - 0x140]
    rcx = v5877;

    // 0x1809ca8eb: imul r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x1809ca8f7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4583;

    // 0x1809ca8fe: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4596;

    // 0x1809ca905: sub r10, rcx
    r10 = t72;

    // 0x1809ca90c: add r10, rcx
    r10 = v5908;

    // 0x1809ca916: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4245;

    // 0x1809ca91a: sub rcx, r8
    rcx = t73;

    // 0x1809ca921: add rcx, rax
    rcx = v5788;

    // 0x1809ca92b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4266;

    // 0x1809ca936: mov r13, r15
    r13 = v5241;

    // 0x1809ca939: mov rax, qword ptr [rbp - 0xf8]
    rax = v4609;

    // 0x1809ca940: sub rax, qword ptr [rbp - 0x110]
    rax = t74;

    // 0x1809ca951: add rcx, rax
    rcx = t75;

    // 0x1809ca958: add rcx, qword ptr [rbp - 0xf0]
    rcx = v4389;

    // 0x1809ca966: mov rax, qword ptr [rbp - 0x100]
    rax = v4622;

    // 0x1809ca96d: sub rax, qword ptr [rbp - 0x120]
    rax = t76;

    // 0x1809ca97e: add rcx, rax
    rcx = t77;

    // 0x1809ca985: add rcx, qword ptr [rbp - 0xe8]
    rcx = v4447;

    // 0x1809ca996: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4648;

    // 0x1809ca99d: sub rdx, r8
    rdx = v6070;

    // 0x1809ca9a5: mov rax, qword ptr [rbp - 0x118]
    rax = v4635;

    // 0x1809ca9ac: sbb rax, r11
    rax = v6082;

    // 0x1809ca9b5: mov r15, qword ptr [rbp - 0x30]
    r15 = v2896;

    // 0x1809ca9bf: mov r10, qword ptr [rbp - 0x78]
    r10 = v3398;

    // 0x1809ca9ca: or rdi, r10
    rdi = v6114;

    // 0x1809ca9d5: add rdi, r8
    rdi = v6068;

    // 0x1809ca9db: mov r10, r13
    r10 = v5989;

    // 0x1809ca9f2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5088;

    // 0x1809caa0a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3213;

    // 0x1809caa17: mov r11, r8
    r11 = v6241;

    // 0x1809caa1a: mov r15, qword ptr [rbp - 0x128]
    r15 = v4661;

    // 0x1809caa2f: mov rax, r8
    rax = v6252;

    // 0x1809caa35: mov rcx, rax
    rcx = v6260;

    // 0x1809caa46: add rdx, rax
    rdx = v6269;

    // 0x1809caa49: mov rax, qword ptr [rbp - 0x130]
    rax = v4674;

    // 0x1809caa58: add rbx, rdx
    rbx = v6273;

    // 0x1809caa5b: add rcx, r15
    rcx = v6250;

    // 0x1809caa66: sub r14, r15
    r14 = v6315;

    // 0x1809caa73: sbb r15, rax
    r15 = v6327;

    // 0x1809caa95: mov rax, r8
    rax = v6252;

    // 0x1809caa9b: add rdx, rdi
    rdx = v6350;

    // 0x1809caaa2: add r11, rdx
    r11 = v6363;

    // 0x1809caaa5: add r14, rax
    r14 = v6358;

    // 0x1809caaab: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6198;

    // 0x1809caab7: add rcx, r14
    rcx = v6405;

    // 0x1809caabd: sub rax, r14
    rax = v6358;

    // 0x1809caac0: sbb r11, r15
    r11 = v6375;

    // 0x1809caac3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6114;

    // 0x1809caacf: add rax, rcx
    rax = v6409;

    // 0x1809caae3: mov r11, r10
    r11 = v6163;

    // 0x1809caaf0: add rcx, qword ptr [rbp - 0x10]
    rcx = t78;

    // 0x1809caaf4: mov r10, qword ptr [rbp - 0x50]
    r10 = v4839;

    // 0x1809caaf8: imul rcx, r10
    rcx = t79;

    // 0x1809cab06: sub rax, rcx
    rax = t80;

    // 0x1809cab09: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5090;

    // 0x1809cab0d: imul rax, rbx
    rax = v6509;

    // 0x1809cab11: add rax, rcx
    rax = t81;

    // 0x1809cab14: sub r12, rax
    r12 = t82;

    // 0x1809cab21: add rcx, r12
    rcx = t83;

    // 0x1809cab24: mov r14, qword ptr [rbp - 0x40]
    r14 = v5261;

    // 0x1809cab36: sub rdx, rax
    rdx = t84;

    // 0x1809cab39: sub rdx, rcx
    rdx = v6557;

    // 0x1809cab3c: mov r15, qword ptr [rbp - 0x38]
    r15 = v5446;

    // 0x1809cab40: imul rdx, r15
    rdx = v6565;

    // 0x1809cab44: sub r9, rax
    r9 = t85;

    // 0x1809cab47: sub r9, rcx
    r9 = v6579;

    // 0x1809cab4a: sub r9, rdx
    r9 = t86;

    // 0x1809cab57: add rdi, r9
    rdi = t87;

    // 0x1809cab5a: mov r9, qword ptr [rbp - 0x58]
    r9 = v5565;

    // 0x1809cab62: sub rsi, rax
    rsi = t88;

    // 0x1809cab65: sub rsi, rcx
    rsi = v6619;

    // 0x1809cab68: sub rsi, rdx
    rsi = t89;

    // 0x1809cab6b: sub rsi, rdi
    rsi = v6635;

    // 0x1809cab78: add r8, rsi
    r8 = t90;

    // 0x1809cab7b: add rax, qword ptr [rbp - 0x28]
    rax = t91;

    // 0x1809cab7f: add rax, rcx
    rax = v6661;

    // 0x1809cab82: add rax, rdx
    rax = t92;

    // 0x1809cab85: add rax, rdi
    rax = v6677;

    // 0x1809cab92: add rcx, rax
    rcx = t93;

    // 0x1809cab95: mov r12, qword ptr [rbp - 0x88]
    r12 = v3665;

    // 0x1809caba0: add rcx, r8
    rcx = v6695;

    // 0x1809cabb4: imul rax, r10
    rax = t94;

    // 0x1809cabc2: imul rdx, r10
    rdx = t95;

    // 0x1809cabd0: add rcx, rdx
    rcx = t96;

    // 0x1809cabd3: imul rcx, rbx
    rcx = v6742;

    // 0x1809cabd7: sub rdx, rcx
    rdx = t97;

    // 0x1809cabe4: add rsi, rdx
    rsi = t98;

    // 0x1809cabeb: mov r8, r9
    r8 = v6613;

    // 0x1809cabee: or r8, r15
    r8 = v6573;

    // 0x1809cabf1: sub rdx, rsi
    rdx = v6754;

    // 0x1809cabfe: add rdi, rdx
    rdi = t99;

    // 0x1809cac01: imul rdi, r8
    rdi = v6795;

    // 0x1809cac05: sub rdx, rdi
    rdx = t100;

    // 0x1809cac12: add r8, rdx
    r8 = t101;

    // 0x1809cac15: imul r8, qword ptr [rbp - 0x98]
    r8 = v6817;

    // 0x1809cac1d: sub rdx, r8
    rdx = t102;

    // 0x1809cac2a: add r9, rdx
    r9 = t103;

    // 0x1809cac31: add rax, qword ptr [rbp - 0x158]
    rax = t104;

    // 0x1809cac38: add rax, rcx
    rax = t105;

    // 0x1809cac3b: add rax, rsi
    rax = v6859;

    // 0x1809cac3e: add rax, rdi
    rax = t106;

    // 0x1809cac41: add rax, r8
    rax = t107;

    // 0x1809cac44: add rax, r9
    rax = v6883;

    // 0x1809cac51: add rcx, rax
    rcx = t108;

    // 0x1809cac54: add rcx, qword ptr [rbp - 0x60]
    rcx = t109;

    // 0x1809cac58: mov r12, r11
    r12 = v6489;

    // 0x1809cac62: pop rbp
    rbp = v2057;

    // 0x1803cf3f3: mov rsp, r12
    rsp = v6917;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5790;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5823;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5858;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5924;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5957;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5976;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6015;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6058;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180011a82: mov r14, rcx
    r14 = v6959;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v4924;

    // 0x180011aa1: movabs r11, 0xcd4419f4915f21d5
    r11 = 0xcd4419f4915f21d5;

    // 0x180011ab5: mov r10, r9
    r10 = v6973;

    // 0x180011ab8: imul r10, rsi
    r10 = t110;

    // 0x180011abc: mov r12, r10
    r12 = v7141;

    // 0x180011abf: shr r12, 0x20
    r12 = t111;

    // 0x180011ac3: mov rcx, r10
    rcx = v7141;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t112;

    // 0x180011aca: shr r12, cl
    r12 = t113;

    // 0x180011ad7: xor r12, r10
    r12 = t114;

    // 0x180011ada: imul r12, rsi
    r12 = t115;

    // 0x180011ae3: xor r12, r9
    r12 = t116;

    // 0x180011aea: or r14, rdx
    r14 = t117;

    // 0x180011aed: mov r13, qword ptr [r8 + 0x10]
    r13 = 0x0;

    // 0x180011af1: mov rbp, qword ptr [r8 + 0x18]
    rbp = 0x0;

    // 0x180011af5: mov rcx, rbp
    rcx = v7217;

    // 0x180011af8: sub rcx, r13
    rcx = v7219;

    // 0x180011afb: lea rdx, [rbx + r13]
    rdx = v7129;

    // 0x180011b12: imul rdi, r12
    rdi = t118;

    // 0x180011b16: xor rdi, r11
    rdi = t119;

    // 0x180011b19: or rdx, rdi
    rdx = t120;

    // 0x180011b26: imul rcx, r12
    rcx = t121;

    // 0x180011b34: xor rsi, rcx
    rsi = t122;

    // 0x180011b37: imul r15, r12
    r15 = t123;

    // 0x180011b3b: xor r15, rax
    r15 = t124;

    // 0x180011b43: mov rax, rbp
    rax = v7217;

    // 0x180011b46: mov ecx, r15d
    rcx = t125;

    // 0x180011b4c: mov rcx, rsi
    rcx = v7288;

    // 0x180011b4f: sub rcx, rax
    rcx = v7327;

    // 0x180011b57: add rax, rbp
    rax = v7217;

    // 0x180011b5d: cmova rax, rdx
    rax = t126;

    // 0x180011b61: mov rsi, rax
    rsi = v7362;

    // 0x180011b64: lea rdx, [rsi + r15]
    rdx = t127;

    // 0x180011b68: mov ecx, r15d
    rcx = t128;

    // 0x180011b6b: shl rdx, cl
    rdx = t129;

    // 0x180011b78: imul rax, r12
    rax = t130;

    // 0x180011b86: xor rcx, qword ptr [rsp + 0x40]
    rcx = t131;

    // 0x180011b8b: xor rcx, rax
    rcx = t132;

    // 0x180011b98: imul rax, r12
    rax = t133;

    // 0x180011ba3: sub r8, rax
    r8 = t134;

    // 0x180011ba6: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c6ff6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f00d91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f00da2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809c9e80: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809c9e93: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1809c9eb1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1bcfe3b67061a067;

    // 0x1809c9eb4: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1809c9ec4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1bcfe3b67061a068;

    // 0x1809c9ee4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x1809c9eff: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x1809c9f08: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xe6;

    // 0x1809c9f15: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ec08a5ebba13e6f;

    // 0x1809c9fcc: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x1809c9feb: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1809ca000: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3213;

    // 0x1809ca014: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3228;

    // 0x1809ca018: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1809ca077: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2896;

    // 0x1809ca090: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc669d6c2ad53b5;

    // 0x1809ca097: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3398;

    // 0x1809ca0a8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3252;

    // 0x1809ca0d1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3350;

    // 0x1809ca0df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8626e631e7c18944;

    // 0x1809ca0e5: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1809ca127: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe4a4f28bba9b9e9f;

    // 0x1809ca12d: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1809ca142: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3614;

    // 0x1809ca159: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x80;
    *(uint8_t*)0x7fff001fecea = 0x30;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v3637;

    // 0x1809ca168: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3665;

    // 0x1809ca17d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3685;

    // 0x1809ca189: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t219;
    *(uint8_t*)0x7fff001fecfe = t220;
    *(uint8_t*)0x7fff001fecfd = t221;
    *(uint8_t*)0x7fff001fecfc = t222;
    *(uint8_t*)0x7fff001fecfb = t223;
    *(uint8_t*)0x7fff001fecfa = t224;
    *(uint8_t*)0x7fff001fecf9 = t225;
    *(uint64_t*)0x7fff001fecf8 = v3706;

    // 0x1809ca19b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t226;
    *(uint8_t*)0x7fff001fece6 = t227;
    *(uint8_t*)0x7fff001fece5 = t228;
    *(uint8_t*)0x7fff001fece4 = t229;
    *(uint8_t*)0x7fff001fece3 = t230;
    *(uint8_t*)0x7fff001fece2 = t231;
    *(uint8_t*)0x7fff001fece1 = t232;
    *(uint64_t*)0x7fff001fece0 = v3727;

    // 0x1809ca1a6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3745;

    // 0x1809ca1cc: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3803;

    // 0x1809ca1ee: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3829;

    // 0x1809ca2b7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4017;

    // 0x1809ca2c2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
    *(uint64_t*)0x7fff001fee20 = v4043;

    // 0x1809ca376: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t240;
    *(uint8_t*)0x7fff001fedc6 = t241;
    *(uint8_t*)0x7fff001fedc5 = t242;
    *(uint8_t*)0x7fff001fedc4 = t243;
    *(uint8_t*)0x7fff001fedc3 = t244;
    *(uint8_t*)0x7fff001fedc2 = t245;
    *(uint8_t*)0x7fff001fedc1 = t246;
    *(uint64_t*)0x7fff001fedc0 = v4245;

    // 0x1809ca387: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v4266;

    // 0x1809ca393: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4283;

    // 0x1809ca3a7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0x92;
    *(uint8_t*)0x7fff001fed7d = 0x9b;
    *(uint8_t*)0x7fff001fed7c = 0xb6;
    *(uint8_t*)0x7fff001fed7b = 0xe5;
    *(uint8_t*)0x7fff001fed7a = 0x91;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v4300;

    // 0x1809ca3bf: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf1;
    *(uint64_t*)0x7fff001fed50 = v4328;

    // 0x1809ca3e8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xd0;
    *(uint8_t*)0x7fff001fed26 = 0x2;
    *(uint8_t*)0x7fff001fed25 = 0xb2;
    *(uint8_t*)0x7fff001fed24 = 0xcb;
    *(uint8_t*)0x7fff001fed23 = 0xc9;
    *(uint8_t*)0x7fff001fed22 = 0xe0;
    *(uint8_t*)0x7fff001fed21 = 0xfe;
    *(uint64_t*)0x7fff001fed20 = v4369;

    // 0x1809ca3fc: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4389;

    // 0x1809ca407: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4408;

    // 0x1809ca41b: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xe1;
    *(uint8_t*)0x7fff001fed16 = 0x60;
    *(uint8_t*)0x7fff001fed15 = 0xd1;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0xeb;
    *(uint8_t*)0x7fff001fed12 = 0x6a;
    *(uint8_t*)0x7fff001fed11 = 0x3;
    *(uint64_t*)0x7fff001fed10 = v4427;

    // 0x1809ca432: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4447;

    // 0x1809ca44a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4485;

    // 0x1809ca455: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
    *(uint64_t*)0x7fff001fee20 = v4502;

    // 0x1809ca46f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xca;
    *(uint8_t*)0x7fff001fee0e = 0xd7;
    *(uint8_t*)0x7fff001fee0d = 0x77;
    *(uint8_t*)0x7fff001fee0c = 0x68;
    *(uint8_t*)0x7fff001fee0b = 0x3a;
    *(uint8_t*)0x7fff001fee0a = 0x9d;
    *(uint8_t*)0x7fff001fee09 = 0x20;
    *(uint64_t*)0x7fff001fee08 = v4544;

    // 0x1809ca478: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t254;
    *(uint8_t*)0x7fff001fed86 = t255;
    *(uint8_t*)0x7fff001fed85 = t256;
    *(uint8_t*)0x7fff001fed84 = t257;
    *(uint8_t*)0x7fff001fed83 = t258;
    *(uint8_t*)0x7fff001fed82 = t259;
    *(uint8_t*)0x7fff001fed81 = t260;
    *(uint64_t*)0x7fff001fed80 = v4557;

    // 0x1809ca487: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t261;
    *(uint8_t*)0x7fff001fed76 = t262;
    *(uint8_t*)0x7fff001fed75 = t263;
    *(uint8_t*)0x7fff001fed74 = t264;
    *(uint8_t*)0x7fff001fed73 = t265;
    *(uint8_t*)0x7fff001fed72 = t266;
    *(uint8_t*)0x7fff001fed71 = t267;
    *(uint64_t*)0x7fff001fed70 = v4570;

    // 0x1809ca496: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t268;
    *(uint8_t*)0x7fff001fed5e = t269;
    *(uint8_t*)0x7fff001fed5d = t270;
    *(uint8_t*)0x7fff001fed5c = t271;
    *(uint8_t*)0x7fff001fed5b = t272;
    *(uint8_t*)0x7fff001fed5a = t273;
    *(uint8_t*)0x7fff001fed59 = t274;
    *(uint64_t*)0x7fff001fed58 = v4583;

    // 0x1809ca4a5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t275;
    *(uint8_t*)0x7fff001fed66 = t276;
    *(uint8_t*)0x7fff001fed65 = t277;
    *(uint8_t*)0x7fff001fed64 = t278;
    *(uint8_t*)0x7fff001fed63 = t279;
    *(uint8_t*)0x7fff001fed62 = t280;
    *(uint8_t*)0x7fff001fed61 = t281;
    *(uint64_t*)0x7fff001fed60 = v4596;

    // 0x1809ca4b4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t282;
    *(uint8_t*)0x7fff001fed3e = t283;
    *(uint8_t*)0x7fff001fed3d = t284;
    *(uint8_t*)0x7fff001fed3c = t285;
    *(uint8_t*)0x7fff001fed3b = t286;
    *(uint8_t*)0x7fff001fed3a = t287;
    *(uint8_t*)0x7fff001fed39 = t288;
    *(uint64_t*)0x7fff001fed38 = v4609;

    // 0x1809ca4c3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t289;
    *(uint8_t*)0x7fff001fed36 = t290;
    *(uint8_t*)0x7fff001fed35 = t291;
    *(uint8_t*)0x7fff001fed34 = t292;
    *(uint8_t*)0x7fff001fed33 = t293;
    *(uint8_t*)0x7fff001fed32 = t294;
    *(uint8_t*)0x7fff001fed31 = t295;
    *(uint64_t*)0x7fff001fed30 = v4622;

    // 0x1809ca4d2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4635;

    // 0x1809ca4e1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4648;

    // 0x1809ca4f0: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4661;

    // 0x1809ca4ff: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4674;

    // 0x1809ca523: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x1809ca528: movdqu xmmword ptr [r10 + rdx], xmm1
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x1809ca52e: mov qword ptr [r15 + rdx], r11
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v4389;

    // 0x1809ca55e: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v4455;

    // 0x1809ca562: mov word ptr [rsi + r15], ax
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint16_t*)0x7fff001ff110 = 0x0;

    // 0x1809ca57b: cmp r10, rax
    *(bytes<0>*)<sym> = t296;

    // 0x1809ca586: and eax, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x1809ca588: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v4839;

    // 0x1809ca59f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x75630e0c41972878;

    // 0x1809ca5d9: mov qword ptr [r8 + r15], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4924;

    // 0x1809ca668: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5090;

    // 0x1809ca6c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6f42f0ac9801fdb5;

    // 0x1809ca6f8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5261;

    // 0x1809ca730: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ec08a5ebba13e70;

    // 0x1809ca76d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xb8;
    *(uint8_t*)0x7fff001fed8e = 0xfa;
    *(uint8_t*)0x7fff001fed8d = 0xe2;
    *(uint8_t*)0x7fff001fed8c = 0x96;
    *(uint8_t*)0x7fff001fed8b = 0x70;
    *(uint8_t*)0x7fff001fed8a = 0xf5;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v5088;

    // 0x1809ca787: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x1809ca7e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5565;

    // 0x1809ca846: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t305;
    *(uint8_t*)0x7fff001fedd6 = t306;
    *(uint8_t*)0x7fff001fedd5 = t307;
    *(uint8_t*)0x7fff001fedd4 = t308;
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint64_t*)0x7fff001fedd0 = v5687;

    // 0x1809ca850: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t305;
    *(uint8_t*)0x7fff001fee46 = t306;
    *(uint8_t*)0x7fff001fee45 = t307;
    *(uint8_t*)0x7fff001fee44 = t308;
    *(uint8_t*)0x7fff001fee43 = t309;
    *(uint8_t*)0x7fff001fee42 = t310;
    *(uint8_t*)0x7fff001fee41 = t311;
    *(uint64_t*)0x7fff001fee40 = v5687;

    // 0x1809ca894: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf1;
    *(uint64_t*)0x7fff001fee78 = v5790;

    // 0x1809ca8a9: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5823;

    // 0x1809ca8c5: mov qword ptr [r15 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t312;
    *(uint8_t*)0x7fff001feec6 = t313;
    *(uint8_t*)0x7fff001feec5 = t314;
    *(uint8_t*)0x7fff001feec4 = t315;
    *(uint8_t*)0x7fff001feec3 = t316;
    *(uint8_t*)0x7fff001feec2 = t317;
    *(uint8_t*)0x7fff001feec1 = t318;
    *(uint64_t*)0x7fff001feec0 = v5858;

    // 0x1809ca8f0: mov qword ptr [r15 + 0xc0], r11
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5893;

    // 0x1809ca90f: mov qword ptr [r15 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
    *(uint64_t*)0x7fff001fef08 = v5924;

    // 0x1809ca924: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf1;
    *(uint64_t*)0x7fff001fef30 = v5957;

    // 0x1809ca92f: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5976;

    // 0x1809ca95f: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6015;

    // 0x1809ca9c6: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6114;

    // 0x1809ca9de: mov qword ptr [r13 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v6058;

    // 0x1809ca9e5: mov qword ptr [r13 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6155;

    // 0x1809ca9fc: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6198;

    // 0x1809caa76: mov qword ptr [r13 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6147;

    // 0x1809caad5: mov qword ptr [r10 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6451;

    // 0x1809caadc: mov qword ptr [r10 + 0x188], r11
    *(uint64_t*)0x7fff001fefc8 = v6459;

    // 0x1809caba3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t326;
    *(uint8_t*)0x7fff001fefde = t327;
    *(uint8_t*)0x7fff001fefdd = t328;
    *(uint8_t*)0x7fff001fefdc = t329;
    *(uint8_t*)0x7fff001fefdb = t330;
    *(uint8_t*)0x7fff001fefda = t331;
    *(uint8_t*)0x7fff001fefd9 = t332;
    *(uint64_t*)0x7fff001fefd8 = v6709;

    // 0x1803cf3f6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf3fb;

    // 0x1803cf403: call 0x180011a72
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf408;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t333;
    *(uint8_t*)0x7fff001feff6 = t334;
    *(uint8_t*)0x7fff001feff5 = t335;
    *(uint8_t*)0x7fff001feff4 = t336;
    *(uint8_t*)0x7fff001feff3 = t337;
    *(uint8_t*)0x7fff001feff2 = t338;
    *(uint8_t*)0x7fff001feff1 = t339;
    *(uint64_t*)0x7fff001feff0 = v6967;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t340;
    *(uint8_t*)0x7fff001fefee = t341;
    *(uint8_t*)0x7fff001fefed = t342;
    *(uint8_t*)0x7fff001fefec = t343;
    *(uint8_t*)0x7fff001fefeb = t344;
    *(uint8_t*)0x7fff001fefea = t345;
    *(uint8_t*)0x7fff001fefe9 = t346;
    *(uint64_t*)0x7fff001fefe8 = v6971;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v6991;

    // 0x180011a78: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6981;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6987;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t347;
    *(uint8_t*)0x7fff001fefce = t348;
    *(uint8_t*)0x7fff001fefcd = t349;
    *(uint8_t*)0x7fff001fefcc = t350;
    *(uint8_t*)0x7fff001fefcb = t351;
    *(uint8_t*)0x7fff001fefca = t352;
    *(uint8_t*)0x7fff001fefc9 = t353;
    *(uint64_t*)0x7fff001fefc8 = v6945;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t354;
    *(uint8_t*)0x7fff001fefc6 = t355;
    *(uint8_t*)0x7fff001fefc5 = t356;
    *(uint8_t*)0x7fff001fefc4 = t357;
    *(uint8_t*)0x7fff001fefc3 = t358;
    *(uint8_t*)0x7fff001fefc2 = t359;
    *(uint8_t*)0x7fff001fefc1 = t360;
    *(uint64_t*)0x7fff001fefc0 = v7001;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf1;
    *(uint64_t*)0x7fff001fefb8 = v6979;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v6973;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v7129;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf1;
    *(uint64_t*)0x7fff001fefa0 = v6951;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7229;

    // 0x180011b3e: cmp rdx, rsi
    *(bytes<0>*)<sym> = t368;

    // 0x180011b46: mov ecx, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x180011b52: cmp rbp, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x180011b5a: cmp rdx, rax
    *(bytes<0>*)<sym> = v7273;

    // 0x180011b68: mov ecx, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x180011ba6: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1;
    *(uint8_t*)0x7fff001fef69 = 0x1b;
    *(uint64_t*)0x7fff001fef68 = 0x180011ba9;

    // 0x8e625104a15435fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x8e625104a15435fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x8e625104a15435ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x8e625104a1543601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x8e625104a1543603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x8e625104a1543605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x8e625104a1543607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x8e625104a1543609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x8e625104a154360b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x8e625104a154360d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x8e625104a154360f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x8e625104a1543611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x8e625104a1543613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x8e625104a1543615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x8e625104a1543617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x8e625104a1543619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x8e625104a154361b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x8e625104a154361d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x8e625104a154361f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x8e625104a1543621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x8e625104a1543623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x8e625104a1543625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x8e625104a1543627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x8e625104a1543629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x8e625104a154362b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x8e625104a154362d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x8e625104a154362f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x8e625104a1543631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x8e625104a1543633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x8e625104a1543635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x8e625104a1543637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x8e625104a1543639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x8e625104a154363b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x8e625104a154363d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x8e625104a154363f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x8e625104a1543641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x8e625104a1543643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x8e625104a1543645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x8e625104a1543647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x8e625104a1543649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x8e625104a154364b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x8e625104a154364d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x8e625104a154364f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;
```
