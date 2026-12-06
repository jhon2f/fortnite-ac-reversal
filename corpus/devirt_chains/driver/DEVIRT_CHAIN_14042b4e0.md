# Devirtualized pseudocode — chain driver_14042b4e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b4e0` |
| seed | `0xe54978a9c87d13db` |
| insns_emulated | `4000` |
| expected_insns | `1628` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef1c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1519 |
| raw mem_writes | 6127 |
| stmts after lifting | 7646 |
| constant-only writes before fold | 6719 |
| constant-only writes after fold  | 6719 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 5935 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef1c4
```

## CSE common sub-expressions

```
    t1 = (v5035 - v5037)
    t2 = (v5039 + v5026)
    t3 = (v5055 + v5047)
    t4 = (v5037 + v5065)
    t5 = (v5071 - v5065)
    t6 = concat(extract<63:8>(v5106), v4871)
    t7 = (v5079 - v4865)
    t8 = zext<?>(v5378)
    t9 = concat(extract<63:8>(v5379), 0x0)
   t10 = zext<?>(v5388)
   t11 = concat(extract<63:8>(v5389), 0x0)
   t12 = zext<?>(v5398)
   t13 = concat(extract<63:8>(v5379), 0x2)
   t14 = zext<?>(v5409)
   t15 = zext<?>(v5420)
   t16 = concat(extract<63:8>(v5379), 0x10)
   t17 = zext<?>(v5430)
   t18 = concat(extract<63:8>(v5431), 0x7)
   t19 = concat(extract<63:8>(v5431), 0x17)
   t20 = concat(extract<63:8>(v5399), 0x0)
   t21 = concat(extract<63:8>(v5410), 0x2)
   t22 = concat(extract<63:8>(v5421), 0x2)
   t23 = concat(extract<63:8>(v5106), 0x0)
   t24 = concat(extract<63:16>(v5379), 0x0)
   t25 = concat(extract<63:8>(v5493), 0x0)
   t26 = (v7879 ^ v7875)
   t27 = (v7881 * v7875)
   t28 = (v7892 >> 0x3c)
   t29 = (v7901 >> 0x20)
   t30 = (v7903 >> (zext<64>(extract<7:0>(v7894)) & 0x3f))
   t31 = (v7919 ^ v7917)
   t32 = (v7921 * v7917)
   t33 = (v7932 >> 0x3c)
   t34 = (v7941 >> 0x20)
   t35 = (v7943 >> (zext<64>(extract<7:0>(v7934)) & 0x3f))
   t36 = (v7910 ^ v7888)
   t37 = (v7957 * v7875)
   t38 = (v7950 ^ v7928)
   t39 = (v7968 * v7917)
   t40 = (v7975 ^ v7964)
   t41 = concat(0xb2ba93d830a9d5, ((v8020 == 1) ? 0x1 : 0x0))
   t42 = (v8032 ^ v8028)
   t43 = (v8034 * v8028)
   t44 = (v8045 >> 0x3c)
   t45 = (v8054 >> 0x20)
   t46 = (v8056 >> (zext<64>(extract<7:0>(v8047)) & 0x3f))
   t47 = (v8063 ^ v8041)
   t48 = (v8070 * v8028)
   t49 = (v8077 ^ v7964)
   t50 = concat(0x2b6aba2ac6d2b3, ((v8096 == 1) ? 0x1 : 0x0))
   t51 = (v8106 ^ v8104)
   t52 = (v8108 * v8104)
   t53 = (v8119 >> 0x3c)
   t54 = (v8128 >> 0x20)
   t55 = (v8130 >> (zext<64>(extract<7:0>(v8121)) & 0x3f))
   t56 = (v8137 ^ v8115)
   t57 = (v8144 * v8104)
   t58 = (v8151 ^ v7964)
   t59 = concat(0xac7a44965cd2be, ((v8170 == 1) ? 0x1 : 0x0))
   t60 = (v8180 ^ v8178)
   t61 = (v8182 * v8178)
   t62 = (v8193 >> 0x3c)
   t63 = (v8202 >> 0x20)
   t64 = (v8204 >> (zext<64>(extract<7:0>(v8195)) & 0x3f))
   t65 = (v8211 ^ v8189)
   t66 = (v8231 * v8178)
   t67 = (v8238 ^ v7964)
   t68 = (v8286 + v8278)
   t69 = concat(0x2b6aba2ac6d2b3, (((v8096 == 1) ? 0x1 : 0x0) & ((v8020 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x2b6aba2ac6d2b3, ((((v8096 == 1) ? 0x1 : 0x0) & ((v8020 == 1) ? 0x1 : 0x0)) & ((v8170 == 1) ? 0x1 : 0x0)))
   t71 = zext<?>(v8335)
   t72 = (v8423 - v8421)
   t73 = (v8455 - v8447)
   t74 = (v8781 - v8774)
   t75 = (v8791 + v8783)
   t76 = concat(0x0, ((v8096 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v8096 == 1) ? 0x1 : 0x0) & ((v8170 == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, ((((v8096 == 1) ? 0x1 : 0x0) & ((v8170 == 1) ? 0x1 : 0x0)) & ((v8020 == 1) ? 0x1 : 0x0)))
   t79 = zext<?>(v8931)
   t80 = (v9123 * v9125)
   t81 = (v9168 * v9166)
   t82 = (v9170 + v9127)
   t83 = (v9162 * v9121)
   t84 = (v9192 * v9125)
   t85 = (v9194 + v9188)
   t86 = (v9198 + v9184)
   t87 = (v9214 * v9166)
   t88 = (v9216 + v9188)
   t89 = (v9378 - v9382)
   t90 = (v9392 + v9384)
   t91 = (v9376 - v9382)
   t92 = (v9411 + v9404)
   t93 = (v9441 + v9433)
   t94 = -(v10014)
   t95 = (v10030 * v10014)
   t96 = (v10393 * v3116)
   t97 = (v10395 + v8862)
   t98 = (v10431 + v10439)
   t99 = (v10858 - v10834)
  t100 = (v10910 + v10908)
  t101 = extract<63:56>(v2048)
  t102 = extract<55:48>(v2048)
  t103 = extract<47:40>(v2048)
  t104 = extract<39:32>(v2048)
  t105 = extract<31:24>(v2048)
  t106 = extract<23:16>(v2048)
  t107 = extract<15:8>(v2048)
  t108 = extract<63:56>(v2050)
  t109 = extract<55:48>(v2050)
  t110 = extract<47:40>(v2050)
  t111 = extract<39:32>(v2050)
  t112 = extract<31:24>(v2050)
  t113 = extract<23:16>(v2050)
  t114 = extract<15:8>(v2050)
  t115 = extract<63:56>(v2054)
  t116 = extract<55:48>(v2054)
  t117 = extract<47:40>(v2054)
  t118 = extract<39:32>(v2054)
  t119 = extract<31:24>(v2054)
  t120 = extract<23:16>(v2054)
  t121 = extract<15:8>(v2054)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2056)
  t130 = extract<55:48>(v2056)
  t131 = extract<47:40>(v2056)
  t132 = extract<39:32>(v2056)
  t133 = extract<31:24>(v2056)
  t134 = extract<23:16>(v2056)
  t135 = extract<15:8>(v2056)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2053)
  t144 = extract<55:48>(v2053)
  t145 = extract<47:40>(v2053)
  t146 = extract<39:32>(v2053)
  t147 = extract<31:24>(v2053)
  t148 = extract<23:16>(v2053)
  t149 = extract<15:8>(v2053)
  t150 = extract<63:56>(v2055)
  t151 = extract<55:48>(v2055)
  t152 = extract<47:40>(v2055)
  t153 = extract<39:32>(v2055)
  t154 = extract<31:24>(v2055)
  t155 = extract<23:16>(v2055)
  t156 = extract<15:8>(v2055)
  t157 = extract<63:56>(v2057)
  t158 = extract<55:48>(v2057)
  t159 = extract<47:40>(v2057)
  t160 = extract<39:32>(v2057)
  t161 = extract<31:24>(v2057)
  t162 = extract<23:16>(v2057)
  t163 = extract<15:8>(v2057)
  t164 = extract<63:56>(v2403)
  t165 = extract<55:48>(v2403)
  t166 = extract<47:40>(v2403)
  t167 = extract<39:32>(v2403)
  t168 = extract<31:24>(v2403)
  t169 = extract<23:16>(v2403)
  t170 = extract<15:8>(v2403)
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2805)
  t186 = extract<55:48>(v2805)
  t187 = extract<47:40>(v2805)
  t188 = extract<39:32>(v2805)
  t189 = extract<31:24>(v2805)
  t190 = extract<23:16>(v2805)
  t191 = extract<15:8>(v2805)
  t192 = extract<63:56>(v2958)
  t193 = extract<55:48>(v2958)
  t194 = extract<47:40>(v2958)
  t195 = extract<39:32>(v2958)
  t196 = extract<31:24>(v2958)
  t197 = extract<23:16>(v2958)
  t198 = extract<15:8>(v2958)
  t199 = extract<63:56>(v2984)
  t200 = extract<55:48>(v2984)
  t201 = extract<47:40>(v2984)
  t202 = extract<39:32>(v2984)
  t203 = extract<31:24>(v2984)
  t204 = extract<23:16>(v2984)
  t205 = extract<15:8>(v2984)
  t206 = extract<63:56>(v2997)
  t207 = extract<55:48>(v2997)
  t208 = extract<47:40>(v2997)
  t209 = extract<39:32>(v2997)
  t210 = extract<31:24>(v2997)
  t211 = extract<23:16>(v2997)
  t212 = extract<15:8>(v2997)
  t213 = extract<63:56>(v3025)
  t214 = extract<55:48>(v3025)
  t215 = extract<47:40>(v3025)
  t216 = extract<39:32>(v3025)
  t217 = extract<31:24>(v3025)
  t218 = extract<23:16>(v3025)
  t219 = extract<15:8>(v3025)
  t220 = extract<63:56>(v3064)
  t221 = extract<55:48>(v3064)
  t222 = extract<47:40>(v3064)
  t223 = extract<39:32>(v3064)
  t224 = extract<31:24>(v3064)
  t225 = extract<23:16>(v3064)
  t226 = extract<15:8>(v3064)
  t227 = extract<63:56>(v3077)
  t228 = extract<55:48>(v3077)
  t229 = extract<47:40>(v3077)
  t230 = extract<39:32>(v3077)
  t231 = extract<31:24>(v3077)
  t232 = extract<23:16>(v3077)
  t233 = extract<15:8>(v3077)
  t234 = extract<63:56>(v3116)
  t235 = extract<55:48>(v3116)
  t236 = extract<47:40>(v3116)
  t237 = extract<39:32>(v3116)
  t238 = extract<31:24>(v3116)
  t239 = extract<23:16>(v3116)
  t240 = extract<15:8>(v3116)
  t241 = extract<31:0>(v5110)
  t242 = extract<31:0>(v5381)
  t243 = extract<31:0>(v5401)
  t244 = extract<31:0>(v5412)
  t245 = (v8005 - v8012)
  t246 = ((v8020 == 1) ? 0x1 : 0x0)
  t247 = (v8081 - v8088)
  t248 = ((v8096 == 1) ? 0x1 : 0x0)
  t249 = (v8155 - v8162)
  t250 = ((v8170 == 1) ? 0x1 : 0x0)
  t251 = extract<63:56>(v8242)
  t252 = extract<55:48>(v8242)
  t253 = extract<47:40>(v8242)
  t254 = extract<39:32>(v8242)
  t255 = extract<31:24>(v8242)
  t256 = extract<23:16>(v8242)
  t257 = extract<15:8>(v8242)
  t258 = ((((v8096 == 1) ? 0x1 : 0x0) & ((v8020 == 1) ? 0x1 : 0x0)) & ((v8170 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8334)
  t260 = ((((v8096 == 1) ? 0x1 : 0x0) & ((v8170 == 1) ? 0x1 : 0x0)) & ((v8020 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v8930)
  t262 = extract<63:56>(v8554)
  t263 = extract<55:48>(v8554)
  t264 = extract<47:40>(v8554)
  t265 = extract<39:32>(v8554)
  t266 = extract<31:24>(v8554)
  t267 = extract<23:16>(v8554)
  t268 = extract<15:8>(v8554)
  t269 = extract<63:56>(v9276)
  t270 = extract<55:48>(v9276)
  t271 = extract<47:40>(v9276)
  t272 = extract<39:32>(v9276)
  t273 = extract<31:24>(v9276)
  t274 = extract<23:16>(v9276)
  t275 = extract<15:8>(v9276)
  t276 = extract<63:56>(v9359)
  t277 = extract<55:48>(v9359)
  t278 = extract<47:40>(v9359)
  t279 = extract<39:32>(v9359)
  t280 = extract<31:24>(v9359)
  t281 = extract<23:16>(v9359)
  t282 = extract<15:8>(v9359)
  t283 = extract<63:56>(v9483)
  t284 = extract<55:48>(v9483)
  t285 = extract<47:40>(v9483)
  t286 = extract<39:32>(v9483)
  t287 = extract<31:24>(v9483)
  t288 = extract<23:16>(v9483)
  t289 = extract<15:8>(v9483)
  t290 = extract<63:56>(v10076)
  t291 = extract<55:48>(v10076)
  t292 = extract<47:40>(v10076)
  t293 = extract<39:32>(v10076)
  t294 = extract<31:24>(v10076)
  t295 = extract<23:16>(v10076)
  t296 = extract<15:8>(v10076)
  t297 = extract<63:56>(v10111)
  t298 = extract<55:48>(v10111)
  t299 = extract<47:40>(v10111)
  t300 = extract<39:32>(v10111)
  t301 = extract<31:24>(v10111)
  t302 = extract<23:16>(v10111)
  t303 = extract<15:8>(v10111)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f11917: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141384fe8: mov rbp, rsp
    rbp = v2770;

    // 0x141384ff2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141384ffd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141385021: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141385029: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141385043: mov rdx, rcx
    rdx = v2865;

    // 0x141385051: mov rcx, r11
    rcx = v2844;

    // 0x14138506e: mov r13, rcx
    r13 = v2884;

    // 0x14138508d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1413850a2: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1413850ae: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413850bd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413850cc: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1413850d4: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1413850fe: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14138510d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14138513a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141385290: mov rbx, r9
    rbx = v2846;

    // 0x14138529d: mov rcx, rdx
    rcx = v3614;

    // 0x1413852a0: mov r15, rdx
    r15 = v3614;

    // 0x1413852c4: mov rdi, r10
    rdi = v3023;

    // 0x1413852c7: xor rdi, rsi
    rdi = v3655;

    // 0x1413852ce: mov rcx, rdi
    rcx = v3666;

    // 0x1413852d5: mov r8, rdi
    r8 = v3666;

    // 0x1413852e2: mov r14, r8
    r14 = v3695;

    // 0x1413852ef: mov r8, r10
    r8 = v3023;

    // 0x1413852f2: xor r8, rdi
    r8 = v3704;

    // 0x1413852f9: mov rcx, r8
    rcx = v3715;

    // 0x141385300: mov r9, r8
    r9 = v3715;

    // 0x14138533b: mov r8, r10
    r8 = v3023;

    // 0x14138533e: xor r8, rsi
    r8 = v3795;

    // 0x141385345: mov rcx, r8
    rcx = v3806;

    // 0x14138534c: mov r9, r8
    r9 = v3806;

    // 0x141385380: or rcx, rdi
    rcx = v3775;

    // 0x141385391: mov r8, r10
    r8 = v3023;

    // 0x141385394: xor r8, rdi
    r8 = v3909;

    // 0x14138539b: mov rcx, r8
    rcx = v3920;

    // 0x1413853a2: mov r9, r8
    r9 = v3920;

    // 0x1413853f8: imul rdx, rcx
    rdx = v3647;

    // 0x1413853fc: mov rsi, rcx
    rsi = v4001;

    // 0x14138542e: mov r9, rcx
    r9 = v4114;

    // 0x141385445: mov rcx, r15
    rcx = v3624;

    // 0x141385475: imul rdx, rsi
    rdx = v4156;

    // 0x14138547c: mov r15, qword ptr [rbp - 0x28]
    r15 = v3588;

    // 0x14138548b: mov rax, rbx
    rax = v4209;

    // 0x14138549b: sub rax, rcx
    rax = v4232;

    // 0x1413854ae: add r14, rcx
    r14 = v4258;

    // 0x1413854b1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2865;

    // 0x1413854b9: add r14, rdx
    r14 = v4266;

    // 0x1413854c1: mov rcx, r10
    rcx = v3023;

    // 0x1413854c8: mov rdx, r10
    rdx = v3023;

    // 0x1413854e7: mov rdx, rdi
    rdx = v4341;

    // 0x1413854f5: mov r13, r8
    r13 = v4354;

    // 0x1413854fc: add r13, rax
    r13 = v4326;

    // 0x1413854ff: mov rax, r13
    rax = v4367;

    // 0x141385502: add r13, rdx
    r13 = v4347;

    // 0x141385509: sub r9, r12
    r9 = v4122;

    // 0x14138550c: add r12, rbx
    r12 = v4209;

    // 0x141385556: mov rdx, r13
    rdx = v4377;

    // 0x1413855a5: mov rax, qword ptr [rbp - 0x30]
    rax = v3023;

    // 0x1413855bc: mov rcx, rsi
    rcx = v4440;

    // 0x1413855c5: mov rax, qword ptr [rbp - 0x60]
    rax = v4422;

    // 0x141385626: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2943;

    // 0x14138563c: mov r9, qword ptr [rbp - 0x78]
    r9 = v4405;

    // 0x14138567a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3610;

    // 0x14138569b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3588;

    // 0x1413856a3: add rcx, rdi
    rcx = v4942;

    // 0x1413856c1: mov r14, rdx
    r14 = v4962;

    // 0x1413856c4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3025;

    // 0x1413856cf: sub rcx, rdi
    rcx = t1;

    // 0x1413856d2: add rcx, rax
    rcx = t2;

    // 0x1413856df: add rax, rcx
    rax = t3;

    // 0x1413856e2: imul rax, qword ptr [rbp - 0x18]
    rax = v5057;

    // 0x1413856e7: mov rcx, r10
    rcx = v4865;

    // 0x1413856ed: add rdi, rax
    rdi = t4;

    // 0x1413856f0: sub rcx, rax
    rcx = t5;

    // 0x1413856f3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3558;

    // 0x1413856fa: mov r8, qword ptr [rbp - 0x10]
    r8 = v2865;

    // 0x1413856fe: or rax, r8
    rax = v5095;

    // 0x141385701: imul rcx, rax
    rcx = v5087;

    // 0x141385705: mov cl, byte ptr [rcx + rdi]
    rcx = t6;

    // 0x141385708: sub rdi, r10
    rdi = t7;

    // 0x14138570f: add rdi, r10
    rdi = v4865;

    // 0x141385712: mov r12, rdi
    r12 = v5124;

    // 0x14138573c: mov rdx, r9
    rdx = v4878;

    // 0x14138573f: mov r15, r9
    r15 = v4878;

    // 0x14138574a: mov r11, rax
    r11 = v5147;

    // 0x14138576f: mov r11, r15
    r11 = v5173;

    // 0x1413857b4: add rsi, r9
    rsi = v5362;

    // 0x1413857b7: mov eax, ecx
    rax = t8;

    // 0x1413857b9: shr al, 3
    rax = t9;

    // 0x1413857bc: mov edx, eax
    rdx = t10;

    // 0x1413857be: and dl, 2
    rdx = t11;

    // 0x1413857c1: mov edi, eax
    rdi = t12;

    // 0x1413857c3: add al, 2
    rax = t13;

    // 0x1413857c5: mov r9d, eax
    r9 = t14;

    // 0x1413857c8: sub al, dl
    rax = t13;

    // 0x1413857ca: mov r10d, eax
    r10 = t15;

    // 0x1413857cd: shl al, 3
    rax = t16;

    // 0x1413857d0: mov edx, ecx
    rdx = t17;

    // 0x1413857d2: and dl, 7
    rdx = t18;

    // 0x1413857d5: or dl, al
    rdx = t19;

    // 0x1413857db: and dil, 7
    rdi = t20;

    // 0x1413857df: and r9b, 7
    r9 = t21;

    // 0x1413857e3: and r10b, 7
    r10 = t22;

    // 0x1413857e7: shr cl, 6
    rcx = t23;

    // 0x1413857ed: seta al
    rax = t9;

    // 0x1413857f0: mov rbx, r14
    rbx = v5033;

    // 0x1413857f7: mul r10b
    rax = t24;

    // 0x1413857fd: adc al, cl
    rax = t25;

    // 0x1413857ff: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3440;

    // 0x14138580f: shl al, 6
    rax = t25;

    // 0x141385812: and dl, 0x3f
    rdx = t19;

    // 0x141385815: or dl, al
    rdx = t19;

    // 0x141385838: mov r9, rdi
    r9 = v5594;

    // 0x1413858dc: mov r12, qword ptr [rbp - 0x10]
    r12 = v2865;

    // 0x1413858e5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5124;

    // 0x141385970: mov rax, qword ptr [rbp - 0xc8]
    rax = v3614;

    // 0x141385977: mov rcx, rax
    rcx = v6100;

    // 0x1413859a0: mov r9, rsi
    r9 = v6124;

    // 0x1413859c8: mov rcx, rsi
    rcx = v6124;

    // 0x141385a75: mov r11, rdi
    r11 = v6435;

    // 0x141385a7f: mov rcx, r11
    rcx = v6483;

    // 0x141385a86: mov r9, r11
    r9 = v6483;

    // 0x141385aa7: mov r11, rdi
    r11 = v6435;

    // 0x141385ab1: mov rcx, r11
    rcx = v6548;

    // 0x141385ab8: mov r8, r11
    r8 = v6548;

    // 0x141385ad6: mov r14, rdi
    r14 = v6435;

    // 0x141385ae0: mov rcx, r14
    rcx = v6606;

    // 0x141385ae7: mov r10, r14
    r10 = v6606;

    // 0x141385b19: mov rcx, rdi
    rcx = v6671;

    // 0x141385b20: mov r11, rdi
    r11 = v6671;

    // 0x141385b6f: add rdx, qword ptr [rbp - 0x50]
    rdx = v2924;

    // 0x141385b73: mov rsi, rdx
    rsi = v6801;

    // 0x141385b8b: add rdx, qword ptr [rbp - 0x90]
    rdx = v4114;

    // 0x141385b92: mov r10, rdx
    r10 = v6833;

    // 0x141385b9f: mov r14, qword ptr [rbp - 0x58]
    r14 = v2971;

    // 0x141385ba3: mov r9, r14
    r9 = v6845;

    // 0x141385bad: mov rcx, r9
    rcx = v6856;

    // 0x141385bb4: mov rdi, r9
    rdi = v6856;

    // 0x141385bcb: mov r11, r14
    r11 = v6845;

    // 0x141385bd5: mov rcx, r11
    rcx = v6903;

    // 0x141385bdc: mov rax, r11
    rax = v6903;

    // 0x141385bf1: mov rdx, rax
    rdx = v6943;

    // 0x141385bfe: mov r9, r14
    r9 = v6845;

    // 0x141385c08: mov rcx, r9
    rcx = v6960;

    // 0x141385c0f: mov r11, r9
    r11 = v6960;

    // 0x141385c3a: mov r11, r14
    r11 = v6845;

    // 0x141385c44: mov rcx, r11
    rcx = v7027;

    // 0x141385c4b: mov rbx, r11
    rbx = v7027;

    // 0x141385ca5: mov rax, r14
    rax = v6845;

    // 0x141385caf: mov rcx, rax
    rcx = v7168;

    // 0x141385cb6: mov r11, rax
    r11 = v7168;

    // 0x141385cef: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3023;

    // 0x141385cf3: mov r9, rsi
    r9 = v7249;

    // 0x141385cf6: xor r9, rdi
    r9 = v7247;

    // 0x141385cfd: mov rcx, r9
    rcx = v7260;

    // 0x141385d04: mov rdx, r9
    rdx = v7260;

    // 0x141385d19: mov r11, rdx
    r11 = v7300;

    // 0x141385d27: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3610;

    // 0x141385d31: mov r15, qword ptr [rbp - 0x28]
    r15 = v3588;

    // 0x141385d46: sub rdi, r8
    rdi = v7348;

    // 0x141385d4d: add rdi, r8
    rdi = v7320;

    // 0x141385d50: sub r11, rdi
    r11 = v7307;

    // 0x141385d5d: mov r14, rsi
    r14 = v7249;

    // 0x141385d60: xor r14, rbx
    r14 = v7378;

    // 0x141385d67: mov rcx, r14
    rcx = v7389;

    // 0x141385d6e: mov r9, r14
    r9 = v7389;

    // 0x141385d96: mov rbx, rsi
    rbx = v7249;

    // 0x141385d99: xor rbx, r11
    rbx = v7439;

    // 0x141385da0: mov rcx, rbx
    rcx = v7450;

    // 0x141385da7: mov r14, rbx
    r14 = v7450;

    // 0x141385db8: mov rax, qword ptr [rbp - 0x18]
    rax = v4001;

    // 0x141385dc3: mov r10, r15
    r10 = v7328;

    // 0x141385dea: mov r14, rsi
    r14 = v7249;

    // 0x141385ded: xor r14, r11
    r14 = v7539;

    // 0x141385df4: mov rcx, r14
    rcx = v7550;

    // 0x141385dfb: mov r15, r14
    r15 = v7550;

    // 0x141385e2e: mov r15, rsi
    r15 = v7249;

    // 0x141385e31: xor r15, r14
    r15 = v7613;

    // 0x141385e38: mov rcx, r15
    rcx = v7624;

    // 0x141385e3f: mov r12, r15
    r12 = v7624;

    // 0x141385e70: mov r15, rsi
    r15 = v7249;

    // 0x141385e73: xor r15, r14
    r15 = v7687;

    // 0x141385e7a: mov rcx, r15
    rcx = v7698;

    // 0x141385e81: mov r12, r15
    r12 = v7698;

    // 0x141385e95: add r8, rdi
    r8 = v7362;

    // 0x141385e98: sub r12, r8
    r12 = v7738;

    // 0x141385ebd: add rsi, r8
    rsi = v7745;

    // 0x141385ec0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2865;

    // 0x141385ed3: sub r8, rsi
    r8 = v7830;

    // 0x141385eeb: sub r10, rsi
    r10 = v7857;

    // 0x141385eee: sub r10, r8
    r10 = v7859;

    // 0x141385efb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2984;

    // 0x141385f02: mov r15, r9
    r15 = v7877;

    // 0x141385f05: xor r15, r11
    r15 = t26;

    // 0x141385f08: imul r15, r11
    r15 = t27;

    // 0x141385f0c: mov rcx, r15
    rcx = v7888;

    // 0x141385f0f: shr rcx, 0x3c
    rcx = t28;

    // 0x141385f13: mov r14, r15
    r14 = v7888;

    // 0x141385f16: shr r14, 0x20
    r14 = t29;

    // 0x141385f1a: shr r14, cl
    r14 = t30;

    // 0x141385f27: mov rdx, r9
    rdx = v7877;

    // 0x141385f2a: xor rdx, r12
    rdx = t31;

    // 0x141385f2d: imul rdx, r12
    rdx = t32;

    // 0x141385f31: mov rcx, rdx
    rcx = v7928;

    // 0x141385f34: shr rcx, 0x3c
    rcx = t33;

    // 0x141385f38: mov rax, rdx
    rax = v7928;

    // 0x141385f3b: shr rax, 0x20
    rax = t34;

    // 0x141385f3f: shr rax, cl
    rax = t35;

    // 0x141385f42: xor r14, r15
    r14 = t36;

    // 0x141385f45: imul r14, r11
    r14 = t37;

    // 0x141385f49: xor rax, rdx
    rax = t38;

    // 0x141385f4c: imul rax, r12
    rax = t39;

    // 0x141385f50: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6784;

    // 0x141385f62: xor rax, r14
    rax = t40;

    // 0x141385f72: sete r13b
    r13 = t41;

    // 0x141385f84: mov rdi, r9
    rdi = v7877;

    // 0x141385f87: mov rdx, r9
    rdx = v7877;

    // 0x141385f8a: xor rdx, rax
    rdx = t42;

    // 0x141385f8d: imul rdx, rax
    rdx = t43;

    // 0x141385f91: mov rcx, rdx
    rcx = v8041;

    // 0x141385f94: shr rcx, 0x3c
    rcx = t44;

    // 0x141385f98: mov r9, rdx
    r9 = v8041;

    // 0x141385f9b: shr r9, 0x20
    r9 = t45;

    // 0x141385f9f: shr r9, cl
    r9 = t46;

    // 0x141385fa2: xor r9, rdx
    r9 = t47;

    // 0x141385fa5: imul r9, rax
    r9 = t48;

    // 0x141385fa9: xor r9, r14
    r9 = t49;

    // 0x141385fb9: sete r11b
    r11 = t50;

    // 0x141385fcb: mov rdx, rdi
    rdx = v8030;

    // 0x141385fce: xor rdx, rax
    rdx = t51;

    // 0x141385fd1: imul rdx, rax
    rdx = t52;

    // 0x141385fd5: mov rcx, rdx
    rcx = v8115;

    // 0x141385fd8: shr rcx, 0x3c
    rcx = t53;

    // 0x141385fdc: mov r15, rdx
    r15 = v8115;

    // 0x141385fdf: shr r15, 0x20
    r15 = t54;

    // 0x141385fe3: shr r15, cl
    r15 = t55;

    // 0x141385fe6: xor r15, rdx
    r15 = t56;

    // 0x141385fe9: imul r15, rax
    r15 = t57;

    // 0x141385fed: xor r15, r14
    r15 = t58;

    // 0x141385ffd: sete bl
    rbx = t59;

    // 0x14138600d: mov rdx, rdi
    rdx = v8030;

    // 0x141386010: xor rdx, rax
    rdx = t60;

    // 0x141386013: imul rdx, rax
    rdx = t61;

    // 0x141386017: mov rcx, rdx
    rcx = v8189;

    // 0x14138601a: shr rcx, 0x3c
    rcx = t62;

    // 0x14138601e: mov r15, rdx
    r15 = v8189;

    // 0x141386021: shr r15, 0x20
    r15 = t63;

    // 0x141386025: shr r15, cl
    r15 = t64;

    // 0x141386028: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6082;

    // 0x141386036: mov r12, qword ptr [rbp - 0x40]
    r12 = v5960;

    // 0x14138603e: xor r15, rdx
    r15 = t65;

    // 0x141386041: imul r15, rax
    r15 = t66;

    // 0x141386045: xor r15, r14
    r15 = t67;

    // 0x14138604c: mov rax, r15
    rax = v8242;

    // 0x14138604f: sub rax, rsi
    rax = v8260;

    // 0x141386052: sub rax, r8
    rax = v8262;

    // 0x141386055: sub rax, r10
    rax = v8270;

    // 0x141386062: add rcx, rax
    rcx = t68;

    // 0x141386065: add rsi, qword ptr [rbp - 0x120]
    rsi = v2792;

    // 0x14138606c: add rsi, r8
    rsi = v8296;

    // 0x14138606f: add rsi, r10
    rsi = v8304;

    // 0x141386072: and r11b, r13b
    r11 = t69;

    // 0x141386075: and r11b, bl
    r11 = t70;

    // 0x141386078: movzx edi, r11b
    rdi = t71;

    // 0x14138607c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2865;

    // 0x14138609b: add rsi, rcx
    rsi = v8364;

    // 0x1413860a5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7083;

    // 0x1413860b4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7098;

    // 0x1413860c0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3064;

    // 0x1413860c7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2805;

    // 0x1413860ce: sub rcx, rdx
    rcx = t72;

    // 0x1413860d1: mov rax, qword ptr [rbp - 0x20]
    rax = v7229;

    // 0x1413860d9: sub rcx, rax
    rcx = v8425;

    // 0x1413860dc: add rax, rdx
    rax = v8421;

    // 0x1413860df: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4878;

    // 0x1413860e3: sub rdx, rax
    rdx = t73;

    // 0x1413860e6: mov r9, qword ptr [rbp - 0x50]
    r9 = v7330;

    // 0x1413860ee: add rax, rdx
    rax = v8447;

    // 0x1413860f1: sub rcx, rdx
    rcx = v8439;

    // 0x1413860f4: mov r10, qword ptr [rbp - 0x48]
    r10 = v7840;

    // 0x1413860f8: or rdi, r10
    rdi = v8487;

    // 0x141386102: or rdi, qword ptr [rbp - 0x80]
    rdi = v7988;

    // 0x14138610d: or rdi, qword ptr [rbp - 0x58]
    rdi = v7789;

    // 0x141386115: or rdi, qword ptr [rbp - 0x18]
    rdi = v7492;

    // 0x14138611d: add rdi, rax
    rdi = v8471;

    // 0x14138612a: mov r12, qword ptr [rbp - 0x158]
    r12 = v2831;

    // 0x141386131: mov r14, r12
    r14 = v8564;

    // 0x141386142: mov rax, r12
    rax = v8564;

    // 0x14138614f: add rdx, r14
    rdx = v8568;

    // 0x141386152: mov r8, qword ptr [rbp - 0x160]
    r8 = v2818;

    // 0x14138615d: add rcx, rdx
    rcx = v8592;

    // 0x141386171: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3984;

    // 0x14138617e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3558;

    // 0x141386198: or rax, r14
    rax = v8675;

    // 0x14138619b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6784;

    // 0x1413861a2: or rax, rdx
    rax = v8677;

    // 0x1413861a9: mov r10, rax
    r10 = v8693;

    // 0x1413861b3: mov r14, rax
    r14 = v8717;

    // 0x1413861b6: mov r11, rdx
    r11 = v8718;

    // 0x1413861b9: or r11, r10
    r11 = v8713;

    // 0x1413861c6: mov r15, r11
    r15 = v8726;

    // 0x1413861de: mov rbx, rax
    rbx = v8747;

    // 0x1413861e1: mov r10, rdx
    r10 = v8748;

    // 0x1413861e4: add r10, r13
    r10 = v8743;

    // 0x1413861e7: add r10, r15
    r10 = v8737;

    // 0x1413861fb: mov r13, qword ptr [rbp - 0x118]
    r13 = v3116;

    // 0x141386202: sub r13, rax
    r13 = t74;

    // 0x14138620f: lea r15, [rdx + r13]
    r15 = t75;

    // 0x14138621f: add rax, r15
    rax = v8774;

    // 0x141386229: mov rax, qword ptr [rbp - 0x30]
    rax = v3023;

    // 0x14138622d: add rax, rdx
    rax = v8829;

    // 0x141386238: sub rdx, rax
    rdx = v8829;

    // 0x141386243: add rbx, qword ptr [rbp - 0x130]
    rbx = v8576;

    // 0x14138624d: mov al, byte ptr [rbp - 2]
    rax = t76;

    // 0x141386250: and al, byte ptr [rbp - 1]
    rax = t77;

    // 0x141386253: and al, byte ptr [rbp - 3]
    rax = t78;

    // 0x141386256: movzx r15d, al
    r15 = t79;

    // 0x141386268: mov rax, r12
    rax = v8564;

    // 0x14138626e: mov r9, rax
    r9 = v8945;

    // 0x14138627f: add rdx, rax
    rdx = v8954;

    // 0x141386286: add r8, rdx
    r8 = v8958;

    // 0x14138629b: mov rax, r14
    rax = v8722;

    // 0x1413862a1: add rdx, rsi
    rdx = v8984;

    // 0x1413862a4: add rdx, r11
    rdx = v8980;

    // 0x1413862a7: add rax, r9
    rax = v8950;

    // 0x1413862ad: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x1413862b4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8372;

    // 0x1413862ce: add rax, rbx
    rax = v8898;

    // 0x1413862dc: mov r15, rcx
    r15 = v9027;

    // 0x1413862df: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3880;

    // 0x1413862e6: or r11, qword ptr [rbp - 0xa0]
    r11 = v3782;

    // 0x1413862fb: mov r10, qword ptr [rbp - 0x168]
    r10 = v2958;

    // 0x141386302: imul rsi, r10
    rsi = t80;

    // 0x141386306: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3984;

    // 0x14138630d: mov rax, rbx
    rax = v9131;

    // 0x141386310: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3558;

    // 0x141386317: or rax, r8
    rax = v9135;

    // 0x14138631a: or rax, r11
    rax = v9137;

    // 0x14138631d: mov r14, qword ptr [rbp - 0x58]
    r14 = v7789;

    // 0x141386321: or rax, r14
    rax = v9144;

    // 0x141386324: mov rdi, rax
    rdi = v9153;

    // 0x141386327: imul rdi, r10
    rdi = v9125;

    // 0x141386335: mov rcx, rdi
    rcx = v9162;

    // 0x141386338: imul rcx, r9
    rcx = t81;

    // 0x14138633c: add rcx, rsi
    rcx = t82;

    // 0x141386351: imul rdi, rdx
    rdi = t83;

    // 0x141386359: imul rdx, r10
    rdx = t84;

    // 0x14138635d: add rdx, rdi
    rdx = t85;

    // 0x141386360: add rdx, rsi
    rdx = t86;

    // 0x141386363: mov rsi, r10
    rsi = v9125;

    // 0x141386366: imul rsi, r9
    rsi = t87;

    // 0x14138636a: add rsi, rdi
    rsi = t88;

    // 0x14138636d: mov r12, qword ptr [rbp - 0x48]
    r12 = v7840;

    // 0x141386375: add rcx, rdx
    rcx = v9174;

    // 0x141386378: sub rsi, rdx
    rsi = v9220;

    // 0x14138637b: mov r10, qword ptr [rbp - 0x80]
    r10 = v7988;

    // 0x14138637f: mov rdi, r10
    rdi = v9250;

    // 0x141386382: or rdi, qword ptr [rbp - 0x88]
    rdi = v8340;

    // 0x141386394: add rsi, rcx
    rsi = v9234;

    // 0x14138639b: mov rsi, r11
    rsi = v9114;

    // 0x14138639e: or rsi, rbx
    rsi = v9131;

    // 0x1413863a1: or rsi, r8
    rsi = v9135;

    // 0x1413863a4: or rsi, r14
    rsi = v9304;

    // 0x1413863a7: or rsi, qword ptr [rbp - 0x138]
    rsi = v9311;

    // 0x1413863ae: or rsi, r10
    rsi = v9318;

    // 0x1413863c2: imul rcx, rsi
    rcx = v9343;

    // 0x1413863d3: imul rdx, qword ptr [rbp - 0xe8]
    rdx = v2984;

    // 0x1413863e9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2844;

    // 0x1413863f4: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2997;

    // 0x1413863fb: sub rcx, rdi
    rcx = t89;

    // 0x141386408: add rdx, rcx
    rdx = t90;

    // 0x14138641c: sub rsi, rdi
    rsi = t91;

    // 0x14138641f: add rsi, rcx
    rsi = t92;

    // 0x141386422: mov r8, qword ptr [rbp - 0x18]
    r8 = v7492;

    // 0x14138642a: sub rsi, rdx
    rsi = v9419;

    // 0x141386437: add rcx, rsi
    rcx = t93;

    // 0x14138643e: add rcx, rdx
    rcx = v9429;

    // 0x141386441: add rdi, rcx
    rdi = v9382;

    // 0x14138644f: add rcx, rdi
    rcx = v9463;

    // 0x141386459: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7330;

    // 0x14138645d: or rsi, qword ptr [rbp - 0x20]
    rsi = v7229;

    // 0x141386461: mov r11, qword ptr [rbp - 0x30]
    r11 = v3023;

    // 0x141386465: mov rcx, r11
    rcx = v9511;

    // 0x141386468: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4942;

    // 0x141386476: add rbx, rsi
    rbx = v9515;

    // 0x14138648e: add rsi, rdx
    rsi = v9551;

    // 0x141386491: sub rcx, rsi
    rcx = v9517;

    // 0x141386494: mov rsi, rcx
    rsi = v9563;

    // 0x1413864a5: mov r14, qword ptr [rbp - 0x98]
    r14 = v6082;

    // 0x1413864b3: sub rdi, rdx
    rdi = v9585;

    // 0x1413864b6: sub rdi, rsi
    rdi = v9593;

    // 0x1413864bd: lea r8, [rbx + rdx]
    r8 = v9529;

    // 0x1413864c5: add r8, r9
    r8 = v9613;

    // 0x1413864c8: sub rcx, r9
    rcx = v9563;

    // 0x1413864dc: sub r9, rdx
    r9 = v9639;

    // 0x1413864df: sub r9, rsi
    r9 = v9647;

    // 0x1413864e2: sub r9, rdi
    r9 = v9655;

    // 0x1413864e9: add r8, rcx
    r8 = v9617;

    // 0x1413864ec: sub r9, rcx
    r9 = v9663;

    // 0x1413864ef: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8340;

    // 0x1413864fa: add r9, r8
    r9 = v9675;

    // 0x141386512: mov r9, qword ptr [rbp - 0x108]
    r9 = v3038;

    // 0x14138651d: mov rsi, rax
    rsi = v9153;

    // 0x14138652e: mov rcx, rsi
    rcx = v9728;

    // 0x141386535: add rcx, r8
    rcx = v9722;

    // 0x14138654a: add rdi, rsi
    rdi = v9748;

    // 0x141386551: add rcx, rdi
    rcx = v9766;

    // 0x141386554: sub rsi, rdi
    rsi = v9748;

    // 0x141386569: add rdx, rsi
    rdx = v9778;

    // 0x14138656c: add rdi, rsi
    rdi = v9778;

    // 0x141386573: add rcx, rdx
    rcx = v9812;

    // 0x141386576: sub rdi, rdx
    rdi = v9804;

    // 0x14138657d: add rdi, rcx
    rdi = v9816;

    // 0x141386595: mov r8, qword ptr [rbp - 0x110]
    r8 = v3051;

    // 0x1413865b6: add rcx, rdi
    rcx = v9861;

    // 0x1413865dd: add rsi, rax
    rsi = v9885;

    // 0x1413865e0: add rdx, rsi
    rdx = v9891;

    // 0x1413865e3: add rdi, rsi
    rdi = v9897;

    // 0x1413865f8: add rcx, rdx
    rcx = v9935;

    // 0x1413865fb: sub rdi, rdx
    rdi = v9921;

    // 0x1413865fe: sub rax, rdx
    rax = v9885;

    // 0x141386601: add rax, rsi
    rax = v9931;

    // 0x141386608: add rcx, rdi
    rcx = v9971;

    // 0x14138660b: sub rax, rdi
    rax = v9963;

    // 0x141386612: add rax, rcx
    rax = v9975;

    // 0x14138661c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3064;

    // 0x141386623: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3023;

    // 0x141386627: sub rdx, rcx
    rdx = t94;

    // 0x141386639: imul rax, rcx
    rax = t95;

    // 0x14138663d: sub rax, rdx
    rax = v10032;

    // 0x141386645: add rax, rdx
    rax = v10026;

    // 0x141386648: add rcx, rax
    rcx = v10014;

    // 0x141386653: add rax, rcx
    rax = v10056;

    // 0x141386667: imul rax, qword ptr [rbp - 0xb0]
    rax = v10095;

    // 0x14138667c: imul r15, qword ptr [rbp - 0x178]
    r15 = v3077;

    // 0x14138668e: mov r10, qword ptr [rbp - 0x180]
    r10 = v3103;

    // 0x141386695: mov r8, r10
    r8 = v10117;

    // 0x1413866a6: mov rax, r10
    rax = v10117;

    // 0x1413866b0: add rdx, r8
    rdx = v10121;

    // 0x1413866b3: mov r12, qword ptr [rbp - 0x188]
    r12 = v3090;

    // 0x1413866be: add rdi, rdx
    rdi = v10145;

    // 0x1413866c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8693;

    // 0x1413866c5: mov rax, rcx
    rax = v10167;

    // 0x1413866cb: mov r11, rax
    r11 = v10171;

    // 0x1413866ce: mov rsi, rdx
    rsi = v10172;

    // 0x1413866d5: or rsi, rcx
    rsi = v10180;

    // 0x1413866e2: mov r8, rsi
    r8 = v10184;

    // 0x1413866fa: mov rbx, rax
    rbx = v10205;

    // 0x1413866fd: mov r9, rdx
    r9 = v10206;

    // 0x141386700: add r9, rcx
    r9 = v10201;

    // 0x141386703: add r9, r8
    r9 = v10195;

    // 0x141386706: add rbx, qword ptr [rbp - 0x30]
    rbx = v10129;

    // 0x141386717: mov rax, r10
    rax = v10117;

    // 0x14138671d: mov rdi, rax
    rdi = v10250;

    // 0x14138672e: add rdx, rax
    rdx = v10259;

    // 0x141386735: add r12, rdx
    r12 = v10263;

    // 0x14138674a: mov rax, r11
    rax = v10176;

    // 0x141386750: add rdx, r14
    rdx = v10289;

    // 0x141386753: add rdx, rsi
    rdx = v10285;

    // 0x141386756: add rax, rdi
    rax = v10255;

    // 0x14138675c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8934;

    // 0x141386768: add rax, rbx
    rax = v10230;

    // 0x14138676e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141386797: imul rax, qword ptr [rbp - 0x118]
    rax = t96;

    // 0x14138679f: add rax, qword ptr [rbp - 0x68]
    rax = t97;

    // 0x1413867a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8847;

    // 0x1413867a7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8795;

    // 0x1413867ae: add rcx, rsi
    rcx = v10407;

    // 0x1413867b1: sub r13, rcx
    r13 = v8783;

    // 0x1413867b9: sub r13, rax
    r13 = v10419;

    // 0x1413867c6: add r13, rcx
    r13 = t98;

    // 0x1413867c9: mov rcx, r13
    rcx = v10441;

    // 0x1413867d5: sub rdx, rax
    rdx = v10455;

    // 0x1413867d8: sub rdx, rcx
    rdx = v10457;

    // 0x1413867e0: sub r13, rcx
    r13 = v10441;

    // 0x1413867e3: sub r13, rdx
    r13 = v10477;

    // 0x1413867ee: add rsi, qword ptr [rbp - 0x38]
    rsi = v8810;

    // 0x1413867f2: add rsi, rax
    rsi = v10497;

    // 0x1413867f5: mov rax, rsi
    rax = v10505;

    // 0x1413867f8: add rax, rcx
    rax = v10513;

    // 0x1413867fb: add rax, rdx
    rax = v10515;

    // 0x14138680b: add rcx, r13
    rcx = v10533;

    // 0x141386818: mov r15, qword ptr [rbp - 0x190]
    r15 = v3142;

    // 0x14138681f: mov rax, r15
    rax = v10551;

    // 0x141386825: mov r8, rax
    r8 = v10555;

    // 0x141386832: mov rax, r15
    rax = v10551;

    // 0x141386839: add rdx, rax
    rdx = v10566;

    // 0x14138683c: mov r14, qword ptr [rbp - 0x198]
    r14 = v3129;

    // 0x141386847: add r11, rdx
    r11 = v10570;

    // 0x14138684a: mov r13, qword ptr [rbp - 0x28]
    r13 = v8693;

    // 0x14138684e: mov rsi, r13
    rsi = v10592;

    // 0x14138686d: mov rax, r13
    rax = v10596;

    // 0x141386873: mov rdi, rax
    rdi = v10610;

    // 0x141386876: add rdx, rbx
    rdx = v10602;

    // 0x141386881: add r10, rdx
    r10 = v10617;

    // 0x141386884: add rdi, r8
    rdi = v10560;

    // 0x141386894: mov rax, r15
    rax = v10551;

    // 0x14138689a: mov r8, rax
    r8 = v10661;

    // 0x1413868ab: add rdx, rax
    rdx = v10670;

    // 0x1413868ae: mov rax, r14
    rax = v10578;

    // 0x1413868b5: add rax, rdx
    rax = v10674;

    // 0x1413868b8: mov rbx, rax
    rbx = v10688;

    // 0x1413868c9: mov rax, r13
    rax = v10596;

    // 0x1413868cf: add rdx, r9
    rdx = v10698;

    // 0x1413868d6: add rsi, rdx
    rsi = v10711;

    // 0x1413868d9: add rax, r8
    rax = v10666;

    // 0x1413868df: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8934;

    // 0x1413868eb: add rax, rdi
    rax = v10641;

    // 0x141386909: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7113;

    // 0x141386910: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7300;

    // 0x141386927: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7492;

    // 0x14138692f: add rax, rcx
    rax = v10806;

    // 0x14138693f: mov r8, qword ptr [rbp - 0x48]
    r8 = v7840;

    // 0x141386947: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8242;

    // 0x14138694b: sub rdx, rax
    rdx = t99;

    // 0x14138694e: add rax, rcx
    rax = v10834;

    // 0x141386951: sub rdx, rcx
    rdx = v10860;

    // 0x141386961: mov r9, qword ptr [rbp - 0x80]
    r9 = v7988;

    // 0x141386969: sub rdx, rcx
    rdx = v10876;

    // 0x14138696c: mov rsi, rdx
    rsi = v10900;

    // 0x141386979: add rdx, rsi
    rdx = t100;

    // 0x141386983: add rax, rcx
    rax = v10920;

    // 0x141386993: mov r11, qword ptr [rbp - 0x88]
    r11 = v8340;

    // 0x14138699e: add rcx, rdx
    rcx = v10938;

    // 0x1413869b3: mov r10, qword ptr [rbp - 0x20]
    r10 = v7229;

    // 0x1413869c5: add rcx, rax
    rcx = v10979;

    // 0x1413869cd: sub rax, rcx
    rax = v10975;

    // 0x1413869da: add rdx, rax
    rdx = v11001;

    // 0x1413869e1: sub rax, rdx
    rax = v10993;

    // 0x1413869ee: add rsi, rax
    rsi = v11023;

    // 0x1413869f6: sub rax, rsi
    rax = v11015;

    // 0x141386a03: add rdi, rax
    rdi = v11045;

    // 0x141386a0a: sub rax, rdi
    rax = v11037;

    // 0x141386a17: add r8, rax
    r8 = v11067;

    // 0x141386a33: sub rax, r8
    rax = v11059;

    // 0x141386a36: add rax, r9
    rax = v11089;

    // 0x141386a3d: add r10, qword ptr [rbp - 0x128]
    r10 = v3010;

    // 0x141386a44: add r10, rcx
    r10 = v11115;

    // 0x141386a47: add r10, rdx
    r10 = v11123;

    // 0x141386a4a: add r10, rsi
    r10 = v11131;

    // 0x141386a4d: add r10, rdi
    r10 = v11139;

    // 0x141386a50: add r10, r8
    r10 = v11147;

    // 0x141386a53: add r10, rax
    r10 = v11155;

    // 0x141386a71: pop rbp
    rbp = v2057;

    // 0x1403cc58e: mov rsp, r12
    rsp = v10358;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8554;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9276;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9359;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9483;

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
    rax = v9697;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9836;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9995;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10076;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10111;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10541;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cc59e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t108;
    *(uint8_t*)0x7fff001fee76 = t109;
    *(uint8_t*)0x7fff001fee75 = t110;
    *(uint8_t*)0x7fff001fee74 = t111;
    *(uint8_t*)0x7fff001fee73 = t112;
    *(uint8_t*)0x7fff001fee72 = t113;
    *(uint8_t*)0x7fff001fee71 = t114;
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
    *(uint8_t*)0x7fff001fee97 = t115;
    *(uint8_t*)0x7fff001fee96 = t116;
    *(uint8_t*)0x7fff001fee95 = t117;
    *(uint8_t*)0x7fff001fee94 = t118;
    *(uint8_t*)0x7fff001fee93 = t119;
    *(uint8_t*)0x7fff001fee92 = t120;
    *(uint8_t*)0x7fff001fee91 = t121;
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
    *(uint8_t*)0x7fff001feecf = t122;
    *(uint8_t*)0x7fff001feece = t123;
    *(uint8_t*)0x7fff001feecd = t124;
    *(uint8_t*)0x7fff001feecc = t125;
    *(uint8_t*)0x7fff001feecb = t126;
    *(uint8_t*)0x7fff001feeca = t127;
    *(uint8_t*)0x7fff001feec9 = t128;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t129;
    *(uint8_t*)0x7fff001fee26 = t130;
    *(uint8_t*)0x7fff001fee25 = t131;
    *(uint8_t*)0x7fff001fee24 = t132;
    *(uint8_t*)0x7fff001fee23 = t133;
    *(uint8_t*)0x7fff001fee22 = t134;
    *(uint8_t*)0x7fff001fee21 = t135;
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
    *(uint8_t*)0x7fff001fef2f = t136;
    *(uint8_t*)0x7fff001fef2e = t137;
    *(uint8_t*)0x7fff001fef2d = t138;
    *(uint8_t*)0x7fff001fef2c = t139;
    *(uint8_t*)0x7fff001fef2b = t140;
    *(uint8_t*)0x7fff001fef2a = t141;
    *(uint8_t*)0x7fff001fef29 = t142;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t143;
    *(uint8_t*)0x7fff001fef3e = t144;
    *(uint8_t*)0x7fff001fef3d = t145;
    *(uint8_t*)0x7fff001fef3c = t146;
    *(uint8_t*)0x7fff001fef3b = t147;
    *(uint8_t*)0x7fff001fef3a = t148;
    *(uint8_t*)0x7fff001fef39 = t149;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t150;
    *(uint8_t*)0x7fff001fef46 = t151;
    *(uint8_t*)0x7fff001fef45 = t152;
    *(uint8_t*)0x7fff001fef44 = t153;
    *(uint8_t*)0x7fff001fef43 = t154;
    *(uint8_t*)0x7fff001fef42 = t155;
    *(uint8_t*)0x7fff001fef41 = t156;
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef97 = t164;
    *(uint8_t*)0x7fff001fef96 = t165;
    *(uint8_t*)0x7fff001fef95 = t166;
    *(uint8_t*)0x7fff001fef94 = t167;
    *(uint8_t*)0x7fff001fef93 = t168;
    *(uint8_t*)0x7fff001fef92 = t169;
    *(uint8_t*)0x7fff001fef91 = t170;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t171;
    *(uint8_t*)0x7fff001fef9e = t172;
    *(uint8_t*)0x7fff001fef9d = t173;
    *(uint8_t*)0x7fff001fef9c = t174;
    *(uint8_t*)0x7fff001fef9b = t175;
    *(uint8_t*)0x7fff001fef9a = t176;
    *(uint8_t*)0x7fff001fef99 = t177;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t178;
    *(uint8_t*)0x7fff001fefb6 = t179;
    *(uint8_t*)0x7fff001fefb5 = t180;
    *(uint8_t*)0x7fff001fefb4 = t181;
    *(uint8_t*)0x7fff001fefb3 = t182;
    *(uint8_t*)0x7fff001fefb2 = t183;
    *(uint8_t*)0x7fff001fefb1 = t184;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14042b4f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f11928: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f11939: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141384fe7: push rbp
    *(uint8_t*)0x7fff001fee37 = t157;
    *(uint8_t*)0x7fff001fee36 = t158;
    *(uint8_t*)0x7fff001fee35 = t159;
    *(uint8_t*)0x7fff001fee34 = t160;
    *(uint8_t*)0x7fff001fee33 = t161;
    *(uint8_t*)0x7fff001fee32 = t162;
    *(uint8_t*)0x7fff001fee31 = t163;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141384ff6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x46;
    *(uint8_t*)0x7fff001fed16 = 0x2e;
    *(uint8_t*)0x7fff001fed15 = 0xd1;
    *(uint8_t*)0x7fff001fed14 = 0xe6;
    *(uint8_t*)0x7fff001fed13 = 0xb7;
    *(uint8_t*)0x7fff001fed12 = 0xe6;
    *(uint8_t*)0x7fff001fed11 = 0xc9;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x141385002: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t185;
    *(uint8_t*)0x7fff001fed5e = t186;
    *(uint8_t*)0x7fff001fed5d = t187;
    *(uint8_t*)0x7fff001fed5c = t188;
    *(uint8_t*)0x7fff001fed5b = t189;
    *(uint8_t*)0x7fff001fed5a = t190;
    *(uint8_t*)0x7fff001fed59 = t191;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x14138500e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x14138501a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x14138503d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbef6f190e9d9cdf0;

    // 0x141385046: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141385064: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2894;

    // 0x14138507e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2924;

    // 0x141385086: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v2943;

    // 0x141385092: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t192;
    *(uint8_t*)0x7fff001fecce = t193;
    *(uint8_t*)0x7fff001feccd = t194;
    *(uint8_t*)0x7fff001feccc = t195;
    *(uint8_t*)0x7fff001feccb = t196;
    *(uint8_t*)0x7fff001fecca = t197;
    *(uint8_t*)0x7fff001fecc9 = t198;
    *(uint64_t*)0x7fff001fecc8 = v2958;

    // 0x14138509e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2971;

    // 0x1413850a7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t199;
    *(uint8_t*)0x7fff001fed4e = t200;
    *(uint8_t*)0x7fff001fed4d = t201;
    *(uint8_t*)0x7fff001fed4c = t202;
    *(uint8_t*)0x7fff001fed4b = t203;
    *(uint8_t*)0x7fff001fed4a = t204;
    *(uint8_t*)0x7fff001fed49 = t205;
    *(uint64_t*)0x7fff001fed48 = v2984;

    // 0x1413850b6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t206;
    *(uint8_t*)0x7fff001fecc6 = t207;
    *(uint8_t*)0x7fff001fecc5 = t208;
    *(uint8_t*)0x7fff001fecc4 = t209;
    *(uint8_t*)0x7fff001fecc3 = t210;
    *(uint8_t*)0x7fff001fecc2 = t211;
    *(uint8_t*)0x7fff001fecc1 = t212;
    *(uint64_t*)0x7fff001fecc0 = v2997;

    // 0x1413850c5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3010;

    // 0x1413850dc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t213;
    *(uint8_t*)0x7fff001fedc6 = t214;
    *(uint8_t*)0x7fff001fedc5 = t215;
    *(uint8_t*)0x7fff001fedc4 = t216;
    *(uint8_t*)0x7fff001fedc3 = t217;
    *(uint8_t*)0x7fff001fedc2 = t218;
    *(uint8_t*)0x7fff001fedc1 = t219;
    *(uint64_t*)0x7fff001fedc0 = v3025;

    // 0x1413850e8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3038;

    // 0x1413850f7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3051;

    // 0x141385106: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t220;
    *(uint8_t*)0x7fff001fed36 = t221;
    *(uint8_t*)0x7fff001fed35 = t222;
    *(uint8_t*)0x7fff001fed34 = t223;
    *(uint8_t*)0x7fff001fed33 = t224;
    *(uint8_t*)0x7fff001fed32 = t225;
    *(uint8_t*)0x7fff001fed31 = t226;
    *(uint64_t*)0x7fff001fed30 = v3064;

    // 0x141385115: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t227;
    *(uint8_t*)0x7fff001fecbe = t228;
    *(uint8_t*)0x7fff001fecbd = t229;
    *(uint8_t*)0x7fff001fecbc = t230;
    *(uint8_t*)0x7fff001fecbb = t231;
    *(uint8_t*)0x7fff001fecba = t232;
    *(uint8_t*)0x7fff001fecb9 = t233;
    *(uint64_t*)0x7fff001fecb8 = v3077;

    // 0x141385124: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3090;

    // 0x141385133: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3103;

    // 0x141385142: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t234;
    *(uint8_t*)0x7fff001fed1e = t235;
    *(uint8_t*)0x7fff001fed1d = t236;
    *(uint8_t*)0x7fff001fed1c = t237;
    *(uint8_t*)0x7fff001fed1b = t238;
    *(uint8_t*)0x7fff001fed1a = t239;
    *(uint8_t*)0x7fff001fed19 = t240;
    *(uint64_t*)0x7fff001fed18 = v3116;

    // 0x141385151: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3129;

    // 0x141385160: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3142;

    // 0x1413851f2: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413851f8: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138520b: cmp ax, di
    *(bytes<0>*)<sym> = 0x2107;

    // 0x141385222: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3440;

    // 0x14138522a: cmp si, cx
    *(bytes<0>*)<sym> = 0x5aa4;

    // 0x141385237: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0xea;

    // 0x141385246: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0xad522107;

    // 0x14138524d: mov dword ptr [rbp - 0x98], r15d
    *(uint32_t*)0x7fff001fed98 = 0x2;

    // 0x141385260: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe710408108df256d;

    // 0x141385266: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3558;

    // 0x141385279: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe710408108df256e;

    // 0x14138527f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3588;

    // 0x1413852a3: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3614;

    // 0x14138532a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3782;

    // 0x141385360: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3744;

    // 0x141385377: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3880;

    // 0x1413853c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413853c9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3984;

    // 0x1413853da: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v2920;

    // 0x1413853e4: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1413853ff: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4001;

    // 0x141385410: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xb2;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0x93;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0x30;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0xd5;
    *(uint64_t*)0x7fff001fed88 = v3610;

    // 0x14138541a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4086;

    // 0x141385431: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4114;

    // 0x14138548e: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v2844;

    // 0x1413854c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3023;

    // 0x1413854dc: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4326;

    // 0x141385513: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4405;

    // 0x141385524: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4422;

    // 0x14138556a: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141385573: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413855c9: cmp qword ptr [rbp - 0x68], rax
    *(bytes<0>*)<sym> = v4326;

    // 0x1413855d1: cmp rsi, rax
    *(bytes<0>*)<sym> = v4440;

    // 0x1413855e0: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413855f2: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141385611: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141385620: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141385669: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x45;
    *(uint8_t*)0x7fff001fed66 = 0x8b;
    *(uint8_t*)0x7fff001fed65 = 0x65;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0x4;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xdf;
    *(uint64_t*)0x7fff001fed60 = v4942;

    // 0x1413856b0: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v5003;

    // 0x141385715: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5124;

    // 0x141385742: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4878;

    // 0x141385759: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfeaddef9;

    // 0x141385783: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffffffaa;

    // 0x14138578d: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x56;

    // 0x1413857b7: mov eax, ecx
    *(bytes<0>*)<sym> = t241;

    // 0x1413857bc: mov edx, eax
    *(bytes<0>*)<sym> = t242;

    // 0x1413857c1: mov edi, eax
    *(bytes<0>*)<sym> = t242;

    // 0x1413857c5: mov r9d, eax
    *(bytes<0>*)<sym> = t243;

    // 0x1413857ca: mov r10d, eax
    *(bytes<0>*)<sym> = t244;

    // 0x1413857d0: mov edx, ecx
    *(bytes<0>*)<sym> = t241;

    // 0x1413857ea: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413857fa: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x141385834: cmp dil, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x14138583f: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x141385850: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141385882: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x6;

    // 0x141385898: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1413858a4: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413858b8: cmp r13b, 2
    *(bytes<0>*)<sym> = 0x4;

    // 0x141385911: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5960;

    // 0x141385932: cmp dx, 1
    *(bytes<0>*)<sym> = 0x2117;

    // 0x141385969: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xad;
    *(uint8_t*)0x7fff001fed9a = 0x52;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v6082;

    // 0x1413859c1: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413859d5: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413859e5: test r8d, r8d
    *(bytes<0>*)<sym> = 0xaddee8;

    // 0x141385a17: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141385a29: test r10d, r10d
    *(bytes<0>*)<sym> = 0xffffffa9;

    // 0x141385b6b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6784;

    // 0x141385c70: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7083;

    // 0x141385c78: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7098;

    // 0x141385c7f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x2c;
    *(uint8_t*)0x7fff001fed6e = 0xbf;
    *(uint8_t*)0x7fff001fed6d = 0x1b;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v7113;

    // 0x141385cd4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x563e61d9c127e2be;

    // 0x141385ce1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7229;

    // 0x141385d1c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x68;
    *(uint8_t*)0x7fff001fed76 = 0x3a;
    *(uint8_t*)0x7fff001fed75 = 0xe7;
    *(uint8_t*)0x7fff001fed74 = 0xfc;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x8d;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v7300;

    // 0x141385d38: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7330;

    // 0x141385dbf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7492;

    // 0x141385dd7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd703143fdd3bf3c;

    // 0x141385ddd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141385e19: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x704552d8fece4d4a;

    // 0x141385e20: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141385e5d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xae3126cc042df629;

    // 0x141385e63: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141385eb5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7789;

    // 0x141385ed9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7840;

    // 0x141385f5a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7988;

    // 0x141385f6f: cmp rax, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x141385f76: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t246;
    *(uint8_t*)0x7fff001fee2d = t246;

    // 0x141385fb6: cmp r9, rax
    *(bytes<0>*)<sym> = t247;

    // 0x141385fbd: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t248;
    *(uint8_t*)0x7fff001fee2e = t248;

    // 0x141385ffa: cmp r15, rax
    *(bytes<0>*)<sym> = t249;

    // 0x141386000: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t250;
    *(uint8_t*)0x7fff001fee2f = t250;

    // 0x14138603a: mov dword ptr [r12 + r9], ecx
    *(uint8_t*)0x7fff001fed7b = 0xad;
    *(uint8_t*)0x7fff001fed7a = 0x52;
    *(uint8_t*)0x7fff001fed79 = 0x21;
    *(uint8_t*)0x7fff001fed78 = 0x18;
    *(uint32_t*)0x7fff001fed78 = 0xad522118;

    // 0x141386048: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v8242;

    // 0x141386078: movzx edi, r11b
    *(bytes<0>*)<sym> = t258;
    *(bytes<0>*)<sym> = t259;

    // 0x141386087: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8340;

    // 0x14138609e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xe1;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x2a;
    *(uint8_t*)0x7fff001feda4 = 0xf1;
    *(uint8_t*)0x7fff001feda3 = 0x1d;
    *(uint8_t*)0x7fff001feda2 = 0x59;
    *(uint8_t*)0x7fff001feda1 = 0x49;
    *(uint64_t*)0x7fff001feda0 = v8372;

    // 0x1413860ad: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xad;
    *(uint8_t*)0x7fff001fecf2 = 0x52;
    *(uint8_t*)0x7fff001fecf1 = 0x21;
    *(uint64_t*)0x7fff001fecf0 = v8393;

    // 0x1413860bc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8408;

    // 0x1413860fb: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8489;

    // 0x141386106: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8507;

    // 0x141386111: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8525;

    // 0x141386148: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8576;

    // 0x1413861a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8693;

    // 0x141386218: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8795;

    // 0x141386222: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x26;
    *(uint8_t*)0x7fff001fedfe = 0xdc;
    *(uint8_t*)0x7fff001fedfd = 0xf3;
    *(uint8_t*)0x7fff001fedfc = 0x33;
    *(uint8_t*)0x7fff001fedfb = 0x88;
    *(uint8_t*)0x7fff001fedfa = 0xd;
    *(uint8_t*)0x7fff001fedf9 = 0x1e;
    *(uint64_t*)0x7fff001fedf8 = v8810;

    // 0x141386234: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8847;

    // 0x14138623b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v8862;

    // 0x14138623f: add qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0x52;
    *(uint8_t*)0x7fff001fedf1 = 0x20;
    *(uint64_t*)0x7fff001fedf0 = 0xad5220e4;

    // 0x141386256: movzx r15d, al
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x1413862bb: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xe1;
    *(uint8_t*)0x7fff001fee46 = 0xc9;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x1d;
    *(uint8_t*)0x7fff001fee42 = 0x59;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v9029;

    // 0x1413862be: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
    *(uint64_t*)0x7fff001fee48 = v8554;

    // 0x1413862c2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8934;

    // 0x1413862d4: mov qword ptr [rcx + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9072;

    // 0x1413862d8: mov qword ptr [rcx + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9080;

    // 0x141386389: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9254;

    // 0x141386397: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
    *(uint64_t*)0x7fff001fee70 = v9276;

    // 0x1413863b1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9325;

    // 0x1413863db: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t276;
    *(uint8_t*)0x7fff001fee96 = t277;
    *(uint8_t*)0x7fff001fee95 = t278;
    *(uint8_t*)0x7fff001fee94 = t279;
    *(uint8_t*)0x7fff001fee93 = t280;
    *(uint8_t*)0x7fff001fee92 = t281;
    *(uint8_t*)0x7fff001fee91 = t282;
    *(uint64_t*)0x7fff001fee90 = v9359;

    // 0x141386452: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t283;
    *(uint8_t*)0x7fff001feece = t284;
    *(uint8_t*)0x7fff001feecd = t285;
    *(uint8_t*)0x7fff001feecc = t286;
    *(uint8_t*)0x7fff001feecb = t287;
    *(uint8_t*)0x7fff001feeca = t288;
    *(uint8_t*)0x7fff001feec9 = t289;
    *(uint64_t*)0x7fff001feec8 = v9483;

    // 0x1413864fd: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v9697;

    // 0x141386580: mov qword ptr [r15 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9836;

    // 0x141386615: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9995;

    // 0x141386656: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v10076;

    // 0x1413866ac: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10129;

    // 0x141386775: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v10111;

    // 0x14138677d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10342;

    // 0x141386785: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10350;

    // 0x1413868f1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10541;

    // 0x1413868f9: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10757;

    // 0x141386901: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10765;

    // 0x1413869a1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x7a;
    *(uint8_t*)0x7fff001fefdd = 0xf5;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x44;
    *(uint8_t*)0x7fff001fefda = 0x4b;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v10952;

    // 0x1403cc591: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403cc596;

    // 0x1403cc59e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403cc5a2;

    // 0x458b65c3046ef1c2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xfa;
```
