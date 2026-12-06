# Devirtualized pseudocode — chain bdll_1803bd9d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd9d6` |
| seed | `0x1caa409522990df6` |
| insns_emulated | `4000` |
| expected_insns | `1251` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7774cd684d69ee93` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1229 |
| raw mem_writes | 6524 |
| stmts after lifting | 7753 |
| constant-only writes before fold | 6870 |
| constant-only writes after fold  | 6870 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6208 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x2428c8e3b77e3b3b
   rcx = 0xe987a828c9267166
   rdx = 0x90b9d06ad0d708fd
   r12 = 0x5ca56c09679fb7a5
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x7774cd684d69ee95
```

## CSE common sub-expressions

```
    t1 = (v3031 + v3248)
    t2 = (v3286 - v2950)
    t3 = (v3415 - v2950)
    t4 = (v3428 + v3408)
    t5 = (v3436 - v3444)
    t6 = (v3456 + v3448)
    t7 = (v3444 + v2950)
    t8 = (v3674 - v3676)
    t9 = (v3686 + v3678)
   t10 = (v3688 - v3667)
   t11 = (v3678 + v3836)
   t12 = (v3838 - v3667)
   t13 = (v3846 - v3832)
   t14 = (v3667 + v3676)
   t15 = (v3862 + v3832)
   t16 = (v4263 & v4261)
   t17 = (0x10 + v3029)
   t18 = (v4272 & v4261)
   t19 = (v3029 >> 0x2a)
   t20 = zext<?>(v4296)
   t21 = (v4297 << 0x2a)
   t22 = (v4305 | v4274)
   t23 = (v4537 - v4312)
   t24 = (v4655 + v4312)
   t25 = (v4663 + v4671)
   t26 = (v4675 - v4244)
   t27 = (v6315 ^ v6311)
   t28 = (v6317 * v6311)
   t29 = (v6328 >> 0x3c)
   t30 = (v6337 >> 0x20)
   t31 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
   t32 = (v6355 ^ v6353)
   t33 = (v6357 * v6353)
   t34 = (v6368 >> 0x3c)
   t35 = (v6377 >> 0x20)
   t36 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
   t37 = (v6346 ^ v6324)
   t38 = (v6393 * v6311)
   t39 = (v6386 ^ v6364)
   t40 = (v6404 * v6353)
   t41 = (v6400 ^ v6411)
   t42 = (v6422 ^ v6415)
   t43 = (v6433 ^ v6431)
   t44 = (v6435 * v6431)
   t45 = (v6446 >> 0x3c)
   t46 = (v6455 >> 0x20)
   t47 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
   t48 = (v6464 ^ v6442)
   t49 = (v6471 * v6431)
   t50 = (v6478 ^ v6411)
   t51 = (v6489 ^ v6482)
   t52 = (v6500 ^ v6498)
   t53 = (v6502 * v6498)
   t54 = (v6513 >> 0x3c)
   t55 = (v6522 >> 0x20)
   t56 = (v6524 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
   t57 = (v6491 | v6424)
   t58 = (v6531 ^ v6509)
   t59 = (v6545 * v6498)
   t60 = (v6552 ^ v6411)
   t61 = (v6563 ^ v6556)
   t62 = (v6565 | v6538)
   t63 = concat(0x0, ((v6674 == 1) ? 0x1 : 0x0))
   t64 = (v6699 ^ v6697)
   t65 = (v6701 * v6697)
   t66 = (v6712 >> 0x3c)
   t67 = (v6721 >> 0x20)
   t68 = (v6723 >> (zext<64>(extract<7:0>(v6714)) & 0x3f))
   t69 = (v6730 ^ v6708)
   t70 = (v6744 * v6697)
   t71 = (v6751 ^ v6411)
   t72 = (v6123 + v6755)
   t73 = (v6807 + v6799)
   t74 = (v7048 + v2846)
   t75 = (v7050 - v7062)
   t76 = (v7081 - v7062)
   t77 = (v7083 - v7077)
   t78 = (v7103 + v7077)
   t79 = (v7119 + v7111)
   t80 = (v7137 ^ v7135)
   t81 = (v7139 * v7135)
   t82 = (v7150 >> 0x3c)
   t83 = (v7159 >> 0x20)
   t84 = (v7161 >> (zext<64>(extract<7:0>(v7152)) & 0x3f))
   t85 = (v7168 ^ v7146)
   t86 = (v7194 * v7135)
   t87 = (v7207 ^ v7205)
   t88 = (v7211 * v7205)
   t89 = (v7222 >> 0x3c)
   t90 = (v7231 >> 0x20)
   t91 = (v7233 >> (zext<64>(extract<7:0>(v7224)) & 0x3f))
   t92 = (v7240 ^ v7218)
   t93 = (v7247 * v7205)
   t94 = (v7254 ^ v7201)
   t95 = (v7265 ^ v7258)
   t96 = (v7276 ^ v7274)
   t97 = (v7278 * v7274)
   t98 = (v7289 >> 0x3c)
   t99 = (v7298 >> 0x20)
  t100 = (v7300 >> (zext<64>(extract<7:0>(v7291)) & 0x3f))
  t101 = (v7307 ^ v7285)
  t102 = (v7314 * v7274)
  t103 = (v7321 ^ v7201)
  t104 = (v7332 ^ v7325)
  t105 = (v7343 ^ v7341)
  t106 = (v7345 * v7341)
  t107 = (v7356 >> 0x3c)
  t108 = (v7352 >> 0x20)
  t109 = (v7367 >> (zext<64>(extract<7:0>(v7360)) & 0x3f))
  t110 = (v7334 | v7267)
  t111 = (v7374 ^ v7358)
  t112 = (v7388 * v7341)
  t113 = (v7395 ^ v7201)
  t114 = (v7406 ^ v7399)
  t115 = (v7408 | v7381)
  t116 = concat(0x0, ((v7443 == 0) ? 0x1 : 0x0))
  t117 = zext<?>(v7449)
  t118 = (v7491 * v7419)
  t119 = (v7101 - v7497)
  t120 = (v7483 + v7505)
  t121 = -(v7497)
  t122 = (v7529 - v7521)
  t123 = (v7555 - v7521)
  t124 = (v7583 - v7497)
  t125 = (v7585 - v7521)
  t126 = (v7521 + v7497)
  t127 = (v7716 - v7709)
  t128 = (v7718 + v7726)
  t129 = (v7736 + v7709)
  t130 = (v7750 - v7740)
  t131 = (v7765 + v7757)
  t132 = (v7783 - v7740)
  t133 = (v7806 + v7798)
  t134 = (v7840 - v7740)
  t135 = (v7866 + v7726)
  t136 = (v7906 + v7898)
  t137 = (v8601 - v8266)
  t138 = (v8603 - v8597)
  t139 = (v8853 | v7450)
  t140 = (v8867 * v7419)
  t141 = (v8969 + v6755)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2247)
  t199 = extract<55:48>(v2247)
  t200 = extract<47:40>(v2247)
  t201 = extract<39:32>(v2247)
  t202 = extract<31:24>(v2247)
  t203 = extract<23:16>(v2247)
  t204 = extract<15:8>(v2247)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2805)
  t227 = extract<55:48>(v2805)
  t228 = extract<47:40>(v2805)
  t229 = extract<39:32>(v2805)
  t230 = extract<31:24>(v2805)
  t231 = extract<23:16>(v2805)
  t232 = extract<15:8>(v2805)
  t233 = extract<63:56>(v2820)
  t234 = extract<55:48>(v2820)
  t235 = extract<47:40>(v2820)
  t236 = extract<39:32>(v2820)
  t237 = extract<31:24>(v2820)
  t238 = extract<23:16>(v2820)
  t239 = extract<15:8>(v2820)
  t240 = extract<63:56>(v2833)
  t241 = extract<55:48>(v2833)
  t242 = extract<47:40>(v2833)
  t243 = extract<39:32>(v2833)
  t244 = extract<31:24>(v2833)
  t245 = extract<23:16>(v2833)
  t246 = extract<15:8>(v2833)
  t247 = extract<63:56>(v2846)
  t248 = extract<55:48>(v2846)
  t249 = extract<47:40>(v2846)
  t250 = extract<39:32>(v2846)
  t251 = extract<31:24>(v2846)
  t252 = extract<23:16>(v2846)
  t253 = extract<15:8>(v2846)
  t254 = extract<63:56>(v2977)
  t255 = extract<55:48>(v2977)
  t256 = extract<47:40>(v2977)
  t257 = extract<39:32>(v2977)
  t258 = extract<31:24>(v2977)
  t259 = extract<23:16>(v2977)
  t260 = extract<15:8>(v2977)
  t261 = extract<63:56>(v3003)
  t262 = extract<55:48>(v3003)
  t263 = extract<47:40>(v3003)
  t264 = extract<39:32>(v3003)
  t265 = extract<31:24>(v3003)
  t266 = extract<23:16>(v3003)
  t267 = extract<15:8>(v3003)
  t268 = extract<63:56>(v3267)
  t269 = extract<55:48>(v3267)
  t270 = extract<47:40>(v3267)
  t271 = extract<39:32>(v3267)
  t272 = extract<31:24>(v3267)
  t273 = extract<23:16>(v3267)
  t274 = extract<15:8>(v3267)
  t275 = extract<63:56>(v2950)
  t276 = extract<55:48>(v2950)
  t277 = extract<47:40>(v2950)
  t278 = extract<39:32>(v2950)
  t279 = extract<31:24>(v2950)
  t280 = extract<23:16>(v2950)
  t281 = extract<15:8>(v2950)
  t282 = (v4274 - v4265)
  t283 = (extract<31:0>(v4281) + zext<?>(v4290))
  t284 = extract<63:56>(v6755)
  t285 = extract<55:48>(v6755)
  t286 = extract<47:40>(v6755)
  t287 = extract<39:32>(v6755)
  t288 = extract<31:24>(v6755)
  t289 = extract<23:16>(v6755)
  t290 = extract<15:8>(v6755)
  t291 = extract<63:56>(v7175)
  t292 = extract<55:48>(v7175)
  t293 = extract<47:40>(v7175)
  t294 = extract<39:32>(v7175)
  t295 = extract<31:24>(v7175)
  t296 = extract<23:16>(v7175)
  t297 = extract<15:8>(v7175)
  t298 = extract<63:56>(v7419)
  t299 = extract<55:48>(v7419)
  t300 = extract<47:40>(v7419)
  t301 = extract<39:32>(v7419)
  t302 = extract<31:24>(v7419)
  t303 = extract<23:16>(v7419)
  t304 = extract<15:8>(v7419)
  t305 = (extract<31:0>(v7447) & 0x1)
  t306 = extract<63:56>(v7450)
  t307 = extract<55:48>(v7450)
  t308 = extract<47:40>(v7450)
  t309 = extract<39:32>(v7450)
  t310 = extract<31:24>(v7449)
  t311 = extract<23:16>(v7449)
  t312 = extract<15:8>(v7449)
  t313 = extract<63:56>(v8752)
  t314 = extract<55:48>(v8752)
  t315 = extract<47:40>(v8752)
  t316 = extract<39:32>(v8752)
  t317 = extract<31:24>(v8752)
  t318 = extract<23:16>(v8752)
  t319 = extract<15:8>(v8752)
  t320 = extract<63:56>(v7697)
  t321 = extract<55:48>(v7697)
  t322 = extract<47:40>(v7697)
  t323 = extract<39:32>(v7697)
  t324 = extract<31:24>(v7697)
  t325 = extract<23:16>(v7697)
  t326 = extract<15:8>(v7697)
  t327 = extract<63:56>(v7920)
  t328 = extract<55:48>(v7920)
  t329 = extract<47:40>(v7920)
  t330 = extract<39:32>(v7920)
  t331 = extract<31:24>(v7920)
  t332 = extract<23:16>(v7920)
  t333 = extract<15:8>(v7920)
  t334 = extract<63:56>(v8878)
  t335 = extract<55:48>(v8878)
  t336 = extract<47:40>(v8878)
  t337 = extract<39:32>(v8878)
  t338 = extract<31:24>(v8878)
  t339 = extract<23:16>(v8878)
  t340 = extract<15:8>(v8878)
  t341 = extract<63:56>(v8977)
  t342 = extract<55:48>(v8977)
  t343 = extract<47:40>(v8977)
  t344 = extract<39:32>(v8977)
  t345 = extract<31:24>(v8977)
  t346 = extract<23:16>(v8977)
  t347 = extract<15:8>(v8977)
  t348 = extract<63:56>(v9202)
  t349 = extract<55:48>(v9202)
  t350 = extract<47:40>(v9202)
  t351 = extract<39:32>(v9202)
  t352 = extract<31:24>(v9202)
  t353 = extract<23:16>(v9202)
  t354 = extract<15:8>(v9202)
  t355 = extract<63:56>(v9206)
  t356 = extract<55:48>(v9206)
  t357 = extract<47:40>(v9206)
  t358 = extract<39:32>(v9206)
  t359 = extract<31:24>(v9206)
  t360 = extract<23:16>(v9206)
  t361 = extract<15:8>(v9206)
  t362 = extract<63:56>(v9222)
  t363 = extract<55:48>(v9222)
  t364 = extract<47:40>(v9222)
  t365 = extract<39:32>(v9222)
  t366 = extract<31:24>(v9222)
  t367 = extract<23:16>(v9222)
  t368 = extract<15:8>(v9222)
  t369 = extract<63:56>(v9214)
  t370 = extract<55:48>(v9214)
  t371 = extract<47:40>(v9214)
  t372 = extract<39:32>(v9214)
  t373 = extract<31:24>(v9214)
  t374 = extract<23:16>(v9214)
  t375 = extract<15:8>(v9214)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d83dc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807f5d74: mov rbp, rsp
    rbp = v2770;

    // 0x1807f5d7e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807f5d89: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807f5d92: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1807f5d97: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807f5da3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1807f5db2: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1807f5dbe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1807f5e0f: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1807f5e1b: add rsi, rax
    rsi = v2911;

    // 0x1807f5e1e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1807f5e2a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1807f5e48: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1807f5e57: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807f5e66: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1807f5e6e: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x1807f5e8b: mov r8, rax
    r8 = v3035;

    // 0x1807f5e8e: xor r8, rsi
    r8 = v3037;

    // 0x1807f5e95: mov rcx, r8
    rcx = v3048;

    // 0x1807f5e9c: mov rdi, r8
    rdi = v3048;

    // 0x1807f5eb7: mov r10, rax
    r10 = v3035;

    // 0x1807f5eba: xor r10, r8
    r10 = v3088;

    // 0x1807f5ec1: mov rcx, r10
    rcx = v3099;

    // 0x1807f5ec8: mov rsi, r10
    rsi = v3099;

    // 0x1807f5ee6: mov r10, rax
    r10 = v3035;

    // 0x1807f5ee9: xor r10, r8
    r10 = v3146;

    // 0x1807f5ef0: mov rcx, r10
    rcx = v3157;

    // 0x1807f5ef7: mov r11, r10
    r11 = v3157;

    // 0x1807f5f0e: mov r15, rcx
    r15 = v3188;

    // 0x1807f5f4a: add rbx, rdi
    rbx = t1;

    // 0x1807f5f58: sub rdi, r13
    rdi = t2;

    // 0x1807f5f5d: or rcx, r15
    rcx = v3195;

    // 0x1807f5f6d: xor rax, r8
    rax = v3312;

    // 0x1807f5f74: mov rcx, rax
    rcx = v3321;

    // 0x1807f5f7b: mov r10, rax
    r10 = v3321;

    // 0x1807f5fb4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2859;

    // 0x1807f5fbb: mov rsi, r14
    rsi = v2818;

    // 0x1807f5fc5: sub rsi, r13
    rsi = t3;

    // 0x1807f5fc8: add rsi, rcx
    rsi = t4;

    // 0x1807f5fcb: imul rdi, rax
    rdi = v3288;

    // 0x1807f5fcf: sub rsi, rdi
    rsi = t5;

    // 0x1807f5fdc: add rcx, rsi
    rcx = t6;

    // 0x1807f5fdf: add rdi, r13
    rdi = t7;

    // 0x1807f5ff5: mov r8, rdx
    r8 = v3478;

    // 0x1807f5ff8: xor r8, rdi
    r8 = v3480;

    // 0x1807f5fff: mov rcx, r8
    rcx = v3491;

    // 0x1807f6006: mov rsi, r8
    rsi = v3491;

    // 0x1807f601d: mov r11, rdx
    r11 = v3478;

    // 0x1807f6020: xor r11, r10
    r11 = v3527;

    // 0x1807f6027: mov rcx, r11
    rcx = v3538;

    // 0x1807f602e: mov r8, r11
    r8 = v3538;

    // 0x1807f6050: mov r10, rdx
    r10 = v3478;

    // 0x1807f6053: xor r10, rdi
    r10 = v3589;

    // 0x1807f605a: mov rcx, r10
    rcx = v3600;

    // 0x1807f6061: mov r11, r10
    r11 = v3600;

    // 0x1807f60a6: mov r13, qword ptr [rbp - 0x38]
    r13 = v2846;

    // 0x1807f60aa: sub r8, r13
    r8 = t8;

    // 0x1807f60b1: add r10, r8
    r10 = t9;

    // 0x1807f60b4: sub r10, rdi
    r10 = t10;

    // 0x1807f60b9: or r14, rcx
    r14 = v3631;

    // 0x1807f60d0: mov r14, rdx
    r14 = v3478;

    // 0x1807f60d3: xor r14, r11
    r14 = v3731;

    // 0x1807f60da: mov rcx, r14
    rcx = v3742;

    // 0x1807f60e1: mov r15, r14
    r15 = v3742;

    // 0x1807f6111: or rsi, rax
    rsi = v3818;

    // 0x1807f6114: imul r10, rsi
    r10 = v3696;

    // 0x1807f611f: add r8, rax
    r8 = t11;

    // 0x1807f6122: sub r8, rdi
    r8 = t12;

    // 0x1807f6125: sub r8, r10
    r8 = t13;

    // 0x1807f6128: add rdi, r13
    rdi = t14;

    // 0x1807f612b: add rdi, r10
    rdi = t15;

    // 0x1807f6133: add rdi, r8
    rdi = v3870;

    // 0x1807f614e: mov r8, rdi
    r8 = v3892;

    // 0x1807f6151: xor r8, rax
    r8 = v3894;

    // 0x1807f6158: mov rcx, r8
    rcx = v3905;

    // 0x1807f615f: mov r11, r8
    r11 = v3905;

    // 0x1807f6173: mov rbx, rdi
    rbx = v3892;

    // 0x1807f6176: xor rbx, r10
    rbx = v3934;

    // 0x1807f617d: mov rcx, rbx
    rcx = v3945;

    // 0x1807f6184: mov r14, rbx
    r14 = v3945;

    // 0x1807f61b6: mov r8, rdi
    r8 = v3892;

    // 0x1807f61b9: xor r8, rax
    r8 = v4012;

    // 0x1807f61c0: mov rcx, r8
    rcx = v4023;

    // 0x1807f61c7: mov r10, r8
    r10 = v4023;

    // 0x1807f61fa: mov r8, r13
    r8 = v4088;

    // 0x1807f6215: or rcx, rbx
    rcx = v4005;

    // 0x1807f622d: xor rdi, rbx
    rdi = v4148;

    // 0x1807f6234: mov rcx, rdi
    rcx = v4157;

    // 0x1807f623b: mov r15, rdi
    r15 = v4157;

    // 0x1807f6242: shr r15, cl
    r15 = v4172;

    // 0x1807f6275: imul rsi, rcx
    rsi = v4242;

    // 0x1807f6279: mov r8, rcx
    r8 = v4235;

    // 0x1807f628a: mov rcx, r9
    rcx = v3029;

    // 0x1807f628d: and rcx, r11
    rcx = t16;

    // 0x1807f6290: lea rdi, [r9 + 0x10]
    rdi = t17;

    // 0x1807f6294: and rdi, r11
    rdi = t18;

    // 0x1807f6297: shr r9, 0x2a
    r9 = t19;

    // 0x1807f629e: adc r9d, 0
    r9 = t20;

    // 0x1807f62a2: shl r9, 0x2a
    r9 = t21;

    // 0x1807f62a6: or r9, rdi
    r9 = t22;

    // 0x1807f62b3: mov rbx, rdx
    rbx = v3478;

    // 0x1807f62b6: xor rbx, rdi
    rbx = v4319;

    // 0x1807f62bd: mov rcx, rbx
    rcx = v4330;

    // 0x1807f62cb: mov r11, rbx
    r11 = v4330;

    // 0x1807f62e2: mov r15, rdx
    r15 = v3478;

    // 0x1807f62e5: xor r15, r14
    r15 = v4377;

    // 0x1807f62ec: mov rcx, r15
    rcx = v4388;

    // 0x1807f62f3: mov rbx, r15
    rbx = v4388;

    // 0x1807f6315: mov r14, rdx
    r14 = v3478;

    // 0x1807f631c: xor r14, rdi
    r14 = v4439;

    // 0x1807f6323: mov rcx, r14
    rcx = v4461;

    // 0x1807f632a: mov r15, r14
    r15 = v4461;

    // 0x1807f635c: mov rdi, r13
    rdi = v4088;

    // 0x1807f635f: mov r12, r13
    r12 = v4088;

    // 0x1807f6362: sub rdi, r9
    rdi = t23;

    // 0x1807f6367: or r14, rcx
    r14 = v4492;

    // 0x1807f6377: xor rdx, r14
    rdx = v4565;

    // 0x1807f637e: mov rcx, rdx
    rcx = v4574;

    // 0x1807f6385: mov r13, rdx
    r13 = v4574;

    // 0x1807f63b4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2964;

    // 0x1807f63bb: add r10, r9
    r10 = t24;

    // 0x1807f63be: imul rdi, rcx
    rdi = v4541;

    // 0x1807f63c2: add r10, rdi
    r10 = t25;

    // 0x1807f63c5: sub r10, rsi
    r10 = t26;

    // 0x1807f63ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v2898;

    // 0x1807f63d6: add rax, r10
    rax = v4699;

    // 0x1807f63f1: mov rdi, r13
    rdi = v4723;

    // 0x1807f63f4: xor rdi, rsi
    rdi = v4725;

    // 0x1807f63fb: mov rcx, rdi
    rcx = v4736;

    // 0x1807f6402: mov rax, rdi
    rax = v4736;

    // 0x1807f6416: mov r10, r13
    r10 = v4723;

    // 0x1807f6419: xor r10, r9
    r10 = v4765;

    // 0x1807f6420: mov rcx, r10
    rcx = v4776;

    // 0x1807f6427: mov rbx, r10
    rbx = v4776;

    // 0x1807f6459: mov r9, r13
    r9 = v4723;

    // 0x1807f645c: xor r9, rdi
    r9 = v4843;

    // 0x1807f6463: mov rcx, r9
    rcx = v4854;

    // 0x1807f646a: mov r10, r9
    r10 = v4854;

    // 0x1807f6495: mov r10, r13
    r10 = v4723;

    // 0x1807f6498: xor r10, r9
    r10 = v4910;

    // 0x1807f649f: mov rcx, r10
    rcx = v4921;

    // 0x1807f64a6: mov rbx, r10
    rbx = v4921;

    // 0x1807f64eb: mov rdi, r13
    rdi = v4723;

    // 0x1807f64f2: mov r9, r13
    r9 = v4723;

    // 0x1807f6558: mov rdi, r13
    rdi = v4723;

    // 0x1807f6583: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4092;

    // 0x1807f658b: imul rsi, rdi
    rsi = v5277;

    // 0x1807f658f: mov r15, r12
    r15 = v4539;

    // 0x1807f6592: mov rdi, r12
    rdi = v4539;

    // 0x1807f6595: sub rdi, r13
    rdi = v5285;

    // 0x1807f6598: mov r8, qword ptr [rbp - 8]
    r8 = v4635;

    // 0x1807f659c: imul rdi, r8
    rdi = v5287;

    // 0x1807f65a0: mov r12, qword ptr [rbp - 0x50]
    r12 = v2964;

    // 0x1807f65a7: add rcx, r13
    rcx = v5303;

    // 0x1807f65b6: mov r14, r11
    r14 = v4707;

    // 0x1807f65bd: add rax, rcx
    rax = v5343;

    // 0x1807f65ce: mov rax, r13
    rax = v4723;

    // 0x1807f65d8: mov rcx, r13
    rcx = v4723;

    // 0x1807f6607: mov r10, rdx
    r10 = v5367;

    // 0x1807f660a: xor r10, rdi
    r10 = v5432;

    // 0x1807f6611: mov rcx, r10
    rcx = v5443;

    // 0x1807f6618: mov r9, r10
    r9 = v5443;

    // 0x1807f6622: or rax, rsi
    rax = v5395;

    // 0x1807f6636: mov rdi, rdx
    rdi = v5367;

    // 0x1807f6639: xor rdi, rsi
    rdi = v5490;

    // 0x1807f6640: mov rcx, rdi
    rcx = v5501;

    // 0x1807f6647: mov r11, rdi
    r11 = v5501;

    // 0x1807f6672: mov rdi, rdx
    rdi = v5367;

    // 0x1807f6675: mov rbx, rdx
    rbx = v5367;

    // 0x1807f667f: xor rdi, rsi
    rdi = v5557;

    // 0x1807f6686: mov rcx, rdi
    rcx = v5581;

    // 0x1807f668d: mov r11, rdi
    r11 = v5581;

    // 0x1807f66ae: mov rsi, r15
    rsi = v5283;

    // 0x1807f66c0: or rcx, r10
    rcx = v5550;

    // 0x1807f66d1: mov r11, rbx
    r11 = v5561;

    // 0x1807f66d4: xor r11, r10
    r11 = v5673;

    // 0x1807f66db: mov rcx, r11
    rcx = v5684;

    // 0x1807f66e2: mov rbx, r11
    rbx = v5684;

    // 0x1807f6717: imul rsi, r10
    rsi = v5639;

    // 0x1807f6728: mov r15, qword ptr [rbp - 0x20]
    r15 = v2859;

    // 0x1807f672f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4092;

    // 0x1807f6733: mov rcx, r8
    rcx = v5793;

    // 0x1807f6746: mov rbx, rdi
    rbx = v5807;

    // 0x1807f677a: or rdx, r10
    rdx = v5856;

    // 0x1807f677d: mov r8, qword ptr [rbp - 0x40]
    r8 = v4235;

    // 0x1807f6781: imul rbx, r8
    rbx = v5815;

    // 0x1807f6789: mov rsi, r12
    rsi = v5301;

    // 0x1807f678c: mov r10, r12
    r10 = v5301;

    // 0x1807f67ac: imul rcx, rdx
    rcx = v5836;

    // 0x1807f67d1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5367;

    // 0x1807f67d8: xor rbx, rsi
    rbx = v5976;

    // 0x1807f67df: mov rcx, rbx
    rcx = v5987;

    // 0x1807f67e6: mov rax, rbx
    rax = v5987;

    // 0x1807f67fd: imul r11, rdx
    r11 = v6018;

    // 0x1807f680b: mov rdi, r14
    rdi = v5351;

    // 0x1807f681d: mov r14, r8
    r14 = v5870;

    // 0x1807f6820: imul r14, rsi
    r14 = v6059;

    // 0x1807f684a: sub r14, rsi
    r14 = v6063;

    // 0x1807f6861: sub rax, rcx
    rax = v6145;

    // 0x1807f6864: mov r8, rcx
    r8 = v6141;

    // 0x1807f6875: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3478;

    // 0x1807f6879: xor rsi, rdx
    rsi = v6174;

    // 0x1807f6880: mov rcx, rsi
    rcx = v6185;

    // 0x1807f6887: mov r9, rsi
    r9 = v6185;

    // 0x1807f68a9: mov rax, qword ptr [rbp - 0x48]
    rax = v5745;

    // 0x1807f68ba: sub r9, r8
    r9 = v6266;

    // 0x1807f68bd: sub r9, r13
    r9 = v6274;

    // 0x1807f68db: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2833;

    // 0x1807f68e2: mov r10, r15
    r10 = v6313;

    // 0x1807f68e5: xor r10, rbx
    r10 = t27;

    // 0x1807f68e8: imul r10, rbx
    r10 = t28;

    // 0x1807f68ec: mov rcx, r10
    rcx = v6324;

    // 0x1807f68ef: shr rcx, 0x3c
    rcx = t29;

    // 0x1807f68f3: mov r9, r10
    r9 = v6324;

    // 0x1807f68f6: shr r9, 0x20
    r9 = t30;

    // 0x1807f68fa: shr r9, cl
    r9 = t31;

    // 0x1807f6907: mov rdx, r15
    rdx = v6313;

    // 0x1807f690a: xor rdx, rax
    rdx = t32;

    // 0x1807f690d: imul rdx, rax
    rdx = t33;

    // 0x1807f6911: mov rcx, rdx
    rcx = v6364;

    // 0x1807f6914: shr rcx, 0x3c
    rcx = t34;

    // 0x1807f6918: mov r8, rdx
    r8 = v6364;

    // 0x1807f691b: shr r8, 0x20
    r8 = t35;

    // 0x1807f691f: shr r8, cl
    r8 = t36;

    // 0x1807f6922: xor r9, r10
    r9 = t37;

    // 0x1807f6925: imul r9, rbx
    r9 = t38;

    // 0x1807f6929: xor r8, rdx
    r8 = t39;

    // 0x1807f692c: imul r8, rax
    r8 = t40;

    // 0x1807f6930: xor r9, r8
    r9 = t41;

    // 0x1807f693d: xor rax, r9
    rax = t42;

    // 0x1807f694a: mov r9, r15
    r9 = v6313;

    // 0x1807f694d: xor r9, rdx
    r9 = t43;

    // 0x1807f6950: imul r9, rdx
    r9 = t44;

    // 0x1807f6954: mov rcx, r9
    rcx = v6442;

    // 0x1807f6957: shr rcx, 0x3c
    rcx = t45;

    // 0x1807f695b: mov r10, r9
    r10 = v6442;

    // 0x1807f695e: shr r10, 0x20
    r10 = t46;

    // 0x1807f6962: shr r10, cl
    r10 = t47;

    // 0x1807f6965: xor r10, r9
    r10 = t48;

    // 0x1807f6968: imul r10, rdx
    r10 = t49;

    // 0x1807f696c: xor r10, r8
    r10 = t50;

    // 0x1807f6979: xor r9, r10
    r9 = t51;

    // 0x1807f6986: mov r10, r15
    r10 = v6313;

    // 0x1807f6989: xor r10, rdx
    r10 = t52;

    // 0x1807f698c: imul r10, rdx
    r10 = t53;

    // 0x1807f6990: mov rcx, r10
    rcx = v6509;

    // 0x1807f6993: shr rcx, 0x3c
    rcx = t54;

    // 0x1807f6997: mov rbx, r10
    rbx = v6509;

    // 0x1807f699a: shr rbx, 0x20
    rbx = t55;

    // 0x1807f699e: shr rbx, cl
    rbx = t56;

    // 0x1807f69a1: or r9, rax
    r9 = t57;

    // 0x1807f69a4: xor rbx, r10
    rbx = t58;

    // 0x1807f69a7: imul rbx, rdx
    rbx = t59;

    // 0x1807f69ab: xor rbx, r8
    rbx = t60;

    // 0x1807f69b8: xor rcx, rbx
    rcx = t61;

    // 0x1807f69bb: mov r10, rdi
    r10 = v6048;

    // 0x1807f69be: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5939;

    // 0x1807f69c6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5872;

    // 0x1807f69d4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4235;

    // 0x1807f69d8: imul r12, rdx
    r12 = v6592;

    // 0x1807f69f5: imul rax, rdx
    rax = v6622;

    // 0x1807f69f9: mov rdx, qword ptr [rbp - 8]
    rdx = v4635;

    // 0x1807f6a04: mov rbx, r10
    rbx = v6572;

    // 0x1807f6a07: mov r10, qword ptr [rbp - 0x28]
    r10 = v6292;

    // 0x1807f6a11: or rcx, r9
    rcx = t62;

    // 0x1807f6a2b: sete dl
    rdx = t63;

    // 0x1807f6a38: mov rdi, r15
    rdi = v6313;

    // 0x1807f6a3b: xor rdi, rsi
    rdi = t64;

    // 0x1807f6a3e: imul rdi, rsi
    rdi = t65;

    // 0x1807f6a42: mov rcx, rdi
    rcx = v6708;

    // 0x1807f6a45: shr rcx, 0x3c
    rcx = t66;

    // 0x1807f6a49: mov r15, rdi
    r15 = v6708;

    // 0x1807f6a4c: shr r15, 0x20
    r15 = t67;

    // 0x1807f6a50: shr r15, cl
    r15 = t68;

    // 0x1807f6a55: xor r15, rdi
    r15 = t69;

    // 0x1807f6a58: imul r15, rsi
    r15 = t70;

    // 0x1807f6a5c: xor r15, r8
    r15 = t71;

    // 0x1807f6a63: add r14, r15
    r14 = t72;

    // 0x1807f6a66: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6141;

    // 0x1807f6a6a: sub r14, rsi
    r14 = v6773;

    // 0x1807f6a6d: sub r14, r13
    r14 = v6783;

    // 0x1807f6a70: sub r14, r10
    r14 = v6791;

    // 0x1807f6a7d: add rcx, r14
    rcx = t73;

    // 0x1807f6a87: add rax, qword ptr [rbp - 0x68]
    rax = v6817;

    // 0x1807f6a8b: add rax, rsi
    rax = v6825;

    // 0x1807f6a8e: add rax, r13
    rax = v6833;

    // 0x1807f6a91: add rax, r10
    rax = v6841;

    // 0x1807f6aa9: add rsi, rcx
    rsi = v6859;

    // 0x1807f6ab0: mov rax, r11
    rax = v6682;

    // 0x1807f6ab3: sub rax, r9
    rax = v6901;

    // 0x1807f6ab6: mov r13, qword ptr [rbp - 0x40]
    r13 = v4235;

    // 0x1807f6abe: mov r15, qword ptr [rbp - 0x98]
    r15 = v6105;

    // 0x1807f6ac5: mov rdi, r15
    rdi = v6917;

    // 0x1807f6ac8: or rdi, qword ptr [rbp - 0x10]
    rdi = v6077;

    // 0x1807f6ad0: mov rsi, qword ptr [rbp - 8]
    rsi = v6636;

    // 0x1807f6ad4: or rsi, rdx
    rsi = v6737;

    // 0x1807f6adb: or rsi, rdi
    rsi = v6921;

    // 0x1807f6ae2: mov r12, qword ptr [rbp - 0x48]
    r12 = v6244;

    // 0x1807f6ae6: or rsi, r12
    rsi = v6977;

    // 0x1807f6ae9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2805;

    // 0x1807f6aed: mov rdx, rdi
    rdx = v6986;

    // 0x1807f6af0: sub rdx, r9
    rdx = v6988;

    // 0x1807f6af3: sub rdx, rax
    rdx = v6990;

    // 0x1807f6af6: add rax, r9
    rax = v6676;

    // 0x1807f6b04: add rdx, rax
    rdx = v7006;

    // 0x1807f6b0b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3248;

    // 0x1807f6b12: add rdx, qword ptr [rbp - 0x38]
    rdx = t74;

    // 0x1807f6b20: mov r14, qword ptr [rbp - 0x20]
    r14 = v2859;

    // 0x1807f6b27: sub rdx, rax
    rdx = t75;

    // 0x1807f6b2a: imul rdx, r13
    rdx = v7069;

    // 0x1807f6b2e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3267;

    // 0x1807f6b35: sub rcx, rax
    rcx = t76;

    // 0x1807f6b38: sub rcx, rdx
    rcx = t77;

    // 0x1807f6b3b: mov r8, rcx
    r8 = v7091;

    // 0x1807f6b3e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2964;

    // 0x1807f6b45: add rax, rdx
    rax = t78;

    // 0x1807f6b52: add rcx, rax
    rcx = t79;

    // 0x1807f6b55: mov r11, rcx
    r11 = v7121;

    // 0x1807f6b66: mov rsi, rdi
    rsi = v6986;

    // 0x1807f6b69: xor rsi, rdx
    rsi = t80;

    // 0x1807f6b6c: imul rsi, rdx
    rsi = t81;

    // 0x1807f6b70: mov rcx, rsi
    rcx = v7146;

    // 0x1807f6b73: shr rcx, 0x3c
    rcx = t82;

    // 0x1807f6b77: mov rax, rsi
    rax = v7146;

    // 0x1807f6b7a: shr rax, 0x20
    rax = t83;

    // 0x1807f6b7e: shr rax, cl
    rax = t84;

    // 0x1807f6b81: add r11, r8
    r11 = v7129;

    // 0x1807f6b88: xor rax, rsi
    rax = t85;

    // 0x1807f6b8b: imul rax, rdx
    rax = t86;

    // 0x1807f6b99: mov rsi, rdi
    rsi = v6986;

    // 0x1807f6b9c: mov r11, rdi
    r11 = v6986;

    // 0x1807f6b9f: xor rsi, rdx
    rsi = t87;

    // 0x1807f6ba2: imul rsi, rdx
    rsi = t88;

    // 0x1807f6ba6: mov rcx, rsi
    rcx = v7218;

    // 0x1807f6ba9: shr rcx, 0x3c
    rcx = t89;

    // 0x1807f6bad: mov rdi, rsi
    rdi = v7218;

    // 0x1807f6bb0: shr rdi, 0x20
    rdi = t90;

    // 0x1807f6bb4: shr rdi, cl
    rdi = t91;

    // 0x1807f6bb7: xor rdi, rsi
    rdi = t92;

    // 0x1807f6bba: imul rdi, rdx
    rdi = t93;

    // 0x1807f6bbe: xor rdi, rax
    rdi = t94;

    // 0x1807f6bcb: xor rdx, rdi
    rdx = t95;

    // 0x1807f6bd8: mov rdi, r11
    rdi = v7209;

    // 0x1807f6bdb: xor rdi, rsi
    rdi = t96;

    // 0x1807f6bde: imul rdi, rsi
    rdi = t97;

    // 0x1807f6be2: mov rcx, rdi
    rcx = v7285;

    // 0x1807f6be5: shr rcx, 0x3c
    rcx = t98;

    // 0x1807f6be9: mov r8, rdi
    r8 = v7285;

    // 0x1807f6bec: shr r8, 0x20
    r8 = t99;

    // 0x1807f6bf0: shr r8, cl
    r8 = t100;

    // 0x1807f6bf3: xor r8, rdi
    r8 = t101;

    // 0x1807f6bf6: imul r8, rsi
    r8 = t102;

    // 0x1807f6bfa: xor r8, rax
    r8 = t103;

    // 0x1807f6c07: xor rsi, r8
    rsi = t104;

    // 0x1807f6c14: mov r8, r11
    r8 = v7209;

    // 0x1807f6c17: xor r8, rdi
    r8 = t105;

    // 0x1807f6c1a: imul r8, rdi
    r8 = t106;

    // 0x1807f6c1e: mov rcx, r8
    rcx = v7352;

    // 0x1807f6c21: mov r11, r8
    r11 = v7352;

    // 0x1807f6c24: shr rcx, 0x3c
    rcx = t107;

    // 0x1807f6c28: shr r8, 0x20
    r8 = t108;

    // 0x1807f6c2c: shr r8, cl
    r8 = t109;

    // 0x1807f6c2f: or rsi, rdx
    rsi = t110;

    // 0x1807f6c32: xor r8, r11
    r8 = t111;

    // 0x1807f6c35: imul r8, rdi
    r8 = t112;

    // 0x1807f6c39: xor r8, rax
    r8 = t113;

    // 0x1807f6c46: xor rax, r8
    rax = t114;

    // 0x1807f6c49: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3003;

    // 0x1807f6c50: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5367;

    // 0x1807f6c57: sub rcx, rdx
    rcx = v7415;

    // 0x1807f6c61: or rax, rsi
    rax = t115;

    // 0x1807f6c69: setne al
    rax = t116;

    // 0x1807f6c6c: and eax, dword ptr [rbp - 0xc8]
    rax = t117;

    // 0x1807f6c72: mov rsi, rax
    rsi = v7450;

    // 0x1807f6c83: mov r11, r14
    r11 = v7060;

    // 0x1807f6c96: mov rax, rsi
    rax = v7457;

    // 0x1807f6c99: imul rax, rcx
    rax = t118;

    // 0x1807f6c9d: add rax, rdx
    rax = v7493;

    // 0x1807f6ca0: sub rbx, rax
    rbx = t119;

    // 0x1807f6ca3: add r8, rbx
    r8 = t120;

    // 0x1807f6ca6: imul r8, r13
    r8 = v7513;

    // 0x1807f6caa: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6682;

    // 0x1807f6cb1: mov rdx, r10
    rdx = v7525;

    // 0x1807f6cb4: sub rdx, rax
    rdx = t121;

    // 0x1807f6cb7: sub rdx, r8
    rdx = t122;

    // 0x1807f6cba: mov rcx, rdx
    rcx = v7537;

    // 0x1807f6cbd: mov r14, qword ptr [rbp - 0x10]
    r14 = v6077;

    // 0x1807f6cc5: mov rsi, r9
    rsi = v6676;

    // 0x1807f6cc8: sub rsi, rax
    rsi = t121;

    // 0x1807f6ccb: sub rsi, r8
    rsi = t123;

    // 0x1807f6cce: sub rsi, rcx
    rsi = v7563;

    // 0x1807f6cd5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2820;

    // 0x1807f6cdc: sub rdi, rax
    rdi = t124;

    // 0x1807f6cdf: sub rdi, r8
    rdi = t125;

    // 0x1807f6ce2: sub rdi, rcx
    rdi = v7593;

    // 0x1807f6ce5: add rcx, rsi
    rcx = v7579;

    // 0x1807f6ce8: sub rdi, rsi
    rdi = v7601;

    // 0x1807f6ceb: add r8, rax
    r8 = t126;

    // 0x1807f6cee: sub rdx, rcx
    rdx = v7537;

    // 0x1807f6cf1: add r8, rcx
    r8 = v7625;

    // 0x1807f6cf4: mov rax, qword ptr [rbp - 8]
    rax = v6636;

    // 0x1807f6cf8: or rax, r12
    rax = v6977;

    // 0x1807f6cff: mov rbx, rax
    rbx = v7651;

    // 0x1807f6d06: sub rdi, rdx
    rdi = v7617;

    // 0x1807f6d09: add r8, rdx
    r8 = v7641;

    // 0x1807f6d0c: mov r12, qword ptr [rbp - 0x18]
    r12 = v6737;

    // 0x1807f6d14: add r8, rdi
    r8 = v7683;

    // 0x1807f6d21: mov rdi, r11
    rdi = v7472;

    // 0x1807f6d27: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2950;

    // 0x1807f6d2e: sub r11, rcx
    r11 = t127;

    // 0x1807f6d3b: add r11, rax
    r11 = t128;

    // 0x1807f6d3e: imul r11, r13
    r11 = v7728;

    // 0x1807f6d42: add r11, rcx
    r11 = t129;

    // 0x1807f6d52: sub rcx, r11
    rcx = t130;

    // 0x1807f6d5f: add rdx, rcx
    rdx = t131;

    // 0x1807f6d62: mov rsi, rdx
    rsi = v7767;

    // 0x1807f6d76: sub rcx, r11
    rcx = t132;

    // 0x1807f6d79: sub rcx, rsi
    rcx = v7790;

    // 0x1807f6d86: add rdi, rcx
    rdi = t133;

    // 0x1807f6d8d: sub rdx, rsi
    rdx = v7767;

    // 0x1807f6d90: sub rdx, rdi
    rdx = v7820;

    // 0x1807f6d97: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2833;

    // 0x1807f6d9e: sub rcx, r11
    rcx = t134;

    // 0x1807f6da1: sub rcx, rsi
    rcx = v7842;

    // 0x1807f6da4: sub rcx, rdi
    rcx = v7850;

    // 0x1807f6da7: sub rcx, rdx
    rcx = v7858;

    // 0x1807f6daa: add rcx, rax
    rcx = t135;

    // 0x1807f6dad: add rsi, r11
    rsi = v7740;

    // 0x1807f6db0: add rsi, rdi
    rsi = v7882;

    // 0x1807f6db3: add rsi, rdx
    rsi = v7890;

    // 0x1807f6dc0: add r14, rsi
    r14 = t136;

    // 0x1807f6dc7: add r14, rcx
    r14 = v7908;

    // 0x1807f6dee: mov r13, r9
    r13 = v6676;

    // 0x1807f6df5: mov r15, r9
    r15 = v6676;

    // 0x1807f6e40: mov rsi, r9
    rsi = v6676;

    // 0x1807f6ecb: mov rsi, r10
    rsi = v7525;

    // 0x1807f6ed2: mov r15, r10
    r15 = v7525;

    // 0x1807f6f15: mov r9, r10
    r9 = v7525;

    // 0x1807f6f66: mov r10, qword ptr [rbp - 0x40]
    r10 = v4235;

    // 0x1807f6f6a: imul r11, r10
    r11 = v8587;

    // 0x1807f6f6e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2977;

    // 0x1807f6f75: sub rdx, rcx
    rdx = t137;

    // 0x1807f6f78: sub rdx, r11
    rdx = t138;

    // 0x1807f6f7b: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6979;

    // 0x1807f6f86: add rdx, r11
    rdx = v8597;

    // 0x1807f6f8c: mov rdi, rdx
    rdi = v8633;

    // 0x1807f6f9d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2990;

    // 0x1807f6fb4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3798;

    // 0x1807f6fbb: or rdx, qword ptr [rbp - 0x118]
    rdx = v3711;

    // 0x1807f6fc5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3377;

    // 0x1807f6fcc: or rsi, qword ptr [rbp - 0x128]
    rsi = v3188;

    // 0x1807f6fd3: or rsi, qword ptr [rbp - 0x130]
    rsi = v3228;

    // 0x1807f6fe3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4206;

    // 0x1807f6fea: or r9, qword ptr [rbp - 0x100]
    r9 = v4128;

    // 0x1807f6ff1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1807f6ff8: mov r9, qword ptr [rbp - 0x60]
    r9 = v6882;

    // 0x1807f7000: mov r11, qword ptr [rbp - 0x58]
    r11 = v7029;

    // 0x1807f7009: mov r11, qword ptr [rbp - 0x38]
    r11 = v7175;

    // 0x1807f7030: or rsi, rbx
    rsi = v8619;

    // 0x1807f7044: add rcx, rsi
    rcx = v8822;

    // 0x1807f704f: mov rax, r10
    rax = v8595;

    // 0x1807f7052: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6244;

    // 0x1807f7056: or rax, rcx
    rax = v8849;

    // 0x1807f7059: or rax, qword ptr [rbp - 0x80]
    rax = t139;

    // 0x1807f705d: or rax, qword ptr [rbp - 0x68]
    rax = v8860;

    // 0x1807f7061: imul rax, qword ptr [rbp - 0x90]
    rax = t140;

    // 0x1807f7069: add rax, qword ptr [rbp - 0x88]
    rax = v8874;

    // 0x1807f7078: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6921;

    // 0x1807f707c: or rdx, rcx
    rdx = v8851;

    // 0x1807f707f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3016;

    // 0x1807f7086: mov rax, qword ptr [rbp - 0xd0]
    rax = v4723;

    // 0x1807f708d: sub rax, rcx
    rax = v8908;

    // 0x1807f70a2: add rcx, rdx
    rcx = v8918;

    // 0x1807f70a5: sub rax, rdx
    rax = v8924;

    // 0x1807f70ad: add rax, rcx
    rax = v8928;

    // 0x1807f70c9: add rax, qword ptr [rbp - 0x28]
    rax = t141;

    // 0x1807f70e7: mov rax, r10
    rax = v8595;

    // 0x1807f70ea: imul r8, r10
    r8 = v9000;

    // 0x1807f70f8: imul rax, rcx
    rax = v9014;

    // 0x1807f70fc: mov rdi, rax
    rdi = v9016;

    // 0x1807f7112: sub rdi, rcx
    rdi = v9020;

    // 0x1807f712a: sub rdi, rdx
    rdi = v9030;

    // 0x1807f7135: sub rdi, rax
    rdi = v9052;

    // 0x1807f714a: mov rdi, r8
    rdi = v9010;

    // 0x1807f7154: add rdi, rcx
    rdi = v9096;

    // 0x1807f7157: add rdi, rdx
    rdi = v9104;

    // 0x1807f715a: add rdi, rax
    rdi = v9112;

    // 0x1807f715d: add rdi, rsi
    rdi = v9120;

    // 0x1807f7177: pop rbp
    rbp = v2057;

    // 0x1803c9acf: mov rsp, r12
    rsp = v8724;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8739;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8752;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7697;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7920;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8641;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8830;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8878;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8948;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb36b: mov r14, r9
    r14 = v9208;

    // 0x1800cb36e: mov rbx, r8
    rbx = v9186;

    // 0x1800cb371: mov rdi, rdx
    rdi = v9196;

    // 0x1800cb374: mov rsi, rcx
    rsi = v9194;

    // 0x1800cb381: mov rdx, r9
    rdx = v9208;

    // 0x1800cb388: mov r12, rdx
    r12 = v9350;

    // 0x1800cb38f: mov rcx, rdx
    rcx = v9350;

    // 0x1800cb3a0: xor r12, r9
    r12 = 0x5ca56c09679fb7a5;

    // 0x1800cb3be: xor rcx, rax
    rcx = 0xe987a828c9267166;

    // 0x1800cb3d9: xor rdx, rax
    rdx = 0x90b9d06ad0d708fd;

    // 0x1800cb3e6: imul rax, r12
    rax = 0x2428c8e3b77e3b3b;

    // 0x1800cb3f1: sub r8, rax
    r8 = 0x7774cd684d69d9dd;

    // 0x1800cb3f4: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee7f = t149;
    *(uint8_t*)0x7fff001fee7e = t150;
    *(uint8_t*)0x7fff001fee7d = t151;
    *(uint8_t*)0x7fff001fee7c = t152;
    *(uint8_t*)0x7fff001fee7b = t153;
    *(uint8_t*)0x7fff001fee7a = t154;
    *(uint8_t*)0x7fff001fee79 = t155;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t170;
    *(uint8_t*)0x7fff001feec6 = t171;
    *(uint8_t*)0x7fff001feec5 = t172;
    *(uint8_t*)0x7fff001feec4 = t173;
    *(uint8_t*)0x7fff001feec3 = t174;
    *(uint8_t*)0x7fff001feec2 = t175;
    *(uint8_t*)0x7fff001feec1 = t176;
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
    *(uint8_t*)0x7fff001feee7 = t177;
    *(uint8_t*)0x7fff001feee6 = t178;
    *(uint8_t*)0x7fff001feee5 = t179;
    *(uint8_t*)0x7fff001feee4 = t180;
    *(uint8_t*)0x7fff001feee3 = t181;
    *(uint8_t*)0x7fff001feee2 = t182;
    *(uint8_t*)0x7fff001feee1 = t183;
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
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t191;
    *(uint8_t*)0x7fff001fef0e = t192;
    *(uint8_t*)0x7fff001fef0d = t193;
    *(uint8_t*)0x7fff001fef0c = t194;
    *(uint8_t*)0x7fff001fef0b = t195;
    *(uint8_t*)0x7fff001fef0a = t196;
    *(uint8_t*)0x7fff001fef09 = t197;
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
    *(uint8_t*)0x7fff001fef37 = t198;
    *(uint8_t*)0x7fff001fef36 = t199;
    *(uint8_t*)0x7fff001fef35 = t200;
    *(uint8_t*)0x7fff001fef34 = t201;
    *(uint8_t*)0x7fff001fef33 = t202;
    *(uint8_t*)0x7fff001fef32 = t203;
    *(uint8_t*)0x7fff001fef31 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t212;
    *(uint8_t*)0x7fff001fef7e = t213;
    *(uint8_t*)0x7fff001fef7d = t214;
    *(uint8_t*)0x7fff001fef7c = t215;
    *(uint8_t*)0x7fff001fef7b = t216;
    *(uint8_t*)0x7fff001fef7a = t217;
    *(uint8_t*)0x7fff001fef79 = t218;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t219;
    *(uint8_t*)0x7fff001fefbe = t220;
    *(uint8_t*)0x7fff001fefbd = t221;
    *(uint8_t*)0x7fff001fefbc = t222;
    *(uint8_t*)0x7fff001fefbb = t223;
    *(uint8_t*)0x7fff001fefba = t224;
    *(uint8_t*)0x7fff001fefb9 = t225;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bd9ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d83dd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d83de6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807f5d73: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807f5d82: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x10;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0xd;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1807f5d8e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t226;
    *(uint8_t*)0x7fff001fedb6 = t227;
    *(uint8_t*)0x7fff001fedb5 = t228;
    *(uint8_t*)0x7fff001fedb4 = t229;
    *(uint8_t*)0x7fff001fedb3 = t230;
    *(uint8_t*)0x7fff001fedb2 = t231;
    *(uint8_t*)0x7fff001fedb1 = t232;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x1807f5d9c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t233;
    *(uint8_t*)0x7fff001fed2e = t234;
    *(uint8_t*)0x7fff001fed2d = t235;
    *(uint8_t*)0x7fff001fed2c = t236;
    *(uint8_t*)0x7fff001fed2b = t237;
    *(uint8_t*)0x7fff001fed2a = t238;
    *(uint8_t*)0x7fff001fed29 = t239;
    *(uint64_t*)0x7fff001fed28 = v2820;

    // 0x1807f5dab: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x1807f5dba: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t247;
    *(uint8_t*)0x7fff001fedfe = t248;
    *(uint8_t*)0x7fff001fedfd = t249;
    *(uint8_t*)0x7fff001fedfc = t250;
    *(uint8_t*)0x7fff001fedfb = t251;
    *(uint8_t*)0x7fff001fedfa = t252;
    *(uint8_t*)0x7fff001fedf9 = t253;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x1807f5dc6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x5f;
    *(uint8_t*)0x7fff001fee16 = 0xce;
    *(uint8_t*)0x7fff001fee15 = 0x35;
    *(uint8_t*)0x7fff001fee14 = 0xbe;
    *(uint8_t*)0x7fff001fee13 = 0x90;
    *(uint8_t*)0x7fff001fee12 = 0x69;
    *(uint8_t*)0x7fff001fee11 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x1807f5de3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd78e1117a78b7d9a;

    // 0x1807f5dea: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1807f5df1: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x1807f5e26: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2964;

    // 0x1807f5e32: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t254;
    *(uint8_t*)0x7fff001fecf6 = t255;
    *(uint8_t*)0x7fff001fecf5 = t256;
    *(uint8_t*)0x7fff001fecf4 = t257;
    *(uint8_t*)0x7fff001fecf3 = t258;
    *(uint8_t*)0x7fff001fecf2 = t259;
    *(uint8_t*)0x7fff001fecf1 = t260;
    *(uint64_t*)0x7fff001fecf0 = v2977;

    // 0x1807f5e41: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v2990;

    // 0x1807f5e50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t261;
    *(uint8_t*)0x7fff001feda6 = t262;
    *(uint8_t*)0x7fff001feda5 = t263;
    *(uint8_t*)0x7fff001feda4 = t264;
    *(uint8_t*)0x7fff001feda3 = t265;
    *(uint8_t*)0x7fff001feda2 = t266;
    *(uint8_t*)0x7fff001feda1 = t267;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x1807f5e5f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3016;

    // 0x1807f5f11: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3188;

    // 0x1807f5f2f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3228;

    // 0x1807f5f43: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x31;
    *(uint8_t*)0x7fff001fed5e = 0xa8;
    *(uint8_t*)0x7fff001fed5d = 0x68;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0xb3;
    *(uint8_t*)0x7fff001fed5a = 0x65;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3248;

    // 0x1807f5f4d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t268;
    *(uint8_t*)0x7fff001fed56 = t269;
    *(uint8_t*)0x7fff001fed55 = t270;
    *(uint8_t*)0x7fff001fed54 = t271;
    *(uint8_t*)0x7fff001fed53 = t272;
    *(uint8_t*)0x7fff001fed52 = t273;
    *(uint8_t*)0x7fff001fed51 = t274;
    *(uint64_t*)0x7fff001fed50 = v3267;

    // 0x1807f5f9e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3377;

    // 0x1807f5fbe: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v2950;

    // 0x1807f60bc: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3711;

    // 0x1807f6104: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3798;

    // 0x1807f6201: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4092;

    // 0x1807f6218: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4128;

    // 0x1807f625c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4206;

    // 0x1807f627c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4235;

    // 0x1807f629b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t282;

    // 0x1807f629e: adc r9d, 0
    *(bytes<0>*)<sym> = t283;

    // 0x1807f62c4: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1807f6318: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3478;

    // 0x1807f634b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4417;

    // 0x1807f63a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f63b0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4635;

    // 0x1807f6525: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1807f6532: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6546: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6579: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5255;

    // 0x1807f65d1: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4723;

    // 0x1807f65f3: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5395;

    // 0x1807f6678: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5367;

    // 0x1807f6700: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6710: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5745;

    // 0x1807f6785: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v5872;

    // 0x1807f67b3: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5939;

    // 0x1807f6834: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6077;

    // 0x1807f683c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6090;

    // 0x1807f6843: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6105;

    // 0x1807f6867: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6141;

    // 0x1807f68af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6244;

    // 0x1807f68cd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6292;

    // 0x1807f6a00: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6636;

    // 0x1807f6a24: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6682;

    // 0x1807f6a5f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t284;
    *(uint8_t*)0x7fff001fee0e = t285;
    *(uint8_t*)0x7fff001fee0d = t286;
    *(uint8_t*)0x7fff001fee0c = t287;
    *(uint8_t*)0x7fff001fee0b = t288;
    *(uint8_t*)0x7fff001fee0a = t289;
    *(uint8_t*)0x7fff001fee09 = t290;
    *(uint64_t*)0x7fff001fee08 = v6755;

    // 0x1807f6aa1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6737;

    // 0x1807f6aac: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x38;
    *(uint8_t*)0x7fff001fedd6 = 0xce;
    *(uint8_t*)0x7fff001fedd5 = 0x5c;
    *(uint8_t*)0x7fff001fedd4 = 0x8;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0x9a;
    *(uint64_t*)0x7fff001fedd0 = v6882;

    // 0x1807f6acc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6921;

    // 0x1807f6ad7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6941;

    // 0x1807f6ade: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6959;

    // 0x1807f6afd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6979;

    // 0x1807f6b07: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7029;

    // 0x1807f6b84: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v7175;

    // 0x1807f6c5a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint8_t*)0x7fff001feda3 = t302;
    *(uint8_t*)0x7fff001feda2 = t303;
    *(uint8_t*)0x7fff001feda1 = t304;
    *(uint64_t*)0x7fff001feda0 = v7419;

    // 0x1807f6c6c: and eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t305;

    // 0x1807f6c75: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t306;
    *(uint8_t*)0x7fff001fedb6 = t307;
    *(uint8_t*)0x7fff001fedb5 = t308;
    *(uint8_t*)0x7fff001fedb4 = t309;
    *(uint8_t*)0x7fff001fedb3 = t310;
    *(uint8_t*)0x7fff001fedb2 = t311;
    *(uint8_t*)0x7fff001fedb1 = t312;
    *(uint64_t*)0x7fff001fedb0 = v7450;

    // 0x1807f6d02: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7651;

    // 0x1807f6e06: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6e0e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6e4f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6e5d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6e65: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6e71: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6ee3: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6eed: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f24: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f31: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f43: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6ffc: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xce;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x9a;
    *(uint64_t*)0x7fff001fee40 = v8726;

    // 0x1807f7004: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8739;

    // 0x1807f700d: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t313;
    *(uint8_t*)0x7fff001fee7e = t314;
    *(uint8_t*)0x7fff001fee7d = t315;
    *(uint8_t*)0x7fff001fee7c = t316;
    *(uint8_t*)0x7fff001fee7b = t317;
    *(uint8_t*)0x7fff001fee7a = t318;
    *(uint8_t*)0x7fff001fee79 = t319;
    *(uint64_t*)0x7fff001fee78 = v8752;

    // 0x1807f7012: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t320;
    *(uint8_t*)0x7fff001feebe = t321;
    *(uint8_t*)0x7fff001feebd = t322;
    *(uint8_t*)0x7fff001feebc = t323;
    *(uint8_t*)0x7fff001feebb = t324;
    *(uint8_t*)0x7fff001feeba = t325;
    *(uint8_t*)0x7fff001feeb9 = t326;
    *(uint64_t*)0x7fff001feeb8 = v7697;

    // 0x1807f7017: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t327;
    *(uint8_t*)0x7fff001feec6 = t328;
    *(uint8_t*)0x7fff001feec5 = t329;
    *(uint8_t*)0x7fff001feec4 = t330;
    *(uint8_t*)0x7fff001feec3 = t331;
    *(uint8_t*)0x7fff001feec2 = t332;
    *(uint8_t*)0x7fff001feec1 = t333;
    *(uint64_t*)0x7fff001feec0 = v7920;

    // 0x1807f701f: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x61;
    *(uint8_t*)0x7fff001fef0e = 0x9b;
    *(uint8_t*)0x7fff001fef0d = 0x4c;
    *(uint8_t*)0x7fff001fef0c = 0x91;
    *(uint8_t*)0x7fff001fef0b = 0x67;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0x2e;
    *(uint64_t*)0x7fff001fef08 = v8641;

    // 0x1807f7047: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x61;
    *(uint8_t*)0x7fff001fef3e = 0x9b;
    *(uint8_t*)0x7fff001fef3d = 0x4c;
    *(uint8_t*)0x7fff001fef3c = 0x91;
    *(uint8_t*)0x7fff001fef3b = 0x67;
    *(uint8_t*)0x7fff001fef3a = 0x3f;
    *(uint8_t*)0x7fff001fef39 = 0x2e;
    *(uint64_t*)0x7fff001fef38 = v8830;

    // 0x1807f7070: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
    *(uint64_t*)0x7fff001fef60 = v8878;

    // 0x1807f70b0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8948;

    // 0x1807f70cd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t341;
    *(uint8_t*)0x7fff001fefde = t342;
    *(uint8_t*)0x7fff001fefdd = t343;
    *(uint8_t*)0x7fff001fefdc = t344;
    *(uint8_t*)0x7fff001fefdb = t345;
    *(uint8_t*)0x7fff001fefda = t346;
    *(uint8_t*)0x7fff001fefd9 = t347;
    *(uint64_t*)0x7fff001fefd8 = v8977;

    // 0x1803c9ad2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9ad7;

    // 0x1803c9adf: call 0x1800cb35e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9ae4;

    // 0x1800cb35e: push r15
    *(uint8_t*)0x7fff001feff7 = t348;
    *(uint8_t*)0x7fff001feff6 = t349;
    *(uint8_t*)0x7fff001feff5 = t350;
    *(uint8_t*)0x7fff001feff4 = t351;
    *(uint8_t*)0x7fff001feff3 = t352;
    *(uint8_t*)0x7fff001feff2 = t353;
    *(uint8_t*)0x7fff001feff1 = t354;
    *(uint64_t*)0x7fff001feff0 = v9202;

    // 0x1800cb360: push r14
    *(uint8_t*)0x7fff001fefef = t355;
    *(uint8_t*)0x7fff001fefee = t356;
    *(uint8_t*)0x7fff001fefed = t357;
    *(uint8_t*)0x7fff001fefec = t358;
    *(uint8_t*)0x7fff001fefeb = t359;
    *(uint8_t*)0x7fff001fefea = t360;
    *(uint8_t*)0x7fff001fefe9 = t361;
    *(uint64_t*)0x7fff001fefe8 = v9206;

    // 0x1800cb362: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0x9b;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0x91;
    *(uint8_t*)0x7fff001fefe3 = 0x67;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x2e;
    *(uint64_t*)0x7fff001fefe0 = v9216;

    // 0x1800cb364: push rsi
    *(uint8_t*)0x7fff001fefdf = t362;
    *(uint8_t*)0x7fff001fefde = t363;
    *(uint8_t*)0x7fff001fefdd = t364;
    *(uint8_t*)0x7fff001fefdc = t365;
    *(uint8_t*)0x7fff001fefdb = t366;
    *(uint8_t*)0x7fff001fefda = t367;
    *(uint8_t*)0x7fff001fefd9 = t368;
    *(uint64_t*)0x7fff001fefd8 = v9222;

    // 0x1800cb365: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9180;

    // 0x1800cb366: push rbx
    *(uint8_t*)0x7fff001fefcf = t369;
    *(uint8_t*)0x7fff001fefce = t370;
    *(uint8_t*)0x7fff001fefcd = t371;
    *(uint8_t*)0x7fff001fefcc = t372;
    *(uint8_t*)0x7fff001fefcb = t373;
    *(uint8_t*)0x7fff001fefca = t374;
    *(uint8_t*)0x7fff001fefc9 = t375;
    *(uint64_t*)0x7fff001fefc8 = v9214;

    // 0x1800cb3f4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb3f7;

    // 0x7774cd684d69ee93: add byte ptr [rax], al
    *(uint8_t*)0x2428c8e3b77e3b3b = 0x34;
```
