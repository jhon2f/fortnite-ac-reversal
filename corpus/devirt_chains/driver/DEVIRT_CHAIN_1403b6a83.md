# Devirtualized pseudocode — chain driver_1403b6a83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6a83` |
| seed | `0x22837dccc6608a4b` |
| insns_emulated | `3092` |
| expected_insns | `641` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 622 |
| raw mem_writes | 5658 |
| stmts after lifting | 1586 |
| constant-only writes before fold | 908 |
| constant-only writes after fold  | 908 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 420 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12ac
```

## CSE common sub-expressions

```
    t1 = (v2904 & v2902)
    t2 = (v2922 >> 0x1a)
    t3 = (v2924 & v2902)
    t4 = (v2809 >> 0x34)
    t5 = (v3089 & v3179)
    t6 = (v3197 >> 0x24)
    t7 = (v3059 >> 0x23)
    t8 = zext<?>(v3300)
    t9 = (v3091 & v3179)
   t10 = (v3332 << 0x24)
   t11 = (v3340 | v3317)
   t12 = (v4219 ^ v4217)
   t13 = (v4223 * v4217)
   t14 = (v4234 >> 0x3c)
   t15 = (v4243 >> 0x20)
   t16 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t17 = (v4252 ^ v4230)
   t18 = (v4267 * v4217)
   t19 = (v4280 ^ v4278)
   t20 = (v4284 * v4278)
   t21 = (v4295 >> 0x3c)
   t22 = (v4304 >> 0x20)
   t23 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t24 = (v4313 ^ v4291)
   t25 = (v4320 * v4278)
   t26 = (v4274 ^ v4327)
   t27 = (v4338 ^ v4331)
   t28 = (v4221 ^ v4347)
   t29 = (v4349 * v4347)
   t30 = (v4360 >> 0x3c)
   t31 = (v4369 >> 0x20)
   t32 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t33 = (v4378 ^ v4356)
   t34 = (v4385 * v4347)
   t35 = (v4392 ^ v4327)
   t36 = (v4405 ^ v4403)
   t37 = (v4420 * v4403)
   t38 = (v4431 >> 0x3c)
   t39 = (v4440 >> 0x20)
   t40 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t41 = (v4456 ^ v4396)
   t42 = (v4458 | v4340)
   t43 = (v4449 ^ v4427)
   t44 = (v4472 * v4403)
   t45 = (v4479 ^ v4327)
   t46 = (v4490 ^ v4483)
   t47 = (v4492 | v4465)
   t48 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t49 = (v4559 ^ v4557)
   t50 = (v4561 * v4557)
   t51 = (v4572 >> 0x3c)
   t52 = (v4581 >> 0x20)
   t53 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t54 = zext<?>(v4597)
   t55 = (v4590 ^ v4568)
   t56 = (v4616 * v4557)
   t57 = (v4623 ^ v4327)
   t58 = (v4634 - v4512)
   t59 = (v4636 - v4539)
   t60 = (v4718 + v4657)
   t61 = (v4720 * v4598)
   t62 = (v4665 + v4873)
   t63 = (v4899 + v4644)
   t64 = (v4909 - v4901)
   t65 = (v5245 - v4873)
   t66 = (v5253 - v4932)
   t67 = (v5269 + v5261)
   t68 = (v4901 + v5279)
   t69 = (v5281 + v4932)
   t70 = (v5297 + v5289)
   t71 = (v5013 - v5319)
   t72 = (v5329 + v5319)
   t73 = (v5367 - v5374)
   t74 = (v5384 + v5376)
   t75 = (v5394 + v5374)
   t76 = (v5432 - v5430)
   t77 = (v5442 | v5444)
   t78 = (v5466 | v5446)
   t79 = (v5480 * v5434)
   t80 = (v5487 + v5430)
   t81 = (v5512 - v5519)
   t82 = (v5529 + v5521)
   t83 = (v5539 + v5519)
   t84 = (v5603 * v5446)
   t85 = (v5613 + v5621)
   t86 = (v5644 + v4627)
   t87 = (v5646 * v5444)
   t88 = (v5670 + v5654)
   t89 = (v5735 * v5446)
   t90 = (v5725 - v5743)
   t91 = (v5755 + v5747)
   t92 = (v5747 - v5765)
   t93 = (v5779 + v5777)
   t94 = (v5801 + v5743)
   t95 = (v5809 + v5765)
   t96 = (v5833 + v5825)
   t97 = (v5835 + v5311)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2403)
  t162 = extract<55:48>(v2403)
  t163 = extract<47:40>(v2403)
  t164 = extract<39:32>(v2403)
  t165 = extract<31:24>(v2403)
  t166 = extract<23:16>(v2403)
  t167 = extract<15:8>(v2403)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = (extract<31:0>(v3199) + zext<?>(v3294))
  t183 = extract<63:56>(v3347)
  t184 = extract<55:48>(v3347)
  t185 = extract<47:40>(v3347)
  t186 = extract<39:32>(v3347)
  t187 = extract<31:24>(v3347)
  t188 = extract<23:16>(v3347)
  t189 = extract<15:8>(v3347)
  t190 = extract<63:56>(v4282)
  t191 = extract<55:48>(v4282)
  t192 = extract<47:40>(v4282)
  t193 = extract<39:32>(v4282)
  t194 = extract<31:24>(v4282)
  t195 = extract<23:16>(v4282)
  t196 = extract<15:8>(v4282)
  t197 = (0x1 & extract<31:0>(v4555))
  t198 = extract<63:56>(v4598)
  t199 = extract<55:48>(v4598)
  t200 = extract<47:40>(v4598)
  t201 = extract<39:32>(v4598)
  t202 = extract<31:24>(v4597)
  t203 = extract<23:16>(v4597)
  t204 = extract<15:8>(v4597)
  t205 = extract<63:56>(v4873)
  t206 = extract<55:48>(v4873)
  t207 = extract<47:40>(v4873)
  t208 = extract<39:32>(v4873)
  t209 = extract<31:24>(v4873)
  t210 = extract<23:16>(v4873)
  t211 = extract<15:8>(v4873)
  t212 = extract<63:56>(v5000)
  t213 = extract<55:48>(v5000)
  t214 = extract<47:40>(v5000)
  t215 = extract<39:32>(v5000)
  t216 = extract<31:24>(v5000)
  t217 = extract<23:16>(v5000)
  t218 = extract<15:8>(v5000)
  t219 = extract<63:56>(v5028)
  t220 = extract<55:48>(v5028)
  t221 = extract<47:40>(v5028)
  t222 = extract<39:32>(v5028)
  t223 = extract<31:24>(v5028)
  t224 = extract<23:16>(v5028)
  t225 = extract<15:8>(v5028)
  t226 = extract<63:56>(v5041)
  t227 = extract<55:48>(v5041)
  t228 = extract<47:40>(v5041)
  t229 = extract<39:32>(v5041)
  t230 = extract<31:24>(v5041)
  t231 = extract<23:16>(v5041)
  t232 = extract<15:8>(v5041)
  t233 = extract<63:56>(v5071)
  t234 = extract<55:48>(v5071)
  t235 = extract<47:40>(v5071)
  t236 = extract<39:32>(v5071)
  t237 = extract<31:24>(v5071)
  t238 = extract<23:16>(v5071)
  t239 = extract<15:8>(v5071)
  t240 = extract<63:56>(v5162)
  t241 = extract<55:48>(v5162)
  t242 = extract<47:40>(v5162)
  t243 = extract<39:32>(v5162)
  t244 = extract<31:24>(v5162)
  t245 = extract<23:16>(v5162)
  t246 = extract<15:8>(v5162)
  t247 = extract<63:56>(v5311)
  t248 = extract<55:48>(v5311)
  t249 = extract<47:40>(v5311)
  t250 = extract<39:32>(v5311)
  t251 = extract<31:24>(v5311)
  t252 = extract<23:16>(v5311)
  t253 = extract<15:8>(v5311)
  t254 = extract<63:56>(v5333)
  t255 = extract<55:48>(v5333)
  t256 = extract<47:40>(v5333)
  t257 = extract<39:32>(v5333)
  t258 = extract<31:24>(v5333)
  t259 = extract<23:16>(v5333)
  t260 = extract<15:8>(v5333)
  t261 = extract<63:56>(v5398)
  t262 = extract<55:48>(v5398)
  t263 = extract<47:40>(v5398)
  t264 = extract<39:32>(v5398)
  t265 = extract<31:24>(v5398)
  t266 = extract<23:16>(v5398)
  t267 = extract<15:8>(v5398)
  t268 = extract<63:56>(v5417)
  t269 = extract<55:48>(v5417)
  t270 = extract<47:40>(v5417)
  t271 = extract<39:32>(v5417)
  t272 = extract<31:24>(v5417)
  t273 = extract<23:16>(v5417)
  t274 = extract<15:8>(v5417)
  t275 = extract<63:56>(v5491)
  t276 = extract<55:48>(v5491)
  t277 = extract<47:40>(v5491)
  t278 = extract<39:32>(v5491)
  t279 = extract<31:24>(v5491)
  t280 = extract<23:16>(v5491)
  t281 = extract<15:8>(v5491)
  t282 = extract<63:56>(v5543)
  t283 = extract<55:48>(v5543)
  t284 = extract<47:40>(v5543)
  t285 = extract<39:32>(v5543)
  t286 = extract<31:24>(v5543)
  t287 = extract<23:16>(v5543)
  t288 = extract<15:8>(v5543)
  t289 = extract<63:56>(v5625)
  t290 = extract<55:48>(v5625)
  t291 = extract<47:40>(v5625)
  t292 = extract<39:32>(v5625)
  t293 = extract<31:24>(v5625)
  t294 = extract<23:16>(v5625)
  t295 = extract<15:8>(v5625)
  t296 = extract<63:56>(v5678)
  t297 = extract<55:48>(v5678)
  t298 = extract<47:40>(v5678)
  t299 = extract<39:32>(v5678)
  t300 = extract<31:24>(v5678)
  t301 = extract<23:16>(v5678)
  t302 = extract<15:8>(v5678)
  t303 = extract<7:0>(v5909)
  t304 = (0x2 * extract<7:0>(v5909))
  t305 = (0x3 * extract<7:0>(v5909))
  t306 = (0x4 * extract<7:0>(v5909))
  t307 = (0x5 * extract<7:0>(v5909))
  t308 = (0x6 * extract<7:0>(v5909))
  t309 = (0x7 * extract<7:0>(v5909))
  t310 = (0x8 * extract<7:0>(v5909))
  t311 = (0x9 * extract<7:0>(v5909))
  t312 = (0xa * extract<7:0>(v5909))
  t313 = (0xb * extract<7:0>(v5909))
  t314 = (0xc * extract<7:0>(v5909))
  t315 = (0xd * extract<7:0>(v5909))
  t316 = (0xe * extract<7:0>(v5909))
  t317 = (0xf * extract<7:0>(v5909))
  t318 = (0x10 * extract<7:0>(v5909))
  t319 = (0x11 * extract<7:0>(v5909))
  t320 = (0x12 * extract<7:0>(v5909))
  t321 = (0x13 * extract<7:0>(v5909))
  t322 = (0x14 * extract<7:0>(v5909))
  t323 = (0x15 * extract<7:0>(v5909))
  t324 = (0x16 * extract<7:0>(v5909))
  t325 = (0x17 * extract<7:0>(v5909))
  t326 = (0x18 * extract<7:0>(v5909))
  t327 = (0x19 * extract<7:0>(v5909))
  t328 = (0x1a * extract<7:0>(v5909))
  t329 = (0x1b * extract<7:0>(v5909))
  t330 = (0x1c * extract<7:0>(v5909))
  t331 = (0x1d * extract<7:0>(v5909))
  t332 = (0x1e * extract<7:0>(v5909))
  t333 = (0x1f * extract<7:0>(v5909))
  t334 = (0x20 * extract<7:0>(v5909))
  t335 = (0x21 * extract<7:0>(v5909))
  t336 = (0x22 * extract<7:0>(v5909))
  t337 = (0x23 * extract<7:0>(v5909))
  t338 = (0x24 * extract<7:0>(v5909))
  t339 = (0x25 * extract<7:0>(v5909))
  t340 = (0x26 * extract<7:0>(v5909))
  t341 = (0x27 * extract<7:0>(v5909))
  t342 = (0x28 * extract<7:0>(v5909))
  t343 = (0x29 * extract<7:0>(v5909))
  t344 = (0x2a * extract<7:0>(v5909))
  t345 = (0x2b * extract<7:0>(v5909))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426f915c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e366df: mov rbp, rsp
    rbp = v2783;

    // 0x140e366e9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e366f1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140e366f9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140e36701: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140e36754: mov rdi, rax
    rdi = v2809;

    // 0x140e36757: and rdi, rsi
    rdi = t1;

    // 0x140e3675a: mov rcx, r8
    rcx = v2807;

    // 0x140e36760: mov rdx, rax
    rdx = v2809;

    // 0x140e36763: shr rdx, 0x1a
    rdx = t2;

    // 0x140e36767: and rdx, rsi
    rdx = t3;

    // 0x140e3676a: mov r10, r8
    r10 = v2807;

    // 0x140e3676d: mov r13, r8
    r13 = v2807;

    // 0x140e3677b: mov rsi, rdi
    rsi = v2906;

    // 0x140e36786: mov r15, rdi
    r15 = v2906;

    // 0x140e3678d: mov rbx, rdx
    rbx = v2931;

    // 0x140e36794: mov r8, r12
    r8 = v2673;

    // 0x140e3679b: mov r12, rbx
    r12 = v2988;

    // 0x140e367a2: add r12, r15
    r12 = v2982;

    // 0x140e367a9: mov r11, rsi
    r11 = v3022;

    // 0x140e367b0: add r11, r12
    r11 = v3014;

    // 0x140e367c3: mov r14, qword ptr [r8 + 0x88]
    r14 = v2058;

    // 0x140e367ce: lea r8, [r11 + r14]
    r8 = v3059;

    // 0x140e367d5: add r11, r11
    r11 = v3074;

    // 0x140e367d8: mov r9, r8
    r9 = v3072;

    // 0x140e367db: sub r8, r11
    r8 = v3072;

    // 0x140e367ec: shr rax, 0x34
    rax = t4;

    // 0x140e367fb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2883;

    // 0x140e367ff: mov r13, qword ptr [rbp - 0x40]
    r13 = v2841;

    // 0x140e36803: imul rcx, r13
    rcx = v3160;

    // 0x140e36815: mov r11, qword ptr [rbp - 8]
    r11 = v3035;

    // 0x140e3681c: and r9, rcx
    r9 = t5;

    // 0x140e3681f: mov rdx, r14
    rdx = v3059;

    // 0x140e36822: shr rdx, 0x24
    rdx = t6;

    // 0x140e36826: mov r10, rdi
    r10 = v3052;

    // 0x140e36846: shr r14, 0x23
    r14 = t7;

    // 0x140e36853: adc r10d, edx
    r10 = t8;

    // 0x140e36856: add r10d, eax
    r10 = t8;

    // 0x140e36859: and r8, rcx
    r8 = t9;

    // 0x140e3685f: sbb r10d, edi
    r10 = t8;

    // 0x140e36862: shl r10, 0x24
    r10 = t10;

    // 0x140e36866: or r10, r8
    r10 = t11;

    // 0x140e36877: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x140e3687b: mov rdi, rax
    rdi = v3367;

    // 0x140e3687e: xor rdi, rdx
    rdi = v3365;

    // 0x140e36885: mov rcx, rdi
    rcx = v3378;

    // 0x140e3688c: mov rsi, rdi
    rsi = v3378;

    // 0x140e368a0: mov r9, rax
    r9 = v3367;

    // 0x140e368a3: mov r15, rax
    r15 = v3367;

    // 0x140e368a6: xor r9, r8
    r9 = v3407;

    // 0x140e368ad: mov rcx, r9
    rcx = v3420;

    // 0x140e368b4: mov rax, r9
    rax = v3420;

    // 0x140e368e6: mov rdi, r15
    rdi = v3411;

    // 0x140e368e9: xor rdi, rsi
    rdi = v3488;

    // 0x140e368f0: mov rcx, rdi
    rcx = v3499;

    // 0x140e368f7: mov r8, rdi
    r8 = v3499;

    // 0x140e36922: mov r8, r15
    r8 = v3411;

    // 0x140e36925: xor r8, rsi
    r8 = v3555;

    // 0x140e3692c: mov rcx, r8
    rcx = v3566;

    // 0x140e36933: mov r9, r8
    r9 = v3566;

    // 0x140e36967: mov r8, r15
    r8 = v3411;

    // 0x140e3696a: xor r8, rdi
    r8 = v3638;

    // 0x140e36971: mov rcx, r8
    rcx = v3649;

    // 0x140e36978: mov r9, r8
    r9 = v3649;

    // 0x140e369b0: mov r12, qword ptr [rbp - 0x28]
    r12 = v2811;

    // 0x140e369c4: mov r8, r15
    r8 = v3411;

    // 0x140e369c7: xor r8, rsi
    r8 = v3747;

    // 0x140e369ce: mov rcx, r8
    rcx = v3758;

    // 0x140e369d5: mov rdi, r8
    rdi = v3758;

    // 0x140e369f0: mov r9, r15
    r9 = v3411;

    // 0x140e369f3: xor r9, r8
    r9 = v3798;

    // 0x140e369fa: mov rcx, r9
    rcx = v3809;

    // 0x140e36a01: mov rsi, r9
    rsi = v3809;

    // 0x140e36a1f: mov r9, r15
    r9 = v3411;

    // 0x140e36a22: xor r9, r8
    r9 = v3856;

    // 0x140e36a29: mov rcx, r9
    rcx = v3867;

    // 0x140e36a30: mov r10, r9
    r10 = v3867;

    // 0x140e36a37: shr r10, cl
    r10 = v3882;

    // 0x140e36a75: sub rdi, rax
    rdi = v3952;

    // 0x140e36a7f: imul rdi, r9
    rdi = v3962;

    // 0x140e36a94: mov r10, r15
    r10 = v3411;

    // 0x140e36a97: xor r10, r9
    r10 = v3983;

    // 0x140e36a9e: mov rcx, r10
    rcx = v3994;

    // 0x140e36aa5: mov r14, r10
    r14 = v3994;

    // 0x140e36ad0: mov r10, r8
    r10 = v4065;

    // 0x140e36ae0: mov r9, r15
    r9 = v3411;

    // 0x140e36ae3: xor r9, r8
    r9 = v4071;

    // 0x140e36aea: mov rcx, r9
    rcx = v4082;

    // 0x140e36af1: mov rbx, r9
    rbx = v4082;

    // 0x140e36b16: add rdi, rax
    rdi = v3970;

    // 0x140e36b19: mov rax, rbx
    rax = v4140;

    // 0x140e36b30: mov rbx, rcx
    rbx = v4186;

    // 0x140e36b45: mov r10, rcx
    r10 = v4209;

    // 0x140e36b48: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x140e36b4c: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140e36b5a: mov rdx, rcx
    rdx = v4215;

    // 0x140e36b5d: mov r8, rcx
    r8 = v4215;

    // 0x140e36b60: xor rdx, rax
    rdx = t12;

    // 0x140e36b63: imul rdx, rax
    rdx = t13;

    // 0x140e36b67: mov rcx, rdx
    rcx = v4230;

    // 0x140e36b6a: shr rcx, 0x3c
    rcx = t14;

    // 0x140e36b6e: mov rsi, rdx
    rsi = v4230;

    // 0x140e36b71: shr rsi, 0x20
    rsi = t15;

    // 0x140e36b75: shr rsi, cl
    rsi = t16;

    // 0x140e36b78: add rbx, rdi
    rbx = v4158;

    // 0x140e36b7b: xor rsi, rdx
    rsi = t17;

    // 0x140e36b7e: imul rsi, rax
    rsi = t18;

    // 0x140e36b8c: mov rdi, r8
    rdi = v4221;

    // 0x140e36b8f: mov r9, r8
    r9 = v4221;

    // 0x140e36b92: xor rdi, rdx
    rdi = t19;

    // 0x140e36b95: imul rdi, rdx
    rdi = t20;

    // 0x140e36b99: mov rcx, rdi
    rcx = v4291;

    // 0x140e36b9c: shr rcx, 0x3c
    rcx = t21;

    // 0x140e36ba0: mov rax, rdi
    rax = v4291;

    // 0x140e36ba3: shr rax, 0x20
    rax = t22;

    // 0x140e36ba7: shr rax, cl
    rax = t23;

    // 0x140e36baa: xor rax, rdi
    rax = t24;

    // 0x140e36bad: imul rax, rdx
    rax = t25;

    // 0x140e36bb1: xor rsi, rax
    rsi = t26;

    // 0x140e36bbe: xor rdx, rsi
    rdx = t27;

    // 0x140e36bcb: xor r8, rdi
    r8 = t28;

    // 0x140e36bce: imul r8, rdi
    r8 = t29;

    // 0x140e36bd2: mov rcx, r8
    rcx = v4356;

    // 0x140e36bd5: shr rcx, 0x3c
    rcx = t30;

    // 0x140e36bd9: mov rsi, r8
    rsi = v4356;

    // 0x140e36bdc: shr rsi, 0x20
    rsi = t31;

    // 0x140e36be0: shr rsi, cl
    rsi = t32;

    // 0x140e36be3: xor rsi, r8
    rsi = t33;

    // 0x140e36be6: imul rsi, rdi
    rsi = t34;

    // 0x140e36bea: xor rsi, rax
    rsi = t35;

    // 0x140e36bf7: mov r8, r9
    r8 = v4282;

    // 0x140e36bfa: mov r14, r9
    r14 = v4282;

    // 0x140e36c04: xor r8, rdi
    r8 = t36;

    // 0x140e36c07: imul r8, rdi
    r8 = t37;

    // 0x140e36c0b: mov rcx, r8
    rcx = v4427;

    // 0x140e36c0e: shr rcx, 0x3c
    rcx = t38;

    // 0x140e36c12: mov r9, r8
    r9 = v4427;

    // 0x140e36c15: shr r9, 0x20
    r9 = t39;

    // 0x140e36c19: shr r9, cl
    r9 = t40;

    // 0x140e36c26: xor rcx, rsi
    rcx = t41;

    // 0x140e36c29: or rcx, rdx
    rcx = t42;

    // 0x140e36c2c: xor r9, r8
    r9 = t43;

    // 0x140e36c2f: imul r9, rdi
    r9 = t44;

    // 0x140e36c33: xor r9, rax
    r9 = t45;

    // 0x140e36c40: xor rdx, r9
    rdx = t46;

    // 0x140e36c46: mov r11, r10
    r11 = v4211;

    // 0x140e36c56: mov rdi, rbx
    rdi = v4259;

    // 0x140e36c67: imul r8, rsi
    r8 = v4514;

    // 0x140e36c6b: mov r9, r8
    r9 = v4535;

    // 0x140e36c70: or rdx, rcx
    rdx = t47;

    // 0x140e36c73: sete sil
    rsi = t48;

    // 0x140e36c81: mov r8, r14
    r8 = v4407;

    // 0x140e36c84: xor r8, rdx
    r8 = t49;

    // 0x140e36c87: imul r8, rdx
    r8 = t50;

    // 0x140e36c8b: mov rcx, r8
    rcx = v4568;

    // 0x140e36c8e: shr rcx, 0x3c
    rcx = t51;

    // 0x140e36c92: mov rbx, r8
    rbx = v4568;

    // 0x140e36c95: shr rbx, 0x20
    rbx = t52;

    // 0x140e36c99: shr rbx, cl
    rbx = t53;

    // 0x140e36c9c: and r11d, esi
    r11 = t54;

    // 0x140e36ca3: xor rbx, r8
    rbx = t55;

    // 0x140e36ca6: imul rbx, rdx
    rbx = t56;

    // 0x140e36caa: xor rbx, rax
    rbx = t57;

    // 0x140e36cad: mov rdx, rbx
    rdx = v4627;

    // 0x140e36cb0: sub rdx, rdi
    rdx = t58;

    // 0x140e36cb3: mov r10, rdi
    r10 = v4512;

    // 0x140e36cba: sub rdx, r9
    rdx = t59;

    // 0x140e36cbd: mov r14, r9
    r14 = v4539;

    // 0x140e36cce: mov r8, r15
    r8 = v3411;

    // 0x140e36cd1: xor r8, rsi
    r8 = v4678;

    // 0x140e36cd8: mov rcx, r8
    rcx = v4689;

    // 0x140e36cdf: mov rdi, r8
    rdi = v4689;

    // 0x140e36cf3: add rax, rdx
    rax = t60;

    // 0x140e36d07: mov rsi, r15
    rsi = v3411;

    // 0x140e36d0a: xor rsi, rdx
    rsi = v4739;

    // 0x140e36d11: mov rcx, rsi
    rcx = v4750;

    // 0x140e36d18: mov r8, rsi
    r8 = v4750;

    // 0x140e36d43: mov r8, r15
    r8 = v3411;

    // 0x140e36d46: xor r8, rsi
    r8 = v4806;

    // 0x140e36d4d: mov rcx, r8
    rcx = v4817;

    // 0x140e36d54: mov r9, r8
    r9 = v4817;

    // 0x140e36d75: imul rax, r11
    rax = t61;

    // 0x140e36d80: mov rsi, r13
    rsi = v3162;

    // 0x140e36d86: lea r13, [r14 + rax]
    r13 = t62;

    // 0x140e36d8a: add r13, r10
    r13 = t63;

    // 0x140e36d97: sub r10, r13
    r10 = t64;

    // 0x140e36da2: imul r10, rax
    r10 = v4911;

    // 0x140e36db7: mov rdx, r15
    rdx = v3411;

    // 0x140e36dba: xor rdx, r11
    rdx = v4945;

    // 0x140e36dc1: mov rcx, rdx
    rcx = v4956;

    // 0x140e36dc8: mov rax, rdx
    rax = v4956;

    // 0x140e36dd2: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140e36dd6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e36dde: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e36dec: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e36dfb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140e36e07: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e36e13: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140e36e26: mov r15, qword ptr [rbp - 0x18]
    r15 = v3164;

    // 0x140e36e2a: mov r14, qword ptr [rbp - 8]
    r14 = v3347;

    // 0x140e36e5a: mov r8, r14
    r8 = v5130;

    // 0x140e36e5d: or r8, qword ptr [rbp - 0x10]
    r8 = v4919;

    // 0x140e36e61: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x140e36e65: mov rax, qword ptr [rbp - 8]
    rax = v3347;

    // 0x140e36e69: sub rax, rdx
    rax = v5148;

    // 0x140e36e6c: imul rax, r8
    rax = v5150;

    // 0x140e36e70: add rax, rdx
    rax = v5158;

    // 0x140e36e81: xor rdx, rsi
    rdx = v5181;

    // 0x140e36e88: mov rcx, rdx
    rcx = v5190;

    // 0x140e36e8f: mov rax, rdx
    rax = v5190;

    // 0x140e36eab: sub rax, qword ptr [rbp - 0x70]
    rax = t65;

    // 0x140e36eaf: sub rax, r10
    rax = t66;

    // 0x140e36ebc: add rcx, rax
    rcx = t67;

    // 0x140e36ebf: mov r15, qword ptr [rbp - 0x38]
    r15 = v4987;

    // 0x140e36ec3: add r13, r15
    r13 = t68;

    // 0x140e36ec6: add r13, r10
    r13 = t69;

    // 0x140e36ed3: add r11, r13
    r11 = t70;

    // 0x140e36eda: add r11, rcx
    r11 = v5299;

    // 0x140e36edd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4282;

    // 0x140e36ee4: sub r9, rcx
    r9 = t71;

    // 0x140e36ee7: imul r9, r8
    r9 = v5321;

    // 0x140e36eeb: add r9, rcx
    r9 = t72;

    // 0x140e36f01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2811;

    // 0x140e36f08: mov rax, qword ptr [rbp - 0x48]
    rax = v5000;

    // 0x140e36f0c: sub rcx, rax
    rcx = t73;

    // 0x140e36f19: add rdx, rcx
    rdx = t74;

    // 0x140e36f1c: imul rdx, r8
    rdx = v5386;

    // 0x140e36f20: add rdx, rax
    rdx = t75;

    // 0x140e36f28: mov rax, qword ptr [rbp - 8]
    rax = v5162;

    // 0x140e36f34: mov rax, qword ptr [rbp - 0x50]
    rax = v5054;

    // 0x140e36f38: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5028;

    // 0x140e36f3c: sub rdx, rax
    rdx = t76;

    // 0x140e36f3f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4522;

    // 0x140e36f46: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4598;

    // 0x140e36f4a: or r10, rdi
    r10 = t77;

    // 0x140e36f4d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3934;

    // 0x140e36f54: mov rcx, r13
    rcx = v5453;

    // 0x140e36f5b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4111;

    // 0x140e36f62: or rcx, r9
    rcx = v5457;

    // 0x140e36f65: or rcx, r10
    rcx = t78;

    // 0x140e36f68: or rcx, r14
    rcx = v5473;

    // 0x140e36f6b: imul rcx, rdx
    rcx = t79;

    // 0x140e36f6f: add rcx, rax
    rcx = t80;

    // 0x140e36f87: mov rax, qword ptr [rbp - 0x78]
    rax = v5041;

    // 0x140e36f8b: sub rcx, rax
    rcx = t81;

    // 0x140e36f98: add rdx, rcx
    rdx = t82;

    // 0x140e36f9b: imul rdx, r8
    rdx = v5531;

    // 0x140e36f9f: add rdx, rax
    rdx = t83;

    // 0x140e36fcc: add rcx, r15
    rcx = v5279;

    // 0x140e36fec: imul rsi, r10
    rsi = t84;

    // 0x140e36ff0: add rdx, rsi
    rdx = t85;

    // 0x140e37005: add rcx, rbx
    rcx = t86;

    // 0x140e37008: imul rcx, rdi
    rcx = t87;

    // 0x140e3700c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5015;

    // 0x140e37023: add rdx, rcx
    rdx = t88;

    // 0x140e37038: mov r8, r13
    r8 = v5453;

    // 0x140e3703b: imul rcx, r13
    rcx = v5697;

    // 0x140e37049: imul r8, rdx
    r8 = v5705;

    // 0x140e3705e: sub r8, rdx
    r8 = v5707;

    // 0x140e3706e: imul rsi, r10
    rsi = t89;

    // 0x140e37072: sub r8, rsi
    r8 = t90;

    // 0x140e3707f: add rdi, r8
    rdi = t91;

    // 0x140e37082: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5757;

    // 0x140e37087: sub r8, rdi
    r8 = t92;

    // 0x140e3708a: mov r9, r8
    r9 = v5769;

    // 0x140e37097: add r8, r9
    r8 = t93;

    // 0x140e370a1: add rcx, rdx
    rcx = v5793;

    // 0x140e370a4: add rcx, rsi
    rcx = t94;

    // 0x140e370a7: add rcx, rdi
    rcx = t95;

    // 0x140e370aa: add rcx, r8
    rcx = v5817;

    // 0x140e370b7: add rdx, rcx
    rdx = t96;

    // 0x140e370ba: add rdx, r11
    rdx = t97;

    // 0x140e370c4: pop rbp
    rbp = v2057;

    // 0x1403da4ec: mov rsp, r12
    rsp = v4985;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5333;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5398;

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
    rax = v5417;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5491;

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
    rdx = v5543;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403da4fc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee77 = t105;
    *(uint8_t*)0x7fff001fee76 = t106;
    *(uint8_t*)0x7fff001fee75 = t107;
    *(uint8_t*)0x7fff001fee74 = t108;
    *(uint8_t*)0x7fff001fee73 = t109;
    *(uint8_t*)0x7fff001fee72 = t110;
    *(uint8_t*)0x7fff001fee71 = t111;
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
    *(uint8_t*)0x7fff001fee97 = t112;
    *(uint8_t*)0x7fff001fee96 = t113;
    *(uint8_t*)0x7fff001fee95 = t114;
    *(uint8_t*)0x7fff001fee94 = t115;
    *(uint8_t*)0x7fff001fee93 = t116;
    *(uint8_t*)0x7fff001fee92 = t117;
    *(uint8_t*)0x7fff001fee91 = t118;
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
    *(uint8_t*)0x7fff001feecf = t119;
    *(uint8_t*)0x7fff001feece = t120;
    *(uint8_t*)0x7fff001feecd = t121;
    *(uint8_t*)0x7fff001feecc = t122;
    *(uint8_t*)0x7fff001feecb = t123;
    *(uint8_t*)0x7fff001feeca = t124;
    *(uint8_t*)0x7fff001feec9 = t125;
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
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001fef2f = t133;
    *(uint8_t*)0x7fff001fef2e = t134;
    *(uint8_t*)0x7fff001fef2d = t135;
    *(uint8_t*)0x7fff001fef2c = t136;
    *(uint8_t*)0x7fff001fef2b = t137;
    *(uint8_t*)0x7fff001fef2a = t138;
    *(uint8_t*)0x7fff001fef29 = t139;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t140;
    *(uint8_t*)0x7fff001fef3e = t141;
    *(uint8_t*)0x7fff001fef3d = t142;
    *(uint8_t*)0x7fff001fef3c = t143;
    *(uint8_t*)0x7fff001fef3b = t144;
    *(uint8_t*)0x7fff001fef3a = t145;
    *(uint8_t*)0x7fff001fef39 = t146;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t147;
    *(uint8_t*)0x7fff001fef46 = t148;
    *(uint8_t*)0x7fff001fef45 = t149;
    *(uint8_t*)0x7fff001fef44 = t150;
    *(uint8_t*)0x7fff001fef43 = t151;
    *(uint8_t*)0x7fff001fef42 = t152;
    *(uint8_t*)0x7fff001fef41 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef97 = t161;
    *(uint8_t*)0x7fff001fef96 = t162;
    *(uint8_t*)0x7fff001fef95 = t163;
    *(uint8_t*)0x7fff001fef94 = t164;
    *(uint8_t*)0x7fff001fef93 = t165;
    *(uint8_t*)0x7fff001fef92 = t166;
    *(uint8_t*)0x7fff001fef91 = t167;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t168;
    *(uint8_t*)0x7fff001fef9e = t169;
    *(uint8_t*)0x7fff001fef9d = t170;
    *(uint8_t*)0x7fff001fef9c = t171;
    *(uint8_t*)0x7fff001fef9b = t172;
    *(uint8_t*)0x7fff001fef9a = t173;
    *(uint8_t*)0x7fff001fef99 = t174;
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
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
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

    // 0x1403b6a9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426f916d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426f917b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426f9190: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e366de: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e36709: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xd5;
    *(uint8_t*)0x7fff001fee0e = 0x79;
    *(uint8_t*)0x7fff001fee0d = 0xc8;
    *(uint8_t*)0x7fff001fee0c = 0xd9;
    *(uint8_t*)0x7fff001fee0b = 0x39;
    *(uint8_t*)0x7fff001fee0a = 0xab;
    *(uint8_t*)0x7fff001fee09 = 0x57;
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x140e36719: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe3ee92d8e3d8f72;

    // 0x140e36720: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x140e3674b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140e36770: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140e36797: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140e367ca: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3035;

    // 0x140e36807: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v3164;

    // 0x140e3682f: cmp r15, r12
    *(bytes<0>*)<sym> = v2982;

    // 0x140e36836: cmp rdi, r12
    *(bytes<0>*)<sym> = v3052;

    // 0x140e36850: cmp r9, r11
    *(bytes<0>*)<sym> = v3190;

    // 0x140e36853: adc r10d, edx
    *(bytes<0>*)<sym> = t182;

    // 0x140e3685c: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e36869: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t183;
    *(uint8_t*)0x7fff001fee2e = t184;
    *(uint8_t*)0x7fff001fee2d = t185;
    *(uint8_t*)0x7fff001fee2c = t186;
    *(uint8_t*)0x7fff001fee2b = t187;
    *(uint8_t*)0x7fff001fee2a = t188;
    *(uint8_t*)0x7fff001fee29 = t189;
    *(uint64_t*)0x7fff001fee28 = v3347;

    // 0x140e36998: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x31c42e69fb269543;

    // 0x140e369b4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc5131af78fe6425c;

    // 0x140e36a64: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3934;

    // 0x140e36ac9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfed0e3f1a7a72dca;

    // 0x140e36afe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4111;

    // 0x140e36b0f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xe9;
    *(uint8_t*)0x7fff001fed8e = 0x9a;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xf7;
    *(uint8_t*)0x7fff001fed8a = 0xe6;
    *(uint8_t*)0x7fff001fed89 = 0xb2;
    *(uint64_t*)0x7fff001fed88 = v4140;

    // 0x140e36b3f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4118bcf665f4e280;

    // 0x140e36bfd: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t190;
    *(uint8_t*)0x7fff001feda6 = t191;
    *(uint8_t*)0x7fff001feda5 = t192;
    *(uint8_t*)0x7fff001feda4 = t193;
    *(uint8_t*)0x7fff001feda3 = t194;
    *(uint8_t*)0x7fff001feda2 = t195;
    *(uint8_t*)0x7fff001feda1 = t196;
    *(uint64_t*)0x7fff001feda0 = v4282;

    // 0x140e36c60: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4522;

    // 0x140e36c9c: and r11d, esi
    *(bytes<0>*)<sym> = t197;

    // 0x140e36c9f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t198;
    *(uint8_t*)0x7fff001fedb6 = t199;
    *(uint8_t*)0x7fff001fedb5 = t200;
    *(uint8_t*)0x7fff001fedb4 = t201;
    *(uint8_t*)0x7fff001fedb3 = t202;
    *(uint8_t*)0x7fff001fedb2 = t203;
    *(uint8_t*)0x7fff001fedb1 = t204;
    *(uint64_t*)0x7fff001fedb0 = v4598;

    // 0x140e36cb6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x94;
    *(uint8_t*)0x7fff001fedde = 0xac;
    *(uint8_t*)0x7fff001feddd = 0x76;
    *(uint8_t*)0x7fff001feddc = 0xf1;
    *(uint8_t*)0x7fff001feddb = 0x73;
    *(uint8_t*)0x7fff001fedda = 0xd8;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x140e36cc0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x2;
    *(uint8_t*)0x7fff001fedce = 0x2b;
    *(uint8_t*)0x7fff001fedcd = 0x9b;
    *(uint8_t*)0x7fff001fedcc = 0x84;
    *(uint8_t*)0x7fff001fedcb = 0x61;
    *(uint8_t*)0x7fff001fedca = 0x18;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v4539;

    // 0x140e36d79: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t205;
    *(uint8_t*)0x7fff001fedc6 = t206;
    *(uint8_t*)0x7fff001fedc5 = t207;
    *(uint8_t*)0x7fff001fedc4 = t208;
    *(uint8_t*)0x7fff001fedc3 = t209;
    *(uint8_t*)0x7fff001fedc2 = t210;
    *(uint8_t*)0x7fff001fedc1 = t211;
    *(uint64_t*)0x7fff001fedc0 = v4873;

    // 0x140e36d9e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4919;

    // 0x140e36dda: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x9e;
    *(uint8_t*)0x7fff001fedfe = 0x98;
    *(uint8_t*)0x7fff001fedfd = 0xb8;
    *(uint8_t*)0x7fff001fedfc = 0x99;
    *(uint8_t*)0x7fff001fedfb = 0xa6;
    *(uint8_t*)0x7fff001fedfa = 0x4;
    *(uint8_t*)0x7fff001fedf9 = 0xcd;
    *(uint64_t*)0x7fff001fedf8 = v4987;

    // 0x140e36de3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t212;
    *(uint8_t*)0x7fff001fedee = t213;
    *(uint8_t*)0x7fff001feded = t214;
    *(uint8_t*)0x7fff001fedec = t215;
    *(uint8_t*)0x7fff001fedeb = t216;
    *(uint8_t*)0x7fff001fedea = t217;
    *(uint8_t*)0x7fff001fede9 = t218;
    *(uint64_t*)0x7fff001fede8 = v5000;

    // 0x140e36df4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v5015;

    // 0x140e36e03: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t219;
    *(uint8_t*)0x7fff001fedd6 = t220;
    *(uint8_t*)0x7fff001fedd5 = t221;
    *(uint8_t*)0x7fff001fedd4 = t222;
    *(uint8_t*)0x7fff001fedd3 = t223;
    *(uint8_t*)0x7fff001fedd2 = t224;
    *(uint8_t*)0x7fff001fedd1 = t225;
    *(uint64_t*)0x7fff001fedd0 = v5028;

    // 0x140e36e0f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t226;
    *(uint8_t*)0x7fff001fedbe = t227;
    *(uint8_t*)0x7fff001fedbd = t228;
    *(uint8_t*)0x7fff001fedbc = t229;
    *(uint8_t*)0x7fff001fedbb = t230;
    *(uint8_t*)0x7fff001fedba = t231;
    *(uint8_t*)0x7fff001fedb9 = t232;
    *(uint64_t*)0x7fff001fedb8 = v5041;

    // 0x140e36e1b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x39;
    *(uint8_t*)0x7fff001fede6 = 0x54;
    *(uint8_t*)0x7fff001fede5 = 0x18;
    *(uint8_t*)0x7fff001fede4 = 0xbc;
    *(uint8_t*)0x7fff001fede3 = 0xf4;
    *(uint8_t*)0x7fff001fede2 = 0x28;
    *(uint8_t*)0x7fff001fede1 = 0x95;
    *(uint64_t*)0x7fff001fede0 = v5054;

    // 0x140e36e2e: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = t233;
    *(uint8_t*)0x7fff001ff00e = t234;
    *(uint8_t*)0x7fff001ff00d = t235;
    *(uint8_t*)0x7fff001ff00c = t236;
    *(uint8_t*)0x7fff001ff00b = t237;
    *(uint8_t*)0x7fff001ff00a = t238;
    *(uint8_t*)0x7fff001ff009 = t239;
    *(uint64_t*)0x7fff001ff008 = v5071;

    // 0x140e36e4c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4bc052da9281183e;

    // 0x140e36e73: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2e = t241;
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2c = t243;
    *(uint8_t*)0x7fff001fee2b = t244;
    *(uint8_t*)0x7fff001fee2a = t245;
    *(uint8_t*)0x7fff001fee29 = t246;
    *(uint64_t*)0x7fff001fee28 = v5162;

    // 0x140e36eee: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t247;
    *(uint8_t*)0x7fff001fee46 = t248;
    *(uint8_t*)0x7fff001fee45 = t249;
    *(uint8_t*)0x7fff001fee44 = t250;
    *(uint8_t*)0x7fff001fee43 = t251;
    *(uint8_t*)0x7fff001fee42 = t252;
    *(uint8_t*)0x7fff001fee41 = t253;
    *(uint64_t*)0x7fff001fee40 = v5311;

    // 0x140e36ef2: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v5333;

    // 0x140e36f23: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v5398;

    // 0x140e36f2c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
    *(uint64_t*)0x7fff001fef30 = v5417;

    // 0x140e36f72: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
    *(uint64_t*)0x7fff001fef40 = v5491;

    // 0x140e36fa2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
    *(uint64_t*)0x7fff001fefb0 = v5543;

    // 0x140e36ff3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t289;
    *(uint8_t*)0x7fff001fefde = t290;
    *(uint8_t*)0x7fff001fefdd = t291;
    *(uint8_t*)0x7fff001fefdc = t292;
    *(uint8_t*)0x7fff001fefdb = t293;
    *(uint8_t*)0x7fff001fefda = t294;
    *(uint8_t*)0x7fff001fefd9 = t295;
    *(uint64_t*)0x7fff001fefd8 = v5625;

    // 0x140e37026: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t296;
    *(uint8_t*)0x7fff001fefe6 = t297;
    *(uint8_t*)0x7fff001fefe5 = t298;
    *(uint8_t*)0x7fff001fefe4 = t299;
    *(uint8_t*)0x7fff001fefe3 = t300;
    *(uint8_t*)0x7fff001fefe2 = t301;
    *(uint8_t*)0x7fff001fefe1 = t302;
    *(uint64_t*)0x7fff001fefe0 = v5678;

    // 0x1403da4ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x1403da4f4;

    // 0x1403da4fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x1403da500;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;
```
