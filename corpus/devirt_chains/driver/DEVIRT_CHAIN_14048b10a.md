# Devirtualized pseudocode — chain driver_14048b10a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048b10a` |
| seed | `0x785f5632f72663f9` |
| insns_emulated | `4000` |
| expected_insns | `1200` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d68e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1138 |
| raw mem_writes | 6669 |
| stmts after lifting | 7807 |
| constant-only writes before fold | 6926 |
| constant-only writes after fold  | 6926 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6279 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x7fff001ff0b0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d68e2
```

## CSE common sub-expressions

```
    t1 = (v3873 & v3869)
    t2 = (v3893 >> 0x22)
    t3 = (0x8 + v3871)
    t4 = (v3913 & v3869)
    t5 = zext<?>(v3930)
    t6 = (v3931 << 0x22)
    t7 = (v3939 | v3915)
    t8 = zext<?>(v3955)
    t9 = (v3963 - v3946)
   t10 = (v3946 - v3770)
   t11 = (v3965 * v3956)
   t12 = (v3981 + v3973)
   t13 = (v4024 * v3956)
   t14 = (v4052 + v4060)
   t15 = (v4141 * v4064)
   t16 = (v4180 + v4122)
   t17 = (v4184 + v4204)
   t18 = (v4212 - v4222)
   t19 = (v4234 + v4226)
   t20 = (v4549 & v4551)
   t21 = (v4539 + v4547)
   t22 = (v4560 & v4551)
   t23 = (v4547 >> 0x27)
   t24 = zext<?>(v4591)
   t25 = (v4592 << 0x27)
   t26 = (v4600 | v4562)
   t27 = (v5177 - v4614)
   t28 = (v5198 + v4614)
   t29 = (v6107 ^ v6103)
   t30 = (v6109 * v6103)
   t31 = (v6120 >> 0x3c)
   t32 = (v6129 >> 0x20)
   t33 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
   t34 = (v6138 ^ v6116)
   t35 = (v6155 * v6103)
   t36 = (v6168 ^ v6166)
   t37 = (v6170 * v6166)
   t38 = (v6181 >> 0x3c)
   t39 = (v6190 >> 0x20)
   t40 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
   t41 = (v6199 ^ v6177)
   t42 = (v6206 * v6166)
   t43 = (v6162 ^ v6213)
   t44 = (v6226 ^ v6224)
   t45 = (v6228 * v6224)
   t46 = (v6239 >> 0x3c)
   t47 = (v6248 >> 0x20)
   t48 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
   t49 = (v6264 ^ v6217)
   t50 = (v6257 ^ v6235)
   t51 = (v6273 * v6224)
   t52 = (v6280 ^ v6213)
   t53 = (v6291 ^ v6284)
   t54 = (v6293 | v6266)
   t55 = (v6309 ^ v6307)
   t56 = (v6311 * v6307)
   t57 = (v6322 >> 0x3c)
   t58 = (v6331 >> 0x20)
   t59 = (v6333 >> (zext<64>(extract<7:0>(v6324)) & 0x3f))
   t60 = (v6340 ^ v6318)
   t61 = (v6347 * v6307)
   t62 = (v6354 ^ v6213)
   t63 = (v6365 ^ v6358)
   t64 = (v6367 | v6300)
   t65 = concat(0x0, ((v6405 == 1) ? 0x1 : 0x0))
   t66 = (v6422 ^ v6420)
   t67 = (v6424 * v6420)
   t68 = (v6435 >> 0x3c)
   t69 = (v6444 >> 0x20)
   t70 = (v6446 >> (zext<64>(extract<7:0>(v6437)) & 0x3f))
   t71 = (v6453 ^ v6431)
   t72 = (v6460 * v6420)
   t73 = (v6467 ^ v6213)
   t74 = (v6489 - v5574)
   t75 = (v6491 - v5814)
   t76 = (v6531 + v6523)
   t77 = (v6608 * v6610)
   t78 = (v6616 * v6610)
   t79 = (v6659 - v6649)
   t80 = (v6661 + v6642)
   t81 = (v6612 - v6649)
   t82 = (v6701 + v6693)
   t83 = (v6677 - v6717)
   t84 = (v6717 + v6649)
   t85 = (v6618 - v6649)
   t86 = (v6624 - v6751)
   t87 = (v6743 - v6713)
   t88 = (v6759 - v6713)
   t89 = (v6869 - v6871)
   t90 = (v6933 + v6871)
   t91 = (v6947 * v6949)
   t92 = concat(extract<63:8>(v6861), 0x1)
   t93 = (v7059 * v7055)
   t94 = (v7061 + v6951)
   t95 = (v7055 * v6945)
   t96 = (v7077 * v6949)
   t97 = (v7073 + v7079)
   t98 = (v7329 + 0x1000)
   t99 = (v7331 & v7339)
  t100 = zext<?>(v7358)
  t101 = (v7359 << 0x22)
  t102 = (v7367 | v7341)
  t103 = (v7381 * v7374)
  t104 = (v7383 + v3332)
  t105 = (v7428 * v7374)
  t106 = (v7434 * v7374)
  t107 = (v7430 + v7424)
  t108 = (v7436 - v7424)
  t109 = concat(extract<63:8>(v7490), (extract<7:0>(v3955) ^ 0x1))
  t110 = concat(extract<63:8>(v7490), ((extract<7:0>(v3955) ^ 0x1) | 0x1))
  t111 = (v7806 & 0xffffffffffffff00)
  t112 = (v7815 | v7808)
  t113 = (v7824 * v7804)
  t114 = (v7804 - v7817)
  t115 = (v7817 + v7842)
  t116 = (v7826 - v7846)
  t117 = (v7830 - v7881)
  t118 = (v7865 - v7916)
  t119 = (v8149 - v8141)
  t120 = (v8151 - v7702)
  t121 = (v8159 + v8127)
  t122 = (v8185 - v8175)
  t123 = (v8201 + v8193)
  t124 = (v8167 - v8175)
  t125 = (v8217 - v8175)
  t126 = (v8277 + v8267)
  t127 = (v8287 + v8175)
  t128 = (v8319 + v8311)
  t129 = (v7889 - v8391)
  t130 = (v8409 - v8411)
  t131 = (v8413 - v8391)
  t132 = (v8463 + v8391)
  t133 = (v8556 - v8544)
  t134 = (v8590 + v8588)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2403)
  t199 = extract<55:48>(v2403)
  t200 = extract<47:40>(v2403)
  t201 = extract<39:32>(v2403)
  t202 = extract<31:24>(v2403)
  t203 = extract<23:16>(v2403)
  t204 = extract<15:8>(v2403)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v3280)
  t220 = extract<55:48>(v3280)
  t221 = extract<47:40>(v3280)
  t222 = extract<39:32>(v3280)
  t223 = extract<31:24>(v3280)
  t224 = extract<23:16>(v3280)
  t225 = extract<15:8>(v3280)
  t226 = extract<63:56>(v3306)
  t227 = extract<55:48>(v3306)
  t228 = extract<47:40>(v3306)
  t229 = extract<39:32>(v3306)
  t230 = extract<31:24>(v3306)
  t231 = extract<23:16>(v3306)
  t232 = extract<15:8>(v3306)
  t233 = extract<63:56>(v3332)
  t234 = extract<55:48>(v3332)
  t235 = extract<47:40>(v3332)
  t236 = extract<39:32>(v3332)
  t237 = extract<31:24>(v3332)
  t238 = extract<23:16>(v3332)
  t239 = extract<15:8>(v3332)
  t240 = extract<63:56>(v3358)
  t241 = extract<55:48>(v3358)
  t242 = extract<47:40>(v3358)
  t243 = extract<39:32>(v3358)
  t244 = extract<31:24>(v3358)
  t245 = extract<23:16>(v3358)
  t246 = extract<15:8>(v3358)
  t247 = extract<63:56>(v3384)
  t248 = extract<55:48>(v3384)
  t249 = extract<47:40>(v3384)
  t250 = extract<39:32>(v3384)
  t251 = extract<31:24>(v3384)
  t252 = extract<23:16>(v3384)
  t253 = extract<15:8>(v3384)
  t254 = extract<63:56>(v3875)
  t255 = extract<55:48>(v3875)
  t256 = extract<47:40>(v3875)
  t257 = extract<39:32>(v3875)
  t258 = extract<31:24>(v3875)
  t259 = extract<23:16>(v3875)
  t260 = extract<15:8>(v3875)
  t261 = extract<63:56>(v3895)
  t262 = extract<55:48>(v3895)
  t263 = extract<47:40>(v3895)
  t264 = extract<39:32>(v3895)
  t265 = extract<31:24>(v3895)
  t266 = extract<23:16>(v3895)
  t267 = extract<15:8>(v3895)
  t268 = (v3915 - 0x8)
  t269 = (extract<31:0>(v3895) + zext<?>(v3924))
  t270 = (extract<31:0>(v3953) >> 0x1f)
  t271 = extract<63:56>(v3956)
  t272 = extract<55:48>(v3956)
  t273 = extract<47:40>(v3956)
  t274 = extract<39:32>(v3956)
  t275 = extract<31:24>(v3955)
  t276 = extract<23:16>(v3955)
  t277 = extract<15:8>(v3955)
  t278 = (v4562 - v4553)
  t279 = ((0x64105 + extract<31:0>(v4569)) + zext<?>(v4585))
  t280 = extract<63:56>(v4614)
  t281 = extract<55:48>(v4614)
  t282 = extract<47:40>(v4614)
  t283 = extract<39:32>(v4614)
  t284 = extract<31:24>(v4614)
  t285 = extract<23:16>(v4614)
  t286 = extract<15:8>(v4614)
  t287 = extract<63:56>(v5202)
  t288 = extract<55:48>(v5202)
  t289 = extract<47:40>(v5202)
  t290 = extract<39:32>(v5202)
  t291 = extract<31:24>(v5202)
  t292 = extract<23:16>(v5202)
  t293 = extract<15:8>(v5202)
  t294 = extract<63:56>(v6471)
  t295 = extract<55:48>(v6471)
  t296 = extract<47:40>(v6471)
  t297 = extract<39:32>(v6471)
  t298 = extract<31:24>(v6471)
  t299 = extract<23:16>(v6471)
  t300 = extract<15:8>(v6471)
  t301 = extract<63:56>(v6861)
  t302 = extract<55:48>(v6861)
  t303 = extract<47:40>(v6861)
  t304 = extract<39:32>(v6861)
  t305 = extract<31:24>(v6861)
  t306 = extract<23:16>(v6861)
  t307 = extract<15:8>(v6861)
  t308 = extract<63:56>(v6937)
  t309 = extract<55:48>(v6937)
  t310 = extract<47:40>(v6937)
  t311 = extract<39:32>(v6937)
  t312 = extract<31:24>(v6937)
  t313 = extract<23:16>(v6937)
  t314 = extract<15:8>(v6937)
  t315 = extract<63:56>(v7099)
  t316 = extract<55:48>(v7099)
  t317 = extract<47:40>(v7099)
  t318 = extract<39:32>(v7099)
  t319 = extract<31:24>(v7099)
  t320 = extract<23:16>(v7099)
  t321 = extract<15:8>(v7099)
  t322 = (v7341 - v3875)
  t323 = (extract<31:0>(v7356) + zext<?>(v7350))
  t324 = extract<63:56>(v7471)
  t325 = extract<55:48>(v7471)
  t326 = extract<47:40>(v7471)
  t327 = extract<39:32>(v7471)
  t328 = extract<31:24>(v7471)
  t329 = extract<23:16>(v7471)
  t330 = extract<15:8>(v7471)
  t331 = extract<63:56>(v7846)
  t332 = extract<55:48>(v7846)
  t333 = extract<47:40>(v7846)
  t334 = extract<39:32>(v7846)
  t335 = extract<31:24>(v7846)
  t336 = extract<23:16>(v7846)
  t337 = extract<15:8>(v7846)
  t338 = extract<63:56>(v7901)
  t339 = extract<55:48>(v7901)
  t340 = extract<47:40>(v7901)
  t341 = extract<39:32>(v7901)
  t342 = extract<31:24>(v7901)
  t343 = extract<23:16>(v7901)
  t344 = extract<15:8>(v7901)
  t345 = extract<63:56>(v8335)
  t346 = extract<55:48>(v8335)
  t347 = extract<47:40>(v8335)
  t348 = extract<39:32>(v8335)
  t349 = extract<31:24>(v8335)
  t350 = extract<23:16>(v8335)
  t351 = extract<15:8>(v8335)
  t352 = extract<63:56>(v8495)
  t353 = extract<55:48>(v8495)
  t354 = extract<47:40>(v8495)
  t355 = extract<39:32>(v8495)
  t356 = extract<31:24>(v8495)
  t357 = extract<23:16>(v8495)
  t358 = extract<15:8>(v8495)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14287169a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413f1f97: mov rbp, rsp
    rbp = v2770;

    // 0x1413f1fa1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413f1fa9: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1413f1fb1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1413f1fcd: mov rdx, r15
    rdx = v2807;

    // 0x1413f1fe7: mov r9, r14
    r9 = v2794;

    // 0x1413f1fea: xor r9, rdi
    r9 = v2821;

    // 0x1413f1ff1: mov rcx, r9
    rcx = v2832;

    // 0x1413f1ff8: mov rsi, r9
    rsi = v2832;

    // 0x1413f2016: mov r9, r14
    r9 = v2794;

    // 0x1413f2019: xor r9, rdi
    r9 = v2880;

    // 0x1413f2020: mov rcx, r9
    rcx = v2891;

    // 0x1413f2027: mov rbx, r12
    rbx = v2673;

    // 0x1413f202a: mov r11, r9
    r11 = v2891;

    // 0x1413f203e: mov r12, r11
    r12 = v2929;

    // 0x1413f2058: mov r9, r14
    r9 = v2794;

    // 0x1413f205b: xor r9, rsi
    r9 = v2951;

    // 0x1413f2062: mov rcx, r9
    rcx = v2962;

    // 0x1413f2069: mov r11, r9
    r11 = v2962;

    // 0x1413f2090: or rcx, rdi
    rcx = v2944;

    // 0x1413f20a1: mov r9, r14
    r9 = v2794;

    // 0x1413f20a4: xor r9, rdi
    r9 = v3045;

    // 0x1413f20ab: mov rcx, r9
    rcx = v3056;

    // 0x1413f20b2: mov r11, r9
    r11 = v3056;

    // 0x1413f20e2: imul rcx, rdi
    rcx = v3113;

    // 0x1413f210f: mov rsi, r9
    rsi = v3172;

    // 0x1413f2129: mov r9, rax
    r9 = v2792;

    // 0x1413f2136: imul r10, rsi
    r10 = v3205;

    // 0x1413f213a: mov r12, rsi
    r12 = v3174;

    // 0x1413f2147: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1413f2151: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x1413f2161: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x1413f2169: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x1413f2177: mov rax, qword ptr [rbx + 0x100]
    rax = v2055;

    // 0x1413f2190: mov rax, qword ptr [rbx + 0x120]
    rax = v2057;

    // 0x1413f21ac: mov rax, qword ptr [rbx + 0x170]
    rax = v2049;

    // 0x1413f21dd: mov r10, r14
    r10 = v2794;

    // 0x1413f21e4: mov rax, r14
    rax = v2794;

    // 0x1413f21e7: mov rcx, r14
    rcx = v2794;

    // 0x1413f21fb: mov r13, r10
    r13 = v3425;

    // 0x1413f220a: or r8, rsi
    r8 = v3416;

    // 0x1413f220d: mov rsi, r15
    rsi = v2807;

    // 0x1413f2210: sub rsi, r8
    rsi = v3510;

    // 0x1413f2213: imul rsi, rdi
    rsi = v3512;

    // 0x1413f221e: sub r10, r8
    r10 = v3524;

    // 0x1413f2221: add r8, rsi
    r8 = v3520;

    // 0x1413f2227: imul r10, r12
    r10 = v3542;

    // 0x1413f2260: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2796;

    // 0x1413f2278: imul r10, rdi
    r10 = v3640;

    // 0x1413f228c: imul r8, r12
    r8 = v3654;

    // 0x1413f22a1: add rsi, rcx
    rsi = v3434;

    // 0x1413f22bf: or r8, rsi
    r8 = v3715;

    // 0x1413f22c2: mov rsi, r15
    rsi = v2807;

    // 0x1413f22c5: sub rsi, r8
    rsi = v3754;

    // 0x1413f22c8: imul rsi, rdi
    rsi = v3756;

    // 0x1413f22cc: mov r9, rdi
    r9 = v3119;

    // 0x1413f22d6: mov r10, rdi
    r10 = v3770;

    // 0x1413f22d9: sub r10, r8
    r10 = v3772;

    // 0x1413f22dc: add r8, rsi
    r8 = v3764;

    // 0x1413f22ec: mov rax, rbx
    rax = v3621;

    // 0x1413f22ff: imul r10, r12
    r10 = v3790;

    // 0x1413f2324: mov r12, rax
    r12 = v3800;

    // 0x1413f2339: mov rax, qword ptr [rbp - 0x30]
    rax = v3306;

    // 0x1413f233d: mov rcx, rax
    rcx = v3871;

    // 0x1413f2340: and rcx, r8
    rcx = t1;

    // 0x1413f234a: mov r10, rax
    r10 = v3871;

    // 0x1413f234d: shr r10, 0x22
    r10 = t2;

    // 0x1413f2358: lea rsi, [rax + 8]
    rsi = t3;

    // 0x1413f235c: and rsi, r8
    rsi = t4;

    // 0x1413f2363: adc r10d, 0
    r10 = t5;

    // 0x1413f2367: shl r10, 0x22
    r10 = t6;

    // 0x1413f236b: or r10, rsi
    r10 = t7;

    // 0x1413f236e: mov rax, qword ptr [rbp - 0x38]
    rax = v3332;

    // 0x1413f2372: shr eax, 0x1f
    rax = t8;

    // 0x1413f2375: mov r8, r15
    r8 = v2807;

    // 0x1413f2378: sub r8, r10
    r8 = t9;

    // 0x1413f237b: sub r10, rdi
    r10 = t10;

    // 0x1413f237e: imul r8, rax
    r8 = t11;

    // 0x1413f2382: add r8, r10
    r8 = t12;

    // 0x1413f2392: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3319;

    // 0x1413f239c: mov r10, r15
    r10 = v4004;

    // 0x1413f23af: mov r14, r13
    r14 = v4002;

    // 0x1413f23c5: imul rbx, rax
    rbx = t13;

    // 0x1413f23c9: mov rcx, rax
    rcx = v3956;

    // 0x1413f23d0: add r10, rbx
    r10 = t14;

    // 0x1413f2401: mov r14, r15
    r14 = v4004;

    // 0x1413f2418: imul rdx, r9
    rdx = v4104;

    // 0x1413f2422: imul rax, rcx
    rax = t15;

    // 0x1413f2426: add rax, rdi
    rax = t16;

    // 0x1413f2429: mov rsi, r13
    rsi = v4002;

    // 0x1413f242f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2792;

    // 0x1413f2439: add rax, rsi
    rax = t17;

    // 0x1413f243c: mov r14, qword ptr [rbp - 0x40]
    r14 = v3246;

    // 0x1413f2440: imul rbx, r14
    rbx = v4164;

    // 0x1413f2444: sub rax, rbx
    rax = t18;

    // 0x1413f2451: add rsi, rax
    rsi = t19;

    // 0x1413f245e: add rdx, rsi
    rdx = v4252;

    // 0x1413f246c: mov rax, qword ptr [r8 + rsi]
    rax = v3811;

    // 0x1413f247f: mov rax, qword ptr [r10 + rsi]
    rax = v3811;

    // 0x1413f2483: mov r8, rsi
    r8 = v4276;

    // 0x1413f2497: mov rdi, qword ptr [rax + rdx]
    rdi = v3811;

    // 0x1413f24b8: imul r15, r9
    r15 = v4344;

    // 0x1413f24e5: imul rsi, r14
    rsi = v4383;

    // 0x1413f24f6: add r10, rdx
    r10 = v4435;

    // 0x1413f24f9: mov rsi, rdi
    rsi = v4323;

    // 0x1413f24fc: mov rax, rdi
    rax = v4323;

    // 0x1413f250c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3293;

    // 0x1413f2510: mov rdx, rdi
    rdx = v4468;

    // 0x1413f251a: mov rax, rsi
    rax = v4455;

    // 0x1413f251d: mov rcx, rsi
    rcx = v4455;

    // 0x1413f2530: mov r8, rdi
    r8 = v4468;

    // 0x1413f2545: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3332;

    // 0x1413f2549: mov rax, rsi
    rax = v4547;

    // 0x1413f2556: and rax, rcx
    rax = t20;

    // 0x1413f2559: lea rdx, [r8 + rsi]
    rdx = t21;

    // 0x1413f255d: and rdx, rcx
    rdx = t22;

    // 0x1413f2560: shr rsi, 0x27
    rsi = t23;

    // 0x1413f256b: adc r8d, esi
    r8 = t24;

    // 0x1413f256e: shl r8, 0x27
    r8 = t25;

    // 0x1413f2572: or r8, rdx
    r8 = t26;

    // 0x1413f2575: mov r12, r8
    r12 = v4607;

    // 0x1413f2582: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3425;

    // 0x1413f2586: mov rax, rcx
    rax = v4618;

    // 0x1413f258c: mov rdi, rax
    rdi = v4622;

    // 0x1413f2597: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1413f25ae: mov rax, qword ptr [rbp - 0x70]
    rax = v3447;

    // 0x1413f25b5: mov rcx, rax
    rcx = v4664;

    // 0x1413f25ba: add rcx, rdi
    rcx = v4627;

    // 0x1413f25ec: mov rdi, rcx
    rdi = v4679;

    // 0x1413f25f8: mov rax, rcx
    rax = v4679;

    // 0x1413f262d: mov rsi, rcx
    rsi = v4679;

    // 0x1413f2669: mov r8, rax
    r8 = v4964;

    // 0x1413f267e: mov rsi, r13
    rsi = v4641;

    // 0x1413f2681: xor rsi, rdx
    rsi = v4982;

    // 0x1413f2688: mov rcx, rsi
    rcx = v4993;

    // 0x1413f268f: mov rdi, rsi
    rdi = v4993;

    // 0x1413f2699: or r8, rax
    r8 = v4971;

    // 0x1413f269c: mov rbx, r8
    rbx = v5022;

    // 0x1413f26b1: mov r11, rdi
    r11 = v5053;

    // 0x1413f26c2: mov r15, qword ptr [rbp - 0x20]
    r15 = v3399;

    // 0x1413f26c6: mov rsi, r15
    rsi = v5075;

    // 0x1413f26c9: xor rsi, rdx
    rsi = v5073;

    // 0x1413f26d0: mov rcx, rsi
    rcx = v5086;

    // 0x1413f26d7: mov r8, rsi
    r8 = v5086;

    // 0x1413f26eb: mov r9, r15
    r9 = v5075;

    // 0x1413f26ee: xor r9, rdi
    r9 = v5115;

    // 0x1413f26f5: mov rcx, r9
    rcx = v5126;

    // 0x1413f26fc: mov rax, r9
    rax = v5126;

    // 0x1413f2714: mov rdi, rbx
    rdi = v5029;

    // 0x1413f271e: sub rdi, r12
    rdi = t27;

    // 0x1413f2721: imul rdi, r14
    rdi = v5190;

    // 0x1413f2725: add rdi, r12
    rdi = t28;

    // 0x1413f2735: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5212;

    // 0x1413f275f: mov r9, r15
    r9 = v5075;

    // 0x1413f2762: xor r9, r8
    r9 = v5256;

    // 0x1413f2769: mov rcx, r9
    rcx = v5267;

    // 0x1413f2770: mov r11, r9
    r11 = v5267;

    // 0x1413f27ae: mov r8, r15
    r8 = v5075;

    // 0x1413f27b1: xor r8, rsi
    r8 = v5355;

    // 0x1413f27b8: mov rcx, r8
    rcx = v5366;

    // 0x1413f27bf: mov r9, r8
    r9 = v5366;

    // 0x1413f27f4: mov r8, rsi
    r8 = v5446;

    // 0x1413f2801: mov r9, r15
    r9 = v5075;

    // 0x1413f2804: xor r9, rsi
    r9 = v5450;

    // 0x1413f280b: mov rcx, r9
    rcx = v5461;

    // 0x1413f280e: mov r11, r9
    r11 = v5461;

    // 0x1413f2842: mov rcx, r9
    rcx = v5532;

    // 0x1413f2859: add rsi, rdx
    rsi = v5220;

    // 0x1413f2866: mov rdx, r13
    rdx = v4641;

    // 0x1413f2869: xor rdx, rax
    rdx = v5582;

    // 0x1413f2870: mov rcx, rdx
    rcx = v5593;

    // 0x1413f2877: mov rdi, rdx
    rdi = v5593;

    // 0x1413f288e: mov r9, r13
    r9 = v4641;

    // 0x1413f2891: xor r9, r8
    r9 = v5629;

    // 0x1413f2898: mov rcx, r9
    rcx = v5640;

    // 0x1413f289f: mov rdx, r9
    rdx = v5640;

    // 0x1413f28a6: shr rdx, cl
    rdx = v5655;

    // 0x1413f28c1: mov r8, r13
    r8 = v4641;

    // 0x1413f28c4: xor r8, rax
    r8 = v5691;

    // 0x1413f28cb: mov rcx, r8
    rcx = v5702;

    // 0x1413f28d2: mov r9, r8
    r9 = v5702;

    // 0x1413f2900: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x1413f290e: mov r11, rax
    r11 = v5767;

    // 0x1413f2925: imul r10, rdi
    r10 = v5806;

    // 0x1413f2940: mov rdi, r13
    rdi = v4641;

    // 0x1413f2943: xor rdi, rax
    rdi = v5838;

    // 0x1413f294a: mov rcx, rdi
    rcx = v5849;

    // 0x1413f2951: mov r9, rdi
    r9 = v5849;

    // 0x1413f2981: mov rbx, rax
    rbx = v5930;

    // 0x1413f298e: xor r13, rax
    r13 = v5934;

    // 0x1413f2995: mov rcx, r13
    rcx = v5943;

    // 0x1413f299c: mov r9, r13
    r9 = v5943;

    // 0x1413f29a3: shr r9, cl
    r9 = v5958;

    // 0x1413f29c1: mov rcx, r9
    rcx = v6003;

    // 0x1413f29de: mov r14, qword ptr [rbp - 0x58]
    r14 = v3856;

    // 0x1413f29e5: lea r9, [r10 + r8]
    r9 = v5814;

    // 0x1413f2a05: add r11, rdi
    r11 = v6066;

    // 0x1413f2a12: mov r12, qword ptr [rbp - 0x30]
    r12 = v3306;

    // 0x1413f2a16: mov r13, r12
    r13 = v6105;

    // 0x1413f2a19: xor r13, r15
    r13 = t29;

    // 0x1413f2a1c: imul r13, r15
    r13 = t30;

    // 0x1413f2a20: mov rcx, r13
    rcx = v6116;

    // 0x1413f2a23: shr rcx, 0x3c
    rcx = t31;

    // 0x1413f2a27: mov rbx, r13
    rbx = v6116;

    // 0x1413f2a2a: shr rbx, 0x20
    rbx = t32;

    // 0x1413f2a2e: shr rbx, cl
    rbx = t33;

    // 0x1413f2a3e: xor rbx, r13
    rbx = t34;

    // 0x1413f2a41: imul rbx, r15
    rbx = t35;

    // 0x1413f2a4f: mov r13, r12
    r13 = v6105;

    // 0x1413f2a52: xor r13, r15
    r13 = t36;

    // 0x1413f2a55: imul r13, r15
    r13 = t37;

    // 0x1413f2a59: mov rcx, r13
    rcx = v6177;

    // 0x1413f2a5c: shr rcx, 0x3c
    rcx = t38;

    // 0x1413f2a60: mov r11, r13
    r11 = v6177;

    // 0x1413f2a63: shr r11, 0x20
    r11 = t39;

    // 0x1413f2a67: shr r11, cl
    r11 = t40;

    // 0x1413f2a6a: xor r11, r13
    r11 = t41;

    // 0x1413f2a6d: imul r11, r15
    r11 = t42;

    // 0x1413f2a71: xor rbx, r11
    rbx = t43;

    // 0x1413f2a7e: mov rax, r12
    rax = v6105;

    // 0x1413f2a81: xor rax, r15
    rax = t44;

    // 0x1413f2a84: imul rax, r15
    rax = t45;

    // 0x1413f2a88: mov rcx, rax
    rcx = v6235;

    // 0x1413f2a8b: shr rcx, 0x3c
    rcx = t46;

    // 0x1413f2a8f: mov r13, rax
    r13 = v6235;

    // 0x1413f2a92: shr r13, 0x20
    r13 = t47;

    // 0x1413f2a96: shr r13, cl
    r13 = t48;

    // 0x1413f2aa3: xor rcx, rbx
    rcx = t49;

    // 0x1413f2aa6: xor r13, rax
    r13 = t50;

    // 0x1413f2aa9: imul r13, r15
    r13 = t51;

    // 0x1413f2aad: xor r13, r11
    r13 = t52;

    // 0x1413f2aba: xor rbx, r13
    rbx = t53;

    // 0x1413f2abd: or rbx, rcx
    rbx = t54;

    // 0x1413f2aca: mov r15, r12
    r15 = v6105;

    // 0x1413f2acd: xor r15, rax
    r15 = t55;

    // 0x1413f2ad0: imul r15, rax
    r15 = t56;

    // 0x1413f2ad4: mov rcx, r15
    rcx = v6318;

    // 0x1413f2ad7: shr rcx, 0x3c
    rcx = t57;

    // 0x1413f2adb: mov r13, r15
    r13 = v6318;

    // 0x1413f2ade: shr r13, 0x20
    r13 = t58;

    // 0x1413f2ae2: shr r13, cl
    r13 = t59;

    // 0x1413f2ae5: xor r13, r15
    r13 = t60;

    // 0x1413f2ae8: imul r13, rax
    r13 = t61;

    // 0x1413f2aec: xor r13, r11
    r13 = t62;

    // 0x1413f2af9: xor rax, r13
    rax = t63;

    // 0x1413f2b0d: or rax, rbx
    rax = t64;

    // 0x1413f2b15: sete al
    rax = t65;

    // 0x1413f2b1b: mov r15, rax
    r15 = v6411;

    // 0x1413f2b28: mov rbx, r12
    rbx = v6105;

    // 0x1413f2b2b: xor rbx, rax
    rbx = t66;

    // 0x1413f2b2e: imul rbx, rax
    rbx = t67;

    // 0x1413f2b32: mov rcx, rbx
    rcx = v6431;

    // 0x1413f2b35: shr rcx, 0x3c
    rcx = t68;

    // 0x1413f2b39: mov r14, rbx
    r14 = v6431;

    // 0x1413f2b3c: shr r14, 0x20
    r14 = t69;

    // 0x1413f2b40: shr r14, cl
    r14 = t70;

    // 0x1413f2b43: xor r14, rbx
    r14 = t71;

    // 0x1413f2b46: imul r14, rax
    r14 = t72;

    // 0x1413f2b4a: xor r14, r11
    r14 = t73;

    // 0x1413f2b54: mov rax, r14
    rax = v6471;

    // 0x1413f2b57: sub rax, rsi
    rax = t74;

    // 0x1413f2b5a: sub rax, r10
    rax = t75;

    // 0x1413f2b5d: sub rax, r8
    rax = v6499;

    // 0x1413f2b60: sub rax, rdi
    rax = v6507;

    // 0x1413f2b63: sub rax, rdx
    rax = v6515;

    // 0x1413f2b70: add rcx, rax
    rcx = t76;

    // 0x1413f2b7d: add rsi, rdi
    rsi = v6549;

    // 0x1413f2b80: add rsi, rdx
    rsi = v6557;

    // 0x1413f2b94: mov r12, r15
    r12 = v6418;

    // 0x1413f2b97: add rax, rcx
    rax = v6575;

    // 0x1413f2ba8: mov rax, qword ptr [rbp - 0x80]
    rax = v3280;

    // 0x1413f2bac: imul rcx, rax
    rcx = t77;

    // 0x1413f2bba: imul rdx, rax
    rdx = t78;

    // 0x1413f2bbe: mov r8, qword ptr [rbp - 0x28]
    r8 = v2794;

    // 0x1413f2bc2: sub rax, r8
    rax = v6610;

    // 0x1413f2bc5: mov r14, qword ptr [rbp - 0x78]
    r14 = v3768;

    // 0x1413f2bc9: mov rdi, r14
    rdi = v6632;

    // 0x1413f2bcc: imul rdi, rax
    rdi = v6624;

    // 0x1413f2bde: add r8, rdi
    r8 = v6636;

    // 0x1413f2be1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3319;

    // 0x1413f2be8: mov r9, r13
    r9 = v6657;

    // 0x1413f2beb: sub r9, r8
    r9 = t79;

    // 0x1413f2bee: add r9, rsi
    r9 = t80;

    // 0x1413f2bf1: sub rcx, r8
    rcx = t81;

    // 0x1413f2bf4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5503;

    // 0x1413f2bf8: mov r10, rbx
    r10 = v6685;

    // 0x1413f2bff: sub r9, r10
    r9 = v6669;

    // 0x1413f2c0c: add r11, r9
    r11 = t82;

    // 0x1413f2c0f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5786;

    // 0x1413f2c13: imul r11, r15
    r11 = v6703;

    // 0x1413f2c17: lea rsi, [r10 + r11]
    rsi = v6713;

    // 0x1413f2c1b: sub rcx, rsi
    rcx = t83;

    // 0x1413f2c1e: add rsi, r8
    rsi = t84;

    // 0x1413f2c21: sub rdx, r8
    rdx = t85;

    // 0x1413f2c24: sub rdx, r10
    rdx = v6735;

    // 0x1413f2c27: add r10, rdi
    r10 = v6636;

    // 0x1413f2c2a: sub rax, r10
    rax = t86;

    // 0x1413f2c2d: sub rdx, r11
    rdx = t87;

    // 0x1413f2c30: sub rax, r11
    rax = t88;

    // 0x1413f2c33: mov r11, qword ptr [rbp - 0x40]
    r11 = v5974;

    // 0x1413f2c3b: add rsi, rcx
    rsi = v6727;

    // 0x1413f2c3e: sub rdx, rcx
    rdx = v6767;

    // 0x1413f2c41: sub rax, rcx
    rax = v6775;

    // 0x1413f2c44: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6078;

    // 0x1413f2c4c: add rsi, rdx
    rsi = v6789;

    // 0x1413f2c4f: sub rax, rdx
    rax = v6805;

    // 0x1413f2c52: mov rdx, r12
    rdx = v6587;

    // 0x1413f2c55: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6383;

    // 0x1413f2c59: or rdx, rdi
    rdx = v6837;

    // 0x1413f2c64: add rax, rsi
    rax = v6819;

    // 0x1413f2c67: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3293;

    // 0x1413f2c6b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4614;

    // 0x1413f2c72: sub rsi, r9
    rsi = t89;

    // 0x1413f2c75: mov rdx, rcx
    rdx = v6813;

    // 0x1413f2c78: or rdx, rdi
    rdx = v6837;

    // 0x1413f2c7b: mov rcx, r12
    rcx = v6587;

    // 0x1413f2c7e: or rcx, rdx
    rcx = v6883;

    // 0x1413f2c81: mov r10, r15
    r10 = v6711;

    // 0x1413f2c84: mov r8, r15
    r8 = v6711;

    // 0x1413f2c87: or r8, r14
    r8 = v6901;

    // 0x1413f2c8a: or r8, rcx
    r8 = v6903;

    // 0x1413f2c8d: or r8, r11
    r8 = v6910;

    // 0x1413f2c90: mov r15, r11
    r15 = v6783;

    // 0x1413f2c93: or r8, rbx
    r8 = v6917;

    // 0x1413f2c96: imul r8, rsi
    r8 = v6873;

    // 0x1413f2c9a: add r8, r9
    r8 = t90;

    // 0x1413f2cab: mov r14, qword ptr [rbp - 0x30]
    r14 = v3306;

    // 0x1413f2caf: imul rdi, r14
    rdi = t91;

    // 0x1413f2cb3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5912;

    // 0x1413f2cc1: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2904;

    // 0x1413f2cc8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6589;

    // 0x1413f2cd7: setne al
    rax = t92;

    // 0x1413f2cf9: or al, bl
    rax = t92;

    // 0x1413f2d01: or rdx, rax
    rdx = v7041;

    // 0x1413f2d04: imul rdx, r14
    rdx = v6949;

    // 0x1413f2d12: imul r8, rdx
    r8 = t93;

    // 0x1413f2d16: add r8, rdi
    r8 = t94;

    // 0x1413f2d19: imul rdx, rsi
    rdx = t95;

    // 0x1413f2d27: imul rsi, r14
    rsi = t96;

    // 0x1413f2d2b: mov rdi, r14
    rdi = v6949;

    // 0x1413f2d2e: add rdx, rsi
    rdx = t97;

    // 0x1413f2d31: mov r14, r12
    r14 = v6587;

    // 0x1413f2d38: add rdx, r8
    rdx = v7065;

    // 0x1413f2d3f: or rcx, rax
    rcx = v7041;

    // 0x1413f2d4c: imul rax, rcx
    rax = v7125;

    // 0x1413f2d5d: imul rcx, r13
    rcx = v6657;

    // 0x1413f2d61: mov r9, r13
    r9 = v6657;

    // 0x1413f2d6b: mov r13, r11
    r13 = v6964;

    // 0x1413f2d7d: or rcx, r15
    rcx = v6924;

    // 0x1413f2d80: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x1413f2d84: mov rax, r15
    rax = v7187;

    // 0x1413f2d87: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5022;

    // 0x1413f2d9f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x1413f2da9: sub rsi, rcx
    rsi = v7216;

    // 0x1413f2db9: lea rsi, [rcx + r8]
    rsi = v7191;

    // 0x1413f2dbd: sub rax, rcx
    rax = v7193;

    // 0x1413f2dc0: mov rcx, rdx
    rcx = v7234;

    // 0x1413f2dc3: mov r10, qword ptr [rbp - 0x20]
    r10 = v6078;

    // 0x1413f2dcb: add rsi, rcx
    rsi = v7242;

    // 0x1413f2dce: sub rax, rcx
    rax = v7244;

    // 0x1413f2dd1: sub rdx, rcx
    rdx = v7234;

    // 0x1413f2dd4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6383;

    // 0x1413f2ddc: add rsi, rax
    rsi = v7260;

    // 0x1413f2ddf: sub rdx, rax
    rdx = v7276;

    // 0x1413f2de6: add rdx, rsi
    rdx = v7290;

    // 0x1413f2df0: mov rax, rdi
    rax = v7083;

    // 0x1413f2df3: add rax, 0x1000
    rax = t98;

    // 0x1413f2e03: and rax, rcx
    rax = t99;

    // 0x1413f2e0d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3895;

    // 0x1413f2e14: adc esi, 0
    rsi = t100;

    // 0x1413f2e17: shl rsi, 0x22
    rsi = t101;

    // 0x1413f2e1b: or rsi, rax
    rsi = t102;

    // 0x1413f2e28: imul rax, rsi
    rax = t103;

    // 0x1413f2e2c: add rax, qword ptr [rbp - 0x38]
    rax = t104;

    // 0x1413f2e43: imul rax, rcx
    rax = v7387;

    // 0x1413f2e51: imul rcx, rsi
    rcx = t105;

    // 0x1413f2e5f: imul rdx, rsi
    rdx = t106;

    // 0x1413f2e63: add rcx, rax
    rcx = t107;

    // 0x1413f2e66: sub rdx, rax
    rdx = t108;

    // 0x1413f2e74: add rdx, rcx
    rdx = v7440;

    // 0x1413f2e7e: mov rax, qword ptr [rbp - 0x68]
    rax = v3956;

    // 0x1413f2e82: xor al, 1
    rax = t109;

    // 0x1413f2e84: or al, bl
    rax = t110;

    // 0x1413f2e86: mov rcx, rax
    rcx = v7499;

    // 0x1413f2e8e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3345;

    // 0x1413f2e95: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4455;

    // 0x1413f2e9c: sub rcx, rdi
    rcx = v7519;

    // 0x1413f2ead: mov r8, rcx
    r8 = v7549;

    // 0x1413f2eba: mov rsi, r15
    rsi = v7187;

    // 0x1413f2ebd: xor rsi, rdx
    rsi = v7555;

    // 0x1413f2ec4: mov rcx, rsi
    rcx = v7566;

    // 0x1413f2ecb: mov rax, rsi
    rax = v7566;

    // 0x1413f2ed5: add r8, rdi
    r8 = v7517;

    // 0x1413f2ef0: mov rsi, r15
    rsi = v7187;

    // 0x1413f2ef3: xor rsi, rdx
    rsi = v7625;

    // 0x1413f2efa: mov rcx, rsi
    rcx = v7636;

    // 0x1413f2efd: mov rdi, rsi
    rdi = v7636;

    // 0x1413f2f2f: mov r14, r9
    r14 = v7145;

    // 0x1413f2f32: mov rax, r9
    rax = v7145;

    // 0x1413f2f56: mov rsi, r14
    rsi = v7702;

    // 0x1413f2f7b: mov rax, r12
    rax = v7207;

    // 0x1413f2f82: mov rcx, rax
    rcx = v7794;

    // 0x1413f2f85: mov r12, qword ptr [rbp - 0x90]
    r12 = v3384;

    // 0x1413f2f8c: mov rax, r12
    rax = v7804;

    // 0x1413f2f8f: and rax, 0xffffffffffffff00
    rax = t111;

    // 0x1413f2f98: or rcx, rax
    rcx = t112;

    // 0x1413f2fa5: imul r15, r12
    r15 = t113;

    // 0x1413f2fa9: sub r12, rcx
    r12 = t114;

    // 0x1413f2fac: mov rax, r12
    rax = v7830;

    // 0x1413f2faf: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3768;

    // 0x1413f2fb3: imul rax, rbx
    rax = v7838;

    // 0x1413f2fb7: add rcx, rax
    rcx = t115;

    // 0x1413f2fbe: sub r15, rcx
    r15 = t116;

    // 0x1413f2fc1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5503;

    // 0x1413f2fc5: mov r13, rcx
    r13 = v7873;

    // 0x1413f2fcc: add rax, r13
    rax = v7842;

    // 0x1413f2fcf: sub r12, rax
    r12 = t117;

    // 0x1413f2fd2: mov rax, r12
    rax = v7889;

    // 0x1413f2fd5: mov r8, qword ptr [rbp - 0x48]
    r8 = v5786;

    // 0x1413f2fd9: imul rax, r8
    rax = v7897;

    // 0x1413f2fe1: add rax, r13
    rax = v7901;

    // 0x1413f2fe4: sub r15, rax
    r15 = t118;

    // 0x1413f2fe7: mov rax, qword ptr [rbp - 0x70]
    rax = v5053;

    // 0x1413f2feb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5532;

    // 0x1413f300a: lea rdx, [rax + rsi]
    rdx = v7932;

    // 0x1413f3012: mov rax, qword ptr [rbp - 0x100]
    rax = v6003;

    // 0x1413f3029: mov rax, qword ptr [rbp - 0x40]
    rax = v5974;

    // 0x1413f3043: imul rdx, rbx
    rdx = v8023;

    // 0x1413f3060: sub rdx, rsi
    rdx = v8025;

    // 0x1413f3070: imul r11, r8
    r11 = v8058;

    // 0x1413f3086: or rax, r8
    rax = v7899;

    // 0x1413f3089: or rax, rcx
    rax = v8095;

    // 0x1413f308c: mov rsi, r9
    rsi = v7726;

    // 0x1413f30a2: imul rdi, rbx
    rdi = v8129;

    // 0x1413f30a9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3358;

    // 0x1413f30b0: sub rcx, rsi
    rcx = t119;

    // 0x1413f30b3: sub rcx, r14
    rcx = t120;

    // 0x1413f30b6: add rcx, r8
    rcx = t121;

    // 0x1413f30b9: imul rax, rcx
    rax = v8167;

    // 0x1413f30ce: sub r8, rax
    r8 = t122;

    // 0x1413f30db: add rbx, r8
    rbx = t123;

    // 0x1413f30ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v6078;

    // 0x1413f30f7: sub rcx, rax
    rcx = t124;

    // 0x1413f30fa: sub rcx, rbx
    rcx = v8231;

    // 0x1413f3102: sub r8, rax
    r8 = t125;

    // 0x1413f3105: sub r8, rbx
    r8 = v8251;

    // 0x1413f3108: sub r8, rcx
    r8 = v8259;

    // 0x1413f310b: mov rsi, rcx
    rsi = v8247;

    // 0x1413f3118: add rcx, r8
    rcx = t126;

    // 0x1413f311e: add rdi, rax
    rdi = t127;

    // 0x1413f3121: add rdi, rbx
    rdi = v8295;

    // 0x1413f3124: add rdi, rsi
    rdi = v8303;

    // 0x1413f3131: add rax, rdi
    rax = t128;

    // 0x1413f3134: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7093;

    // 0x1413f313f: add rax, rcx
    rax = v8321;

    // 0x1413f3142: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2904;

    // 0x1413f3150: mov rax, qword ptr [rbp - 0x140]
    rax = v3371;

    // 0x1413f3157: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4306;

    // 0x1413f315e: sub rcx, rax
    rcx = v8358;

    // 0x1413f3166: add rcx, rax
    rcx = v8356;

    // 0x1413f3170: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7901;

    // 0x1413f3174: sub r12, rdi
    r12 = t129;

    // 0x1413f3177: sub r12, r15
    r12 = v8393;

    // 0x1413f317a: mov rax, qword ptr [rbp - 0x130]
    rax = v4278;

    // 0x1413f3181: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7846;

    // 0x1413f3185: sub rax, rsi
    rax = t130;

    // 0x1413f3188: sub rax, rdi
    rax = t131;

    // 0x1413f318b: sub rax, r13
    rax = v8421;

    // 0x1413f318e: sub rax, r15
    rax = v8429;

    // 0x1413f3191: mov rcx, r14
    rcx = v8225;

    // 0x1413f3198: sub r12, rax
    r12 = v8401;

    // 0x1413f31a0: add r13, rsi
    r13 = v8411;

    // 0x1413f31a3: add r13, rdi
    r13 = t132;

    // 0x1413f31a6: add r13, r15
    r13 = v8471;

    // 0x1413f31a9: add r13, rax
    r13 = v8479;

    // 0x1413f31ac: add r13, r12
    r13 = v8487;

    // 0x1413f31b6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7969;

    // 0x1413f31ba: mov r14, qword ptr [rbp - 0x60]
    r14 = v8008;

    // 0x1413f31be: add rsi, r14
    rsi = v8514;

    // 0x1413f31d2: mov r15, rcx
    r15 = v8445;

    // 0x1413f31d5: lea rcx, [rsi + rax]
    rcx = v8518;

    // 0x1413f31d9: mov rdi, rsi
    rdi = v8518;

    // 0x1413f31e9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6471;

    // 0x1413f31f0: sub rcx, rdi
    rcx = t133;

    // 0x1413f31f3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6383;

    // 0x1413f31fb: sub rcx, rax
    rcx = v8558;

    // 0x1413f31fe: sub rcx, rsi
    rcx = v8572;

    // 0x1413f3201: mov rdi, rcx
    rdi = v8580;

    // 0x1413f320e: add rcx, rdi
    rcx = t134;

    // 0x1413f3211: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5053;

    // 0x1413f321c: add rdi, qword ptr [rbp - 0x28]
    rdi = v8602;

    // 0x1413f3220: add rdi, r14
    rdi = v8610;

    // 0x1413f3223: add rdi, rax
    rdi = v8618;

    // 0x1413f3226: add rdi, rsi
    rdi = v8626;

    // 0x1413f3236: mov rdi, r8
    rdi = v8329;

    // 0x1413f323d: add rax, rcx
    rax = v8644;

    // 0x1413f3251: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8677;

    // 0x1413f3256: mov r8, qword ptr [rbp - 0x88]
    r8 = v8080;

    // 0x1413f325d: sub rdx, r8
    rdx = v8070;

    // 0x1413f3271: sub rdx, rax
    rdx = v8685;

    // 0x1413f327b: sub rdx, r10
    rdx = v8707;

    // 0x1413f3296: add rcx, qword ptr [rbp - 0x90]
    rcx = v8749;

    // 0x1413f32a0: add rcx, r8
    rcx = v8765;

    // 0x1413f32a3: add rcx, rax
    rcx = v8773;

    // 0x1413f32a6: add rcx, r10
    rcx = v8781;

    // 0x1413f32a9: add rcx, rsi
    rcx = v8789;

    // 0x1413f32bd: mov r12, r9
    r12 = v8343;

    // 0x1413f32c7: pop rbp
    rbp = v2057;

    // 0x1403d255a: mov rsp, r12
    rsp = v8823;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6861;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6937;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7099;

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
    rax = v7310;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7471;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7595;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8335;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8372;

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
    rdx = v8495;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d256a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee77 = t142;
    *(uint8_t*)0x7fff001fee76 = t143;
    *(uint8_t*)0x7fff001fee75 = t144;
    *(uint8_t*)0x7fff001fee74 = t145;
    *(uint8_t*)0x7fff001fee73 = t146;
    *(uint8_t*)0x7fff001fee72 = t147;
    *(uint8_t*)0x7fff001fee71 = t148;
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
    *(uint8_t*)0x7fff001fee97 = t149;
    *(uint8_t*)0x7fff001fee96 = t150;
    *(uint8_t*)0x7fff001fee95 = t151;
    *(uint8_t*)0x7fff001fee94 = t152;
    *(uint8_t*)0x7fff001fee93 = t153;
    *(uint8_t*)0x7fff001fee92 = t154;
    *(uint8_t*)0x7fff001fee91 = t155;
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
    *(uint8_t*)0x7fff001feecf = t156;
    *(uint8_t*)0x7fff001feece = t157;
    *(uint8_t*)0x7fff001feecd = t158;
    *(uint8_t*)0x7fff001feecc = t159;
    *(uint8_t*)0x7fff001feecb = t160;
    *(uint8_t*)0x7fff001feeca = t161;
    *(uint8_t*)0x7fff001feec9 = t162;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t177;
    *(uint8_t*)0x7fff001fef3e = t178;
    *(uint8_t*)0x7fff001fef3d = t179;
    *(uint8_t*)0x7fff001fef3c = t180;
    *(uint8_t*)0x7fff001fef3b = t181;
    *(uint8_t*)0x7fff001fef3a = t182;
    *(uint8_t*)0x7fff001fef39 = t183;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t184;
    *(uint8_t*)0x7fff001fef46 = t185;
    *(uint8_t*)0x7fff001fef45 = t186;
    *(uint8_t*)0x7fff001fef44 = t187;
    *(uint8_t*)0x7fff001fef43 = t188;
    *(uint8_t*)0x7fff001fef42 = t189;
    *(uint8_t*)0x7fff001fef41 = t190;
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
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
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
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t205;
    *(uint8_t*)0x7fff001fef9e = t206;
    *(uint8_t*)0x7fff001fef9d = t207;
    *(uint8_t*)0x7fff001fef9c = t208;
    *(uint8_t*)0x7fff001fef9b = t209;
    *(uint8_t*)0x7fff001fef9a = t210;
    *(uint8_t*)0x7fff001fef99 = t211;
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
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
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

    // 0x14048b121: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428716ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428716bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413f1f96: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413f207d: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x1413f20d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f20f0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x1413f20f4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x16c856ab59719bfb;

    // 0x1413f20f7: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1413f2108: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x16c856ab59719bfc;

    // 0x1413f211f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3178;

    // 0x1413f212c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1413f2140: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2904;

    // 0x1413f214a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0x8a;
    *(uint8_t*)0x7fff001fed6d = 0x8a;
    *(uint8_t*)0x7fff001fed6c = 0xce;
    *(uint8_t*)0x7fff001fed6b = 0x97;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x54;
    *(uint64_t*)0x7fff001fed68 = v3267;

    // 0x1413f2155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t219;
    *(uint8_t*)0x7fff001fedb6 = t220;
    *(uint8_t*)0x7fff001fedb5 = t221;
    *(uint8_t*)0x7fff001fedb4 = t222;
    *(uint8_t*)0x7fff001fedb3 = t223;
    *(uint8_t*)0x7fff001fedb2 = t224;
    *(uint8_t*)0x7fff001fedb1 = t225;
    *(uint64_t*)0x7fff001fedb0 = v3280;

    // 0x1413f215d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3293;

    // 0x1413f2165: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t226;
    *(uint8_t*)0x7fff001fee06 = t227;
    *(uint8_t*)0x7fff001fee05 = t228;
    *(uint8_t*)0x7fff001fee04 = t229;
    *(uint8_t*)0x7fff001fee03 = t230;
    *(uint8_t*)0x7fff001fee02 = t231;
    *(uint8_t*)0x7fff001fee01 = t232;
    *(uint64_t*)0x7fff001fee00 = v3306;

    // 0x1413f2170: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3319;

    // 0x1413f217e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t233;
    *(uint8_t*)0x7fff001fedfe = t234;
    *(uint8_t*)0x7fff001fedfd = t235;
    *(uint8_t*)0x7fff001fedfc = t236;
    *(uint8_t*)0x7fff001fedfb = t237;
    *(uint8_t*)0x7fff001fedfa = t238;
    *(uint8_t*)0x7fff001fedf9 = t239;
    *(uint64_t*)0x7fff001fedf8 = v3332;

    // 0x1413f2189: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3345;

    // 0x1413f2197: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t240;
    *(uint8_t*)0x7fff001fecfe = t241;
    *(uint8_t*)0x7fff001fecfd = t242;
    *(uint8_t*)0x7fff001fecfc = t243;
    *(uint8_t*)0x7fff001fecfb = t244;
    *(uint8_t*)0x7fff001fecfa = t245;
    *(uint8_t*)0x7fff001fecf9 = t246;
    *(uint64_t*)0x7fff001fecf8 = v3358;

    // 0x1413f21a5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3371;

    // 0x1413f21b3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v3384;

    // 0x1413f21c8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3399;

    // 0x1413f21ea: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1413f21f1: cmp rsi, rax
    *(bytes<0>*)<sym> = v3416;

    // 0x1413f21f4: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3447;

    // 0x1413f21fe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3425;

    // 0x1413f2252: mov dword ptr [r10 + r8], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1413f2288: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3246;

    // 0x1413f22b1: cmp rsi, rax
    *(bytes<0>*)<sym> = v3715;

    // 0x1413f230d: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xf59a030fe880dd3b;

    // 0x1413f2310: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1413f2321: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xf59a030fe880dd3c;

    // 0x1413f232b: mov qword ptr [r10 + r8], rbx
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xbf;
    *(uint8_t*)0x7fff001fed9d = 0xb2;
    *(uint8_t*)0x7fff001fed9c = 0x20;
    *(uint8_t*)0x7fff001fed9b = 0xa9;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3811;

    // 0x1413f2343: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t254;
    *(uint8_t*)0x7fff001fed16 = t255;
    *(uint8_t*)0x7fff001fed15 = t256;
    *(uint8_t*)0x7fff001fed14 = t257;
    *(uint8_t*)0x7fff001fed13 = t258;
    *(uint8_t*)0x7fff001fed12 = t259;
    *(uint8_t*)0x7fff001fed11 = t260;
    *(uint64_t*)0x7fff001fed10 = v3875;

    // 0x1413f2351: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t261;
    *(uint8_t*)0x7fff001fed1e = t262;
    *(uint8_t*)0x7fff001fed1d = t263;
    *(uint8_t*)0x7fff001fed1c = t264;
    *(uint8_t*)0x7fff001fed1b = t265;
    *(uint8_t*)0x7fff001fed1a = t266;
    *(uint8_t*)0x7fff001fed19 = t267;
    *(uint64_t*)0x7fff001fed18 = v3895;

    // 0x1413f235f: cmp rsi, 8
    *(bytes<0>*)<sym> = t268;

    // 0x1413f2363: adc r10d, 0
    *(bytes<0>*)<sym> = t269;

    // 0x1413f2372: shr eax, 0x1f
    *(bytes<0>*)<sym> = t270;

    // 0x1413f23cc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t271;
    *(uint8_t*)0x7fff001fedce = t272;
    *(uint8_t*)0x7fff001fedcd = t273;
    *(uint8_t*)0x7fff001fedcc = t274;
    *(uint8_t*)0x7fff001fedcb = t275;
    *(uint8_t*)0x7fff001fedca = t276;
    *(uint8_t*)0x7fff001fedc9 = t277;
    *(uint64_t*)0x7fff001fedc8 = v3956;

    // 0x1413f2414: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3768;

    // 0x1413f2470: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x1f;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0xb2;
    *(uint8_t*)0x7fff001fed04 = 0x20;
    *(uint8_t*)0x7fff001fed03 = 0xa9;
    *(uint8_t*)0x7fff001fed02 = 0xd2;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v4278;

    // 0x1413f247b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3856;

    // 0x1413f2486: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xbf;
    *(uint8_t*)0x7fff001fed0d = 0xb2;
    *(uint8_t*)0x7fff001fed0c = 0x20;
    *(uint8_t*)0x7fff001fed0b = 0xa9;
    *(uint8_t*)0x7fff001fed0a = 0xd2;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v4306;

    // 0x1413f2520: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x1f;
    *(uint8_t*)0x7fff001fed26 = 0xbf;
    *(uint8_t*)0x7fff001fed25 = 0xb2;
    *(uint8_t*)0x7fff001fed24 = 0x20;
    *(uint8_t*)0x7fff001fed23 = 0xa9;
    *(uint8_t*)0x7fff001fed22 = 0xd2;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4455;

    // 0x1413f2568: cmp rdx, rax
    *(bytes<0>*)<sym> = t278;

    // 0x1413f256b: adc r8d, esi
    *(bytes<0>*)<sym> = t279;

    // 0x1413f2607: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f260e: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x49d537c;

    // 0x1413f2645: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f264e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x1080db9e;

    // 0x1413f269f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0x1b;
    *(uint8_t*)0x7fff001fed44 = 0x73;
    *(uint8_t*)0x7fff001fed43 = 0xc4;
    *(uint8_t*)0x7fff001fed42 = 0x9d;
    *(uint8_t*)0x7fff001fed41 = 0x53;
    *(uint64_t*)0x7fff001fed40 = v5022;

    // 0x1413f26b4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0xd8;
    *(uint8_t*)0x7fff001fedc5 = 0xcc;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0xc0;
    *(uint8_t*)0x7fff001fedc2 = 0x5c;
    *(uint8_t*)0x7fff001fedc1 = 0x95;
    *(uint64_t*)0x7fff001fedc0 = v5053;

    // 0x1413f2717: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t280;
    *(uint8_t*)0x7fff001fed4e = t281;
    *(uint8_t*)0x7fff001fed4d = t282;
    *(uint8_t*)0x7fff001fed4c = t283;
    *(uint8_t*)0x7fff001fed4b = t284;
    *(uint8_t*)0x7fff001fed4a = t285;
    *(uint8_t*)0x7fff001fed49 = t286;
    *(uint64_t*)0x7fff001fed48 = v4614;

    // 0x1413f274f: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1413f2796: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1413f27e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21278d85f176f42f;

    // 0x1413f27e9: mov dword ptr [rbp - 0x9c], r8d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1413f2826: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff00f = t287;
    *(uint8_t*)0x7fff001ff00e = t288;
    *(uint8_t*)0x7fff001ff00d = t289;
    *(uint8_t*)0x7fff001ff00c = t290;
    *(uint8_t*)0x7fff001ff00b = t291;
    *(uint8_t*)0x7fff001ff00a = t292;
    *(uint8_t*)0x7fff001ff009 = t293;
    *(uint64_t*)0x7fff001ff008 = v5202;

    // 0x1413f282d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5503;

    // 0x1413f283b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x87;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0x23;
    *(uint8_t*)0x7fff001fed2c = 0x61;
    *(uint8_t*)0x7fff001fed2b = 0x42;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v5532;

    // 0x1413f2909: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb6;

    // 0x1413f2914: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5786;

    // 0x1413f292c: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xd3;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xdf;
    *(uint8_t*)0x7fff001fed54 = 0x1f;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0xb5;
    *(uint8_t*)0x7fff001fed51 = 0x3c;
    *(uint64_t*)0x7fff001fed50 = v5818;

    // 0x1413f2977: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x2f;
    *(uint8_t*)0x7fff001fed65 = 0x42;
    *(uint8_t*)0x7fff001fed64 = 0xfa;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0x7;
    *(uint8_t*)0x7fff001fed61 = 0x16;
    *(uint64_t*)0x7fff001fed60 = v5912;

    // 0x1413f29ac: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5974;

    // 0x1413f29ba: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x26;
    *(uint8_t*)0x7fff001fed36 = 0xcf;
    *(uint8_t*)0x7fff001fed35 = 0xcd;
    *(uint8_t*)0x7fff001fed34 = 0x80;
    *(uint8_t*)0x7fff001fed33 = 0x2d;
    *(uint8_t*)0x7fff001fed32 = 0xe7;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v6003;

    // 0x1413f29fd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6078;

    // 0x1413f2b05: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6383;

    // 0x1413f2b4d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t294;
    *(uint8_t*)0x7fff001fed3e = t295;
    *(uint8_t*)0x7fff001fed3d = t296;
    *(uint8_t*)0x7fff001fed3c = t297;
    *(uint8_t*)0x7fff001fed3b = t298;
    *(uint8_t*)0x7fff001fed3a = t299;
    *(uint8_t*)0x7fff001fed39 = t300;
    *(uint64_t*)0x7fff001fed38 = v6471;

    // 0x1413f2b9a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x2;
    *(uint8_t*)0x7fff001fedde = 0xdd;
    *(uint8_t*)0x7fff001feddd = 0x76;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0xe7;
    *(uint8_t*)0x7fff001fedda = 0xbe;
    *(uint8_t*)0x7fff001fedd9 = 0xd6;
    *(uint64_t*)0x7fff001fedd8 = v6589;

    // 0x1413f2c5c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6839;

    // 0x1413f2ccc: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x76;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0xe7;
    *(uint8_t*)0x7fff001fee42 = 0xbe;
    *(uint8_t*)0x7fff001fee41 = 0xd6;
    *(uint64_t*)0x7fff001fee40 = v6966;

    // 0x1413f2ccf: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
    *(uint64_t*)0x7fff001fee48 = v6861;

    // 0x1413f2cd3: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t308;
    *(uint8_t*)0x7fff001fee8e = t309;
    *(uint8_t*)0x7fff001fee8d = t310;
    *(uint8_t*)0x7fff001fee8c = t311;
    *(uint8_t*)0x7fff001fee8b = t312;
    *(uint8_t*)0x7fff001fee8a = t313;
    *(uint8_t*)0x7fff001fee89 = t314;
    *(uint64_t*)0x7fff001fee88 = v6937;

    // 0x1413f2d3b: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t315;
    *(uint8_t*)0x7fff001fee96 = t316;
    *(uint8_t*)0x7fff001fee95 = t317;
    *(uint8_t*)0x7fff001fee94 = t318;
    *(uint8_t*)0x7fff001fee93 = t319;
    *(uint8_t*)0x7fff001fee92 = t320;
    *(uint8_t*)0x7fff001fee91 = t321;
    *(uint64_t*)0x7fff001fee90 = v7099;

    // 0x1413f2d64: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7141;

    // 0x1413f2de9: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x2;
    *(uint8_t*)0x7fff001fef36 = 0x10;
    *(uint8_t*)0x7fff001fef35 = 0x1b;
    *(uint8_t*)0x7fff001fef34 = 0x73;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x9d;
    *(uint8_t*)0x7fff001fef31 = 0x53;
    *(uint64_t*)0x7fff001fef30 = v7310;

    // 0x1413f2e06: cmp rax, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t322;

    // 0x1413f2e14: adc esi, 0
    *(bytes<0>*)<sym> = t323;

    // 0x1413f2e69: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7093;

    // 0x1413f2e77: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
    *(uint64_t*)0x7fff001fef40 = v7471;

    // 0x1413f2ea5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7531;

    // 0x1413f2ed8: mov qword ptr [r13 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7595;

    // 0x1413f2f61: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x1413f2fba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t331;
    *(uint8_t*)0x7fff001fee1e = t332;
    *(uint8_t*)0x7fff001fee1d = t333;
    *(uint8_t*)0x7fff001fee1c = t334;
    *(uint8_t*)0x7fff001fee1b = t335;
    *(uint8_t*)0x7fff001fee1a = t336;
    *(uint8_t*)0x7fff001fee19 = t337;
    *(uint64_t*)0x7fff001fee18 = v7846;

    // 0x1413f2fdd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t338;
    *(uint8_t*)0x7fff001fee06 = t339;
    *(uint8_t*)0x7fff001fee05 = t340;
    *(uint8_t*)0x7fff001fee04 = t341;
    *(uint8_t*)0x7fff001fee03 = t342;
    *(uint8_t*)0x7fff001fee02 = t343;
    *(uint8_t*)0x7fff001fee01 = t344;
    *(uint64_t*)0x7fff001fee00 = v7901;

    // 0x1413f3006: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7954;

    // 0x1413f300e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xf8;
    *(uint8_t*)0x7fff001fedce = 0xd8;
    *(uint8_t*)0x7fff001fedcd = 0xcc;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xc0;
    *(uint8_t*)0x7fff001fedca = 0x5c;
    *(uint8_t*)0x7fff001fedc9 = 0x95;
    *(uint64_t*)0x7fff001fedc8 = v7969;

    // 0x1413f3035: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8008;

    // 0x1413f3059: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8033;

    // 0x1413f307f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8080;

    // 0x1413f3149: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v8335;

    // 0x1413f3169: mov qword ptr [r9 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8372;

    // 0x1413f31af: mov qword ptr [r9 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
    *(uint64_t*)0x7fff001fefb0 = v8495;

    // 0x1413f3240: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4a;
    *(uint8_t*)0x7fff001fefde = 0xf7;
    *(uint8_t*)0x7fff001fefdd = 0x12;
    *(uint8_t*)0x7fff001fefdc = 0xaa;
    *(uint8_t*)0x7fff001fefdb = 0x2d;
    *(uint8_t*)0x7fff001fefda = 0x7b;
    *(uint8_t*)0x7fff001fefd9 = 0x4d;
    *(uint64_t*)0x7fff001fefd8 = v8658;

    // 0x1403d255d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2562;

    // 0x1403d256a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1403d256e;

    // 0x2101b73c49d68e0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = 0xb4;
```
