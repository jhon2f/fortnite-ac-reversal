# Devirtualized pseudocode — chain driver_14042f5ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042f5ba` |
| seed | `0xa2f64db462a81d67` |
| insns_emulated | `4000` |
| expected_insns | `1157` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b43483` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1071 |
| raw mem_writes | 6935 |
| stmts after lifting | 8006 |
| constant-only writes before fold | 7127 |
| constant-only writes after fold  | 7127 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 6360 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0xc8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b43485
```

## CSE common sub-expressions

```
    t1 = (v2952 - v2985)
    t2 = (v2987 - v2818)
    t3 = (v3005 + v2995)
    t4 = (v3057 - v3662)
    t5 = (v3664 - v3655)
    t6 = (v3680 + v3672)
    t7 = (v3655 + v3662)
    t8 = (v3705 + v3701)
    t9 = (v5980 ^ v5978)
   t10 = (v5982 * v5978)
   t11 = (v5993 >> 0x3c)
   t12 = (v6002 >> 0x20)
   t13 = (v6004 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
   t14 = (v6011 ^ v5989)
   t15 = (v6171 * v5978)
   t16 = (v6184 ^ v6182)
   t17 = (v6186 * v6182)
   t18 = (v6197 >> 0x3c)
   t19 = (v6206 >> 0x20)
   t20 = (v6208 >> (zext<64>(extract<7:0>(v6199)) & 0x3f))
   t21 = (v6215 ^ v6193)
   t22 = (v6222 * v6182)
   t23 = (v6229 ^ v6178)
   t24 = concat(0x669acd4b395311, ((v6266 == 0) ? 0x1 : 0x0))
   t25 = (v6276 ^ v6274)
   t26 = (v6289 * v6274)
   t27 = (v6300 >> 0x3c)
   t28 = (v6309 >> 0x20)
   t29 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
   t30 = (v6318 ^ v6296)
   t31 = (v6331 * v6274)
   t32 = (v6338 ^ v6178)
   t33 = concat(extract<63:8>(v6327), ((v6357 == 0) ? 0x1 : 0x0))
   t34 = (v5976 ^ v6365)
   t35 = (v6367 * v6365)
   t36 = (v6378 >> 0x3c)
   t37 = (v6387 >> 0x20)
   t38 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
   t39 = (v6396 ^ v6374)
   t40 = (v6403 * v6365)
   t41 = (v6410 ^ v6178)
   t42 = zext<?>(v6421)
   t43 = concat(extract<63:8>(v6422), (((v6357 == 0) ? 0x1 : 0x0) | ((v6266 == 0) ? 0x1 : 0x0)))
   t44 = concat(0x2c96ca75165e17, ((v6439 == 0) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v6422), ((((v6357 == 0) ? 0x1 : 0x0) | ((v6266 == 0) ? 0x1 : 0x0)) | ((v6439 == 0) ? 0x1 : 0x0)))
   t46 = zext<?>(v6455)
   t47 = -(v6640)
   t48 = -(v6656)
   t49 = (v6678 * v6033)
   t50 = (v6680 - v6656)
   t51 = (v6033 - v6656)
   t52 = (v6802 & v6800)
   t53 = (v6804 + v6804)
   t54 = (v6800 + v6061)
   t55 = (v6819 - v6811)
   t56 = (v6839 & v6837)
   t57 = (v6827 & v6837)
   t58 = (v6829 & v6837)
   t59 = (v6862 >> 0x25)
   t60 = (v6871 >> 0x24)
   t61 = zext<?>(v6880)
   t62 = concat(0x0, (((~(v6897) & ~(v6901)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6905)
   t64 = zext<?>(v6967)
   t65 = zext<?>(v6976)
   t66 = zext<?>(v6985)
   t67 = (v6986 << 0x25)
   t68 = (v6994 | v6855)
   t69 = (v7008 * v7001)
   t70 = (v7001 - v7014)
   t71 = (v7010 - v7014)
   t72 = (v7056 * v7014)
   t73 = concat(extract<63:8>(v7279), 0x0)
   t74 = concat(extract<63:8>(v7279), ((v6439 == 0) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v7279), (((v6439 == 0) ? 0x1 : 0x0) | ((v6357 == 0) ? 0x1 : 0x0)))
   t76 = concat(extract<63:8>(v7279), ((((v6439 == 0) ? 0x1 : 0x0) | ((v6357 == 0) ? 0x1 : 0x0)) | ((v6266 == 0) ? 0x1 : 0x0)))
   t77 = zext<?>(v7388)
   t78 = (v7466 - v7459)
   t79 = (v7476 + v7468)
   t80 = concat(extract<63:8>(v7468), 0xd0)
   t81 = concat(extract<63:8>(v7468), 0xd1)
   t82 = (v7711 + v7705)
   t83 = (v7985 * v6089)
   t84 = (v8002 - v8004)
   t85 = (v7987 + v8006)
   t86 = (v8014 - v7995)
   t87 = (v8006 + v5976)
   t88 = (v8034 - v7995)
   t89 = (v7995 + v8004)
   t90 = (v8078 + v8070)
   t91 = (v8149 - v8111)
   t92 = (v8151 + v8161)
   t93 = (v8200 + v8192)
   t94 = extract<63:56>(v2048)
   t95 = extract<55:48>(v2048)
   t96 = extract<47:40>(v2048)
   t97 = extract<39:32>(v2048)
   t98 = extract<31:24>(v2048)
   t99 = extract<23:16>(v2048)
  t100 = extract<15:8>(v2048)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2054)
  t109 = extract<55:48>(v2054)
  t110 = extract<47:40>(v2054)
  t111 = extract<39:32>(v2054)
  t112 = extract<31:24>(v2054)
  t113 = extract<23:16>(v2054)
  t114 = extract<15:8>(v2054)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2051)
  t130 = extract<55:48>(v2051)
  t131 = extract<47:40>(v2051)
  t132 = extract<39:32>(v2051)
  t133 = extract<31:24>(v2051)
  t134 = extract<23:16>(v2051)
  t135 = extract<15:8>(v2051)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2057)
  t151 = extract<55:48>(v2057)
  t152 = extract<47:40>(v2057)
  t153 = extract<39:32>(v2057)
  t154 = extract<31:24>(v2057)
  t155 = extract<23:16>(v2057)
  t156 = extract<15:8>(v2057)
  t157 = extract<63:56>(v2403)
  t158 = extract<55:48>(v2403)
  t159 = extract<47:40>(v2403)
  t160 = extract<39:32>(v2403)
  t161 = extract<31:24>(v2403)
  t162 = extract<23:16>(v2403)
  t163 = extract<15:8>(v2403)
  t164 = extract<63:56>(v2059)
  t165 = extract<55:48>(v2059)
  t166 = extract<47:40>(v2059)
  t167 = extract<39:32>(v2059)
  t168 = extract<31:24>(v2059)
  t169 = extract<23:16>(v2059)
  t170 = extract<15:8>(v2059)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = extract<63:56>(v2952)
  t179 = extract<55:48>(v2952)
  t180 = extract<47:40>(v2952)
  t181 = extract<39:32>(v2952)
  t182 = extract<31:24>(v2952)
  t183 = extract<23:16>(v2952)
  t184 = extract<15:8>(v2952)
  t185 = extract<63:56>(v3713)
  t186 = extract<55:48>(v3713)
  t187 = extract<47:40>(v3713)
  t188 = extract<39:32>(v3713)
  t189 = extract<31:24>(v3713)
  t190 = extract<23:16>(v3713)
  t191 = extract<15:8>(v3713)
  t192 = extract<63:56>(v6035)
  t193 = extract<55:48>(v6035)
  t194 = extract<47:40>(v6035)
  t195 = extract<39:32>(v6035)
  t196 = extract<31:24>(v6035)
  t197 = extract<23:16>(v6035)
  t198 = extract<15:8>(v6035)
  t199 = extract<63:56>(v6048)
  t200 = extract<55:48>(v6048)
  t201 = extract<47:40>(v6048)
  t202 = extract<39:32>(v6048)
  t203 = extract<31:24>(v6048)
  t204 = extract<23:16>(v6048)
  t205 = extract<15:8>(v6048)
  t206 = extract<63:56>(v6089)
  t207 = extract<55:48>(v6089)
  t208 = extract<47:40>(v6089)
  t209 = extract<39:32>(v6089)
  t210 = extract<31:24>(v6089)
  t211 = extract<23:16>(v6089)
  t212 = extract<15:8>(v6089)
  t213 = extract<63:56>(v6102)
  t214 = extract<55:48>(v6102)
  t215 = extract<47:40>(v6102)
  t216 = extract<39:32>(v6102)
  t217 = extract<31:24>(v6102)
  t218 = extract<23:16>(v6102)
  t219 = extract<15:8>(v6102)
  t220 = extract<63:56>(v6115)
  t221 = extract<55:48>(v6115)
  t222 = extract<47:40>(v6115)
  t223 = extract<39:32>(v6115)
  t224 = extract<31:24>(v6115)
  t225 = extract<23:16>(v6115)
  t226 = extract<15:8>(v6115)
  t227 = extract<63:56>(v6128)
  t228 = extract<55:48>(v6128)
  t229 = extract<47:40>(v6128)
  t230 = extract<39:32>(v6128)
  t231 = extract<31:24>(v6128)
  t232 = extract<23:16>(v6128)
  t233 = extract<15:8>(v6128)
  t234 = extract<63:56>(v6141)
  t235 = extract<55:48>(v6141)
  t236 = extract<47:40>(v6141)
  t237 = extract<39:32>(v6141)
  t238 = extract<31:24>(v6141)
  t239 = extract<23:16>(v6141)
  t240 = extract<15:8>(v6141)
  t241 = (v6251 - v6258)
  t242 = ((v6266 == 0) ? 0x1 : 0x0)
  t243 = extract<63:56>(v5976)
  t244 = extract<55:48>(v5976)
  t245 = extract<47:40>(v5976)
  t246 = extract<39:32>(v5976)
  t247 = extract<31:24>(v5976)
  t248 = extract<23:16>(v5976)
  t249 = extract<15:8>(v5976)
  t250 = (v6342 - v6349)
  t251 = ((v6357 == 0) ? 0x1 : 0x0)
  t252 = extract<31:0>(v6359)
  t253 = (v6414 - v6431)
  t254 = ((v6439 == 0) ? 0x1 : 0x0)
  t255 = ((((v6357 == 0) ? 0x1 : 0x0) | ((v6266 == 0) ? 0x1 : 0x0)) | ((v6439 == 0) ? 0x1 : 0x0))
  t256 = zext<?>(v6454)
  t257 = extract<63:56>(v6781)
  t258 = extract<55:48>(v6781)
  t259 = extract<47:40>(v6781)
  t260 = extract<39:32>(v6781)
  t261 = extract<31:24>(v6781)
  t262 = extract<23:16>(v6781)
  t263 = extract<15:8>(v6781)
  t264 = (extract<31:0>(v6873) & 0x8574c)
  t265 = (v6855 - v6848)
  t266 = (extract<31:0>(v6903) | v6880)
  t267 = (v6848 - v6841)
  t268 = (extract<31:0>(v6864) + zext<?>(v6915))
  t269 = (v6967 - v6905)
  t270 = (v6976 + 0x4042ba6)
  t271 = extract<63:56>(v7279)
  t272 = extract<55:48>(v7279)
  t273 = extract<47:40>(v7279)
  t274 = extract<39:32>(v7279)
  t275 = extract<31:24>(v7279)
  t276 = extract<23:16>(v7279)
  t277 = extract<15:8>(v7279)
  t278 = ((((v6439 == 0) ? 0x1 : 0x0) | ((v6357 == 0) ? 0x1 : 0x0)) | ((v6266 == 0) ? 0x1 : 0x0))
  t279 = zext<?>(v7387)
  t280 = extract<63:56>(v7595)
  t281 = extract<55:48>(v7595)
  t282 = extract<47:40>(v7595)
  t283 = extract<39:32>(v7595)
  t284 = extract<31:24>(v7595)
  t285 = extract<23:16>(v7595)
  t286 = extract<15:8>(v7595)
  t287 = extract<63:56>(v7104)
  t288 = extract<55:48>(v7104)
  t289 = extract<47:40>(v7104)
  t290 = extract<39:32>(v7104)
  t291 = extract<31:24>(v7104)
  t292 = extract<23:16>(v7104)
  t293 = extract<15:8>(v7104)
  t294 = extract<63:56>(v7630)
  t295 = extract<55:48>(v7630)
  t296 = extract<47:40>(v7630)
  t297 = extract<39:32>(v7630)
  t298 = extract<31:24>(v7630)
  t299 = extract<23:16>(v7630)
  t300 = extract<15:8>(v7630)
  t301 = extract<63:56>(v7310)
  t302 = extract<55:48>(v7310)
  t303 = extract<47:40>(v7310)
  t304 = extract<39:32>(v7310)
  t305 = extract<31:24>(v7310)
  t306 = extract<23:16>(v7310)
  t307 = extract<15:8>(v7310)
  t308 = extract<63:56>(v7719)
  t309 = extract<55:48>(v7719)
  t310 = extract<47:40>(v7719)
  t311 = extract<39:32>(v7719)
  t312 = extract<31:24>(v7719)
  t313 = extract<23:16>(v7719)
  t314 = extract<15:8>(v7719)
  t315 = extract<63:56>(v7861)
  t316 = extract<55:48>(v7861)
  t317 = extract<47:40>(v7861)
  t318 = extract<39:32>(v7861)
  t319 = extract<31:24>(v7861)
  t320 = extract<23:16>(v7861)
  t321 = extract<15:8>(v7861)
  t322 = extract<63:56>(v7896)
  t323 = extract<55:48>(v7896)
  t324 = extract<47:40>(v7896)
  t325 = extract<39:32>(v7896)
  t326 = extract<31:24>(v7896)
  t327 = extract<23:16>(v7896)
  t328 = extract<15:8>(v7896)
  t329 = extract<63:56>(v7931)
  t330 = extract<55:48>(v7931)
  t331 = extract<47:40>(v7931)
  t332 = extract<39:32>(v7931)
  t333 = extract<31:24>(v7931)
  t334 = extract<23:16>(v7931)
  t335 = extract<15:8>(v7931)
  t336 = extract<63:56>(v7966)
  t337 = extract<55:48>(v7966)
  t338 = extract<47:40>(v7966)
  t339 = extract<39:32>(v7966)
  t340 = extract<31:24>(v7966)
  t341 = extract<23:16>(v7966)
  t342 = extract<15:8>(v7966)
  t343 = extract<63:56>(v8088)
  t344 = extract<55:48>(v8088)
  t345 = extract<47:40>(v8088)
  t346 = extract<39:32>(v8088)
  t347 = extract<31:24>(v8088)
  t348 = extract<23:16>(v8088)
  t349 = extract<15:8>(v8088)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142609ed6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ac90d8: mov rbp, rsp
    rbp = v2796;

    // 0x140ac90e2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ac90ea: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x140ac916a: mov rdx, rcx
    rdx = v2937;

    // 0x140ac9171: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140ac9191: lea r9, [r11 + r8]
    r9 = v2824;

    // 0x140ac9195: sub rsi, r9
    rsi = t1;

    // 0x140ac9198: sub rsi, rdi
    rsi = t2;

    // 0x140ac91a8: add rax, rsi
    rax = t3;

    // 0x140ac91c1: mov rcx, rdx
    rcx = v3042;

    // 0x140ac91cf: mov rdx, rsi
    rdx = v3057;

    // 0x140ac91d5: mov r10, rdx
    r10 = v3061;

    // 0x140ac91db: sub r10, rax
    r10 = v3071;

    // 0x140ac91ee: add r11, r8
    r11 = v3097;

    // 0x140ac91f1: add r11, rax
    r11 = v3105;

    // 0x140ac91f4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ac9200: add r11, r9
    r11 = v3113;

    // 0x140ac920d: mov r13, rax
    r13 = v3121;

    // 0x140ac9213: mov rcx, rax
    rcx = v3121;

    // 0x140ac922b: mov r10, r9
    r10 = v3184;

    // 0x140ac9239: mov r8, r15
    r8 = v3197;

    // 0x140ac9247: add r8, r11
    r8 = v3210;

    // 0x140ac924a: mov rbx, r8
    rbx = v3214;

    // 0x140ac924d: add r8, r10
    r8 = v3190;

    // 0x140ac9261: add r12, r12
    r12 = v3245;

    // 0x140ac926e: add r10, r8
    r10 = v3260;

    // 0x140ac9271: mov r14, r10
    r14 = v3262;

    // 0x140ac9274: sub r10, r12
    r10 = v3262;

    // 0x140ac9291: mov rax, rcx
    rax = v3157;

    // 0x140ac92c2: mov r12, r8
    r12 = v3224;

    // 0x140ac92cb: mov rcx, rax
    rcx = v3369;

    // 0x140ac931e: mov r13, qword ptr [rbp - 0x80]
    r13 = v2820;

    // 0x140ac9325: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x140ac9329: mov r8, qword ptr [r11 + 0xc0]
    r8 = v2390;

    // 0x140ac934a: mov r12, qword ptr [rbp - 0x28]
    r12 = v2862;

    // 0x140ac9362: sub rax, r8
    rax = v3596;

    // 0x140ac9372: add r8, rcx
    r8 = v3511;

    // 0x140ac937a: add r9, r8
    r9 = v3622;

    // 0x140ac938e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2952;

    // 0x140ac9395: sub rsi, rcx
    rsi = t4;

    // 0x140ac9398: sub rsi, r8
    rsi = t5;

    // 0x140ac93a5: add rax, rsi
    rax = t6;

    // 0x140ac93b1: imul rax, rsi
    rax = v3682;

    // 0x140ac93b5: add r8, rcx
    r8 = t7;

    // 0x140ac93b8: add r8, rax
    r8 = t8;

    // 0x140ac93cc: mov rax, rdx
    rax = v3061;

    // 0x140ac93df: imul r8, rsi
    r8 = v3753;

    // 0x140ac93fa: mov rax, rdx
    rax = v3061;

    // 0x140ac940d: imul r8, rsi
    r8 = v3813;

    // 0x140ac942b: mov rax, rdx
    rax = v3061;

    // 0x140ac943e: imul r8, rsi
    r8 = v3873;

    // 0x140ac945c: mov rax, rdx
    rax = v3061;

    // 0x140ac946f: imul r8, rsi
    r8 = v3933;

    // 0x140ac948d: mov rax, rdx
    rax = v3061;

    // 0x140ac94a0: imul r8, rsi
    r8 = v3993;

    // 0x140ac94bb: mov rax, rdx
    rax = v3061;

    // 0x140ac94ce: imul r8, rsi
    r8 = v4053;

    // 0x140ac94ec: mov rax, rdx
    rax = v3061;

    // 0x140ac94ff: imul r8, rsi
    r8 = v4113;

    // 0x140ac952a: imul rax, rsi
    rax = v4171;

    // 0x140ac9531: mov rdi, rcx
    rdi = v4183;

    // 0x140ac953e: mov r9, qword ptr [rbp - 0x88]
    r9 = v3121;

    // 0x140ac9545: mov r8, r9
    r8 = v4195;

    // 0x140ac9548: xor r8, rdx
    r8 = v4193;

    // 0x140ac954f: mov rcx, r8
    rcx = v4206;

    // 0x140ac9556: mov rsi, r8
    rsi = v4206;

    // 0x140ac955d: shr rsi, cl
    rsi = v4221;

    // 0x140ac957b: mov rdx, r9
    rdx = v4195;

    // 0x140ac957e: mov r10, r9
    r10 = v4195;

    // 0x140ac9581: xor rdx, rax
    rdx = v4265;

    // 0x140ac9588: mov rcx, rdx
    rcx = v4278;

    // 0x140ac958f: mov rdi, rdx
    rdi = v4278;

    // 0x140ac95a6: xor r9, r8
    r9 = v4314;

    // 0x140ac95ad: mov rcx, r9
    rcx = v4323;

    // 0x140ac95b4: mov rdx, r9
    rdx = v4323;

    // 0x140ac95d6: mov r8, r10
    r8 = v4269;

    // 0x140ac95d9: xor r8, rax
    r8 = v4374;

    // 0x140ac95e0: mov rcx, r8
    rcx = v4385;

    // 0x140ac95e7: mov r9, r8
    r9 = v4385;

    // 0x140ac9657: mov r8, r10
    r8 = v4269;

    // 0x140ac965a: xor r8, rdx
    r8 = v4511;

    // 0x140ac9661: mov rcx, r8
    rcx = v4522;

    // 0x140ac9668: mov r9, r8
    r9 = v4522;

    // 0x140ac968e: mov rdi, rdx
    rdi = v4586;

    // 0x140ac969b: mov r8, r10
    r8 = v4269;

    // 0x140ac969e: xor r8, rdx
    r8 = v4590;

    // 0x140ac96a5: mov rcx, r8
    rcx = v4601;

    // 0x140ac96ac: mov rsi, r8
    rsi = v4601;

    // 0x140ac96b8: mov r11, rdi
    r11 = v4630;

    // 0x140ac96d3: mov rdi, r10
    rdi = v4269;

    // 0x140ac96d6: mov r9, r10
    r9 = v4269;

    // 0x140ac96d9: xor r9, rdx
    r9 = v4661;

    // 0x140ac96e0: mov rcx, r9
    rcx = v4674;

    // 0x140ac96e7: mov r8, r9
    r8 = v4674;

    // 0x140ac9705: xor r10, r9
    r10 = v4721;

    // 0x140ac970c: mov rcx, r10
    rcx = v4730;

    // 0x140ac9713: mov rdx, r10
    rdx = v4730;

    // 0x140ac971a: shr rdx, cl
    rdx = v4745;

    // 0x140ac972a: mov r15, rcx
    r15 = v4761;

    // 0x140ac9748: mov r9, rdi
    r9 = v4663;

    // 0x140ac974b: mov rbx, rdi
    rbx = v4663;

    // 0x140ac974e: xor r9, r8
    r9 = v4799;

    // 0x140ac9755: mov rcx, r9
    rcx = v4812;

    // 0x140ac975c: mov r10, r9
    r10 = v4812;

    // 0x140ac9773: mov rdx, rcx
    rdx = v4843;

    // 0x140ac9794: mov r9, rcx
    r9 = v4883;

    // 0x140ac97c2: sub r8, rax
    r8 = v4940;

    // 0x140ac97c9: mov rcx, rdx
    rcx = v4850;

    // 0x140ac97d7: mov rdi, rdx
    rdi = v4977;

    // 0x140ac97e4: mov r9, rbx
    r9 = v4803;

    // 0x140ac97e7: xor r9, rdx
    r9 = v4981;

    // 0x140ac97ee: mov rcx, r9
    rcx = v4992;

    // 0x140ac97f5: mov r10, r9
    r10 = v4992;

    // 0x140ac981a: add r8, rax
    r8 = v4903;

    // 0x140ac981d: mov rax, r10
    rax = v5050;

    // 0x140ac9820: sub rax, r8
    rax = v5076;

    // 0x140ac9834: add rcx, r8
    rcx = v5068;

    // 0x140ac9837: mov rbx, rcx
    rbx = v5100;

    // 0x140ac983a: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140ac984d: mov rsi, rax
    rsi = v5112;

    // 0x140ac9850: mov rdi, rax
    rdi = v5112;

    // 0x140ac985a: mov rcx, rsi
    rcx = v5127;

    // 0x140ac9861: mov rax, rsi
    rax = v5127;

    // 0x140ac9875: mov r9, rdi
    r9 = v5118;

    // 0x140ac987f: mov rcx, r9
    rcx = v5167;

    // 0x140ac9886: mov r10, r9
    r10 = v5167;

    // 0x140ac98bf: mov r10, rdi
    r10 = v5118;

    // 0x140ac98c2: mov rsi, rdi
    rsi = v5118;

    // 0x140ac98cc: mov rcx, rsi
    rcx = v5258;

    // 0x140ac98d3: mov r8, rsi
    r8 = v5258;

    // 0x140ac98f4: mov r14, rcx
    r14 = v5307;

    // 0x140ac9908: mov rsi, rdi
    rsi = v5118;

    // 0x140ac9919: mov rcx, rsi
    rcx = v5349;

    // 0x140ac9920: mov r8, rsi
    r8 = v5349;

    // 0x140ac9941: mov rsi, rcx
    rsi = v5398;

    // 0x140ac994b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2937;

    // 0x140ac995f: sub rdx, rbx
    rdx = v5429;

    // 0x140ac9970: mov r15, rdx
    r15 = v5452;

    // 0x140ac9973: mov rcx, r14
    rcx = v5314;

    // 0x140ac9981: mov rdi, rdx
    rdi = v5481;

    // 0x140ac9995: mov rcx, r10
    rcx = v5494;

    // 0x140ac999c: mov r8, r10
    r8 = v5494;

    // 0x140ac99c1: mov rax, r8
    rax = v5552;

    // 0x140ac99cb: sub rax, rbx
    rax = v5570;

    // 0x140ac99ce: sub rax, r15
    rax = v5583;

    // 0x140ac99e5: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2742;

    // 0x140ac99f7: mov r8, r11
    r8 = v5620;

    // 0x140ac9a01: mov rcx, r8
    rcx = v5633;

    // 0x140ac9a08: mov rsi, r8
    rsi = v5633;

    // 0x140ac9a1f: mov r9, r11
    r9 = v5620;

    // 0x140ac9a29: mov rcx, r9
    rcx = v5680;

    // 0x140ac9a30: mov r10, r9
    r10 = v5680;

    // 0x140ac9a57: add rax, rbx
    rax = v5108;

    // 0x140ac9a68: sub r15, rax
    r15 = v5769;

    // 0x140ac9a96: mov r9, r11
    r9 = v5620;

    // 0x140ac9aa0: mov rcx, r9
    rcx = v5830;

    // 0x140ac9aa7: mov r10, r9
    r10 = v5830;

    // 0x140ac9ad8: mov r9, r11
    r9 = v5620;

    // 0x140ac9ae2: mov rcx, r9
    rcx = v5904;

    // 0x140ac9ae9: mov r10, r9
    r10 = v5904;

    // 0x140ac9af0: shr r10, cl
    r10 = v5919;

    // 0x140ac9b14: mov rdi, r12
    rdi = v5110;

    // 0x140ac9b17: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ac9b29: mov r14, rdx
    r14 = v5976;

    // 0x140ac9b2c: xor r14, r12
    r14 = t9;

    // 0x140ac9b2f: imul r14, r12
    r14 = t10;

    // 0x140ac9b33: mov rcx, r14
    rcx = v5989;

    // 0x140ac9b36: shr rcx, 0x3c
    rcx = t11;

    // 0x140ac9b3a: mov rax, r14
    rax = v5989;

    // 0x140ac9b3d: shr rax, 0x20
    rax = t12;

    // 0x140ac9b41: shr rax, cl
    rax = t13;

    // 0x140ac9b44: mov rcx, rdi
    rcx = v5974;

    // 0x140ac9b47: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x140ac9b51: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x140ac9b55: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x140ac9b60: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140ac9b68: mov r10, qword ptr [rcx + 0x88]
    r10 = v2058;

    // 0x140ac9b8b: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x140ac9b99: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x140ac9ba7: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x140ac9bb5: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x140ac9bc3: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x140ac9bdb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3127;

    // 0x140ac9bdf: mov r13, qword ptr [rbp - 0x50]
    r13 = v3634;

    // 0x140ac9be7: xor rax, r14
    rax = t14;

    // 0x140ac9bea: imul rax, r12
    rax = t15;

    // 0x140ac9bf8: mov r14, rdx
    r14 = v5976;

    // 0x140ac9bfb: xor r14, rdi
    r14 = t16;

    // 0x140ac9bfe: imul r14, rdi
    r14 = t17;

    // 0x140ac9c02: mov rcx, r14
    rcx = v6193;

    // 0x140ac9c05: shr rcx, 0x3c
    rcx = t18;

    // 0x140ac9c09: mov r12, r14
    r12 = v6193;

    // 0x140ac9c0c: shr r12, 0x20
    r12 = t19;

    // 0x140ac9c10: shr r12, cl
    r12 = t20;

    // 0x140ac9c13: xor r12, r14
    r12 = t21;

    // 0x140ac9c16: imul r12, rdi
    r12 = t22;

    // 0x140ac9c1a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3042;

    // 0x140ac9c26: xor r12, rax
    r12 = t23;

    // 0x140ac9c36: setne r8b
    r8 = t24;

    // 0x140ac9c48: mov r14, rdx
    r14 = v5976;

    // 0x140ac9c52: xor r14, rbx
    r14 = t25;

    // 0x140ac9c55: imul r14, rbx
    r14 = t26;

    // 0x140ac9c59: mov rcx, r14
    rcx = v6296;

    // 0x140ac9c5c: shr rcx, 0x3c
    rcx = t27;

    // 0x140ac9c60: mov r12, r14
    r12 = v6296;

    // 0x140ac9c63: shr r12, 0x20
    r12 = t28;

    // 0x140ac9c67: shr r12, cl
    r12 = t29;

    // 0x140ac9c74: mov r13, qword ptr [rbp - 0x30]
    r13 = v3713;

    // 0x140ac9c7e: xor r12, r14
    r12 = t30;

    // 0x140ac9c81: imul r12, rbx
    r12 = t31;

    // 0x140ac9c85: xor r12, rax
    r12 = t32;

    // 0x140ac9c95: setne r13b
    r13 = t33;

    // 0x140ac9ca7: xor rdx, rbx
    rdx = t34;

    // 0x140ac9caa: imul rdx, rbx
    rdx = t35;

    // 0x140ac9cae: mov rcx, rdx
    rcx = v6374;

    // 0x140ac9cb1: shr rcx, 0x3c
    rcx = t36;

    // 0x140ac9cb5: mov r12, rdx
    r12 = v6374;

    // 0x140ac9cb8: shr r12, 0x20
    r12 = t37;

    // 0x140ac9cbc: shr r12, cl
    r12 = t38;

    // 0x140ac9cbf: xor r12, rdx
    r12 = t39;

    // 0x140ac9cc2: imul r12, rbx
    r12 = t40;

    // 0x140ac9cc6: xor r12, rax
    r12 = t41;

    // 0x140ac9cc9: mov eax, r13d
    rax = t42;

    // 0x140ac9ccc: or al, r8b
    rax = t43;

    // 0x140ac9cdc: setne cl
    rcx = t44;

    // 0x140ac9ce2: or al, cl
    rax = t45;

    // 0x140ac9ce4: movzx eax, al
    rax = t46;

    // 0x140ac9ced: mov rbx, rcx
    rbx = v6460;

    // 0x140ac9d01: mov rcx, r11
    rcx = v6478;

    // 0x140ac9d08: mov rdx, r11
    rdx = v6478;

    // 0x140ac9d23: mov rax, rdx
    rax = v6518;

    // 0x140ac9d26: sub rax, qword ptr [rbp - 0xd8]
    rax = v6536;

    // 0x140ac9d2d: sub rax, qword ptr [rbp - 0xe0]
    rax = v6538;

    // 0x140ac9d34: sub rax, qword ptr [rbp - 0x48]
    rax = v6546;

    // 0x140ac9d38: sub rax, r15
    rax = v6554;

    // 0x140ac9d48: mov rax, qword ptr [rbp - 0x70]
    rax = v5750;

    // 0x140ac9d4c: add rax, qword ptr [rbp - 0xb0]
    rax = v6020;

    // 0x140ac9d53: add rax, r15
    rax = v6582;

    // 0x140ac9d5e: add rax, rcx
    rax = v6590;

    // 0x140ac9d79: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6141;

    // 0x140ac9d80: sub rcx, rdx
    rcx = t47;

    // 0x140ac9d83: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4922;

    // 0x140ac9d8e: add rcx, rdx
    rcx = v6640;

    // 0x140ac9d91: sub rax, rcx
    rax = t48;

    // 0x140ac9d94: mov r15, qword ptr [rbp - 0x90]
    r15 = v5021;

    // 0x140ac9da9: imul rdx, r9
    rdx = t49;

    // 0x140ac9dad: sub rdx, rcx
    rdx = t50;

    // 0x140ac9db0: sub r9, rcx
    r9 = t51;

    // 0x140ac9db3: add rcx, rax
    rcx = v6656;

    // 0x140ac9db6: sub rdx, rax
    rdx = v6684;

    // 0x140ac9db9: sub r9, rax
    r9 = v6692;

    // 0x140ac9dbc: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5523;

    // 0x140ac9dc3: or r14, qword ptr [rbp - 0xc0]
    r14 = v5439;

    // 0x140ac9dd2: add rcx, rdx
    rcx = v6700;

    // 0x140ac9dd5: sub r9, rdx
    r9 = v6716;

    // 0x140ac9dd8: mov rax, rbx
    rax = v6467;

    // 0x140ac9ddb: mov r13, qword ptr [rbp - 0x10]
    r13 = v5779;

    // 0x140ac9ddf: or rax, r13
    rax = v6766;

    // 0x140ac9de6: mov rbx, rax
    rbx = v6768;

    // 0x140ac9de9: add r9, rcx
    r9 = v6748;

    // 0x140ac9dfa: mov rdx, r10
    rdx = v6061;

    // 0x140ac9dfd: and rdx, rcx
    rdx = t52;

    // 0x140ac9e00: add rdx, rdx
    rdx = t53;

    // 0x140ac9e03: add rcx, r10
    rcx = t54;

    // 0x140ac9e06: mov rax, rcx
    rax = v6819;

    // 0x140ac9e09: sub rcx, rdx
    rcx = t55;

    // 0x140ac9e16: mov r8, r10
    r8 = v6061;

    // 0x140ac9e19: and r8, rdx
    r8 = t56;

    // 0x140ac9e1c: and rax, rdx
    rax = t57;

    // 0x140ac9e1f: and rcx, rdx
    rcx = t58;

    // 0x140ac9e22: mov rsi, r10
    rsi = v6061;

    // 0x140ac9e25: shr rsi, 0x25
    rsi = t59;

    // 0x140ac9e29: mov rdx, r10
    rdx = v6061;

    // 0x140ac9e2c: shr rdx, 0x24
    rdx = t60;

    // 0x140ac9e30: and edx, 0x8574c
    rdx = t61;

    // 0x140ac9e3c: seta r11b
    r11 = t62;

    // 0x140ac9e40: or r11d, edx
    r11 = t63;

    // 0x140ac9e50: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3773;

    // 0x140ac9e66: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3833;

    // 0x140ac9e7f: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3893;

    // 0x140ac9e94: mov r8, qword ptr [rbp - 0x160]
    r8 = v3953;

    // 0x140ac9e9f: adc esi, 0
    rsi = t64;

    // 0x140ac9ea2: sub esi, r11d
    rsi = t65;

    // 0x140ac9ea5: add esi, 0x4042ba6
    rsi = t66;

    // 0x140ac9eab: shl rsi, 0x25
    rsi = t67;

    // 0x140ac9eaf: or rsi, rcx
    rsi = t68;

    // 0x140ac9ebc: imul rcx, rsi
    rcx = t69;

    // 0x140ac9ec0: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6035;

    // 0x140ac9ec7: sub rsi, r8
    rsi = t70;

    // 0x140ac9ece: sub rcx, r8
    rcx = t71;

    // 0x140ac9ed1: sub rcx, rsi
    rcx = v7028;

    // 0x140ac9ed8: add rcx, rsi
    rcx = v7024;

    // 0x140ac9ee5: imul r11, r8
    r11 = t72;

    // 0x140ac9ee9: lea rsi, [rcx + r8]
    rsi = v7014;

    // 0x140ac9eed: sub r11, rcx
    r11 = v7058;

    // 0x140ac9ef4: add rsi, r11
    rsi = v7062;

    // 0x140ac9ef7: add r11, rcx
    r11 = v7048;

    // 0x140ac9f01: add r11, rsi
    r11 = v7076;

    // 0x140ac9f04: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5398;

    // 0x140ac9f12: mov r12, qword ptr [rbp - 0x108]
    r12 = v5118;

    // 0x140ac9f19: mov rcx, r12
    rcx = v7121;

    // 0x140ac9f1c: sub rcx, rdx
    rcx = v7123;

    // 0x140ac9f30: mov r8, qword ptr [rbp - 0x60]
    r8 = v4013;

    // 0x140ac9f46: mov r8, qword ptr [rbp - 0x178]
    r8 = v4073;

    // 0x140ac9f67: mov r15, rdi
    r15 = v7188;

    // 0x140ac9f6a: or r15, r13
    r15 = v7190;

    // 0x140ac9f6d: imul r15, rcx
    r15 = v7125;

    // 0x140ac9f7f: sub rcx, rdx
    rcx = v7205;

    // 0x140ac9f82: add rdx, r15
    rdx = v7199;

    // 0x140ac9f88: mov r13, qword ptr [rbp - 0x20]
    r13 = v6467;

    // 0x140ac9f90: add rcx, rdx
    rcx = v7217;

    // 0x140ac9f93: or rbx, rdi
    rbx = v7188;

    // 0x140ac9f9a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6048;

    // 0x140ac9f9e: sub rdx, r8
    rdx = v7265;

    // 0x140ac9fa1: imul rdx, rbx
    rdx = v7267;

    // 0x140ac9fa5: add rdx, r8
    rdx = v7275;

    // 0x140ac9fac: sub r10, rax
    r10 = v6061;

    // 0x140ac9faf: imul r10, rbx
    r10 = v7298;

    // 0x140ac9fb3: add r10, rax
    r10 = v7306;

    // 0x140ac9fc0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6076;

    // 0x140ac9fc7: sub rbx, r8
    rbx = v7322;

    // 0x140ac9fcf: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6063;

    // 0x140ac9fd6: sbb r9, r15
    r9 = v7334;

    // 0x140ac9fd9: mov dl, byte ptr [rbp - 4]
    rdx = t73;

    // 0x140ac9fdc: and dl, byte ptr [rbp - 5]
    rdx = t73;

    // 0x140ac9fdf: mov r12, qword ptr [rbp - 0x18]
    r12 = v3042;

    // 0x140ac9feb: mov dl, byte ptr [rbp - 1]
    rdx = t74;

    // 0x140ac9fee: or dl, byte ptr [rbp - 2]
    rdx = t75;

    // 0x140ac9ff1: or dl, byte ptr [rbp - 3]
    rdx = t76;

    // 0x140ac9ff4: movzx edx, dl
    rdx = t77;

    // 0x140ac9fff: mov r14, qword ptr [rbp - 0x80]
    r14 = v2820;

    // 0x140aca011: or r9, rdx
    r9 = v7430;

    // 0x140aca014: add rax, r8
    rax = v7320;

    // 0x140aca027: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6089;

    // 0x140aca02e: sub rdx, r8
    rdx = t78;

    // 0x140aca03b: add r12, rdx
    r12 = t79;

    // 0x140aca03e: mov r14, qword ptr [rbp - 0x148]
    r14 = v4883;

    // 0x140aca04c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6726;

    // 0x140aca050: or rbx, qword ptr [rbp - 0x10]
    rbx = v5779;

    // 0x140aca054: mov rsi, rbx
    rsi = v7497;

    // 0x140aca057: or rsi, r13
    rsi = v7233;

    // 0x140aca05e: mov dl, byte ptr [rbp - 0x38]
    rdx = t80;

    // 0x140aca061: or dl, r13b
    rdx = t81;

    // 0x140aca075: mov r15, qword ptr [rbp - 0x68]
    r15 = v4133;

    // 0x140aca08b: mov r15, qword ptr [rbp - 0x188]
    r15 = v4235;

    // 0x140aca0a4: mov r14, qword ptr [rbp - 0x70]
    r14 = v6613;

    // 0x140aca0b4: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x140aca0bb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6781;

    // 0x140aca0cb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7279;

    // 0x140aca0e8: mov rdi, r15
    rdi = v7582;

    // 0x140aca0f6: or rax, rsi
    rax = v7694;

    // 0x140aca0f9: mov r14, rsi
    r14 = v7506;

    // 0x140aca0fc: imul rax, r12
    rax = v7478;

    // 0x140aca10d: add rcx, rax
    rcx = t82;

    // 0x140aca133: add r15, r8
    r15 = v7744;

    // 0x140aca136: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4922;

    // 0x140aca141: mov r12, qword ptr [rbp - 0x90]
    r12 = v5021;

    // 0x140aca148: or rcx, r12
    rcx = v7760;

    // 0x140aca14b: or rbx, rcx
    rbx = v7762;

    // 0x140aca14e: mov r9, qword ptr [rbp - 0x88]
    r9 = v3121;

    // 0x140aca155: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3511;

    // 0x140aca163: mov r11, qword ptr [rbp - 0x198]
    r11 = v4452;

    // 0x140aca16d: sub r11, r9
    r11 = v7794;

    // 0x140aca175: add r11, r9
    r11 = v7788;

    // 0x140aca178: add r11, r10
    r11 = v7778;

    // 0x140aca17b: mov r13, rdi
    r13 = v7676;

    // 0x140aca185: mov rax, qword ptr [rbp - 0x130]
    rax = v6102;

    // 0x140aca18c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7144;

    // 0x140aca190: sub rax, rsi
    rax = v7843;

    // 0x140aca193: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7247;

    // 0x140aca197: imul rax, rdx
    rax = v7847;

    // 0x140aca19b: add rax, rsi
    rax = v7857;

    // 0x140aca1a5: mov rax, qword ptr [rbp - 0x138]
    rax = v6115;

    // 0x140aca1ac: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7535;

    // 0x140aca1b0: sub rax, rsi
    rax = v7880;

    // 0x140aca1b3: imul rax, rdx
    rax = v7884;

    // 0x140aca1b7: add rax, rsi
    rax = v7892;

    // 0x140aca1c1: mov rax, qword ptr [rbp - 0x140]
    rax = v6128;

    // 0x140aca1c8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6925;

    // 0x140aca1cc: sub rax, rsi
    rax = v7915;

    // 0x140aca1cf: imul rax, rdx
    rax = v7919;

    // 0x140aca1d3: add rax, rsi
    rax = v7927;

    // 0x140aca1dd: mov rax, qword ptr [rbp - 0xa0]
    rax = v6141;

    // 0x140aca1e4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6942;

    // 0x140aca1e8: sub rax, rsi
    rax = v7950;

    // 0x140aca1eb: imul rax, rdx
    rax = v7954;

    // 0x140aca1ef: add rax, rsi
    rax = v7962;

    // 0x140aca203: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t83;

    // 0x140aca215: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2820;

    // 0x140aca226: mov rax, qword ptr [rbp - 0xd0]
    rax = v2952;

    // 0x140aca22d: sub r10, rax
    r10 = t84;

    // 0x140aca230: add rsi, r10
    rsi = t85;

    // 0x140aca233: sub rsi, r9
    rsi = t86;

    // 0x140aca23a: add r10, qword ptr [rbp - 0x128]
    r10 = t87;

    // 0x140aca241: sub r10, r9
    r10 = t88;

    // 0x140aca244: sub r10, rsi
    r10 = v8042;

    // 0x140aca24b: add r9, rax
    r9 = t89;

    // 0x140aca24e: add r9, rsi
    r9 = v8062;

    // 0x140aca25b: add rcx, r9
    rcx = t90;

    // 0x140aca25e: add rcx, r10
    rcx = v8080;

    // 0x140aca268: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v4467;

    // 0x140aca26f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6020;

    // 0x140aca28b: lea rsi, [rcx + rdx]
    rsi = v8111;

    // 0x140aca28f: mov r10, qword ptr [rbp - 0x38]
    r10 = v7552;

    // 0x140aca2a3: mov r10, rax
    r10 = v8004;

    // 0x140aca2a6: sub r10, rcx
    r10 = t91;

    // 0x140aca2b6: mov r14, rdi
    r14 = v7993;

    // 0x140aca2b9: add r10, rcx
    r10 = t92;

    // 0x140aca2bc: mov rax, qword ptr [rbp - 0x30]
    rax = v6726;

    // 0x140aca2c4: sub r10, rdx
    r10 = v8170;

    // 0x140aca2c7: sub r10, r9
    r10 = v8184;

    // 0x140aca2d4: add rcx, r10
    rcx = t93;

    // 0x140aca2d7: add rdx, rbx
    rdx = v8107;

    // 0x140aca2da: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6518;

    // 0x140aca2e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v5779;

    // 0x140aca2ec: sub rdi, r9
    rdi = v8220;

    // 0x140aca2ef: sub rdi, rcx
    rdi = v8234;

    // 0x140aca2ff: add r9, rsi
    r9 = v8127;

    // 0x140aca302: add r9, rcx
    r9 = v8260;

    // 0x140aca312: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6467;

    // 0x140aca31a: add rcx, rdx
    rcx = v8278;

    // 0x140aca342: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3542;

    // 0x140aca34d: sub rcx, rdx
    rcx = v8336;

    // 0x140aca367: add rcx, rdx
    rcx = v8356;

    // 0x140aca36e: add rcx, rsi
    rcx = v8358;

    // 0x140aca38a: mov rdx, rdi
    rdx = v8334;

    // 0x140aca38d: add rcx, rdi
    rcx = v8334;

    // 0x140aca390: mov r9, qword ptr [rbp - 0x190]
    r9 = v5050;

    // 0x140aca3b6: sub rdx, rsi
    rdx = v8429;

    // 0x140aca3ce: mov rdx, r9
    rdx = v8405;

    // 0x140aca3d4: add rdx, rsi
    rdx = v8461;

    // 0x140aca3d7: mov rsi, rdx
    rsi = v8469;

    // 0x140aca3e7: add rdx, rdi
    rdx = v8481;

    // 0x140aca3f1: sub r8, r15
    r8 = v7740;

    // 0x140aca3fe: add rdx, r8
    rdx = v8516;

    // 0x140aca405: sub r8, rdx
    r8 = v8508;

    // 0x140aca408: mov r9, rdx
    r9 = v8526;

    // 0x140aca415: add rdx, r8
    rdx = v8540;

    // 0x140aca41c: sub r8, rdx
    r8 = v8530;

    // 0x140aca429: add rsi, r8
    rsi = v8562;

    // 0x140aca430: sub r8, rsi
    r8 = v8554;

    // 0x140aca43d: add rdi, r8
    rdi = v8584;

    // 0x140aca444: add rcx, r15
    rcx = v8397;

    // 0x140aca447: add rcx, r9
    rcx = v8598;

    // 0x140aca44a: add rcx, rdx
    rcx = v8606;

    // 0x140aca44d: add rcx, rsi
    rcx = v8614;

    // 0x140aca450: add rcx, rdi
    rcx = v8622;

    // 0x140aca464: mov r12, r13
    r12 = v7830;

    // 0x140aca46e: pop rbp
    rbp = v2057;

    // 0x1403f7007: mov rsp, r12
    rsp = v8656;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7104;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7239;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7630;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7310;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7719;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7822;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7861;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7896;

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
    rbx = v7931;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7966;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8088;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f7017: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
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
    *(uint8_t*)0x7fff001fee77 = t101;
    *(uint8_t*)0x7fff001fee76 = t102;
    *(uint8_t*)0x7fff001fee75 = t103;
    *(uint8_t*)0x7fff001fee74 = t104;
    *(uint8_t*)0x7fff001fee73 = t105;
    *(uint8_t*)0x7fff001fee72 = t106;
    *(uint8_t*)0x7fff001fee71 = t107;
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
    *(uint8_t*)0x7fff001fee97 = t108;
    *(uint8_t*)0x7fff001fee96 = t109;
    *(uint8_t*)0x7fff001fee95 = t110;
    *(uint8_t*)0x7fff001fee94 = t111;
    *(uint8_t*)0x7fff001fee93 = t112;
    *(uint8_t*)0x7fff001fee92 = t113;
    *(uint8_t*)0x7fff001fee91 = t114;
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
    *(uint8_t*)0x7fff001feecf = t115;
    *(uint8_t*)0x7fff001feece = t116;
    *(uint8_t*)0x7fff001feecd = t117;
    *(uint8_t*)0x7fff001feecc = t118;
    *(uint8_t*)0x7fff001feecb = t119;
    *(uint8_t*)0x7fff001feeca = t120;
    *(uint8_t*)0x7fff001feec9 = t121;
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
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t129;
    *(uint8_t*)0x7fff001fef2e = t130;
    *(uint8_t*)0x7fff001fef2d = t131;
    *(uint8_t*)0x7fff001fef2c = t132;
    *(uint8_t*)0x7fff001fef2b = t133;
    *(uint8_t*)0x7fff001fef2a = t134;
    *(uint8_t*)0x7fff001fef29 = t135;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t136;
    *(uint8_t*)0x7fff001fef3e = t137;
    *(uint8_t*)0x7fff001fef3d = t138;
    *(uint8_t*)0x7fff001fef3c = t139;
    *(uint8_t*)0x7fff001fef3b = t140;
    *(uint8_t*)0x7fff001fef3a = t141;
    *(uint8_t*)0x7fff001fef39 = t142;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t143;
    *(uint8_t*)0x7fff001fef46 = t144;
    *(uint8_t*)0x7fff001fef45 = t145;
    *(uint8_t*)0x7fff001fef44 = t146;
    *(uint8_t*)0x7fff001fef43 = t147;
    *(uint8_t*)0x7fff001fef42 = t148;
    *(uint8_t*)0x7fff001fef41 = t149;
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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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
    *(uint8_t*)0x7fff001fef97 = t157;
    *(uint8_t*)0x7fff001fef96 = t158;
    *(uint8_t*)0x7fff001fef95 = t159;
    *(uint8_t*)0x7fff001fef94 = t160;
    *(uint8_t*)0x7fff001fef93 = t161;
    *(uint8_t*)0x7fff001fef92 = t162;
    *(uint8_t*)0x7fff001fef91 = t163;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t164;
    *(uint8_t*)0x7fff001fef9e = t165;
    *(uint8_t*)0x7fff001fef9d = t166;
    *(uint8_t*)0x7fff001fef9c = t167;
    *(uint8_t*)0x7fff001fef9b = t168;
    *(uint8_t*)0x7fff001fef9a = t169;
    *(uint8_t*)0x7fff001fef99 = t170;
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
    *(uint8_t*)0x7fff001fefb7 = t171;
    *(uint8_t*)0x7fff001fefb6 = t172;
    *(uint8_t*)0x7fff001fefb5 = t173;
    *(uint8_t*)0x7fff001fefb4 = t174;
    *(uint8_t*)0x7fff001fefb3 = t175;
    *(uint8_t*)0x7fff001fefb2 = t176;
    *(uint8_t*)0x7fff001fefb1 = t177;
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

    // 0x14042f5d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142609ee7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142609ef5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142609f07: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142609f1c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140ac90d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ac9109: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa54a65389b98213;

    // 0x140ac910c: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x140ac911c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa54a65389b98214;

    // 0x140ac9122: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2862;

    // 0x140ac9151: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaf42f92f08dabc9f;

    // 0x140ac9164: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaf42f92f08dabca0;

    // 0x140ac916d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2937;

    // 0x140ac9179: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t178;
    *(uint8_t*)0x7fff001fed66 = t179;
    *(uint8_t*)0x7fff001fed65 = t180;
    *(uint8_t*)0x7fff001fed64 = t181;
    *(uint8_t*)0x7fff001fed63 = t182;
    *(uint8_t*)0x7fff001fed62 = t183;
    *(uint8_t*)0x7fff001fed61 = t184;
    *(uint64_t*)0x7fff001fed60 = v2952;

    // 0x140ac918d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x1f;
    *(uint8_t*)0x7fff001fedb6 = 0xd3;
    *(uint8_t*)0x7fff001fedb5 = 0x1d;
    *(uint8_t*)0x7fff001fedb4 = 0x74;
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0xc9;
    *(uint8_t*)0x7fff001fedb1 = 0x9d;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x140ac91bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x778ff062e03830f0;

    // 0x140ac91c4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3042;

    // 0x140ac9203: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3127;

    // 0x140ac9216: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3121;

    // 0x140ac9250: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140ac92d5: cmp r11, rbx
    *(bytes<0>*)<sym> = v3210;

    // 0x140ac92dc: cmp rax, rbx
    *(bytes<0>*)<sym> = v3369;

    // 0x140ac92f1: cmp r14, r12
    *(bytes<0>*)<sym> = v3387;

    // 0x140ac92fa: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac930d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xb7;
    *(uint8_t*)0x7fff001fec8e = 0x50;
    *(uint8_t*)0x7fff001fec8d = 0x25;
    *(uint8_t*)0x7fff001fec8c = 0xaa;
    *(uint8_t*)0x7fff001fec8b = 0x16;
    *(uint8_t*)0x7fff001fec8a = 0xb4;
    *(uint8_t*)0x7fff001fec89 = 0x1e;
    *(uint64_t*)0x7fff001fec88 = v3511;

    // 0x140ac9330: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x3d;
    *(uint64_t*)0x7fff001fec80 = v3542;

    // 0x140ac937d: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3634;

    // 0x140ac93bb: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t185;
    *(uint8_t*)0x7fff001fee06 = t186;
    *(uint8_t*)0x7fff001fee05 = t187;
    *(uint8_t*)0x7fff001fee04 = t188;
    *(uint8_t*)0x7fff001fee03 = t189;
    *(uint8_t*)0x7fff001fee02 = t190;
    *(uint8_t*)0x7fff001fee01 = t191;
    *(uint64_t*)0x7fff001fee00 = v3713;

    // 0x140ac93e9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3773;

    // 0x140ac9417: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xdd;
    *(uint8_t*)0x7fff001fecc6 = 0xcc;
    *(uint8_t*)0x7fff001fecc5 = 0x18;
    *(uint8_t*)0x7fff001fecc4 = 0x22;
    *(uint8_t*)0x7fff001fecc3 = 0xfb;
    *(uint8_t*)0x7fff001fecc2 = 0x1e;
    *(uint8_t*)0x7fff001fecc1 = 0x36;
    *(uint64_t*)0x7fff001fecc0 = v3833;

    // 0x140ac9448: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x73;
    *(uint8_t*)0x7fff001fecce = 0x8;
    *(uint8_t*)0x7fff001feccd = 0x31;
    *(uint8_t*)0x7fff001feccc = 0x67;
    *(uint8_t*)0x7fff001feccb = 0x65;
    *(uint8_t*)0x7fff001fecca = 0xda;
    *(uint8_t*)0x7fff001fecc9 = 0xc9;
    *(uint64_t*)0x7fff001fecc8 = v3893;

    // 0x140ac9479: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x7e;
    *(uint8_t*)0x7fff001fecd6 = 0xbb;
    *(uint8_t*)0x7fff001fecd5 = 0x73;
    *(uint8_t*)0x7fff001fecd4 = 0x9d;
    *(uint8_t*)0x7fff001fecd3 = 0xa6;
    *(uint8_t*)0x7fff001fecd2 = 0xad;
    *(uint8_t*)0x7fff001fecd1 = 0x2b;
    *(uint64_t*)0x7fff001fecd0 = v3953;

    // 0x140ac94aa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x140ac94d8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x19;
    *(uint8_t*)0x7fff001fecbe = 0x57;
    *(uint8_t*)0x7fff001fecbd = 0xc4;
    *(uint8_t*)0x7fff001fecbc = 0x25;
    *(uint8_t*)0x7fff001fecbb = 0x84;
    *(uint8_t*)0x7fff001fecba = 0x82;
    *(uint8_t*)0x7fff001fecb9 = 0xb1;
    *(uint64_t*)0x7fff001fecb8 = v4073;

    // 0x140ac9509: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x140ac9563: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x5f;
    *(uint8_t*)0x7fff001fecae = 0xda;
    *(uint8_t*)0x7fff001fecad = 0x9c;
    *(uint8_t*)0x7fff001fecac = 0x8c;
    *(uint8_t*)0x7fff001fecab = 0x45;
    *(uint8_t*)0x7fff001fecaa = 0x79;
    *(uint8_t*)0x7fff001feca9 = 0x12;
    *(uint64_t*)0x7fff001feca8 = v4235;

    // 0x140ac9627: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xb8;
    *(uint8_t*)0x7fff001fec9e = 0xd;
    *(uint8_t*)0x7fff001fec9d = 0x91;
    *(uint8_t*)0x7fff001fec9c = 0xbb;
    *(uint8_t*)0x7fff001fec9b = 0x5c;
    *(uint8_t*)0x7fff001fec9a = 0x9a;
    *(uint8_t*)0x7fff001fec99 = 0xde;
    *(uint64_t*)0x7fff001fec98 = v4452;

    // 0x140ac9631: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x7d;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0xe;
    *(uint8_t*)0x7fff001fec94 = 0x70;
    *(uint8_t*)0x7fff001fec93 = 0xc8;
    *(uint8_t*)0x7fff001fec92 = 0x68;
    *(uint8_t*)0x7fff001fec91 = 0xde;
    *(uint64_t*)0x7fff001fec90 = v4467;

    // 0x140ac9688: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x41c953e8df92332e;

    // 0x140ac96bb: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4630;

    // 0x140ac972d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x8b;
    *(uint8_t*)0x7fff001fece6 = 0x4c;
    *(uint8_t*)0x7fff001fece5 = 0x53;
    *(uint8_t*)0x7fff001fece4 = 0x5c;
    *(uint8_t*)0x7fff001fece3 = 0x7b;
    *(uint8_t*)0x7fff001fece2 = 0xd7;
    *(uint8_t*)0x7fff001fece1 = 0x2b;
    *(uint64_t*)0x7fff001fece0 = v4761;

    // 0x140ac9776: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xfc;
    *(uint8_t*)0x7fff001fecde = 0x49;
    *(uint8_t*)0x7fff001fecdd = 0x1c;
    *(uint8_t*)0x7fff001fecdc = 0x2;
    *(uint8_t*)0x7fff001fecdb = 0x27;
    *(uint8_t*)0x7fff001fecda = 0x84;
    *(uint8_t*)0x7fff001fecd9 = 0x72;
    *(uint64_t*)0x7fff001fecd8 = v4843;

    // 0x140ac9797: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x21;
    *(uint8_t*)0x7fff001fecee = 0xfa;
    *(uint8_t*)0x7fff001feced = 0x21;
    *(uint8_t*)0x7fff001fecec = 0x3f;
    *(uint8_t*)0x7fff001feceb = 0xa9;
    *(uint8_t*)0x7fff001fecea = 0x3c;
    *(uint8_t*)0x7fff001fece9 = 0x53;
    *(uint64_t*)0x7fff001fece8 = v4883;

    // 0x140ac97b1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4922;

    // 0x140ac9802: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5021;

    // 0x140ac9813: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x2c;
    *(uint8_t*)0x7fff001feca6 = 0x6c;
    *(uint8_t*)0x7fff001feca5 = 0x6f;
    *(uint8_t*)0x7fff001feca4 = 0x28;
    *(uint8_t*)0x7fff001feca3 = 0x4b;
    *(uint8_t*)0x7fff001feca2 = 0x29;
    *(uint8_t*)0x7fff001feca1 = 0x97;
    *(uint64_t*)0x7fff001feca0 = v5050;

    // 0x140ac98ae: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0xc1;
    *(uint8_t*)0x7fff001fed16 = 0x9d;
    *(uint8_t*)0x7fff001fed15 = 0x74;
    *(uint8_t*)0x7fff001fed14 = 0x6c;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0x37;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v5227;

    // 0x140ac98f7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x50;
    *(uint8_t*)0x7fff001fed1e = 0x34;
    *(uint8_t*)0x7fff001fed1d = 0xca;
    *(uint8_t*)0x7fff001fed1c = 0x54;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0x38;
    *(uint8_t*)0x7fff001fed19 = 0x2;
    *(uint64_t*)0x7fff001fed18 = v5307;

    // 0x140ac990b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v5118;

    // 0x140ac9944: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf7;
    *(uint8_t*)0x7fff001fed26 = 0xe3;
    *(uint8_t*)0x7fff001fed25 = 0x16;
    *(uint8_t*)0x7fff001fed24 = 0x20;
    *(uint8_t*)0x7fff001fed23 = 0x5c;
    *(uint8_t*)0x7fff001fed22 = 0x54;
    *(uint8_t*)0x7fff001fed21 = 0x1f;
    *(uint64_t*)0x7fff001fed20 = v5398;

    // 0x140ac9965: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5439;

    // 0x140ac99a9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5523;

    // 0x140ac99ba: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xf;
    *(uint8_t*)0x7fff001fecb6 = 0x42;
    *(uint8_t*)0x7fff001fecb5 = 0xee;
    *(uint8_t*)0x7fff001fecb4 = 0x89;
    *(uint8_t*)0x7fff001fecb3 = 0x27;
    *(uint8_t*)0x7fff001fecb2 = 0xbe;
    *(uint8_t*)0x7fff001fecb1 = 0x87;
    *(uint64_t*)0x7fff001fecb0 = v5552;

    // 0x140ac99c4: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5108;

    // 0x140ac99d1: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5456;

    // 0x140ac9a49: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5724;

    // 0x140ac9a5a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5750;

    // 0x140ac9a6e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5779;

    // 0x140ac9a83: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6daa9435c254add1;

    // 0x140ac9a89: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140ac9ac5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24ce9866d53db9fb;

    // 0x140ac9acb: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140ac9b09: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbae19766a24b0473;

    // 0x140ac9b10: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ac9b4a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x5f;
    *(uint8_t*)0x7fff001fed86 = 0xfb;
    *(uint8_t*)0x7fff001fed85 = 0x28;
    *(uint8_t*)0x7fff001fed84 = 0xd;
    *(uint8_t*)0x7fff001fed83 = 0x50;
    *(uint8_t*)0x7fff001fed82 = 0xf;
    *(uint8_t*)0x7fff001fed81 = 0xc6;
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x140ac9b59: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t192;
    *(uint8_t*)0x7fff001fed4e = t193;
    *(uint8_t*)0x7fff001fed4d = t194;
    *(uint8_t*)0x7fff001fed4c = t195;
    *(uint8_t*)0x7fff001fed4b = t196;
    *(uint8_t*)0x7fff001fed4a = t197;
    *(uint8_t*)0x7fff001fed49 = t198;
    *(uint64_t*)0x7fff001fed48 = v6035;

    // 0x140ac9b64: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t199;
    *(uint8_t*)0x7fff001fee0e = t200;
    *(uint8_t*)0x7fff001fee0d = t201;
    *(uint8_t*)0x7fff001fee0c = t202;
    *(uint8_t*)0x7fff001fee0b = t203;
    *(uint8_t*)0x7fff001fee0a = t204;
    *(uint8_t*)0x7fff001fee09 = t205;
    *(uint64_t*)0x7fff001fee08 = v6048;

    // 0x140ac9b76: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6063;

    // 0x140ac9b84: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6076;

    // 0x140ac9b92: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t206;
    *(uint8_t*)0x7fff001fed8e = t207;
    *(uint8_t*)0x7fff001fed8d = t208;
    *(uint8_t*)0x7fff001fed8c = t209;
    *(uint8_t*)0x7fff001fed8b = t210;
    *(uint8_t*)0x7fff001fed8a = t211;
    *(uint8_t*)0x7fff001fed89 = t212;
    *(uint64_t*)0x7fff001fed88 = v6089;

    // 0x140ac9ba0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t213;
    *(uint8_t*)0x7fff001fed06 = t214;
    *(uint8_t*)0x7fff001fed05 = t215;
    *(uint8_t*)0x7fff001fed04 = t216;
    *(uint8_t*)0x7fff001fed03 = t217;
    *(uint8_t*)0x7fff001fed02 = t218;
    *(uint8_t*)0x7fff001fed01 = t219;
    *(uint64_t*)0x7fff001fed00 = v6102;

    // 0x140ac9bae: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t220;
    *(uint8_t*)0x7fff001fecfe = t221;
    *(uint8_t*)0x7fff001fecfd = t222;
    *(uint8_t*)0x7fff001fecfc = t223;
    *(uint8_t*)0x7fff001fecfb = t224;
    *(uint8_t*)0x7fff001fecfa = t225;
    *(uint8_t*)0x7fff001fecf9 = t226;
    *(uint64_t*)0x7fff001fecf8 = v6115;

    // 0x140ac9bbc: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t227;
    *(uint8_t*)0x7fff001fecf6 = t228;
    *(uint8_t*)0x7fff001fecf5 = t229;
    *(uint8_t*)0x7fff001fecf4 = t230;
    *(uint8_t*)0x7fff001fecf3 = t231;
    *(uint8_t*)0x7fff001fecf2 = t232;
    *(uint8_t*)0x7fff001fecf1 = t233;
    *(uint64_t*)0x7fff001fecf0 = v6128;

    // 0x140ac9bca: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t234;
    *(uint8_t*)0x7fff001fed96 = t235;
    *(uint8_t*)0x7fff001fed95 = t236;
    *(uint8_t*)0x7fff001fed94 = t237;
    *(uint8_t*)0x7fff001fed93 = t238;
    *(uint8_t*)0x7fff001fed92 = t239;
    *(uint8_t*)0x7fff001fed91 = t240;
    *(uint64_t*)0x7fff001fed90 = v6141;

    // 0x140ac9be3: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v6158;

    // 0x140ac9c33: cmp r12, rcx
    *(bytes<0>*)<sym> = t241;

    // 0x140ac9c3a: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2d = t242;

    // 0x140ac9c4b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t243;
    *(uint8_t*)0x7fff001fed0e = t244;
    *(uint8_t*)0x7fff001fed0d = t245;
    *(uint8_t*)0x7fff001fed0c = t246;
    *(uint8_t*)0x7fff001fed0b = t247;
    *(uint8_t*)0x7fff001fed0a = t248;
    *(uint8_t*)0x7fff001fed09 = t249;
    *(uint64_t*)0x7fff001fed08 = v5976;

    // 0x140ac9c92: cmp r12, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x140ac9c99: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t251;
    *(uint8_t*)0x7fff001fee2e = t251;

    // 0x140ac9cc9: mov eax, r13d
    *(bytes<0>*)<sym> = t252;

    // 0x140ac9cd9: cmp r12, rcx
    *(bytes<0>*)<sym> = t253;

    // 0x140ac9cdf: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t254;
    *(uint8_t*)0x7fff001fee2f = t254;

    // 0x140ac9ce4: movzx eax, al
    *(bytes<0>*)<sym> = t255;
    *(bytes<0>*)<sym> = t256;

    // 0x140ac9d1c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x7;
    *(uint8_t*)0x7fff001fed36 = 0xc8;
    *(uint8_t*)0x7fff001fed35 = 0x50;
    *(uint8_t*)0x7fff001fed34 = 0xf6;
    *(uint8_t*)0x7fff001fed33 = 0x8f;
    *(uint8_t*)0x7fff001fed32 = 0x43;
    *(uint8_t*)0x7fff001fed31 = 0x96;
    *(uint64_t*)0x7fff001fed30 = v6518;

    // 0x140ac9d56: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6467;

    // 0x140ac9d61: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x5f;
    *(uint8_t*)0x7fff001fedc6 = 0xfb;
    *(uint8_t*)0x7fff001fedc5 = 0x28;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0x50;
    *(uint8_t*)0x7fff001fedc2 = 0xf;
    *(uint8_t*)0x7fff001fedc1 = 0xc6;
    *(uint64_t*)0x7fff001fedc0 = v6613;

    // 0x140ac9dce: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6726;

    // 0x140ac9dec: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t257;
    *(uint8_t*)0x7fff001fedee = t258;
    *(uint8_t*)0x7fff001feded = t259;
    *(uint8_t*)0x7fff001fedec = t260;
    *(uint8_t*)0x7fff001fedeb = t261;
    *(uint8_t*)0x7fff001fedea = t262;
    *(uint8_t*)0x7fff001fede9 = t263;
    *(uint64_t*)0x7fff001fede8 = v6781;

    // 0x140ac9e30: and edx, 0x8574c
    *(bytes<0>*)<sym> = t264;

    // 0x140ac9e39: cmp rcx, rax
    *(bytes<0>*)<sym> = t265;

    // 0x140ac9e40: or r11d, edx
    *(bytes<0>*)<sym> = t266;

    // 0x140ac9e43: cmp rax, r8
    *(bytes<0>*)<sym> = t267;

    // 0x140ac9e58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6925;

    // 0x140ac9e71: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6942;

    // 0x140ac9e9f: adc esi, 0
    *(bytes<0>*)<sym> = t268;

    // 0x140ac9ea2: sub esi, r11d
    *(bytes<0>*)<sym> = t269;

    // 0x140ac9ea5: add esi, 0x4042ba6
    *(bytes<0>*)<sym> = t270;

    // 0x140ac9f38: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7144;

    // 0x140ac9f96: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7247;

    // 0x140ac9fa8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v7279;

    // 0x140ac9ff4: movzx edx, dl
    *(bytes<0>*)<sym> = t278;
    *(bytes<0>*)<sym> = t279;

    // 0x140aca07d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7535;

    // 0x140aca096: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7552;

    // 0x140aca0b0: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xb0;
    *(uint8_t*)0x7fff001fee1e = 0x27;
    *(uint8_t*)0x7fff001fee1d = 0x10;
    *(uint8_t*)0x7fff001fee1c = 0xae;
    *(uint8_t*)0x7fff001fee1b = 0x19;
    *(uint8_t*)0x7fff001fee1a = 0xb5;
    *(uint8_t*)0x7fff001fee19 = 0x53;
    *(uint64_t*)0x7fff001fee18 = v7569;

    // 0x140aca0b8: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0x27;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0xae;
    *(uint8_t*)0x7fff001fee43 = 0x19;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v7569;

    // 0x140aca0bf: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v7595;

    // 0x140aca0c3: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
    *(uint64_t*)0x7fff001fee70 = v7104;

    // 0x140aca0c7: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7239;

    // 0x140aca0cf: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
    *(uint64_t*)0x7fff001fee90 = v7630;

    // 0x140aca0d3: mov qword ptr [r15 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
    *(uint64_t*)0x7fff001feec8 = v7310;

    // 0x140aca0da: mov qword ptr [r15 + 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7449;

    // 0x140aca0e1: mov qword ptr [r15 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7441;

    // 0x140aca110: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v7719;

    // 0x140aca17e: mov qword ptr [rdi + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0xb7;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x25;
    *(uint8_t*)0x7fff001fef34 = 0xaa;
    *(uint8_t*)0x7fff001fef33 = 0x16;
    *(uint8_t*)0x7fff001fef32 = 0xb4;
    *(uint8_t*)0x7fff001fef31 = 0x1e;
    *(uint64_t*)0x7fff001fef30 = v7822;

    // 0x140aca19e: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v7861;

    // 0x140aca1ba: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
    *(uint64_t*)0x7fff001fef40 = v7896;

    // 0x140aca1d6: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v7931;

    // 0x140aca1f2: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
    *(uint64_t*)0x7fff001fef98 = v7966;

    // 0x140aca261: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
    *(uint64_t*)0x7fff001fefb0 = v8088;

    // 0x140aca31d: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0x45;
    *(uint8_t*)0x7fff001fefdc = 0x59;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0x36;
    *(uint8_t*)0x7fff001fefd9 = 0x79;
    *(uint64_t*)0x7fff001fefd8 = v8292;

    // 0x140aca371: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x5e;
    *(uint8_t*)0x7fff001fefe6 = 0x7e;
    *(uint8_t*)0x7fff001fefe5 = 0x38;
    *(uint8_t*)0x7fff001fefe4 = 0x68;
    *(uint8_t*)0x7fff001fefe3 = 0x88;
    *(uint8_t*)0x7fff001fefe2 = 0x21;
    *(uint8_t*)0x7fff001fefe1 = 0x8e;
    *(uint64_t*)0x7fff001fefe0 = v8370;

    // 0x140aca3ea: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x67;
    *(uint8_t*)0x7fff001fefee = 0x3;
    *(uint8_t*)0x7fff001fefed = 0x2d;
    *(uint8_t*)0x7fff001fefec = 0x6c;
    *(uint8_t*)0x7fff001fefeb = 0xf4;
    *(uint8_t*)0x7fff001fefea = 0x1a;
    *(uint8_t*)0x7fff001fefe9 = 0x87;
    *(uint64_t*)0x7fff001fefe8 = v8489;

    // 0x1403f700a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1403f700f;

    // 0x1403f7017: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1403f701b;

    // 0xb75025aa16b43483: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = 0x4e;
```
