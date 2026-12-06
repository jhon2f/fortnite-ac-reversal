# Devirtualized pseudocode — chain bdll_1803ef75c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef75c` |
| seed | `0x7d581c42c59eef73` |
| insns_emulated | `1225` |
| expected_insns | `1131` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1095 |
| raw mem_writes | 1342 |
| stmts after lifting | 2437 |
| constant-only writes before fold | 1585 |
| constant-only writes after fold  | 1585 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 795 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2805)
    t2 = (v2839 - v2831)
    t3 = (v2849 + v2841)
    t4 = (v3156 + v3432)
    t5 = (v5233 ^ v5229)
    t6 = (v5235 * v5229)
    t7 = (v5246 >> 0x3c)
    t8 = (v5255 >> 0x20)
    t9 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
   t10 = (v5264 ^ v5242)
   t11 = (v5282 ^ v5280)
   t12 = (v5284 * v5280)
   t13 = (v5295 >> 0x3c)
   t14 = (v5304 >> 0x20)
   t15 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t16 = (v5278 * v5229)
   t17 = (v5313 ^ v5291)
   t18 = (v5324 * v5280)
   t19 = (v5337 ^ v5335)
   t20 = (v5339 * v5335)
   t21 = (v5350 >> 0x3c)
   t22 = (v5359 >> 0x20)
   t23 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t24 = (v5368 ^ v5346)
   t25 = (v5375 * v5335)
   t26 = (v5382 ^ v5331)
   t27 = (v5393 ^ v5386)
   t28 = (v5404 ^ v5402)
   t29 = (v5406 * v5402)
   t30 = (v5417 >> 0x3c)
   t31 = (v5426 >> 0x20)
   t32 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t33 = (v5435 ^ v5413)
   t34 = (v5442 * v5402)
   t35 = (v5449 ^ v5331)
   t36 = (v5460 ^ v5453)
   t37 = (v5501 ^ v5331)
   t38 = (v5521 + v5503)
   t39 = (v5462 | v5395)
   t40 = concat(0x0, ((v5543 == 1) ? 0x1 : 0x0))
   t41 = (v5549 ^ v5547)
   t42 = (v5551 * v5547)
   t43 = (v5562 >> 0x3c)
   t44 = (v5571 >> 0x20)
   t45 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t46 = (v5580 ^ v5558)
   t47 = (v5587 * v5547)
   t48 = (v5594 ^ v5331)
   t49 = concat(0x0, ((v5613 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5619)
   t51 = (v5523 * v5627)
   t52 = (v5833 - v5829)
   t53 = (v5829 + v5922)
   t54 = (v6087 - v6094)
   t55 = (v6104 + v6096)
   t56 = (v6118 - v6094)
   t57 = (v6140 ^ v6136)
   t58 = (v6142 * v6136)
   t59 = (v6153 >> 0x3c)
   t60 = (v6162 >> 0x20)
   t61 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
   t62 = (v6171 ^ v6149)
   t63 = (v6187 ^ v6185)
   t64 = (v6189 * v6185)
   t65 = (v6200 >> 0x3c)
   t66 = (v6209 >> 0x20)
   t67 = (v6211 >> (zext<64>(extract<7:0>(v6202)) & 0x3f))
   t68 = (v6178 * v6136)
   t69 = (v6218 ^ v6196)
   t70 = (v6229 * v6185)
   t71 = (v6225 ^ v6236)
   t72 = (v6249 ^ v6247)
   t73 = (v6251 * v6247)
   t74 = (v6262 >> 0x3c)
   t75 = (v6271 >> 0x20)
   t76 = (v6273 >> (zext<64>(extract<7:0>(v6264)) & 0x3f))
   t77 = (v6287 ^ v6240)
   t78 = (v6280 ^ v6258)
   t79 = (v6296 * v6247)
   t80 = (v6303 ^ v6236)
   t81 = (v6314 ^ v6307)
   t82 = (v6316 | v6289)
   t83 = (v6332 ^ v6330)
   t84 = (v6334 * v6330)
   t85 = (v6345 >> 0x3c)
   t86 = (v6354 >> 0x20)
   t87 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
   t88 = (v6363 ^ v6341)
   t89 = (v6370 * v6330)
   t90 = (v6377 ^ v6236)
   t91 = (v6388 ^ v6381)
   t92 = (v6390 | v6323)
   t93 = concat(0x0, ((v6437 == 1) ? 0x1 : 0x0))
   t94 = (v6536 ^ v6534)
   t95 = (v6538 * v6534)
   t96 = (v6549 >> 0x3c)
   t97 = (v6558 >> 0x20)
   t98 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
   t99 = (v6567 ^ v6545)
  t100 = (v6574 * v6534)
  t101 = (v6581 ^ v6236)
  t102 = (v6603 - v6094)
  t103 = (v6629 + v6621)
  t104 = (v6726 - v6094)
  t105 = (v6775 + v6767)
  t106 = (v5829 + v2792)
  t107 = (v6785 + v5922)
  t108 = (v6825 + v6817)
  t109 = (v7266 - v7094)
  t110 = (v7629 - v7631)
  t111 = (v7633 - v7641)
  t112 = (v7643 + v7651)
  t113 = concat(extract<63:8>(v8014), 0x0)
  t114 = (v8188 + v5503)
  t115 = (v8196 * v8212)
  t116 = (v8167 + v8214)
  t117 = (v8204 - v8214)
  t118 = (v8234 - v8218)
  t119 = (v8256 + v8248)
  t120 = (v8274 + v8266)
  t121 = (v8300 + v6585)
  t122 = (v8398 * v8212)
  t123 = (v8404 * v8212)
  t124 = (v8410 + v8406)
  t125 = (v8406 - v8420)
  t126 = (v8432 + v8424)
  t127 = (v8454 + v8446)
  t128 = (v8476 + v8468)
  t129 = (v8498 + v8490)
  t130 = (v8400 + v8308)
  t131 = (v8512 + v8420)
  t132 = (v8560 + v8552)
  t133 = (v8562 + v6852)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2050)
  t142 = extract<55:48>(v2050)
  t143 = extract<47:40>(v2050)
  t144 = extract<39:32>(v2050)
  t145 = extract<31:24>(v2050)
  t146 = extract<23:16>(v2050)
  t147 = extract<15:8>(v2050)
  t148 = extract<63:56>(v2056)
  t149 = extract<55:48>(v2056)
  t150 = extract<47:40>(v2056)
  t151 = extract<39:32>(v2056)
  t152 = extract<31:24>(v2056)
  t153 = extract<23:16>(v2056)
  t154 = extract<15:8>(v2056)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2049)
  t163 = extract<55:48>(v2049)
  t164 = extract<47:40>(v2049)
  t165 = extract<39:32>(v2049)
  t166 = extract<31:24>(v2049)
  t167 = extract<23:16>(v2049)
  t168 = extract<15:8>(v2049)
  t169 = extract<63:56>(v2055)
  t170 = extract<55:48>(v2055)
  t171 = extract<47:40>(v2055)
  t172 = extract<39:32>(v2055)
  t173 = extract<31:24>(v2055)
  t174 = extract<23:16>(v2055)
  t175 = extract<15:8>(v2055)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2051)
  t184 = extract<55:48>(v2051)
  t185 = extract<47:40>(v2051)
  t186 = extract<39:32>(v2051)
  t187 = extract<31:24>(v2051)
  t188 = extract<23:16>(v2051)
  t189 = extract<15:8>(v2051)
  t190 = extract<63:56>(v2247)
  t191 = extract<55:48>(v2247)
  t192 = extract<47:40>(v2247)
  t193 = extract<39:32>(v2247)
  t194 = extract<31:24>(v2247)
  t195 = extract<23:16>(v2247)
  t196 = extract<15:8>(v2247)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2805)
  t219 = extract<55:48>(v2805)
  t220 = extract<47:40>(v2805)
  t221 = extract<39:32>(v2805)
  t222 = extract<31:24>(v2805)
  t223 = extract<23:16>(v2805)
  t224 = extract<15:8>(v2805)
  t225 = extract<63:56>(v2921)
  t226 = extract<55:48>(v2921)
  t227 = extract<47:40>(v2921)
  t228 = extract<39:32>(v2921)
  t229 = extract<31:24>(v2921)
  t230 = extract<23:16>(v2921)
  t231 = extract<15:8>(v2921)
  t232 = extract<63:56>(v3013)
  t233 = extract<55:48>(v3013)
  t234 = extract<47:40>(v3013)
  t235 = extract<39:32>(v3013)
  t236 = extract<31:24>(v3013)
  t237 = extract<23:16>(v3013)
  t238 = extract<15:8>(v3013)
  t239 = extract<63:56>(v3041)
  t240 = extract<55:48>(v3041)
  t241 = extract<47:40>(v3041)
  t242 = extract<39:32>(v3041)
  t243 = extract<31:24>(v3041)
  t244 = extract<23:16>(v3041)
  t245 = extract<15:8>(v3041)
  t246 = extract<63:56>(v3054)
  t247 = extract<55:48>(v3054)
  t248 = extract<47:40>(v3054)
  t249 = extract<39:32>(v3054)
  t250 = extract<31:24>(v3054)
  t251 = extract<23:16>(v3054)
  t252 = extract<15:8>(v3054)
  t253 = extract<63:56>(v3067)
  t254 = extract<55:48>(v3067)
  t255 = extract<47:40>(v3067)
  t256 = extract<39:32>(v3067)
  t257 = extract<31:24>(v3067)
  t258 = extract<23:16>(v3067)
  t259 = extract<15:8>(v3067)
  t260 = extract<63:56>(v3093)
  t261 = extract<55:48>(v3093)
  t262 = extract<47:40>(v3093)
  t263 = extract<39:32>(v3093)
  t264 = extract<31:24>(v3093)
  t265 = extract<23:16>(v3093)
  t266 = extract<15:8>(v3093)
  t267 = extract<63:56>(v3119)
  t268 = extract<55:48>(v3119)
  t269 = extract<47:40>(v3119)
  t270 = extract<39:32>(v3119)
  t271 = extract<31:24>(v3119)
  t272 = extract<23:16>(v3119)
  t273 = extract<15:8>(v3119)
  t274 = extract<63:56>(v3440)
  t275 = extract<55:48>(v3440)
  t276 = extract<47:40>(v3440)
  t277 = extract<39:32>(v3440)
  t278 = extract<31:24>(v3440)
  t279 = extract<23:16>(v3440)
  t280 = extract<15:8>(v3440)
  t281 = extract<63:56>(v5503)
  t282 = extract<55:48>(v5503)
  t283 = extract<47:40>(v5503)
  t284 = extract<39:32>(v5503)
  t285 = extract<31:24>(v5503)
  t286 = extract<23:16>(v5503)
  t287 = extract<15:8>(v5503)
  t288 = (v5598 - v5605)
  t289 = (extract<31:0>(v5617) & extract<31:0>(v5545))
  t290 = extract<63:56>(v5620)
  t291 = extract<55:48>(v5620)
  t292 = extract<47:40>(v5620)
  t293 = extract<39:32>(v5620)
  t294 = extract<31:24>(v5619)
  t295 = extract<23:16>(v5619)
  t296 = extract<15:8>(v5619)
  t297 = extract<63:56>(v6585)
  t298 = extract<55:48>(v6585)
  t299 = extract<47:40>(v6585)
  t300 = extract<39:32>(v6585)
  t301 = extract<31:24>(v6585)
  t302 = extract<23:16>(v6585)
  t303 = extract<15:8>(v6585)
  t304 = extract<63:56>(v6852)
  t305 = extract<55:48>(v6852)
  t306 = extract<47:40>(v6852)
  t307 = extract<39:32>(v6852)
  t308 = extract<31:24>(v6852)
  t309 = extract<23:16>(v6852)
  t310 = extract<15:8>(v6852)
  t311 = extract<63:56>(v7545)
  t312 = extract<55:48>(v7545)
  t313 = extract<47:40>(v7545)
  t314 = extract<39:32>(v7545)
  t315 = extract<31:24>(v7545)
  t316 = extract<23:16>(v7545)
  t317 = extract<15:8>(v7545)
  t318 = extract<63:56>(v7610)
  t319 = extract<55:48>(v7610)
  t320 = extract<47:40>(v7610)
  t321 = extract<39:32>(v7610)
  t322 = extract<31:24>(v7610)
  t323 = extract<23:16>(v7610)
  t324 = extract<15:8>(v7610)
  t325 = extract<63:56>(v7927)
  t326 = extract<55:48>(v7927)
  t327 = extract<47:40>(v7927)
  t328 = extract<39:32>(v7927)
  t329 = extract<31:24>(v7927)
  t330 = extract<23:16>(v7927)
  t331 = extract<15:8>(v7927)
  t332 = extract<63:56>(v8001)
  t333 = extract<55:48>(v8001)
  t334 = extract<47:40>(v8001)
  t335 = extract<39:32>(v8001)
  t336 = extract<31:24>(v8001)
  t337 = extract<23:16>(v8001)
  t338 = extract<15:8>(v8001)
  t339 = extract<63:56>(v8014)
  t340 = extract<55:48>(v8014)
  t341 = extract<47:40>(v8014)
  t342 = extract<39:32>(v8014)
  t343 = extract<31:24>(v8014)
  t344 = extract<23:16>(v8014)
  t345 = extract<15:8>(v8014)
  t346 = extract<63:56>(v8290)
  t347 = extract<55:48>(v8290)
  t348 = extract<47:40>(v8290)
  t349 = extract<39:32>(v8290)
  t350 = extract<31:24>(v8290)
  t351 = extract<23:16>(v8290)
  t352 = extract<15:8>(v8290)
  t353 = extract<63:56>(v8379)
  t354 = extract<55:48>(v8379)
  t355 = extract<47:40>(v8379)
  t356 = extract<39:32>(v8379)
  t357 = extract<31:24>(v8379)
  t358 = extract<23:16>(v8379)
  t359 = extract<15:8>(v8379)
  t360 = extract<63:56>(v8606)
  t361 = extract<55:48>(v8606)
  t362 = extract<47:40>(v8606)
  t363 = extract<39:32>(v8606)
  t364 = extract<31:24>(v8606)
  t365 = extract<23:16>(v8606)
  t366 = extract<15:8>(v8606)
  t367 = extract<63:56>(v8640)
  t368 = extract<55:48>(v8640)
  t369 = extract<47:40>(v8640)
  t370 = extract<39:32>(v8640)
  t371 = extract<31:24>(v8640)
  t372 = extract<23:16>(v8640)
  t373 = extract<15:8>(v8640)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f1ccdd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ee05b: mov rbp, rsp
    rbp = v2770;

    // 0x1805ee065: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805ee070: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1805ee07f: mov rsi, r12
    rsi = v2673;

    // 0x1805ee082: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1805ee097: add rdx, rax
    rdx = t1;

    // 0x1805ee0a1: sub rax, rdx
    rax = t2;

    // 0x1805ee0ae: add rcx, rax
    rcx = t3;

    // 0x1805ee0de: mov r8, rdi
    r8 = v2906;

    // 0x1805ee0e5: mov rax, qword ptr [rsi + 8]
    rax = v2059;

    // 0x1805ee11c: or r14, r8
    r14 = v2908;

    // 0x1805ee123: add rcx, rdx
    rcx = v2831;

    // 0x1805ee126: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x1805ee135: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x1805ee140: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x1805ee148: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x1805ee156: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1805ee164: mov r15, qword ptr [rsi + 0xc0]
    r15 = v2398;

    // 0x1805ee16f: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x1805ee188: mov rax, qword ptr [rsi + 0x120]
    rax = v2058;

    // 0x1805ee196: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x1805ee1ab: mov r11, qword ptr [rsi + 0xa0]
    r11 = v2055;

    // 0x1805ee1ca: mov rsi, rbx
    rsi = v3160;

    // 0x1805ee1cd: xor rsi, rax
    rsi = v3162;

    // 0x1805ee1d4: mov rcx, rsi
    rcx = v3173;

    // 0x1805ee1db: mov rdx, rsi
    rdx = v3173;

    // 0x1805ee1f6: mov rsi, rbx
    rsi = v3160;

    // 0x1805ee1f9: xor rsi, rax
    rsi = v3213;

    // 0x1805ee200: mov rcx, rsi
    rcx = v3224;

    // 0x1805ee207: mov r8, rsi
    r8 = v3224;

    // 0x1805ee232: mov r9, rbx
    r9 = v3160;

    // 0x1805ee235: xor r9, rax
    r9 = v3280;

    // 0x1805ee23c: mov rcx, r9
    rcx = v3291;

    // 0x1805ee243: mov r8, r9
    r8 = v3291;

    // 0x1805ee24a: shr r8, cl
    r8 = v3306;

    // 0x1805ee261: mov r9, rbx
    r9 = v3160;

    // 0x1805ee264: xor r9, rax
    r9 = v3338;

    // 0x1805ee26b: mov rcx, r9
    rcx = v3349;

    // 0x1805ee272: mov r10, r9
    r10 = v3349;

    // 0x1805ee2bd: add r11, rdi
    r11 = t4;

    // 0x1805ee2f6: mov rsi, rbx
    rsi = v3160;

    // 0x1805ee2fd: mov r13, rbx
    r13 = v3160;

    // 0x1805ee304: mov r11, rbx
    r11 = v3160;

    // 0x1805ee3b0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3470;

    // 0x1805ee3b8: imul rax, rcx
    rax = v3850;

    // 0x1805ee3c3: mov r11, r15
    r11 = v3856;

    // 0x1805ee3c6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3080;

    // 0x1805ee3dd: add r9, r10
    r9 = v3894;

    // 0x1805ee424: mov rcx, r11
    rcx = v3862;

    // 0x1805ee43e: add rax, rdx
    rax = v4022;

    // 0x1805ee45c: mov rdi, rsi
    rdi = v3860;

    // 0x1805ee45f: mov r9, rsi
    r9 = v3860;

    // 0x1805ee496: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2951;

    // 0x1805ee49a: imul rcx, rsi
    rcx = v4090;

    // 0x1805ee4a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2906;

    // 0x1805ee510: imul rcx, rsi
    rcx = v4257;

    // 0x1805ee56f: add rsi, r8
    rsi = v4350;

    // 0x1805ee58a: mov rax, r11
    rax = v3862;

    // 0x1805ee5a4: add r8, rcx
    r8 = v4418;

    // 0x1805ee5b4: mov rax, r15
    rax = v3856;

    // 0x1805ee5b7: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3028;

    // 0x1805ee5c1: mov rcx, rax
    rcx = v4447;

    // 0x1805ee5db: add rsi, rdx
    rsi = v4479;

    // 0x1805ee60f: mov r13, rax
    r13 = v4535;

    // 0x1805ee635: add rsi, rcx
    rsi = v4592;

    // 0x1805ee649: mov rcx, r9
    rcx = v4445;

    // 0x1805ee66c: mov rdx, rbx
    rdx = v3848;

    // 0x1805ee67c: mov r14, qword ptr [rbp - 0x70]
    r14 = v3106;

    // 0x1805ee680: mov rbx, r14
    rbx = v4677;

    // 0x1805ee68a: mov rcx, rbx
    rcx = v4688;

    // 0x1805ee691: mov r10, rbx
    r10 = v4688;

    // 0x1805ee6b9: mov r11, r14
    r11 = v4677;

    // 0x1805ee6c3: mov rcx, r11
    rcx = v4749;

    // 0x1805ee6ca: mov rbx, r11
    rbx = v4749;

    // 0x1805ee6de: mov r15, rbx
    r15 = v4785;

    // 0x1805ee6f8: mov r10, r14
    r10 = v4677;

    // 0x1805ee702: mov rcx, r10
    rcx = v4818;

    // 0x1805ee709: mov rbx, r10
    rbx = v4818;

    // 0x1805ee749: mov r13, qword ptr [rbp - 0x20]
    r13 = v2951;

    // 0x1805ee74d: imul rax, r13
    rax = v4648;

    // 0x1805ee765: mov r11, r14
    r11 = v4677;

    // 0x1805ee76f: mov rcx, r11
    rcx = v4947;

    // 0x1805ee776: mov rbx, r11
    rbx = v4947;

    // 0x1805ee7c8: mov r8, rcx
    r8 = v5029;

    // 0x1805ee7cf: add rdx, rsi
    rdx = v5054;

    // 0x1805ee7d2: mov r11, rdx
    r11 = v5079;

    // 0x1805ee7ff: mov r9, qword ptr [rbp - 0x10]
    r9 = v3470;

    // 0x1805ee824: imul rdx, r13
    rdx = v5108;

    // 0x1805ee843: add rax, rsi
    rax = v5207;

    // 0x1805ee846: mov rbx, rax
    rbx = v5219;

    // 0x1805ee853: mov r10, qword ptr [rbp - 0x30]
    r10 = v2921;

    // 0x1805ee857: mov rax, r10
    rax = v5231;

    // 0x1805ee85a: xor rax, rdx
    rax = t5;

    // 0x1805ee85d: imul rax, rdx
    rax = t6;

    // 0x1805ee861: mov rcx, rax
    rcx = v5242;

    // 0x1805ee864: shr rcx, 0x3c
    rcx = t7;

    // 0x1805ee868: mov rsi, rax
    rsi = v5242;

    // 0x1805ee86b: shr rsi, 0x20
    rsi = t8;

    // 0x1805ee86f: shr rsi, cl
    rsi = t9;

    // 0x1805ee872: xor rsi, rax
    rsi = t10;

    // 0x1805ee875: mov r9, rsi
    r9 = v5271;

    // 0x1805ee882: mov rdi, r10
    rdi = v5231;

    // 0x1805ee885: xor rdi, rsi
    rdi = t11;

    // 0x1805ee888: imul rdi, rsi
    rdi = t12;

    // 0x1805ee88c: mov rcx, rdi
    rcx = v5291;

    // 0x1805ee88f: shr rcx, 0x3c
    rcx = t13;

    // 0x1805ee893: mov rax, rdi
    rax = v5291;

    // 0x1805ee896: shr rax, 0x20
    rax = t14;

    // 0x1805ee89a: shr rax, cl
    rax = t15;

    // 0x1805ee89d: imul r9, rdx
    r9 = t16;

    // 0x1805ee8a1: xor rax, rdi
    rax = t17;

    // 0x1805ee8a4: imul rax, rsi
    rax = t18;

    // 0x1805ee8b2: mov rsi, r10
    rsi = v5231;

    // 0x1805ee8b5: xor rsi, rdx
    rsi = t19;

    // 0x1805ee8b8: imul rsi, rdx
    rsi = t20;

    // 0x1805ee8bc: mov rcx, rsi
    rcx = v5346;

    // 0x1805ee8bf: shr rcx, 0x3c
    rcx = t21;

    // 0x1805ee8c3: mov rdi, rsi
    rdi = v5346;

    // 0x1805ee8c6: shr rdi, 0x20
    rdi = t22;

    // 0x1805ee8ca: shr rdi, cl
    rdi = t23;

    // 0x1805ee8cd: xor rdi, rsi
    rdi = t24;

    // 0x1805ee8d0: imul rdi, rdx
    rdi = t25;

    // 0x1805ee8d4: xor rdi, rax
    rdi = t26;

    // 0x1805ee8e1: xor rdx, rdi
    rdx = t27;

    // 0x1805ee8ee: mov rdi, r10
    rdi = v5231;

    // 0x1805ee8f1: xor rdi, rsi
    rdi = t28;

    // 0x1805ee8f4: imul rdi, rsi
    rdi = t29;

    // 0x1805ee8f8: mov rcx, rdi
    rcx = v5413;

    // 0x1805ee8fb: shr rcx, 0x3c
    rcx = t30;

    // 0x1805ee8ff: mov r8, rdi
    r8 = v5413;

    // 0x1805ee902: shr r8, 0x20
    r8 = t31;

    // 0x1805ee906: shr r8, cl
    r8 = t32;

    // 0x1805ee909: xor r8, rdi
    r8 = t33;

    // 0x1805ee90c: imul r8, rsi
    r8 = t34;

    // 0x1805ee910: xor r8, rax
    r8 = t35;

    // 0x1805ee91d: xor rcx, r8
    rcx = t36;

    // 0x1805ee920: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2906;

    // 0x1805ee937: mov rsi, r9
    rsi = v5320;

    // 0x1805ee93a: xor rsi, rax
    rsi = t37;

    // 0x1805ee94e: add r9, rsi
    r9 = t38;

    // 0x1805ee953: or rcx, rdx
    rcx = t39;

    // 0x1805ee956: sete dil
    rdi = t40;

    // 0x1805ee964: mov rsi, r10
    rsi = v5231;

    // 0x1805ee967: xor rsi, rdx
    rsi = t41;

    // 0x1805ee96a: imul rsi, rdx
    rsi = t42;

    // 0x1805ee96e: mov rcx, rsi
    rcx = v5558;

    // 0x1805ee971: shr rcx, 0x3c
    rcx = t43;

    // 0x1805ee975: mov r8, rsi
    r8 = v5558;

    // 0x1805ee978: shr r8, 0x20
    r8 = t44;

    // 0x1805ee97c: shr r8, cl
    r8 = t45;

    // 0x1805ee97f: xor r8, rsi
    r8 = t46;

    // 0x1805ee982: imul r8, rdx
    r8 = t47;

    // 0x1805ee986: xor r8, rax
    r8 = t48;

    // 0x1805ee99b: sete al
    rax = t49;

    // 0x1805ee99e: and eax, edi
    rax = t50;

    // 0x1805ee9a0: mov rbx, rax
    rbx = v5620;

    // 0x1805ee9b4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3132;

    // 0x1805ee9bb: mov rdi, rsi
    rdi = v5642;

    // 0x1805ee9be: xor rdi, rax
    rdi = v5640;

    // 0x1805ee9c5: mov rcx, rdi
    rcx = v5653;

    // 0x1805ee9cc: mov rdx, rdi
    rdx = v5653;

    // 0x1805ee9e0: mov r10, rsi
    r10 = v5642;

    // 0x1805ee9e3: mov r14, rsi
    r14 = v5642;

    // 0x1805ee9e6: xor r10, r8
    r10 = v5682;

    // 0x1805ee9ed: mov rcx, r10
    rcx = v5695;

    // 0x1805ee9f4: mov r11, r10
    r11 = v5695;

    // 0x1805eea26: mov r8, rsi
    r8 = v5642;

    // 0x1805eea29: xor r8, rdi
    r8 = v5762;

    // 0x1805eea30: mov rcx, r8
    rcx = v5773;

    // 0x1805eea37: mov r10, r8
    r10 = v5773;

    // 0x1805eea58: imul r9, rbx
    r9 = t51;

    // 0x1805eea66: sub r15, r9
    r15 = t52;

    // 0x1805eea7e: mov r8, r13
    r8 = v4914;

    // 0x1805eea81: mov r10, rsi
    r10 = v5856;

    // 0x1805eea87: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3835;

    // 0x1805eea9e: or r10, rsi
    r10 = v5873;

    // 0x1805eeaa8: imul r15, r10
    r15 = v5835;

    // 0x1805eeabf: mov r10, r14
    r10 = v5686;

    // 0x1805eeac2: xor r10, rdi
    r10 = v5942;

    // 0x1805eeac9: mov rcx, r10
    rcx = v5953;

    // 0x1805eead0: mov r11, r10
    r11 = v5953;

    // 0x1805eeafe: mov rsi, rcx
    rsi = v6016;

    // 0x1805eeb0f: mov rdi, r14
    rdi = v5686;

    // 0x1805eeb12: xor rdi, rax
    rdi = v6036;

    // 0x1805eeb19: mov rcx, rdi
    rcx = v6047;

    // 0x1805eeb20: mov r11, rdi
    r11 = v6047;

    // 0x1805eeb34: lea r13, [r9 + r15]
    r13 = t53;

    // 0x1805eeb38: sub r11, r13
    r11 = t54;

    // 0x1805eeb45: add rdi, r11
    rdi = t55;

    // 0x1805eeb56: sub r8, r13
    r8 = t56;

    // 0x1805eeb59: sub r8, rdi
    r8 = v6120;

    // 0x1805eeb66: mov r10, qword ptr [rbp - 0x78]
    r10 = v3013;

    // 0x1805eeb6a: mov rax, r10
    rax = v6138;

    // 0x1805eeb6d: xor rax, r14
    rax = t57;

    // 0x1805eeb70: imul rax, r14
    rax = t58;

    // 0x1805eeb74: mov rcx, rax
    rcx = v6149;

    // 0x1805eeb77: shr rcx, 0x3c
    rcx = t59;

    // 0x1805eeb7b: mov r11, rax
    r11 = v6149;

    // 0x1805eeb7e: shr r11, 0x20
    r11 = t60;

    // 0x1805eeb82: shr r11, cl
    r11 = t61;

    // 0x1805eeb85: xor r11, rax
    r11 = t62;

    // 0x1805eeb92: mov rax, r10
    rax = v6138;

    // 0x1805eeb95: xor rax, rsi
    rax = t63;

    // 0x1805eeb98: imul rax, rsi
    rax = t64;

    // 0x1805eeb9c: mov rcx, rax
    rcx = v6196;

    // 0x1805eeb9f: shr rcx, 0x3c
    rcx = t65;

    // 0x1805eeba3: mov rdx, rax
    rdx = v6196;

    // 0x1805eeba6: shr rdx, 0x20
    rdx = t66;

    // 0x1805eebaa: shr rdx, cl
    rdx = t67;

    // 0x1805eebad: imul r11, r14
    r11 = t68;

    // 0x1805eebb1: xor rdx, rax
    rdx = t69;

    // 0x1805eebb4: imul rdx, rsi
    rdx = t70;

    // 0x1805eebb8: xor r11, rdx
    r11 = t71;

    // 0x1805eebc5: mov rsi, r10
    rsi = v6138;

    // 0x1805eebc8: xor rsi, rax
    rsi = t72;

    // 0x1805eebcb: imul rsi, rax
    rsi = t73;

    // 0x1805eebcf: mov rcx, rsi
    rcx = v6258;

    // 0x1805eebd2: shr rcx, 0x3c
    rcx = t74;

    // 0x1805eebd6: mov r14, rsi
    r14 = v6258;

    // 0x1805eebd9: shr r14, 0x20
    r14 = t75;

    // 0x1805eebdd: shr r14, cl
    r14 = t76;

    // 0x1805eebea: xor rcx, r11
    rcx = t77;

    // 0x1805eebed: xor r14, rsi
    r14 = t78;

    // 0x1805eebf0: imul r14, rax
    r14 = t79;

    // 0x1805eebf4: xor r14, rdx
    r14 = t80;

    // 0x1805eec01: xor r11, r14
    r11 = t81;

    // 0x1805eec04: or r11, rcx
    r11 = t82;

    // 0x1805eec11: mov rsi, r10
    rsi = v6138;

    // 0x1805eec14: xor rsi, rax
    rsi = t83;

    // 0x1805eec17: imul rsi, rax
    rsi = t84;

    // 0x1805eec1b: mov rcx, rsi
    rcx = v6341;

    // 0x1805eec1e: shr rcx, 0x3c
    rcx = t85;

    // 0x1805eec22: mov r14, rsi
    r14 = v6341;

    // 0x1805eec25: shr r14, 0x20
    r14 = t86;

    // 0x1805eec29: shr r14, cl
    r14 = t87;

    // 0x1805eec2c: xor r14, rsi
    r14 = t88;

    // 0x1805eec2f: imul r14, rax
    r14 = t89;

    // 0x1805eec33: xor r14, rdx
    r14 = t90;

    // 0x1805eec40: xor rax, r14
    rax = t91;

    // 0x1805eec43: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2906;

    // 0x1805eec5c: or rax, r11
    rax = t92;

    // 0x1805eec5f: mov rax, qword ptr [rbp - 0xa8]
    rax = v4895;

    // 0x1805eec66: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4573;

    // 0x1805eec78: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4487;

    // 0x1805eec91: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4600;

    // 0x1805eec9d: mov rax, qword ptr [rbp - 0x10]
    rax = v5155;

    // 0x1805eeca1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5471;

    // 0x1805eecad: mov rax, qword ptr [rbp - 0x50]
    rax = v5178;

    // 0x1805eecb1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5486;

    // 0x1805eecc0: sete cl
    rcx = t93;

    // 0x1805eecc3: mov r11, rcx
    r11 = v6530;

    // 0x1805eecd0: mov rsi, r10
    rsi = v6138;

    // 0x1805eecd3: xor rsi, rax
    rsi = t94;

    // 0x1805eecd6: imul rsi, rax
    rsi = t95;

    // 0x1805eecda: mov rcx, rsi
    rcx = v6545;

    // 0x1805eecdd: shr rcx, 0x3c
    rcx = t96;

    // 0x1805eece1: mov r14, rsi
    r14 = v6545;

    // 0x1805eece4: shr r14, 0x20
    r14 = t97;

    // 0x1805eece8: shr r14, cl
    r14 = t98;

    // 0x1805eeceb: xor r14, rsi
    r14 = t99;

    // 0x1805eecee: imul r14, rax
    r14 = t100;

    // 0x1805eecf2: xor r14, rdx
    r14 = t101;

    // 0x1805eecf9: mov rcx, r14
    rcx = v6585;

    // 0x1805eecfc: sub rcx, r13
    rcx = t102;

    // 0x1805eecff: sub rcx, rdi
    rcx = v6605;

    // 0x1805eed02: sub rcx, r8
    rcx = v6613;

    // 0x1805eed0f: add rax, rcx
    rax = t103;

    // 0x1805eed1c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3106;

    // 0x1805eed27: mov rcx, rsi
    rcx = v6650;

    // 0x1805eed2e: mov r12, rsi
    r12 = v6650;

    // 0x1805eed38: mov r14, r11
    r14 = v6532;

    // 0x1805eed3e: mov r11, qword ptr [rbp - 0x28]
    r11 = v5029;

    // 0x1805eed57: mov rcx, r12
    rcx = v6708;

    // 0x1805eed5a: sub rcx, r13
    rcx = t104;

    // 0x1805eed65: sub rcx, rdi
    rcx = v6728;

    // 0x1805eed68: sub rcx, r8
    rcx = v6751;

    // 0x1805eed6b: sub rcx, rax
    rcx = v6759;

    // 0x1805eed78: add rdx, rcx
    rdx = t105;

    // 0x1805eed7b: add r9, qword ptr [rbp - 0xc0]
    r9 = t106;

    // 0x1805eed82: add r9, r15
    r9 = t107;

    // 0x1805eed85: add r9, rdi
    r9 = v6793;

    // 0x1805eed88: add r9, r8
    r9 = v6801;

    // 0x1805eed8b: add r9, rax
    r9 = v6809;

    // 0x1805eed98: add rax, r9
    rax = t108;

    // 0x1805eed9f: mov r12, r11
    r12 = v6690;

    // 0x1805eeda6: add rax, rdx
    rax = v6827;

    // 0x1805eedb7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2981;

    // 0x1805eedbd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3835;

    // 0x1805eedca: mov r9, qword ptr [rbp - 0x30]
    r9 = v6517;

    // 0x1805eedce: sub r10, r9
    r10 = v6138;

    // 0x1805eedd9: or r12, r14
    r12 = v6681;

    // 0x1805eeddc: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6408;

    // 0x1805eede3: mov r8, r15
    r8 = v6939;

    // 0x1805eede6: mov rax, qword ptr [rbp - 0x20]
    rax = v6016;

    // 0x1805eedea: or r8, rax
    r8 = v6943;

    // 0x1805eeded: mov r14, r12
    r14 = v6932;

    // 0x1805eedf0: or r14, r8
    r14 = v6945;

    // 0x1805eedf3: or r14, r13
    r14 = v6925;

    // 0x1805eedf6: or r8, r13
    r8 = v6925;

    // 0x1805eedf9: or r13, rax
    r13 = v6943;

    // 0x1805eedfc: mov rax, r13
    rax = v6975;

    // 0x1805eee03: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6500;

    // 0x1805eee07: mov rcx, rsi
    rcx = v6988;

    // 0x1805eee0a: sub rcx, r9
    rcx = v6990;

    // 0x1805eee0d: sub rcx, rax
    rcx = v6992;

    // 0x1805eee10: sub r10, rax
    r10 = v6915;

    // 0x1805eee13: add rax, r9
    rax = v6913;

    // 0x1805eee1a: add rax, rcx
    rax = v7024;

    // 0x1805eee1d: sub r10, rcx
    r10 = v7008;

    // 0x1805eee24: add r10, rax
    r10 = v7028;

    // 0x1805eee2b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3041;

    // 0x1805eee2f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6466;

    // 0x1805eee36: sub r10, r11
    r10 = v7067;

    // 0x1805eee39: mov rax, r13
    rax = v6975;

    // 0x1805eee51: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3080;

    // 0x1805eee59: sub rcx, r11
    rcx = v7096;

    // 0x1805eee5c: sub rcx, rax
    rcx = v7098;

    // 0x1805eee70: sub r10, rax
    r10 = v7071;

    // 0x1805eee77: add rcx, r9
    rcx = v7134;

    // 0x1805eee7a: sub r10, r9
    r10 = v7126;

    // 0x1805eee81: add r10, rcx
    r10 = v7138;

    // 0x1805eee88: mov r10, qword ptr [rbp - 0x88]
    r10 = v3054;

    // 0x1805eee8f: sub r10, rsi
    r10 = v7177;

    // 0x1805eee92: mov r11, qword ptr [rbp - 0x70]
    r11 = v3106;

    // 0x1805eee96: mov rax, r11
    rax = v7187;

    // 0x1805eee99: sub rax, rsi
    rax = v7189;

    // 0x1805eee9c: mov rcx, r13
    rcx = v6975;

    // 0x1805eeea7: sub rax, rcx
    rax = v7191;

    // 0x1805eeeaa: sub r10, rcx
    r10 = v7179;

    // 0x1805eeeb1: add r9, rax
    r9 = v7223;

    // 0x1805eeeb4: sub r10, rax
    r10 = v7215;

    // 0x1805eeebb: add r10, r9
    r10 = v7227;

    // 0x1805eeec5: mov rax, qword ptr [rbp - 0x128]
    rax = v3440;

    // 0x1805eeecc: sub rax, rdx
    rax = t109;

    // 0x1805eeed3: add r14, qword ptr [rbp - 0x110]
    r14 = v3939;

    // 0x1805eeeda: mov rax, qword ptr [rbp - 0x130]
    rax = v3067;

    // 0x1805eeee1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6483;

    // 0x1805eeee5: sub rax, rsi
    rax = v7288;

    // 0x1805eeef6: mov r9, r11
    r9 = v7187;

    // 0x1805eeef9: mov rdx, r11
    rdx = v7187;

    // 0x1805eef03: mov rcx, r9
    rcx = v7317;

    // 0x1805eef0a: mov rax, r9
    rax = v7317;

    // 0x1805eef28: mov rcx, rdx
    rcx = v7362;

    // 0x1805eef2f: mov rbx, rdx
    rbx = v7362;

    // 0x1805eef47: add r8, rsi
    r8 = v7290;

    // 0x1805eef65: sub rax, r8
    rax = v7423;

    // 0x1805eef7a: sub r9, r8
    r9 = v7432;

    // 0x1805eef7d: sub r9, rdx
    r9 = v7458;

    // 0x1805eef8d: add rdx, r8
    rdx = v7413;

    // 0x1805eef95: add rdx, rax
    rdx = v7492;

    // 0x1805eef98: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6873;

    // 0x1805eef9f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3093;

    // 0x1805eefa6: mov r8, qword ptr [rbp - 0x30]
    r8 = v6517;

    // 0x1805eefaa: sub rcx, r8
    rcx = v7513;

    // 0x1805eefad: or rsi, r12
    rsi = v6932;

    // 0x1805eefb0: mov rax, qword ptr [rbp - 0x90]
    rax = v2876;

    // 0x1805eefb7: or rax, rsi
    rax = v7532;

    // 0x1805eefba: imul rax, rcx
    rax = v7517;

    // 0x1805eefbe: add rax, r8
    rax = v7541;

    // 0x1805eefc8: mov rax, qword ptr [rbp - 0x40]
    rax = v2981;

    // 0x1805eefcc: or rax, r15
    rax = v6939;

    // 0x1805eefcf: or rax, qword ptr [rbp - 0x20]
    rax = v6016;

    // 0x1805eefd3: or rax, rsi
    rax = v7525;

    // 0x1805eefd6: or rax, qword ptr [rbp - 0xe8]
    rax = v5891;

    // 0x1805eefdd: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2805;

    // 0x1805eefe4: mov r8, qword ptr [rbp - 0x120]
    r8 = v3916;

    // 0x1805eefeb: sub rcx, r8
    rcx = v7594;

    // 0x1805eefee: imul rax, rcx
    rax = v7598;

    // 0x1805eeff2: add rax, r8
    rax = v7606;

    // 0x1805eeff9: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3119;

    // 0x1805ef000: mov r10, qword ptr [rbp - 0x38]
    r10 = v3080;

    // 0x1805ef004: sub rcx, r10
    rcx = t110;

    // 0x1805ef007: mov rax, qword ptr [rbp - 0x108]
    rax = v4535;

    // 0x1805ef00e: sub rcx, rax
    rcx = t111;

    // 0x1805ef01b: add rcx, r8
    rcx = t112;

    // 0x1805ef025: sub rdi, r13
    rdi = v7661;

    // 0x1805ef039: sub rcx, r13
    rcx = v7653;

    // 0x1805ef03c: sub rcx, rax
    rcx = v7695;

    // 0x1805ef043: add r13, qword ptr [rbp - 0xa8]
    r13 = v4895;

    // 0x1805ef04a: add r13, rax
    r13 = v7715;

    // 0x1805ef04d: add r13, rcx
    r13 = v7723;

    // 0x1805ef050: mov r11, qword ptr [rbp - 0x118]
    r11 = v4109;

    // 0x1805ef05a: mov rcx, r10
    rcx = v7631;

    // 0x1805ef05d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3132;

    // 0x1805ef064: sub r11, rax
    r11 = v7741;

    // 0x1805ef06b: mov r12, r15
    r12 = v6939;

    // 0x1805ef06e: add r11, rax
    r11 = v7751;

    // 0x1805ef09d: mov r9, r10
    r9 = v7631;

    // 0x1805ef0aa: mov r10, rsi
    r10 = v7786;

    // 0x1805ef0d6: mov r15, qword ptr [rbp - 0x150]
    r15 = v2818;

    // 0x1805ef0dd: mov rax, qword ptr [rbp - 0x18]
    rax = v6852;

    // 0x1805ef0e4: mov rax, qword ptr [rbp - 0x78]
    rax = v7048;

    // 0x1805ef0ec: mov rax, qword ptr [rbp - 0x80]
    rax = v7158;

    // 0x1805ef0f4: mov rax, qword ptr [rbp - 0x88]
    rax = v7247;

    // 0x1805ef110: mov rax, qword ptr [rbp - 0x90]
    rax = v7545;

    // 0x1805ef11e: mov rax, qword ptr [rbp - 0x40]
    rax = v7610;

    // 0x1805ef129: seta al
    rax = t113;

    // 0x1805ef169: sub rax, r11
    rax = v8089;

    // 0x1805ef16c: mov r9, qword ptr [rbp - 0x10]
    r9 = v6681;

    // 0x1805ef174: sub rcx, r11
    rcx = v8098;

    // 0x1805ef177: add r11, rax
    r11 = v8112;

    // 0x1805ef17a: sub rcx, rax
    rcx = v8116;

    // 0x1805ef17d: mov r10, qword ptr [rbp - 0x28]
    r10 = v6690;

    // 0x1805ef185: add rcx, r11
    rcx = v8124;

    // 0x1805ef1a0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2792;

    // 0x1805ef1a7: mov rcx, rdi
    rcx = v8174;

    // 0x1805ef1ba: add rdx, qword ptr [rbp - 0x100]
    rdx = t114;

    // 0x1805ef1c5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5620;

    // 0x1805ef1cc: imul rdx, r8
    rdx = t115;

    // 0x1805ef1d0: add rax, rdx
    rax = t116;

    // 0x1805ef1d3: sub rcx, rdx
    rcx = t117;

    // 0x1805ef1e0: sub rdx, rax
    rdx = t118;

    // 0x1805ef1e7: sub rcx, rdx
    rcx = v8226;

    // 0x1805ef1f4: add rsi, rcx
    rsi = t119;

    // 0x1805ef1f7: add rdx, rax
    rdx = v8218;

    // 0x1805ef204: add rax, rdx
    rax = t120;

    // 0x1805ef20b: mov r11, r10
    r11 = v8140;

    // 0x1805ef20e: add rax, rsi
    rax = v8276;

    // 0x1805ef21e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3028;

    // 0x1805ef24e: add rsi, rax
    rsi = v8335;

    // 0x1805ef269: add rcx, qword ptr [rbp - 0x68]
    rcx = t121;

    // 0x1805ef27e: imul rax, r8
    rax = t122;

    // 0x1805ef28c: imul rsi, r8
    rsi = t123;

    // 0x1805ef29a: add rcx, rsi
    rcx = t124;

    // 0x1805ef29d: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v8412;

    // 0x1805ef2a5: sub rsi, rcx
    rsi = t125;

    // 0x1805ef2b2: add rdi, rsi
    rdi = t126;

    // 0x1805ef2ba: sub rsi, rdi
    rsi = v8424;

    // 0x1805ef2c7: add rdx, rsi
    rdx = t127;

    // 0x1805ef2ce: sub rsi, rdx
    rsi = v8446;

    // 0x1805ef2db: add r8, rsi
    r8 = t128;

    // 0x1805ef2e2: sub rsi, r8
    rsi = v8468;

    // 0x1805ef2ef: add r9, rsi
    r9 = t129;

    // 0x1805ef2f6: add rax, r10
    rax = t130;

    // 0x1805ef2f9: add rax, rcx
    rax = t131;

    // 0x1805ef2fc: add rax, rdi
    rax = v8520;

    // 0x1805ef2ff: add rax, rdx
    rax = v8528;

    // 0x1805ef302: add rax, r8
    rax = v8536;

    // 0x1805ef305: add rax, r9
    rax = v8544;

    // 0x1805ef312: add rcx, rax
    rcx = t132;

    // 0x1805ef315: add rcx, qword ptr [rbp - 0x18]
    rcx = t133;

    // 0x1805ef319: mov r12, r15
    r12 = v7925;

    // 0x1805ef323: pop rbp
    rbp = v2057;

    // 0x1803de404: mov rsp, r12
    rsp = v8578;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7940;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7953;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7966;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7280;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7496;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8001;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8014;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7731;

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
    rax = v8146;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8622;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8620;

    // 0x18000fb89: mov rdx, r8
    rdx = v8612;

    // 0x18000fb90: mov r10, rdx
    r10 = v8728;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8728;

    // 0x18000fba1: xor r10, rdx
    r10 = v8750;

    // 0x18000fba8: xor r10, r8
    r10 = v8764;

    // 0x18000fbc3: xor rcx, rax
    rcx = v8781;

    // 0x18000fbde: xor r8, rax
    r8 = v8796;

    // 0x18000fbf9: xor rsi, rax
    rsi = v8811;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8783;

    // 0x18000fc04: mov rax, r10
    rax = v8820;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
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
    *(uint8_t*)0x7fff001fee7f = t141;
    *(uint8_t*)0x7fff001fee7e = t142;
    *(uint8_t*)0x7fff001fee7d = t143;
    *(uint8_t*)0x7fff001fee7c = t144;
    *(uint8_t*)0x7fff001fee7b = t145;
    *(uint8_t*)0x7fff001fee7a = t146;
    *(uint8_t*)0x7fff001fee79 = t147;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t148;
    *(uint8_t*)0x7fff001fee26 = t149;
    *(uint8_t*)0x7fff001fee25 = t150;
    *(uint8_t*)0x7fff001fee24 = t151;
    *(uint8_t*)0x7fff001fee23 = t152;
    *(uint8_t*)0x7fff001fee22 = t153;
    *(uint8_t*)0x7fff001fee21 = t154;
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
    *(uint8_t*)0x7fff001feebf = t155;
    *(uint8_t*)0x7fff001feebe = t156;
    *(uint8_t*)0x7fff001feebd = t157;
    *(uint8_t*)0x7fff001feebc = t158;
    *(uint8_t*)0x7fff001feebb = t159;
    *(uint8_t*)0x7fff001feeba = t160;
    *(uint8_t*)0x7fff001feeb9 = t161;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t162;
    *(uint8_t*)0x7fff001feec6 = t163;
    *(uint8_t*)0x7fff001feec5 = t164;
    *(uint8_t*)0x7fff001feec4 = t165;
    *(uint8_t*)0x7fff001feec3 = t166;
    *(uint8_t*)0x7fff001feec2 = t167;
    *(uint8_t*)0x7fff001feec1 = t168;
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
    *(uint8_t*)0x7fff001feee7 = t169;
    *(uint8_t*)0x7fff001feee6 = t170;
    *(uint8_t*)0x7fff001feee5 = t171;
    *(uint8_t*)0x7fff001feee4 = t172;
    *(uint8_t*)0x7fff001feee3 = t173;
    *(uint8_t*)0x7fff001feee2 = t174;
    *(uint8_t*)0x7fff001feee1 = t175;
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
    *(uint8_t*)0x7fff001feeff = t176;
    *(uint8_t*)0x7fff001feefe = t177;
    *(uint8_t*)0x7fff001feefd = t178;
    *(uint8_t*)0x7fff001feefc = t179;
    *(uint8_t*)0x7fff001feefb = t180;
    *(uint8_t*)0x7fff001feefa = t181;
    *(uint8_t*)0x7fff001feef9 = t182;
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
    *(uint8_t*)0x7fff001fef0f = t183;
    *(uint8_t*)0x7fff001fef0e = t184;
    *(uint8_t*)0x7fff001fef0d = t185;
    *(uint8_t*)0x7fff001fef0c = t186;
    *(uint8_t*)0x7fff001fef0b = t187;
    *(uint8_t*)0x7fff001fef0a = t188;
    *(uint8_t*)0x7fff001fef09 = t189;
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
    *(uint8_t*)0x7fff001fef37 = t190;
    *(uint8_t*)0x7fff001fef36 = t191;
    *(uint8_t*)0x7fff001fef35 = t192;
    *(uint8_t*)0x7fff001fef34 = t193;
    *(uint8_t*)0x7fff001fef33 = t194;
    *(uint8_t*)0x7fff001fef32 = t195;
    *(uint8_t*)0x7fff001fef31 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef7f = t204;
    *(uint8_t*)0x7fff001fef7e = t205;
    *(uint8_t*)0x7fff001fef7d = t206;
    *(uint8_t*)0x7fff001fef7c = t207;
    *(uint8_t*)0x7fff001fef7b = t208;
    *(uint8_t*)0x7fff001fef7a = t209;
    *(uint8_t*)0x7fff001fef79 = t210;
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
    *(uint8_t*)0x7fff001fefbf = t211;
    *(uint8_t*)0x7fff001fefbe = t212;
    *(uint8_t*)0x7fff001fefbd = t213;
    *(uint8_t*)0x7fff001fefbc = t214;
    *(uint8_t*)0x7fff001fefbb = t215;
    *(uint8_t*)0x7fff001fefba = t216;
    *(uint8_t*)0x7fff001fefb9 = t217;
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

    // 0x1803ef773: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f1ccee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f1ccff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ee05a: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ee069: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xde;
    *(uint8_t*)0x7fff001fed76 = 0xa;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x7d;
    *(uint8_t*)0x7fff001fed73 = 0x30;
    *(uint8_t*)0x7fff001fed72 = 0x93;
    *(uint8_t*)0x7fff001fed71 = 0xeb;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1805ee078: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t218;
    *(uint8_t*)0x7fff001fecee = t219;
    *(uint8_t*)0x7fff001feced = t220;
    *(uint8_t*)0x7fff001fecec = t221;
    *(uint8_t*)0x7fff001feceb = t222;
    *(uint8_t*)0x7fff001fecea = t223;
    *(uint8_t*)0x7fff001fece9 = t224;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x1805ee0bd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf7ada91548fc853;

    // 0x1805ee0c4: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2876;

    // 0x1805ee0d7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf7ada91548fc854;

    // 0x1805ee0e1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2906;

    // 0x1805ee0e9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t225;
    *(uint8_t*)0x7fff001fee06 = t226;
    *(uint8_t*)0x7fff001fee05 = t227;
    *(uint8_t*)0x7fff001fee04 = t228;
    *(uint8_t*)0x7fff001fee03 = t229;
    *(uint8_t*)0x7fff001fee02 = t230;
    *(uint8_t*)0x7fff001fee01 = t231;
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x1805ee0f9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x606b5415e1a838e;

    // 0x1805ee100: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x1805ee111: cmp r12, rax
    *(bytes<0>*)<sym> = 0x606b5415e1a838d;

    // 0x1805ee118: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2981;

    // 0x1805ee12a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t232;
    *(uint8_t*)0x7fff001fedbe = t233;
    *(uint8_t*)0x7fff001fedbd = t234;
    *(uint8_t*)0x7fff001fedbc = t235;
    *(uint8_t*)0x7fff001fedbb = t236;
    *(uint8_t*)0x7fff001fedba = t237;
    *(uint8_t*)0x7fff001fedb9 = t238;
    *(uint64_t*)0x7fff001fedb8 = v3013;

    // 0x1805ee139: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3028;

    // 0x1805ee144: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t239;
    *(uint8_t*)0x7fff001fedb6 = t240;
    *(uint8_t*)0x7fff001fedb5 = t241;
    *(uint8_t*)0x7fff001fedb4 = t242;
    *(uint8_t*)0x7fff001fedb3 = t243;
    *(uint8_t*)0x7fff001fedb2 = t244;
    *(uint8_t*)0x7fff001fedb1 = t245;
    *(uint64_t*)0x7fff001fedb0 = v3041;

    // 0x1805ee14f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t246;
    *(uint8_t*)0x7fff001fedae = t247;
    *(uint8_t*)0x7fff001fedad = t248;
    *(uint8_t*)0x7fff001fedac = t249;
    *(uint8_t*)0x7fff001fedab = t250;
    *(uint8_t*)0x7fff001fedaa = t251;
    *(uint8_t*)0x7fff001feda9 = t252;
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x1805ee15d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t253;
    *(uint8_t*)0x7fff001fed06 = t254;
    *(uint8_t*)0x7fff001fed05 = t255;
    *(uint8_t*)0x7fff001fed04 = t256;
    *(uint8_t*)0x7fff001fed03 = t257;
    *(uint8_t*)0x7fff001fed02 = t258;
    *(uint8_t*)0x7fff001fed01 = t259;
    *(uint64_t*)0x7fff001fed00 = v3067;

    // 0x1805ee16b: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v3080;

    // 0x1805ee176: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t260;
    *(uint8_t*)0x7fff001fecfe = t261;
    *(uint8_t*)0x7fff001fecfd = t262;
    *(uint8_t*)0x7fff001fecfc = t263;
    *(uint8_t*)0x7fff001fecfb = t264;
    *(uint8_t*)0x7fff001fecfa = t265;
    *(uint8_t*)0x7fff001fecf9 = t266;
    *(uint64_t*)0x7fff001fecf8 = v3093;

    // 0x1805ee184: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3106;

    // 0x1805ee18f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t267;
    *(uint8_t*)0x7fff001fecf6 = t268;
    *(uint8_t*)0x7fff001fecf5 = t269;
    *(uint8_t*)0x7fff001fecf4 = t270;
    *(uint8_t*)0x7fff001fecf3 = t271;
    *(uint8_t*)0x7fff001fecf2 = t272;
    *(uint8_t*)0x7fff001fecf1 = t273;
    *(uint64_t*)0x7fff001fecf0 = v3119;

    // 0x1805ee19d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3132;

    // 0x1805ee1a4: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x1805ee2c0: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t274;
    *(uint8_t*)0x7fff001fed0e = t275;
    *(uint8_t*)0x7fff001fed0d = t276;
    *(uint8_t*)0x7fff001fed0c = t277;
    *(uint8_t*)0x7fff001fed0b = t278;
    *(uint8_t*)0x7fff001fed0a = t279;
    *(uint8_t*)0x7fff001fed09 = t280;
    *(uint64_t*)0x7fff001fed08 = v3440;

    // 0x1805ee2de: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3470;

    // 0x1805ee311: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee326: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee347: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee36b: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee378: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee386: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ee3a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3835;

    // 0x1805ee3ee: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3916;

    // 0x1805ee405: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf1;
    *(uint64_t*)0x7fff001fed20 = v3939;

    // 0x1805ee413: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint128_t*)0x7fff001ff190 = 0x0;

    // 0x1805ee44b: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1805ee48f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xc3;
    *(uint8_t*)0x7fff001fed1e = 0x82;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xcd;
    *(uint8_t*)0x7fff001fed1b = 0x30;
    *(uint8_t*)0x7fff001fed1a = 0xef;
    *(uint8_t*)0x7fff001fed19 = 0x8a;
    *(uint64_t*)0x7fff001fed18 = v4109;

    // 0x1805ee4b0: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1805ee4ef: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xc3;
    *(uint8_t*)0x7fff001fecd6 = 0x8e;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x17;
    *(uint8_t*)0x7fff001fecd2 = 0xf;
    *(uint8_t*)0x7fff001fecd1 = 0x79;
    *(uint64_t*)0x7fff001fecd0 = v4215;

    // 0x1805ee579: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v4354;

    // 0x1805ee5de: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4487;

    // 0x1805ee612: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x41;
    *(uint8_t*)0x7fff001fed2e = 0xfd;
    *(uint8_t*)0x7fff001fed2d = 0x22;
    *(uint8_t*)0x7fff001fed2c = 0x71;
    *(uint8_t*)0x7fff001fed2b = 0xb4;
    *(uint8_t*)0x7fff001fed2a = 0xc6;
    *(uint8_t*)0x7fff001fed29 = 0xdf;
    *(uint64_t*)0x7fff001fed28 = v4535;

    // 0x1805ee62a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4573;

    // 0x1805ee638: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4600;

    // 0x1805ee71d: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x70;
    *(uint8_t*)0x7fff001fed56 = 0x1e;
    *(uint8_t*)0x7fff001fed55 = 0xfd;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xc9;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0x29;
    *(uint64_t*)0x7fff001fed50 = v4796;

    // 0x1805ee742: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v4895;

    // 0x1805ee78a: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1805ee7a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x16fb28a21804d4d7;

    // 0x1805ee7cb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5029;

    // 0x1805ee820: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5155;

    // 0x1805ee82b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5178;

    // 0x1805ee928: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5471;

    // 0x1805ee930: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5486;

    // 0x1805ee93d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t281;
    *(uint8_t*)0x7fff001fed36 = t282;
    *(uint8_t*)0x7fff001fed35 = t283;
    *(uint8_t*)0x7fff001fed34 = t284;
    *(uint8_t*)0x7fff001fed33 = t285;
    *(uint8_t*)0x7fff001fed32 = t286;
    *(uint8_t*)0x7fff001fed31 = t287;
    *(uint64_t*)0x7fff001fed30 = v5503;

    // 0x1805ee993: cmp r8, rax
    *(bytes<0>*)<sym> = t288;

    // 0x1805ee99e: and eax, edi
    *(bytes<0>*)<sym> = t289;

    // 0x1805ee9a3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t290;
    *(uint8_t*)0x7fff001fed46 = t291;
    *(uint8_t*)0x7fff001fed45 = t292;
    *(uint8_t*)0x7fff001fed44 = t293;
    *(uint8_t*)0x7fff001fed43 = t294;
    *(uint8_t*)0x7fff001fed42 = t295;
    *(uint8_t*)0x7fff001fed41 = t296;
    *(uint64_t*)0x7fff001fed40 = v5620;

    // 0x1805eea70: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1805eea77: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0xb7;
    *(uint8_t*)0x7fff001fed9e = 0x9;
    *(uint8_t*)0x7fff001fed9d = 0x7b;
    *(uint8_t*)0x7fff001fed9c = 0x99;
    *(uint8_t*)0x7fff001fed9b = 0x7;
    *(uint8_t*)0x7fff001fed9a = 0xc5;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x1805eea97: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5891;

    // 0x1805eeaa1: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5904;

    // 0x1805eeaee: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf2164858ca9c35bd;

    // 0x1805eeb01: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6016;

    // 0x1805eec4f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6408;

    // 0x1805eec6a: movups xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1805eec80: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6466;

    // 0x1805eec99: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6483;

    // 0x1805eeca9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6500;

    // 0x1805eecbc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6517;

    // 0x1805eecf5: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t297;
    *(uint8_t*)0x7fff001fedce = t298;
    *(uint8_t*)0x7fff001fedcd = t299;
    *(uint8_t*)0x7fff001fedcc = t300;
    *(uint8_t*)0x7fff001fedcb = t301;
    *(uint8_t*)0x7fff001fedca = t302;
    *(uint8_t*)0x7fff001fedc9 = t303;
    *(uint64_t*)0x7fff001fedc8 = v6585;

    // 0x1805eed53: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xa7;
    *(uint8_t*)0x7fff001fedd6 = 0xb;
    *(uint8_t*)0x7fff001fedd5 = 0x90;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0xeb;
    *(uint8_t*)0x7fff001fedd2 = 0xc1;
    *(uint8_t*)0x7fff001fedd1 = 0x1b;
    *(uint64_t*)0x7fff001fedd0 = v6708;

    // 0x1805eed61: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6681;

    // 0x1805eeda2: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6690;

    // 0x1805eeda9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t304;
    *(uint8_t*)0x7fff001fee1e = t305;
    *(uint8_t*)0x7fff001fee1d = t306;
    *(uint8_t*)0x7fff001fee1c = t307;
    *(uint8_t*)0x7fff001fee1b = t308;
    *(uint8_t*)0x7fff001fee1a = t309;
    *(uint8_t*)0x7fff001fee19 = t310;
    *(uint64_t*)0x7fff001fee18 = v6852;

    // 0x1805eedb3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6873;

    // 0x1805eee27: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7048;

    // 0x1805eee84: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7158;

    // 0x1805eeebe: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7247;

    // 0x1805eefc1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v7545;

    // 0x1805eeff5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t318;
    *(uint8_t*)0x7fff001fedf6 = t319;
    *(uint8_t*)0x7fff001fedf5 = t320;
    *(uint8_t*)0x7fff001fedf4 = t321;
    *(uint8_t*)0x7fff001fedf3 = t322;
    *(uint8_t*)0x7fff001fedf2 = t323;
    *(uint8_t*)0x7fff001fedf1 = t324;
    *(uint64_t*)0x7fff001fedf0 = v7610;

    // 0x1805ef0b3: cmp eax, edi
    *(bytes<0>*)<sym> = 0xb83828a3;

    // 0x1805ef0d3: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xeaa4248f;

    // 0x1805ef0e1: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v7927;

    // 0x1805ef0e8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7940;

    // 0x1805ef0f0: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7953;

    // 0x1805ef0fb: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7966;

    // 0x1805ef102: mov qword ptr [r15 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf1;
    *(uint64_t*)0x7fff001feee0 = v7280;

    // 0x1805ef109: mov qword ptr [r15 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7496;

    // 0x1805ef117: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t332;
    *(uint8_t*)0x7fff001fef0e = t333;
    *(uint8_t*)0x7fff001fef0d = t334;
    *(uint8_t*)0x7fff001fef0c = t335;
    *(uint8_t*)0x7fff001fef0b = t336;
    *(uint8_t*)0x7fff001fef0a = t337;
    *(uint8_t*)0x7fff001fef09 = t338;
    *(uint64_t*)0x7fff001fef08 = v8001;

    // 0x1805ef122: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t343;
    *(uint8_t*)0x7fff001fef32 = t344;
    *(uint8_t*)0x7fff001fef31 = t345;
    *(uint64_t*)0x7fff001fef30 = v8014;

    // 0x1805ef12c: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v7731;

    // 0x1805ef133: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x155bdb71;

    // 0x1805ef188: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8146;

    // 0x1805ef229: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t346;
    *(uint8_t*)0x7fff001fefde = t347;
    *(uint8_t*)0x7fff001fefdd = t348;
    *(uint8_t*)0x7fff001fefdc = t349;
    *(uint8_t*)0x7fff001fefdb = t350;
    *(uint8_t*)0x7fff001fefda = t351;
    *(uint8_t*)0x7fff001fefd9 = t352;
    *(uint64_t*)0x7fff001fefd8 = v8290;

    // 0x1805ef251: mov qword ptr [r15 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8347;

    // 0x1805ef262: mov qword ptr [r15 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8366;

    // 0x1805ef26d: mov qword ptr [r15 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t353;
    *(uint8_t*)0x7fff001feff6 = t354;
    *(uint8_t*)0x7fff001feff5 = t355;
    *(uint8_t*)0x7fff001feff4 = t356;
    *(uint8_t*)0x7fff001feff3 = t357;
    *(uint8_t*)0x7fff001feff2 = t358;
    *(uint8_t*)0x7fff001feff1 = t359;
    *(uint64_t*)0x7fff001feff0 = v8379;

    // 0x1803de407: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1803de40c;

    // 0x1803de414: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1803de419;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v8648;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t360;
    *(uint8_t*)0x7fff001fefee = t361;
    *(uint8_t*)0x7fff001fefed = t362;
    *(uint8_t*)0x7fff001fefec = t363;
    *(uint8_t*)0x7fff001fefeb = t364;
    *(uint8_t*)0x7fff001fefea = t365;
    *(uint8_t*)0x7fff001fefe9 = t366;
    *(uint64_t*)0x7fff001fefe8 = v8606;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t367;
    *(uint8_t*)0x7fff001fefe6 = t368;
    *(uint8_t*)0x7fff001fefe5 = t369;
    *(uint8_t*)0x7fff001fefe4 = t370;
    *(uint8_t*)0x7fff001fefe3 = t371;
    *(uint8_t*)0x7fff001fefe2 = t372;
    *(uint8_t*)0x7fff001fefe1 = t373;
    *(uint64_t*)0x7fff001fefe0 = v8640;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0xc45110d8442195;
```
