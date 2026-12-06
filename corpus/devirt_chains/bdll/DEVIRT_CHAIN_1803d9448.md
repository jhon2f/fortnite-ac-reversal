# Devirtualized pseudocode — chain bdll_1803d9448

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9448` |
| seed | `0x7e118a60c7e25f5a` |
| insns_emulated | `1165` |
| expected_insns | `1073` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 1306 |
| stmts after lifting | 2342 |
| constant-only writes before fold | 1413 |
| constant-only writes after fold  | 1413 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 737 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xaac0f97aef5dd345
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3570 - v3572)
    t3 = (v3735 + v3797)
    t4 = (v3818 + v3799)
    t5 = -(v3797)
    t6 = (v4024 - v4015)
    t7 = (v4040 + v4032)
    t8 = (v4157 + v3797)
    t9 = (v4159 + v4078)
   t10 = (v4229 - v4231)
   t11 = (v4233 - v4258)
   t12 = (v4273 + v4265)
   t13 = (v4258 + v4231)
   t14 = (v6249 * v6251)
   t15 = (v6253 - v3735)
   t16 = (v6265 + v6257)
   t17 = (v6275 * v6251)
   t18 = (v6277 - v4015)
   t19 = (v6289 + v6281)
   t20 = (v6426 * v6428)
   t21 = (v6428 + v6401)
   t22 = (v6430 + v6401)
   t23 = (v6401 + v6251)
   t24 = (v6495 * v6497)
   t25 = (v6786 * v6788)
   t26 = (v6788 + v6794)
   t27 = (v6796 + v6778)
   t28 = (v6790 + v6778)
   t29 = (v6820 - v6867)
   t30 = (v6804 - v6867)
   t31 = (v6867 + v6716)
   t32 = (v6716 - v6917)
   t33 = (v6939 * v6941)
   t34 = (v6941 - v6931)
   t35 = (v6943 - v6931)
   t36 = (v6733 - v7108)
   t37 = (v7110 + v6726)
   t38 = (v7136 + v7128)
   t39 = (v7150 * v7152)
   t40 = (v7152 - v7108)
   t41 = (v7176 + v7184)
   t42 = (v7184 - v7166)
   t43 = (v7154 + v7194)
   t44 = (v7441 * v7443)
   t45 = (v7443 + v7449)
   t46 = (v7451 + v7433)
   t47 = (v7445 + v7433)
   t48 = (v7461 - v7471)
   t49 = (v7486 + v7449)
   t50 = (v2909 + v6401)
   t51 = (v7453 - v7935)
   t52 = (v7935 + v6735)
   t53 = (v7975 + v7973)
   t54 = (v8075 + v8077)
   t55 = (v8528 * v8526)
   t56 = (v8534 >> 0x20)
   t57 = (v8543 >> 0x3c)
   t58 = (v8536 >> (zext<64>(extract<7:0>(v8545)) & 0x3f))
   t59 = (v8552 ^ v8530)
   t60 = (v8559 * v8526)
   t61 = (v8566 ^ v8524)
   t62 = (v8577 * v8570)
   t63 = (v8583 ^ v8579)
   t64 = (v8570 * v8600)
   t65 = (v8606 ^ v8602)
   t66 = (v8625 * v8522)
   t67 = extract<127:64>((zext<?>(v8625) * zext<?>(v8522)))
   t68 = extract<63:0>(bvudiv(concat(v8628, v8627), 0x0))
   t69 = extract<63:0>(bvurem(concat(v8628, v8627), 0x0))
   t70 = extract<63:56>(v2059)
   t71 = extract<55:48>(v2059)
   t72 = extract<47:40>(v2059)
   t73 = extract<39:32>(v2059)
   t74 = extract<31:24>(v2059)
   t75 = extract<23:16>(v2059)
   t76 = extract<15:8>(v2059)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2049)
   t99 = extract<55:48>(v2049)
  t100 = extract<47:40>(v2049)
  t101 = extract<39:32>(v2049)
  t102 = extract<31:24>(v2049)
  t103 = extract<23:16>(v2049)
  t104 = extract<15:8>(v2049)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2247)
  t127 = extract<55:48>(v2247)
  t128 = extract<47:40>(v2247)
  t129 = extract<39:32>(v2247)
  t130 = extract<31:24>(v2247)
  t131 = extract<23:16>(v2247)
  t132 = extract<15:8>(v2247)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2805)
  t155 = extract<55:48>(v2805)
  t156 = extract<47:40>(v2805)
  t157 = extract<39:32>(v2805)
  t158 = extract<31:24>(v2805)
  t159 = extract<23:16>(v2805)
  t160 = extract<15:8>(v2805)
  t161 = extract<63:56>(v2909)
  t162 = extract<55:48>(v2909)
  t163 = extract<47:40>(v2909)
  t164 = extract<39:32>(v2909)
  t165 = extract<31:24>(v2909)
  t166 = extract<23:16>(v2909)
  t167 = extract<15:8>(v2909)
  t168 = extract<63:56>(v2932)
  t169 = extract<55:48>(v2932)
  t170 = extract<47:40>(v2932)
  t171 = extract<39:32>(v2932)
  t172 = extract<31:24>(v2932)
  t173 = extract<23:16>(v2932)
  t174 = extract<15:8>(v2932)
  t175 = extract<63:56>(v2982)
  t176 = extract<55:48>(v2982)
  t177 = extract<47:40>(v2982)
  t178 = extract<39:32>(v2982)
  t179 = extract<31:24>(v2982)
  t180 = extract<23:16>(v2982)
  t181 = extract<15:8>(v2982)
  t182 = extract<63:56>(v2995)
  t183 = extract<55:48>(v2995)
  t184 = extract<47:40>(v2995)
  t185 = extract<39:32>(v2995)
  t186 = extract<31:24>(v2995)
  t187 = extract<23:16>(v2995)
  t188 = extract<15:8>(v2995)
  t189 = extract<63:56>(v3008)
  t190 = extract<55:48>(v3008)
  t191 = extract<47:40>(v3008)
  t192 = extract<39:32>(v3008)
  t193 = extract<31:24>(v3008)
  t194 = extract<23:16>(v3008)
  t195 = extract<15:8>(v3008)
  t196 = extract<63:56>(v3021)
  t197 = extract<55:48>(v3021)
  t198 = extract<47:40>(v3021)
  t199 = extract<39:32>(v3021)
  t200 = extract<31:24>(v3021)
  t201 = extract<23:16>(v3021)
  t202 = extract<15:8>(v3021)
  t203 = extract<63:56>(v3047)
  t204 = extract<55:48>(v3047)
  t205 = extract<47:40>(v3047)
  t206 = extract<39:32>(v3047)
  t207 = extract<31:24>(v3047)
  t208 = extract<23:16>(v3047)
  t209 = extract<15:8>(v3047)
  t210 = extract<63:56>(v3060)
  t211 = extract<55:48>(v3060)
  t212 = extract<47:40>(v3060)
  t213 = extract<39:32>(v3060)
  t214 = extract<31:24>(v3060)
  t215 = extract<23:16>(v3060)
  t216 = extract<15:8>(v3060)
  t217 = extract<63:56>(v3073)
  t218 = extract<55:48>(v3073)
  t219 = extract<47:40>(v3073)
  t220 = extract<39:32>(v3073)
  t221 = extract<31:24>(v3073)
  t222 = extract<23:16>(v3073)
  t223 = extract<15:8>(v3073)
  t224 = extract<63:56>(v3099)
  t225 = extract<55:48>(v3099)
  t226 = extract<47:40>(v3099)
  t227 = extract<39:32>(v3099)
  t228 = extract<31:24>(v3099)
  t229 = extract<23:16>(v3099)
  t230 = extract<15:8>(v3099)
  t231 = extract<63:56>(v3799)
  t232 = extract<55:48>(v3799)
  t233 = extract<47:40>(v3799)
  t234 = extract<39:32>(v3799)
  t235 = extract<31:24>(v3799)
  t236 = extract<23:16>(v3799)
  t237 = extract<15:8>(v3799)
  t238 = extract<63:56>(v3820)
  t239 = extract<55:48>(v3820)
  t240 = extract<47:40>(v3820)
  t241 = extract<39:32>(v3820)
  t242 = extract<31:24>(v3820)
  t243 = extract<23:16>(v3820)
  t244 = extract<15:8>(v3820)
  t245 = extract<63:56>(v3839)
  t246 = extract<55:48>(v3839)
  t247 = extract<47:40>(v3839)
  t248 = extract<39:32>(v3839)
  t249 = extract<31:24>(v3839)
  t250 = extract<23:16>(v3839)
  t251 = extract<15:8>(v3839)
  t252 = extract<63:56>(v4042)
  t253 = extract<55:48>(v4042)
  t254 = extract<47:40>(v4042)
  t255 = extract<39:32>(v4042)
  t256 = extract<31:24>(v4042)
  t257 = extract<23:16>(v4042)
  t258 = extract<15:8>(v4042)
  t259 = extract<63:56>(v4167)
  t260 = extract<55:48>(v4167)
  t261 = extract<47:40>(v4167)
  t262 = extract<39:32>(v4167)
  t263 = extract<31:24>(v4167)
  t264 = extract<23:16>(v4167)
  t265 = extract<15:8>(v4167)
  t266 = extract<63:56>(v4206)
  t267 = extract<55:48>(v4206)
  t268 = extract<47:40>(v4206)
  t269 = extract<39:32>(v4206)
  t270 = extract<31:24>(v4206)
  t271 = extract<23:16>(v4206)
  t272 = extract<15:8>(v4206)
  t273 = extract<63:56>((v2909 + v6401))
  t274 = extract<55:48>((v2909 + v6401))
  t275 = extract<47:40>((v2909 + v6401))
  t276 = extract<39:32>((v2909 + v6401))
  t277 = extract<31:24>((v2909 + v6401))
  t278 = extract<23:16>((v2909 + v6401))
  t279 = extract<15:8>((v2909 + v6401))
  t280 = extract<63:56>(v6434)
  t281 = extract<55:48>(v6434)
  t282 = extract<47:40>(v6434)
  t283 = extract<39:32>(v6434)
  t284 = extract<31:24>(v6434)
  t285 = extract<23:16>(v6434)
  t286 = extract<15:8>(v6434)
  t287 = extract<63:56>(v6871)
  t288 = extract<55:48>(v6871)
  t289 = extract<47:40>(v6871)
  t290 = extract<39:32>(v6871)
  t291 = extract<31:24>(v6871)
  t292 = extract<23:16>(v6871)
  t293 = extract<15:8>(v6871)
  t294 = extract<63:56>(v6890)
  t295 = extract<55:48>(v6890)
  t296 = extract<47:40>(v6890)
  t297 = extract<39:32>(v6890)
  t298 = extract<31:24>(v6890)
  t299 = extract<23:16>(v6890)
  t300 = extract<15:8>(v6890)
  t301 = extract<63:56>(v7087)
  t302 = extract<55:48>(v7087)
  t303 = extract<47:40>(v7087)
  t304 = extract<39:32>(v7087)
  t305 = extract<31:24>(v7087)
  t306 = extract<23:16>(v7087)
  t307 = extract<15:8>(v7087)
  t308 = extract<63:56>(v7410)
  t309 = extract<55:48>(v7410)
  t310 = extract<47:40>(v7410)
  t311 = extract<39:32>(v7410)
  t312 = extract<31:24>(v7410)
  t313 = extract<23:16>(v7410)
  t314 = extract<15:8>(v7410)
  t315 = extract<63:56>(v7471)
  t316 = extract<55:48>(v7471)
  t317 = extract<47:40>(v7471)
  t318 = extract<39:32>(v7471)
  t319 = extract<31:24>(v7471)
  t320 = extract<23:16>(v7471)
  t321 = extract<15:8>(v7471)
  t322 = extract<63:56>(v7523)
  t323 = extract<55:48>(v7523)
  t324 = extract<47:40>(v7523)
  t325 = extract<39:32>(v7523)
  t326 = extract<31:24>(v7523)
  t327 = extract<23:16>(v7523)
  t328 = extract<15:8>(v7523)
  t329 = extract<63:56>(v7989)
  t330 = extract<55:48>(v7989)
  t331 = extract<47:40>(v7989)
  t332 = extract<39:32>(v7989)
  t333 = extract<31:24>(v7989)
  t334 = extract<23:16>(v7989)
  t335 = extract<15:8>(v7989)
  t336 = extract<63:56>(v8115)
  t337 = extract<55:48>(v8115)
  t338 = extract<47:40>(v8115)
  t339 = extract<39:32>(v8115)
  t340 = extract<31:24>(v8115)
  t341 = extract<23:16>(v8115)
  t342 = extract<15:8>(v8115)
  t343 = extract<63:56>(v8234)
  t344 = extract<55:48>(v8234)
  t345 = extract<47:40>(v8234)
  t346 = extract<39:32>(v8234)
  t347 = extract<31:24>(v8234)
  t348 = extract<23:16>(v8234)
  t349 = extract<15:8>(v8234)
  t350 = extract<63:56>(v8450)
  t351 = extract<55:48>(v8450)
  t352 = extract<47:40>(v8450)
  t353 = extract<39:32>(v8450)
  t354 = extract<31:24>(v8450)
  t355 = extract<23:16>(v8450)
  t356 = extract<15:8>(v8450)
  t357 = extract<63:56>(v8408)
  t358 = extract<55:48>(v8408)
  t359 = extract<47:40>(v8408)
  t360 = extract<39:32>(v8408)
  t361 = extract<31:24>(v8408)
  t362 = extract<23:16>(v8408)
  t363 = extract<15:8>(v8408)
  t364 = extract<63:56>(v8442)
  t365 = extract<55:48>(v8442)
  t366 = extract<47:40>(v8442)
  t367 = extract<39:32>(v8442)
  t368 = extract<31:24>(v8442)
  t369 = extract<23:16>(v8442)
  t370 = extract<15:8>(v8442)
  t371 = (v8436 & v8585)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181103ce2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18142e968: mov rbp, rsp
    rbp = v2770;

    // 0x18142e972: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18142e97d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18142e985: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18142e994: mov rax, rdx
    rax = v2809;

    // 0x18142e997: mov r13, rdx
    r13 = v2809;

    // 0x18142e99a: sub rax, rcx
    rax = t1;

    // 0x18142e99d: mov rdx, rcx
    rdx = v2805;

    // 0x18142e9f5: mov r8, rdi
    r8 = v2905;

    // 0x18142e9f8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18142ea0e: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18142ea25: or rcx, rsi
    rcx = v2853;

    // 0x18142ea2c: mov rbx, rsi
    rbx = v2853;

    // 0x18142ea33: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x18142ea38: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18142ea44: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18142ea53: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18142ea5f: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18142ea6b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18142ea7a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18142ea89: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18142ea95: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18142eaa4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18142eab0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18142eaca: mov rsi, rdi
    rsi = v3112;

    // 0x18142eade: mov r15, rsi
    r15 = v3151;

    // 0x18142eae5: or rax, r15
    rax = v3118;

    // 0x18142eae8: mov r15, rdi
    r15 = v3112;

    // 0x18142eb14: or rsi, rax
    rsi = v3210;

    // 0x18142eb17: mov rax, r13
    rax = v2813;

    // 0x18142eb1d: mov r11, rax
    r11 = v3235;

    // 0x18142eb37: mov r13, rdi
    r13 = v3112;

    // 0x18142eb52: or rdx, r13
    rdx = v3271;

    // 0x18142eb55: mov r12, rdi
    r12 = v3112;

    // 0x18142eb74: or r15, r12
    r15 = v3360;

    // 0x18142eb7a: lea rcx, [r11 + rsi]
    rcx = v3226;

    // 0x18142eb7e: sub r15, r11
    r15 = v3381;

    // 0x18142eb81: sub rax, r11
    rax = v3235;

    // 0x18142eb88: add rcx, r15
    rcx = v3389;

    // 0x18142eb8b: sub rax, r15
    rax = v3399;

    // 0x18142ebcc: add rsi, r11
    rsi = v3473;

    // 0x18142ebcf: mov r13, rbx
    r13 = v2974;

    // 0x18142ec15: add rcx, rdx
    rcx = v3548;

    // 0x18142ec1f: mov rax, rsi
    rax = v3568;

    // 0x18142ec22: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3008;

    // 0x18142ec26: sub rax, rdx
    rax = t2;

    // 0x18142ec29: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2956;

    // 0x18142ec42: mov rdx, rsi
    rdx = v3568;

    // 0x18142ec58: mov rdx, rcx
    rdx = v3628;

    // 0x18142ec6f: sub rsi, rdx
    rsi = v3651;

    // 0x18142ec7f: sub rcx, rdx
    rcx = v3628;

    // 0x18142ec85: add rax, rdx
    rax = v3685;

    // 0x18142ec8c: sub rcx, r11
    rcx = v3677;

    // 0x18142ec8f: add rax, r11
    rax = v3693;

    // 0x18142ec96: add rax, rcx
    rax = v3713;

    // 0x18142ecce: mov rcx, rdx
    rcx = v3772;

    // 0x18142ecd5: mov r15, qword ptr [rbp - 0x18]
    r15 = v3060;

    // 0x18142ecd9: add rsi, r15
    rsi = t3;

    // 0x18142eced: add rdx, rsi
    rdx = t4;

    // 0x18142ecf7: add rcx, rdx
    rcx = v3820;

    // 0x18142ed36: add rax, rcx
    rax = v3862;

    // 0x18142ed6a: sub rcx, rdx
    rcx = v3948;

    // 0x18142ed84: add rax, rdx
    rax = v3974;

    // 0x18142ed8b: add rax, rsi
    rax = v3993;

    // 0x18142ed9b: mov rcx, qword ptr [rbp - 8]
    rcx = v3086;

    // 0x18142ed9f: sub rcx, r15
    rcx = t5;

    // 0x18142eda2: sub rcx, rdx
    rcx = t6;

    // 0x18142edaf: add rsi, rcx
    rsi = t7;

    // 0x18142edc9: mov r12, rdx
    r12 = v4015;

    // 0x18142ede4: mov rcx, rsi
    rcx = v4042;

    // 0x18142edeb: sub rdx, rcx
    rdx = v4093;

    // 0x18142edf6: sub rsi, rcx
    rsi = v4042;

    // 0x18142edf9: sub rsi, rdx
    rsi = v4141;

    // 0x18142ee06: add r11, r15
    r11 = t8;

    // 0x18142ee09: add r11, r12
    r11 = t9;

    // 0x18142ee13: add rcx, r11
    rcx = v4167;

    // 0x18142ee16: add rcx, rdx
    rcx = v4186;

    // 0x18142ee1d: add rcx, rsi
    rcx = v4194;

    // 0x18142ee35: mov rcx, rsi
    rcx = v4227;

    // 0x18142ee38: mov r15, qword ptr [rbp - 0x28]
    r15 = v3099;

    // 0x18142ee3c: sub rcx, r15
    rcx = t10;

    // 0x18142ee54: sub rcx, rbx
    rcx = t11;

    // 0x18142ee61: add rax, rcx
    rax = t12;

    // 0x18142ee64: mov rcx, rax
    rcx = v4275;

    // 0x18142ee7b: sub rdx, rcx
    rdx = v4298;

    // 0x18142ee8b: sub rax, rcx
    rax = v4275;

    // 0x18142ee8e: add rbx, r15
    rbx = t13;

    // 0x18142ee91: add rbx, rcx
    rbx = v4332;

    // 0x18142ee98: sub rax, r11
    rax = v4324;

    // 0x18142ee9b: add rbx, r11
    rbx = v4340;

    // 0x18142eea2: mov r8, r13
    r8 = v3493;

    // 0x18142eea9: add rbx, rax
    rbx = v4360;

    // 0x18142eeb9: mov rdx, r14
    rdx = v2980;

    // 0x18142eecc: mov r15, rdi
    r15 = v3112;

    // 0x18142eecf: xor r15, rax
    r15 = v4420;

    // 0x18142eed6: mov rcx, r15
    rcx = v4431;

    // 0x18142eedd: mov r11, r15
    r11 = v4431;

    // 0x18142eef4: mov rsi, rcx
    rsi = v4462;

    // 0x18142ef08: mov r15, rdi
    r15 = v3112;

    // 0x18142ef0b: xor r15, rax
    r15 = v4483;

    // 0x18142ef12: mov rcx, r15
    rcx = v4494;

    // 0x18142ef19: mov r14, r15
    r14 = v4494;

    // 0x18142ef2d: mov r12, rdi
    r12 = v3112;

    // 0x18142ef30: xor r12, rdx
    r12 = v4523;

    // 0x18142ef37: mov rcx, r12
    rcx = v4534;

    // 0x18142ef3e: mov r13, r12
    r13 = v4534;

    // 0x18142ef70: mov rdx, rdi
    rdx = v3112;

    // 0x18142ef73: xor rdx, rax
    rdx = v4601;

    // 0x18142ef7a: mov rcx, rdx
    rcx = v4612;

    // 0x18142ef81: mov r15, rdx
    r15 = v4612;

    // 0x18142efd5: mov r12, rdi
    r12 = v3112;

    // 0x18142efd8: xor r12, rdx
    r12 = v4727;

    // 0x18142efdf: mov rcx, r12
    rcx = v4738;

    // 0x18142efe6: mov r13, r12
    r13 = v4738;

    // 0x18142f012: mov r14, rcx
    r14 = v4799;

    // 0x18142f023: mov rsi, qword ptr [rbp - 8]
    rsi = v3086;

    // 0x18142f027: mov rdx, rsi
    rdx = v4821;

    // 0x18142f02a: xor rdx, r12
    rdx = v4819;

    // 0x18142f031: mov rcx, rdx
    rcx = v4832;

    // 0x18142f038: mov r15, rdx
    r15 = v4832;

    // 0x18142f04f: mov r13, rsi
    r13 = v4821;

    // 0x18142f052: xor r13, rdx
    r13 = v4868;

    // 0x18142f059: mov rcx, r13
    rcx = v4879;

    // 0x18142f060: mov r11, r13
    r11 = v4879;

    // 0x18142f082: mov r12, rsi
    r12 = v4821;

    // 0x18142f085: xor r12, rdx
    r12 = v4930;

    // 0x18142f08c: mov rcx, r12
    rcx = v4941;

    // 0x18142f093: mov r13, r12
    r13 = v4941;

    // 0x18142f0d9: sub r15, rax
    r15 = v5030;

    // 0x18142f0f0: mov r14, rsi
    r14 = v4821;

    // 0x18142f0f3: xor r14, r12
    r14 = v5053;

    // 0x18142f0fa: mov rcx, r14
    rcx = v5064;

    // 0x18142f101: mov r13, r14
    r13 = v5064;

    // 0x18142f12a: mov r13, rdx
    r13 = v5135;

    // 0x18142f13b: mov r14, rsi
    r14 = v4821;

    // 0x18142f13e: xor r14, r8
    r14 = v5141;

    // 0x18142f145: mov rcx, r14
    rcx = v5152;

    // 0x18142f14c: mov r12, r14
    r12 = v5152;

    // 0x18142f167: add r15, rax
    r15 = v5006;

    // 0x18142f16a: sub r12, r15
    r12 = v5210;

    // 0x18142f184: mov r8, rdi
    r8 = v3112;

    // 0x18142f187: xor r8, rdx
    r8 = v5243;

    // 0x18142f18e: mov rcx, r8
    rcx = v5254;

    // 0x18142f195: mov r11, r8
    r11 = v5254;

    // 0x18142f1a3: add rax, r15
    rax = v5217;

    // 0x18142f1b7: mov r14, rdi
    r14 = v3112;

    // 0x18142f1ba: xor r14, rdx
    r14 = v5306;

    // 0x18142f1c1: mov rcx, r14
    rcx = v5317;

    // 0x18142f1c8: mov r8, r14
    r8 = v5317;

    // 0x18142f1e6: mov r14, rdi
    r14 = v3112;

    // 0x18142f1e9: xor r14, rdx
    r14 = v5364;

    // 0x18142f1f0: mov rcx, r14
    rcx = v5375;

    // 0x18142f1f7: mov r15, r14
    r15 = v5375;

    // 0x18142f228: mov rsi, r9
    rsi = v2807;

    // 0x18142f232: mov r10, qword ptr [rbp - 0x30]
    r10 = v2907;

    // 0x18142f243: sub r13, rax
    r13 = v5464;

    // 0x18142f268: mov r11, rdi
    r11 = v3112;

    // 0x18142f26b: xor r11, r10
    r11 = v5507;

    // 0x18142f272: mov rcx, r11
    rcx = v5518;

    // 0x18142f279: mov r14, r11
    r14 = v5518;

    // 0x18142f2aa: mov r15, r10
    r15 = v5581;

    // 0x18142f2bb: xor rdi, rdx
    rdi = v5601;

    // 0x18142f2c2: mov rcx, rdi
    rcx = v5610;

    // 0x18142f2c9: mov r10, rdi
    r10 = v5610;

    // 0x18142f2e4: mov rcx, r10
    rcx = v5650;

    // 0x18142f2e7: sub rcx, rax
    rcx = v5668;

    // 0x18142f2ea: sub rcx, r13
    rcx = v5670;

    // 0x18142f304: mov r9, qword ptr [rbp - 8]
    r9 = v3086;

    // 0x18142f308: mov rdi, r9
    rdi = v5698;

    // 0x18142f30b: xor rdi, r11
    rdi = v5696;

    // 0x18142f312: mov rcx, rdi
    rcx = v5709;

    // 0x18142f319: mov r10, rdi
    r10 = v5709;

    // 0x18142f330: mov r14, r9
    r14 = v5698;

    // 0x18142f333: xor r14, rdi
    r14 = v5745;

    // 0x18142f33a: mov rcx, r14
    rcx = v5756;

    // 0x18142f341: mov r8, r14
    r8 = v5756;

    // 0x18142f363: mov r11, r9
    r11 = v5698;

    // 0x18142f366: xor r11, rdi
    r11 = v5807;

    // 0x18142f36d: mov rcx, r11
    rcx = v5818;

    // 0x18142f374: mov r14, r11
    r14 = v5818;

    // 0x18142f3a6: mov r12, qword ptr [rbp - 0x58]
    r12 = v3493;

    // 0x18142f3b4: add r10, rax
    r10 = v5287;

    // 0x18142f3c1: sub r11, r10
    r11 = v5908;

    // 0x18142f3e7: mov r14, r9
    r14 = v5698;

    // 0x18142f3ea: xor r14, rdi
    r14 = v5951;

    // 0x18142f3f1: mov rcx, r14
    rcx = v5962;

    // 0x18142f3f8: mov r12, r14
    r12 = v5962;

    // 0x18142f419: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4241;

    // 0x18142f41d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3099;

    // 0x18142f421: mov r14, qword ptr [rcx + rsi]
    r14 = v3560;

    // 0x18142f441: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4668;

    // 0x18142f45b: mov rbx, rsi
    rbx = v6063;

    // 0x18142f468: mov rdi, r9
    rdi = v5698;

    // 0x18142f46b: xor rdi, rsi
    rdi = v6072;

    // 0x18142f472: mov rcx, rdi
    rcx = v6083;

    // 0x18142f479: mov r9, rdi
    r9 = v6083;

    // 0x18142f491: mov rcx, r9
    rcx = v6123;

    // 0x18142f494: sub rcx, rax
    rcx = v6141;

    // 0x18142f497: sub rcx, r13
    rcx = v6143;

    // 0x18142f49a: sub rcx, rdx
    rcx = v6151;

    // 0x18142f49d: sub rcx, r11
    rcx = v6159;

    // 0x18142f4ad: add r10, qword ptr [rbp - 0xe0]
    r10 = v2792;

    // 0x18142f4b4: add r10, r11
    r10 = v6185;

    // 0x18142f4c8: mov r12, rbx
    r12 = v6070;

    // 0x18142f4cf: add rcx, rax
    rcx = v6203;

    // 0x18142f4d2: mov rbx, rcx
    rbx = v6228;

    // 0x18142f4e6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3060;

    // 0x18142f4ea: imul rax, rcx
    rax = t14;

    // 0x18142f4ee: sub rax, qword ptr [rbp - 0x70]
    rax = t15;

    // 0x18142f4fc: add rdx, rax
    rdx = t16;

    // 0x18142f509: imul rax, rcx
    rax = t17;

    // 0x18142f50d: sub rax, qword ptr [rbp - 0x78]
    rax = t18;

    // 0x18142f51b: add rsi, rax
    rsi = t19;

    // 0x18142f51e: mov rax, qword ptr [rbp - 0x68]
    rax = v4799;

    // 0x18142f555: mov rdx, rax
    rdx = v6299;

    // 0x18142f558: mov rax, r14
    rax = v6023;

    // 0x18142f58d: mov rax, qword ptr [rbp - 0x150]
    rax = v3047;

    // 0x18142f594: imul r9, rax
    r9 = t20;

    // 0x18142f598: add rax, r14
    rax = t21;

    // 0x18142f59f: add r9, r14
    r9 = t22;

    // 0x18142f5a2: mov rax, rcx
    rax = v6251;

    // 0x18142f5a5: add r14, rcx
    r14 = t23;

    // 0x18142f5a8: mov r8, qword ptr [rbp - 0x100]
    r8 = v6027;

    // 0x18142f5af: sub rax, r8
    rax = v6461;

    // 0x18142f5b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v5012;

    // 0x18142f5ba: add r8, rax
    r8 = v6483;

    // 0x18142f5c7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2932;

    // 0x18142f5ce: imul rcx, rdx
    rcx = t24;

    // 0x18142f5d2: sub rdx, r8
    rdx = v6497;

    // 0x18142f5d5: mov r11, qword ptr [rbp - 0x38]
    r11 = v5181;

    // 0x18142f5d9: mov rsi, r11
    rsi = v6511;

    // 0x18142f5e0: add rax, rsi
    rax = v6515;

    // 0x18142f5e6: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5474;

    // 0x18142f5f1: sub rcx, r8
    rcx = v6499;

    // 0x18142f5f4: sub rcx, rsi
    rcx = v6541;

    // 0x18142f5f7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3021;

    // 0x18142f5fb: sub rdi, r8
    rdi = v6557;

    // 0x18142f5fe: sub rdi, rsi
    rdi = v6559;

    // 0x18142f601: add rsi, rax
    rsi = v6537;

    // 0x18142f604: sub rcx, rax
    rcx = v6549;

    // 0x18142f607: sub rdi, rax
    rdi = v6567;

    // 0x18142f60e: sub rdx, rsi
    rdx = v6503;

    // 0x18142f616: add rax, rcx
    rax = v6609;

    // 0x18142f619: sub rdi, rcx
    rdi = v6591;

    // 0x18142f61c: sub rdx, rcx
    rdx = v6601;

    // 0x18142f627: add rax, rdi
    rax = v6637;

    // 0x18142f62a: sub rdx, rdi
    rdx = v6629;

    // 0x18142f631: add rdx, rax
    rdx = v6641;

    // 0x18142f634: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x18142f649: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2807;

    // 0x18142f65d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3034;

    // 0x18142f677: mov rdx, rcx
    rdx = v6706;

    // 0x18142f6a0: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x18142f6a7: imul rdi, rax
    rdi = t25;

    // 0x18142f6b5: add rax, r12
    rax = t26;

    // 0x18142f6b8: add rax, rcx
    rax = t27;

    // 0x18142f6bb: add rdi, rcx
    rdi = t28;

    // 0x18142f6be: mov r12, rdi
    r12 = v6812;

    // 0x18142f6d6: or rbx, r11
    rbx = v6842;

    // 0x18142f6dd: imul rbx, rax
    rbx = v6804;

    // 0x18142f6e1: sub r12, rbx
    r12 = t29;

    // 0x18142f6eb: sub rax, rbx
    rax = t30;

    // 0x18142f6f5: add rbx, rsi
    rbx = t31;

    // 0x18142f6f8: mov rax, qword ptr [rbp - 0xa0]
    rax = v3073;

    // 0x18142f6ff: sub rsi, rax
    rsi = t32;

    // 0x18142f706: add rax, rsi
    rax = v6917;

    // 0x18142f713: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2982;

    // 0x18142f71a: imul rdi, r10
    rdi = t33;

    // 0x18142f71e: sub r10, rax
    r10 = t34;

    // 0x18142f725: add rsi, r11
    rsi = v6955;

    // 0x18142f72b: mov r12, rsi
    r12 = v6967;

    // 0x18142f732: sub rdi, rax
    rdi = t35;

    // 0x18142f735: add rax, r11
    rax = v6931;

    // 0x18142f738: sub rdi, r11
    rdi = v6981;

    // 0x18142f73b: sub rdi, r12
    rdi = v6997;

    // 0x18142f747: add rax, rcx
    rax = v6989;

    // 0x18142f74a: sub rsi, rcx
    rsi = v6967;

    // 0x18142f74d: add r12, r11
    r12 = v6955;

    // 0x18142f750: sub r10, r12
    r10 = v6947;

    // 0x18142f753: sub r10, rdi
    r10 = v7043;

    // 0x18142f756: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5918;

    // 0x18142f761: add rax, rsi
    rax = v7019;

    // 0x18142f764: sub r10, rsi
    r10 = v7051;

    // 0x18142f767: mov r15, qword ptr [rbp - 0x28]
    r15 = v6070;

    // 0x18142f76f: add r10, rax
    r10 = v7065;

    // 0x18142f772: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x18142f77a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3799;

    // 0x18142f781: sub rdx, rdi
    rdx = t36;

    // 0x18142f784: add rdx, r8
    rdx = t37;

    // 0x18142f787: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6301;

    // 0x18142f78e: sub rdx, r8
    rdx = v7118;

    // 0x18142f79b: add rax, rdx
    rax = t38;

    // 0x18142f7ad: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2995;

    // 0x18142f7b4: imul rsi, rcx
    rsi = t39;

    // 0x18142f7b8: sub rcx, rdi
    rcx = t40;

    // 0x18142f7bb: mov rdx, rdi
    rdx = v7108;

    // 0x18142f7be: sub rcx, r8
    rcx = v7158;

    // 0x18142f7c1: sub rcx, rax
    rcx = v7168;

    // 0x18142f7ce: add rcx, rdi
    rcx = t41;

    // 0x18142f7d1: sub rdi, rdx
    rdi = t42;

    // 0x18142f7d4: add rsi, rdi
    rsi = t43;

    // 0x18142f7d7: add rdi, qword ptr [rbp - 0x58]
    rdi = v7194;

    // 0x18142f7db: sub rsi, r8
    rsi = v7202;

    // 0x18142f7de: sub rdi, r8
    rdi = v7210;

    // 0x18142f7e5: sub rsi, rax
    rsi = v7218;

    // 0x18142f7e8: sub rdi, rax
    rdi = v7226;

    // 0x18142f7eb: mov r11, qword ptr [rbp - 0x128]
    r11 = v3772;

    // 0x18142f7f2: sub r11, r10
    r11 = v7252;

    // 0x18142f7f5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3820;

    // 0x18142f7fc: add rdx, r10
    rdx = v7262;

    // 0x18142f7ff: mov rax, rcx
    rax = v7186;

    // 0x18142f807: sub r11, rax
    r11 = v7254;

    // 0x18142f80a: sub rsi, rax
    rsi = v7236;

    // 0x18142f80d: sub rdi, rax
    rdi = v7244;

    // 0x18142f810: sub rcx, rax
    rcx = v7186;

    // 0x18142f813: add rdx, rax
    rdx = v7264;

    // 0x18142f816: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5474;

    // 0x18142f821: sub rsi, r11
    rsi = v7286;

    // 0x18142f824: sub rdi, r11
    rdi = v7294;

    // 0x18142f827: sub rcx, r11
    rcx = v7302;

    // 0x18142f82a: add rdx, r11
    rdx = v7310;

    // 0x18142f82d: mov r11, qword ptr [rbp - 0x30]
    r11 = v5581;

    // 0x18142f835: sub rdi, rsi
    rdi = v7332;

    // 0x18142f838: sub rcx, rsi
    rcx = v7340;

    // 0x18142f83b: add rdx, rsi
    rdx = v7348;

    // 0x18142f842: sub rcx, rdi
    rcx = v7370;

    // 0x18142f845: add rdx, rdi
    rdx = v7378;

    // 0x18142f84c: add rdx, rcx
    rdx = v7398;

    // 0x18142f84f: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x18142f85a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6759;

    // 0x18142f86f: mov rax, qword ptr [rbp - 0x20]
    rax = v3008;

    // 0x18142f873: imul rcx, rax
    rcx = t44;

    // 0x18142f881: lea rdi, [rax + rdx]
    rdi = t45;

    // 0x18142f885: add rdi, rsi
    rdi = t46;

    // 0x18142f888: add rcx, rsi
    rcx = t47;

    // 0x18142f88b: mov rax, qword ptr [rbp - 0x18]
    rax = v6849;

    // 0x18142f88f: imul rax, rdi
    rax = v7453;

    // 0x18142f897: sub rcx, rax
    rcx = t48;

    // 0x18142f89a: add rcx, rdx
    rcx = t49;

    // 0x18142f89d: mov rsi, qword ptr [rbp - 0x50]
    rsi = t50;

    // 0x18142f8a1: mov rax, qword ptr [rbp - 0x40]
    rax = v5012;

    // 0x18142f8ad: mov rdx, qword ptr [rbp - 8]
    rdx = v6434;

    // 0x18142f8b1: sub rdx, rsi
    rdx = v7521;

    // 0x18142f8b8: mov r15, qword ptr [rbp - 0x38]
    r15 = v5181;

    // 0x18142f8c0: mov r12, qword ptr [rbp - 0x10]
    r12 = v6386;

    // 0x18142f8c4: sub r12, rsi
    r12 = v7548;

    // 0x18142f8c7: sub r12, rdx
    r12 = v7550;

    // 0x18142f8ce: sub r9, rsi
    r9 = v6453;

    // 0x18142f8d1: sub r9, rdx
    r9 = v7570;

    // 0x18142f8d4: sub r9, r12
    r9 = v7578;

    // 0x18142f8d7: sub r14, rsi
    r14 = v6463;

    // 0x18142f8da: sub r14, rdx
    r14 = v7594;

    // 0x18142f8dd: sub r14, r12
    r14 = v7602;

    // 0x18142f8e0: add r12, rdx
    r12 = v7544;

    // 0x18142f8e7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4683;

    // 0x18142f8ee: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5650;

    // 0x18142f910: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6123;

    // 0x18142f917: sub rsi, r8
    rsi = v7676;

    // 0x18142f935: add rdx, r13
    rdx = v7713;

    // 0x18142f943: sub r13, rdx
    r13 = v6350;

    // 0x18142f950: add rax, r13
    rax = v7746;

    // 0x18142f95e: sub r13, rax
    r13 = v7738;

    // 0x18142f96b: add r15, r13
    r15 = v7779;

    // 0x18142f972: sub r13, r15
    r13 = v7771;

    // 0x18142f97f: add r10, r13
    r10 = v7801;

    // 0x18142f986: mov r8, r11
    r8 = v7356;

    // 0x18142f989: sub r13, r10
    r13 = v7793;

    // 0x18142f996: add rsi, r13
    rsi = v7825;

    // 0x18142f999: mov rax, qword ptr [rbp - 0xc0]
    rax = v5918;

    // 0x18142f9a4: sub r13, rsi
    r13 = v7817;

    // 0x18142f9b1: add r11, r13
    r11 = v7849;

    // 0x18142f9b8: sub r14, r9
    r14 = v7610;

    // 0x18142f9bf: mov rdx, qword ptr [rbp - 8]
    rdx = v7523;

    // 0x18142f9c3: sub rdx, r12
    rdx = v7875;

    // 0x18142f9c6: sub rdx, r9
    rdx = v7877;

    // 0x18142f9c9: sub rdx, r14
    rdx = v7885;

    // 0x18142f9cc: mov r13, qword ptr [rbp - 0x28]
    r13 = v6070;

    // 0x18142f9d4: mov r12, qword ptr [rbp - 0x20]
    r12 = v7694;

    // 0x18142f9e4: or r13, rax
    r13 = v7835;

    // 0x18142f9e7: mov rax, qword ptr [rbp - 0x18]
    rax = v7471;

    // 0x18142f9eb: sub rdi, rax
    rdi = t51;

    // 0x18142f9ee: add rax, qword ptr [rbp - 0x88]
    rax = t52;

    // 0x18142f9f9: sub rdi, rcx
    rdi = v7937;

    // 0x18142f9fc: add rax, rcx
    rax = v7945;

    // 0x18142f9ff: mov rcx, rax
    rcx = v7965;

    // 0x18142fa0c: add rax, rcx
    rax = t53;

    // 0x18142fa13: add rax, rdi
    rax = v7977;

    // 0x18142fa16: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x18142fa30: add rax, qword ptr [rbp - 0xf0]
    rax = v6023;

    // 0x18142fa37: add rax, qword ptr [rbp - 0x50]
    rax = v8016;

    // 0x18142fa3b: add rax, qword ptr [rbp - 0x10]
    rax = v8024;

    // 0x18142fa3f: add rax, r9
    rax = v8032;

    // 0x18142fa42: add rax, r14
    rax = v8040;

    // 0x18142fa45: add rax, rdx
    rax = v8048;

    // 0x18142fa4f: mov rax, qword ptr [rbp - 0x98]
    rax = v6871;

    // 0x18142fa60: add rax, rdx
    rax = t54;

    // 0x18142fa63: mov r9, r8
    r9 = v7815;

    // 0x18142fa6a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6890;

    // 0x18142fa71: sub rdx, rax
    rdx = v8093;

    // 0x18142fa74: add rbx, rax
    rbx = v6909;

    // 0x18142fa7b: add rbx, rdx
    rbx = v8103;

    // 0x18142fa85: mov rdx, rcx
    rdx = v7997;

    // 0x18142fa88: mov rax, qword ptr [rbp - 0x38]
    rax = v5181;

    // 0x18142fa8c: or rax, qword ptr [rbp - 0x40]
    rax = v5012;

    // 0x18142fa90: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4042;

    // 0x18142fa97: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6316;

    // 0x18142fa9b: sub rcx, rdi
    rcx = v8145;

    // 0x18142faa2: mov r8, qword ptr [rbp - 0x148]
    r8 = v4093;

    // 0x18142faa9: sub r8, rdi
    r8 = v8161;

    // 0x18142faac: sub r8, rax
    r8 = v8163;

    // 0x18142fab7: or r13, r9
    r13 = v8087;

    // 0x18142faba: sub rcx, rax
    rcx = v8149;

    // 0x18142fabd: sub rcx, r8
    rcx = v8190;

    // 0x18142fac4: add rdi, qword ptr [rbp - 0x138]
    rdi = v4167;

    // 0x18142facb: add rdi, rax
    rdi = v8210;

    // 0x18142face: add rdi, r8
    rdi = v8218;

    // 0x18142fad1: add rdi, rcx
    rdi = v8226;

    // 0x18142fadb: mov rax, qword ptr [rbp - 0xd8]
    rax = v4683;

    // 0x18142fae9: add rax, qword ptr [rbp - 0xb8]
    rax = v8255;

    // 0x18142faf0: mov rcx, rax
    rcx = v8263;

    // 0x18142fb00: add rax, qword ptr [rbp - 0x20]
    rax = v8275;

    // 0x18142fb0b: mov rax, qword ptr [rbp - 0x70]
    rax = v6333;

    // 0x18142fb0f: add rax, qword ptr [rbp - 0x130]
    rax = v2980;

    // 0x18142fb16: add rax, qword ptr [rbp - 0xa8]
    rax = v8304;

    // 0x18142fb1d: add rax, qword ptr [rbp - 0xa0]
    rax = v8312;

    // 0x18142fb24: add rax, r15
    rax = v8320;

    // 0x18142fb27: add rax, r10
    rax = v8328;

    // 0x18142fb2a: add rax, rsi
    rax = v8336;

    // 0x18142fb2d: add rax, r11
    rax = v8344;

    // 0x18142fb30: mov rcx, rax
    rcx = v8352;

    // 0x18142fb47: mov r12, rdx
    r12 = v8134;

    // 0x18142fb51: pop rbp
    rbp = v2057;

    // 0x1803e95bb: mov rsp, r12
    rsp = v8380;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6661;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7087;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7410;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7989;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8056;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8115;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8234;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8424;

    // 0x18014a178: mov rax, rcx
    rax = v8422;

    // 0x18014a185: mov rsi, rcx
    rsi = v8422;

    // 0x18014a188: imul rsi, r11
    rsi = t55;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8530;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t56;

    // 0x18014a193: mov rcx, rsi
    rcx = v8530;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t57;

    // 0x18014a19a: shr rdx, cl
    rdx = t58;

    // 0x18014a19d: xor rdx, rsi
    rdx = t59;

    // 0x18014a1a0: imul rdx, r11
    rdx = t60;

    // 0x18014a1a4: xor rdx, rax
    rdx = t61;

    // 0x18014a1b1: imul rax, rdx
    rax = t62;

    // 0x18014a1bf: xor rcx, rax
    rcx = t63;

    // 0x18014a1d1: imul rdx, rax
    rdx = t64;

    // 0x18014a1df: xor rsi, rdx
    rsi = t65;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8585;

    // 0x18014a1ea: mov rax, r11
    rax = v8615;

    // 0x18014a1ed: mul r10
    rax = t66;
    rdx = t67;

    // 0x18014a1f0: div r8
    rax = t68;
    rdx = t69;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee7f = t77;
    *(uint8_t*)0x7fff001fee7e = t78;
    *(uint8_t*)0x7fff001fee7d = t79;
    *(uint8_t*)0x7fff001fee7c = t80;
    *(uint8_t*)0x7fff001fee7b = t81;
    *(uint8_t*)0x7fff001fee7a = t82;
    *(uint8_t*)0x7fff001fee79 = t83;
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
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001feebf = t91;
    *(uint8_t*)0x7fff001feebe = t92;
    *(uint8_t*)0x7fff001feebd = t93;
    *(uint8_t*)0x7fff001feebc = t94;
    *(uint8_t*)0x7fff001feebb = t95;
    *(uint8_t*)0x7fff001feeba = t96;
    *(uint8_t*)0x7fff001feeb9 = t97;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t98;
    *(uint8_t*)0x7fff001feec6 = t99;
    *(uint8_t*)0x7fff001feec5 = t100;
    *(uint8_t*)0x7fff001feec4 = t101;
    *(uint8_t*)0x7fff001feec3 = t102;
    *(uint8_t*)0x7fff001feec2 = t103;
    *(uint8_t*)0x7fff001feec1 = t104;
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
    *(uint8_t*)0x7fff001feee7 = t105;
    *(uint8_t*)0x7fff001feee6 = t106;
    *(uint8_t*)0x7fff001feee5 = t107;
    *(uint8_t*)0x7fff001feee4 = t108;
    *(uint8_t*)0x7fff001feee3 = t109;
    *(uint8_t*)0x7fff001feee2 = t110;
    *(uint8_t*)0x7fff001feee1 = t111;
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
    *(uint8_t*)0x7fff001feeff = t112;
    *(uint8_t*)0x7fff001feefe = t113;
    *(uint8_t*)0x7fff001feefd = t114;
    *(uint8_t*)0x7fff001feefc = t115;
    *(uint8_t*)0x7fff001feefb = t116;
    *(uint8_t*)0x7fff001feefa = t117;
    *(uint8_t*)0x7fff001feef9 = t118;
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
    *(uint8_t*)0x7fff001fef0f = t119;
    *(uint8_t*)0x7fff001fef0e = t120;
    *(uint8_t*)0x7fff001fef0d = t121;
    *(uint8_t*)0x7fff001fef0c = t122;
    *(uint8_t*)0x7fff001fef0b = t123;
    *(uint8_t*)0x7fff001fef0a = t124;
    *(uint8_t*)0x7fff001fef09 = t125;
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
    *(uint8_t*)0x7fff001fef37 = t126;
    *(uint8_t*)0x7fff001fef36 = t127;
    *(uint8_t*)0x7fff001fef35 = t128;
    *(uint8_t*)0x7fff001fef34 = t129;
    *(uint8_t*)0x7fff001fef33 = t130;
    *(uint8_t*)0x7fff001fef32 = t131;
    *(uint8_t*)0x7fff001fef31 = t132;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef7f = t140;
    *(uint8_t*)0x7fff001fef7e = t141;
    *(uint8_t*)0x7fff001fef7d = t142;
    *(uint8_t*)0x7fff001fef7c = t143;
    *(uint8_t*)0x7fff001fef7b = t144;
    *(uint8_t*)0x7fff001fef7a = t145;
    *(uint8_t*)0x7fff001fef79 = t146;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t147;
    *(uint8_t*)0x7fff001fefbe = t148;
    *(uint8_t*)0x7fff001fefbd = t149;
    *(uint8_t*)0x7fff001fefbc = t150;
    *(uint8_t*)0x7fff001fefbb = t151;
    *(uint8_t*)0x7fff001fefba = t152;
    *(uint8_t*)0x7fff001fefb9 = t153;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d945f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181103cf3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181103d04: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18142e967: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142e976: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb5;
    *(uint8_t*)0x7fff001fed56 = 0x9c;
    *(uint8_t*)0x7fff001fed55 = 0x90;
    *(uint8_t*)0x7fff001fed54 = 0x9b;
    *(uint8_t*)0x7fff001fed53 = 0xc0;
    *(uint8_t*)0x7fff001fed52 = 0x5;
    *(uint8_t*)0x7fff001fed51 = 0x77;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18142e9a0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t154;
    *(uint8_t*)0x7fff001fed9e = t155;
    *(uint8_t*)0x7fff001fed9d = t156;
    *(uint8_t*)0x7fff001fed9c = t157;
    *(uint8_t*)0x7fff001fed9b = t158;
    *(uint8_t*)0x7fff001fed9a = t159;
    *(uint8_t*)0x7fff001fed99 = t160;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x18142e9b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x713e913150bd6780;

    // 0x18142e9c4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf0163876be5d0317;

    // 0x18142e9db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf0163876be5d0318;

    // 0x18142e9ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9e38c79ea1147dc6;

    // 0x18142e9fd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t161;
    *(uint8_t*)0x7fff001fede6 = t162;
    *(uint8_t*)0x7fff001fede5 = t163;
    *(uint8_t*)0x7fff001fede4 = t164;
    *(uint8_t*)0x7fff001fede3 = t165;
    *(uint8_t*)0x7fff001fede2 = t166;
    *(uint8_t*)0x7fff001fede1 = t167;
    *(uint64_t*)0x7fff001fede0 = v2909;

    // 0x18142ea0b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9e38c79ea1147dc5;

    // 0x18142ea13: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t168;
    *(uint8_t*)0x7fff001fedae = t169;
    *(uint8_t*)0x7fff001fedad = t170;
    *(uint8_t*)0x7fff001fedac = t171;
    *(uint8_t*)0x7fff001fedab = t172;
    *(uint8_t*)0x7fff001fedaa = t173;
    *(uint8_t*)0x7fff001feda9 = t174;
    *(uint64_t*)0x7fff001feda8 = v2932;

    // 0x18142ea28: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x18142ea3d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t175;
    *(uint8_t*)0x7fff001fed8e = t176;
    *(uint8_t*)0x7fff001fed8d = t177;
    *(uint8_t*)0x7fff001fed8c = t178;
    *(uint8_t*)0x7fff001fed8b = t179;
    *(uint8_t*)0x7fff001fed8a = t180;
    *(uint8_t*)0x7fff001fed89 = t181;
    *(uint64_t*)0x7fff001fed88 = v2982;

    // 0x18142ea4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t182;
    *(uint8_t*)0x7fff001fed7e = t183;
    *(uint8_t*)0x7fff001fed7d = t184;
    *(uint8_t*)0x7fff001fed7c = t185;
    *(uint8_t*)0x7fff001fed7b = t186;
    *(uint8_t*)0x7fff001fed7a = t187;
    *(uint8_t*)0x7fff001fed79 = t188;
    *(uint64_t*)0x7fff001fed78 = v2995;

    // 0x18142ea5b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t189;
    *(uint8_t*)0x7fff001fee16 = t190;
    *(uint8_t*)0x7fff001fee15 = t191;
    *(uint8_t*)0x7fff001fee14 = t192;
    *(uint8_t*)0x7fff001fee13 = t193;
    *(uint8_t*)0x7fff001fee12 = t194;
    *(uint8_t*)0x7fff001fee11 = t195;
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x18142ea67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t196;
    *(uint8_t*)0x7fff001fedb6 = t197;
    *(uint8_t*)0x7fff001fedb5 = t198;
    *(uint8_t*)0x7fff001fedb4 = t199;
    *(uint8_t*)0x7fff001fedb3 = t200;
    *(uint8_t*)0x7fff001fedb2 = t201;
    *(uint8_t*)0x7fff001fedb1 = t202;
    *(uint64_t*)0x7fff001fedb0 = v3021;

    // 0x18142ea73: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x18142ea82: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t203;
    *(uint8_t*)0x7fff001fece6 = t204;
    *(uint8_t*)0x7fff001fece5 = t205;
    *(uint8_t*)0x7fff001fece4 = t206;
    *(uint8_t*)0x7fff001fece3 = t207;
    *(uint8_t*)0x7fff001fece2 = t208;
    *(uint8_t*)0x7fff001fece1 = t209;
    *(uint64_t*)0x7fff001fece0 = v3047;

    // 0x18142ea91: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t210;
    *(uint8_t*)0x7fff001fee1e = t211;
    *(uint8_t*)0x7fff001fee1d = t212;
    *(uint8_t*)0x7fff001fee1c = t213;
    *(uint8_t*)0x7fff001fee1b = t214;
    *(uint8_t*)0x7fff001fee1a = t215;
    *(uint8_t*)0x7fff001fee19 = t216;
    *(uint64_t*)0x7fff001fee18 = v3060;

    // 0x18142ea9d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t217;
    *(uint8_t*)0x7fff001fed96 = t218;
    *(uint8_t*)0x7fff001fed95 = t219;
    *(uint8_t*)0x7fff001fed94 = t220;
    *(uint8_t*)0x7fff001fed93 = t221;
    *(uint8_t*)0x7fff001fed92 = t222;
    *(uint8_t*)0x7fff001fed91 = t223;
    *(uint64_t*)0x7fff001fed90 = v3073;

    // 0x18142eaac: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3086;

    // 0x18142eab8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v3099;

    // 0x18142ead4: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142eaef: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142eb2a: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x18142eb44: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18142eb5c: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142ebd6: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3485;

    // 0x18142ec31: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7 = 0x15;
    *(uint8_t*)0x6 = 0xb9;
    *(uint8_t*)0x5 = 0x91;
    *(uint8_t*)0x4 = 0xc6;
    *(uint8_t*)0x3 = 0xe4;
    *(uint8_t*)0x2 = 0x9f;
    *(uint8_t*)0x1 = 0xdf;
    *(uint64_t*)0x0 = v3560;

    // 0x18142eca6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3735;

    // 0x18142ecc7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xa7;
    *(uint8_t*)0x7fff001fed0e = 0x50;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x87;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0xdf;
    *(uint8_t*)0x7fff001fed09 = 0xd3;
    *(uint64_t*)0x7fff001fed08 = v3772;

    // 0x18142ecdc: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t231;
    *(uint8_t*)0x7fff001fed1e = t232;
    *(uint8_t*)0x7fff001fed1d = t233;
    *(uint8_t*)0x7fff001fed1c = t234;
    *(uint8_t*)0x7fff001fed1b = t235;
    *(uint8_t*)0x7fff001fed1a = t236;
    *(uint8_t*)0x7fff001fed19 = t237;
    *(uint64_t*)0x7fff001fed18 = v3799;

    // 0x18142ecf0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t238;
    *(uint8_t*)0x7fff001fed16 = t239;
    *(uint8_t*)0x7fff001fed15 = t240;
    *(uint8_t*)0x7fff001fed14 = t241;
    *(uint8_t*)0x7fff001fed13 = t242;
    *(uint8_t*)0x7fff001fed12 = t243;
    *(uint8_t*)0x7fff001fed11 = t244;
    *(uint64_t*)0x7fff001fed10 = v3820;

    // 0x18142ed04: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x180320bef = t245;
    *(uint8_t*)0x180320bee = t246;
    *(uint8_t*)0x180320bed = t247;
    *(uint8_t*)0x180320bec = t248;
    *(uint8_t*)0x180320beb = t249;
    *(uint8_t*)0x180320bea = t250;
    *(uint8_t*)0x180320be9 = t251;
    *(uint64_t*)0x180320be8 = v3839;

    // 0x18142ed7d: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2980;

    // 0x18142edb2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t252;
    *(uint8_t*)0x7fff001fecf6 = t253;
    *(uint8_t*)0x7fff001fecf5 = t254;
    *(uint8_t*)0x7fff001fecf4 = t255;
    *(uint8_t*)0x7fff001fecf3 = t256;
    *(uint8_t*)0x7fff001fecf2 = t257;
    *(uint8_t*)0x7fff001fecf1 = t258;
    *(uint64_t*)0x7fff001fecf0 = v4042;

    // 0x18142edcc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4015;

    // 0x18142eddd: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x98;
    *(uint8_t*)0x7fff001fecee = 0x70;
    *(uint8_t*)0x7fff001feced = 0x5f;
    *(uint8_t*)0x7fff001fecec = 0x88;
    *(uint8_t*)0x7fff001feceb = 0x7d;
    *(uint8_t*)0x7fff001fecea = 0x22;
    *(uint8_t*)0x7fff001fece9 = 0x3b;
    *(uint64_t*)0x7fff001fece8 = v4093;

    // 0x18142edf2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2907;

    // 0x18142ee0c: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t259;
    *(uint8_t*)0x7fff001fecfe = t260;
    *(uint8_t*)0x7fff001fecfd = t261;
    *(uint8_t*)0x7fff001fecfc = t262;
    *(uint8_t*)0x7fff001fecfb = t263;
    *(uint8_t*)0x7fff001fecfa = t264;
    *(uint8_t*)0x7fff001fecf9 = t265;
    *(uint64_t*)0x7fff001fecf8 = v4167;

    // 0x18142ee2a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x180320bf7 = t266;
    *(uint8_t*)0x180320bf6 = t267;
    *(uint8_t*)0x180320bf5 = t268;
    *(uint8_t*)0x180320bf4 = t269;
    *(uint8_t*)0x180320bf3 = t270;
    *(uint8_t*)0x180320bf2 = t271;
    *(uint8_t*)0x180320bf1 = t272;
    *(uint64_t*)0x180320bf0 = v4206;

    // 0x18142ee43: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4241;

    // 0x18142eea5: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3493;

    // 0x18142efa6: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4668;

    // 0x18142efad: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x53;
    *(uint8_t*)0x7fff001fed5e = 0xd8;
    *(uint8_t*)0x7fff001fed5d = 0xbd;
    *(uint8_t*)0x7fff001fed5c = 0xf6;
    *(uint8_t*)0x7fff001fed5b = 0xbb;
    *(uint8_t*)0x7fff001fed5a = 0x2b;
    *(uint8_t*)0x7fff001fed59 = 0x11;
    *(uint64_t*)0x7fff001fed58 = v4683;

    // 0x18142f004: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x535de8f6cdaccd1d;

    // 0x18142f015: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4799;

    // 0x18142f0cb: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5012;

    // 0x18142f124: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x38da67fc48952014;

    // 0x18142f159: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5181;

    // 0x18142f22b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x68;
    *(uint8_t*)0x7fff001fed2e = 0x33;
    *(uint8_t*)0x7fff001fed2d = 0x4d;
    *(uint8_t*)0x7fff001fed2c = 0xb3;
    *(uint8_t*)0x7fff001fed2b = 0xac;
    *(uint8_t*)0x7fff001fed2a = 0xe9;
    *(uint8_t*)0x7fff001fed29 = 0x73;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x18142f24a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5474;

    // 0x18142f297: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbbeeb0bb66d3bf2;

    // 0x18142f2ad: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5581;

    // 0x18142f2dd: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xfb;
    *(uint8_t*)0x7fff001fed26 = 0x3d;
    *(uint8_t*)0x7fff001fed25 = 0xf9;
    *(uint8_t*)0x7fff001fed24 = 0xb9;
    *(uint8_t*)0x7fff001fed23 = 0x55;
    *(uint8_t*)0x7fff001fed22 = 0x28;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint64_t*)0x7fff001fed20 = v5650;

    // 0x18142f3c8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5918;

    // 0x18142f416: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4524fc69f5e26701;

    // 0x18142f433: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6027;

    // 0x18142f448: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6044;

    // 0x18142f48d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x29;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xa0;
    *(uint8_t*)0x7fff001fedd4 = 0x40;
    *(uint8_t*)0x7fff001fedd3 = 0xf1;
    *(uint8_t*)0x7fff001fedd2 = 0xaf;
    *(uint8_t*)0x7fff001fedd1 = 0x98;
    *(uint64_t*)0x7fff001fedd0 = v6123;

    // 0x18142f4cb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6070;

    // 0x18142f4d5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x95;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0x86;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0x48;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v6228;

    // 0x18142f526: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6301;

    // 0x18142f531: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6316;

    // 0x18142f543: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6333;

    // 0x18142f55b: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x15;
    *(uint8_t*)0x7fff001fed46 = 0xb9;
    *(uint8_t*)0x7fff001fed45 = 0x91;
    *(uint8_t*)0x7fff001fed44 = 0xc6;
    *(uint8_t*)0x7fff001fed43 = 0xe4;
    *(uint8_t*)0x7fff001fed42 = 0x9f;
    *(uint8_t*)0x7fff001fed41 = 0xdf;
    *(uint64_t*)0x7fff001fed40 = v6023;

    // 0x18142f566: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6369;

    // 0x18142f578: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6386;

    // 0x18142f57f: add qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t273;
    *(uint8_t*)0x7fff001fede6 = t274;
    *(uint8_t*)0x7fff001fede5 = t275;
    *(uint8_t*)0x7fff001fede4 = t276;
    *(uint8_t*)0x7fff001fede3 = t277;
    *(uint8_t*)0x7fff001fede2 = t278;
    *(uint8_t*)0x7fff001fede1 = t279;
    *(uint64_t*)0x7fff001fede0 = t50;

    // 0x18142f59b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t280;
    *(uint8_t*)0x7fff001fee2e = t281;
    *(uint8_t*)0x7fff001fee2d = t282;
    *(uint8_t*)0x7fff001fee2c = t283;
    *(uint8_t*)0x7fff001fee2b = t284;
    *(uint8_t*)0x7fff001fee2a = t285;
    *(uint8_t*)0x7fff001fee29 = t286;
    *(uint64_t*)0x7fff001fee28 = v6434;

    // 0x18142f638: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0x95;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x86;
    *(uint8_t*)0x7fff001fee43 = 0x36;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v6236;

    // 0x18142f63b: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6661;

    // 0x18142f67e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xa;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x52;
    *(uint8_t*)0x7fff001fedb3 = 0x68;
    *(uint8_t*)0x7fff001fedb2 = 0xf7;
    *(uint8_t*)0x7fff001fedb1 = 0xfb;
    *(uint64_t*)0x7fff001fedb0 = v6726;

    // 0x18142f682: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x35;
    *(uint8_t*)0x7fff001fedae = 0xa;
    *(uint8_t*)0x7fff001fedad = 0xed;
    *(uint8_t*)0x7fff001fedac = 0x51;
    *(uint8_t*)0x7fff001fedab = 0x69;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0xeb;
    *(uint64_t*)0x7fff001feda8 = v6735;

    // 0x18142f68c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0x80;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0xe0;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v6759;

    // 0x18142f6d9: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6849;

    // 0x18142f6e4: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t287;
    *(uint8_t*)0x7fff001fed9e = t288;
    *(uint8_t*)0x7fff001fed9d = t289;
    *(uint8_t*)0x7fff001fed9c = t290;
    *(uint8_t*)0x7fff001fed9b = t291;
    *(uint8_t*)0x7fff001fed9a = t292;
    *(uint8_t*)0x7fff001fed99 = t293;
    *(uint64_t*)0x7fff001fed98 = v6871;

    // 0x18142f6ee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t294;
    *(uint8_t*)0x7fff001fed86 = t295;
    *(uint8_t*)0x7fff001fed85 = t296;
    *(uint8_t*)0x7fff001fed84 = t297;
    *(uint8_t*)0x7fff001fed83 = t298;
    *(uint8_t*)0x7fff001fed82 = t299;
    *(uint8_t*)0x7fff001fed81 = t300;
    *(uint64_t*)0x7fff001fed80 = v6890;

    // 0x18142f776: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t301;
    *(uint8_t*)0x7fff001feebe = t302;
    *(uint8_t*)0x7fff001feebd = t303;
    *(uint8_t*)0x7fff001feebc = t304;
    *(uint8_t*)0x7fff001feebb = t305;
    *(uint8_t*)0x7fff001feeba = t306;
    *(uint8_t*)0x7fff001feeb9 = t307;
    *(uint64_t*)0x7fff001feeb8 = v7087;

    // 0x18142f853: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t308;
    *(uint8_t*)0x7fff001feec6 = t309;
    *(uint8_t*)0x7fff001feec5 = t310;
    *(uint8_t*)0x7fff001feec4 = t311;
    *(uint8_t*)0x7fff001feec3 = t312;
    *(uint8_t*)0x7fff001feec2 = t313;
    *(uint8_t*)0x7fff001feec1 = t314;
    *(uint64_t*)0x7fff001feec0 = v7410;

    // 0x18142f893: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v7471;

    // 0x18142f8a9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7506;

    // 0x18142f8b4: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t322;
    *(uint8_t*)0x7fff001fee2e = t323;
    *(uint8_t*)0x7fff001fee2d = t324;
    *(uint8_t*)0x7fff001fee2c = t325;
    *(uint8_t*)0x7fff001fee2b = t326;
    *(uint8_t*)0x7fff001fee2a = t327;
    *(uint8_t*)0x7fff001fee29 = t328;
    *(uint64_t*)0x7fff001fee28 = v7523;

    // 0x18142f8e3: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7618;

    // 0x18142f909: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7659;

    // 0x18142f927: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7694;

    // 0x18142f93c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7723;

    // 0x18142f957: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7756;

    // 0x18142f9dc: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7909;

    // 0x18142fa1a: mov qword ptr [rcx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t329;
    *(uint8_t*)0x7fff001feee6 = t330;
    *(uint8_t*)0x7fff001feee5 = t331;
    *(uint8_t*)0x7fff001feee4 = t332;
    *(uint8_t*)0x7fff001feee3 = t333;
    *(uint8_t*)0x7fff001feee2 = t334;
    *(uint8_t*)0x7fff001feee1 = t335;
    *(uint64_t*)0x7fff001feee0 = v7989;

    // 0x18142fa48: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x15;
    *(uint8_t*)0x7fff001fef0e = 0xb9;
    *(uint8_t*)0x7fff001fef0d = 0x91;
    *(uint8_t*)0x7fff001fef0c = 0xc6;
    *(uint8_t*)0x7fff001fef0b = 0xe4;
    *(uint8_t*)0x7fff001fef0a = 0x9f;
    *(uint8_t*)0x7fff001fef09 = 0xdf;
    *(uint64_t*)0x7fff001fef08 = v8056;

    // 0x18142fa7e: mov qword ptr [rcx + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t336;
    *(uint8_t*)0x7fff001fef36 = t337;
    *(uint8_t*)0x7fff001fef35 = t338;
    *(uint8_t*)0x7fff001fef34 = t339;
    *(uint8_t*)0x7fff001fef33 = t340;
    *(uint8_t*)0x7fff001fef32 = t341;
    *(uint8_t*)0x7fff001fef31 = t342;
    *(uint64_t*)0x7fff001fef30 = v8115;

    // 0x18142fad4: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
    *(uint64_t*)0x7fff001fefb0 = v8234;

    // 0x18142fb04: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x52;
    *(uint8_t*)0x7fff001fefde = 0x2d;
    *(uint8_t*)0x7fff001fefdd = 0x25;
    *(uint8_t*)0x7fff001fefdc = 0xeb;
    *(uint8_t*)0x7fff001fefdb = 0x97;
    *(uint8_t*)0x7fff001fefda = 0x34;
    *(uint8_t*)0x7fff001fefd9 = 0x80;
    *(uint64_t*)0x7fff001fefd8 = v8283;

    // 0x1803e95be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x1803e95c3;

    // 0x1803e95cb: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1803e95d0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t350;
    *(uint8_t*)0x7fff001feff6 = t351;
    *(uint8_t*)0x7fff001feff5 = t352;
    *(uint8_t*)0x7fff001feff4 = t353;
    *(uint8_t*)0x7fff001feff3 = t354;
    *(uint8_t*)0x7fff001feff2 = t355;
    *(uint8_t*)0x7fff001feff1 = t356;
    *(uint64_t*)0x7fff001feff0 = v8450;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t357;
    *(uint8_t*)0x7fff001fefee = t358;
    *(uint8_t*)0x7fff001fefed = t359;
    *(uint8_t*)0x7fff001fefec = t360;
    *(uint8_t*)0x7fff001fefeb = t361;
    *(uint8_t*)0x7fff001fefea = t362;
    *(uint8_t*)0x7fff001fefe9 = t363;
    *(uint64_t*)0x7fff001fefe8 = v8408;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t364;
    *(uint8_t*)0x7fff001fefe6 = t365;
    *(uint8_t*)0x7fff001fefe5 = t366;
    *(uint8_t*)0x7fff001fefe4 = t367;
    *(uint8_t*)0x7fff001fefe3 = t368;
    *(uint8_t*)0x7fff001fefe2 = t369;
    *(uint8_t*)0x7fff001fefe1 = t370;
    *(uint64_t*)0x7fff001fefe0 = v8442;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8436;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t371;
```
