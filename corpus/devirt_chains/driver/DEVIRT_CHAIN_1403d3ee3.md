# Devirtualized pseudocode — chain driver_1403d3ee3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3ee3` |
| seed | `0xcdd370e765de71b6` |
| insns_emulated | `3325` |
| expected_insns | `854` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 814 |
| raw mem_writes | 5781 |
| stmts after lifting | 1861 |
| constant-only writes before fold | 1178 |
| constant-only writes after fold  | 1178 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 638 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735382
```

## CSE common sub-expressions

```
    t1 = (v3294 * v3377)
    t2 = (v3352 + v3379)
    t3 = zext<?>(v3415)
    t4 = zext<?>(v3420)
    t5 = (v3428 >> 0x1a)
    t6 = concat(0x0, ((v3457 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3465)
    t8 = (v3474 << 0x1a)
    t9 = (v3421 | v3476)
   t10 = (v3490 >> 0x34)
   t11 = concat(0x0, ((v3511 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3515)
   t13 = zext<?>(v3523)
   t14 = (v3524 << 0x34)
   t15 = (v3483 & v3539)
   t16 = (v3541 | v3532)
   t17 = (v3848 - v3588)
   t18 = (v3873 - v3588)
   t19 = (v5813 ^ v5809)
   t20 = (v5815 * v5809)
   t21 = (v5826 >> 0x3c)
   t22 = (v5835 >> 0x20)
   t23 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t24 = (v5844 ^ v5822)
   t25 = (v5861 * v5809)
   t26 = (v5874 ^ v5872)
   t27 = (v5876 * v5872)
   t28 = (v5887 >> 0x3c)
   t29 = (v5896 >> 0x20)
   t30 = (v5898 >> (zext<64>(extract<7:0>(v5889)) & 0x3f))
   t31 = (v5905 ^ v5883)
   t32 = (v5912 * v5872)
   t33 = (v5868 ^ v5919)
   t34 = (v5932 ^ v5930)
   t35 = (v5934 * v5930)
   t36 = (v5945 >> 0x3c)
   t37 = (v5954 >> 0x20)
   t38 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t39 = (v5970 ^ v5923)
   t40 = (v5963 ^ v5941)
   t41 = (v5979 * v5930)
   t42 = (v5986 ^ v5919)
   t43 = (v5997 ^ v5990)
   t44 = (v5999 | v5972)
   t45 = concat(0xb53f70, ((v6065 == 1) ? 0x1 : 0x0))
   t46 = (v6071 ^ v6069)
   t47 = (v6073 * v6069)
   t48 = (v6084 >> 0x3c)
   t49 = (v6093 >> 0x20)
   t50 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
   t51 = concat(0xb53f70, (((v6065 == 1) ? 0x1 : 0x0) & 0x1))
   t52 = (v6102 ^ v6080)
   t53 = (v6131 * v6069)
   t54 = (v6138 ^ v5919)
   t55 = concat(0x0, ((v6164 == 1) ? 0x1 : 0x0))
   t56 = (v5811 ^ v6168)
   t57 = (v6170 * v6168)
   t58 = (v6181 >> 0x3c)
   t59 = (v6190 >> 0x20)
   t60 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
   t61 = zext<?>(v6207)
   t62 = zext<?>(v6210)
   t63 = (v6199 ^ v6177)
   t64 = (v6218 * v6168)
   t65 = (v6225 ^ v5919)
   t66 = (v6244 - v5748)
   t67 = (v6254 - v6056)
   t68 = (v6270 + v6262)
   t69 = (v6272 * v6211)
   t70 = (v6306 + v6314)
   t71 = (v6347 * v6349)
   t72 = (v6357 * v6349)
   t73 = (v6351 + v6370)
   t74 = (v6364 - v6370)
   t75 = (v6527 | v6211)
   t76 = (v6529 | v6518)
   t77 = (v6374 + v6578)
   t78 = (v3394 - v6370)
   t79 = (v6590 - v6578)
   t80 = (v6382 - v6578)
   t81 = (v6582 + v6608)
   t82 = (v6600 - v6608)
   t83 = (v6622 * v6211)
   t84 = (v6630 + v6614)
   t85 = (v6762 * v6211)
   t86 = (v6770 + v6778)
   t87 = (v6824 * v6820)
   t88 = (v6812 + v6826)
   t89 = (v6838 * v6822)
   t90 = (v6844 * v6822)
   t91 = (v6840 + v6857)
   t92 = (v6851 - v6857)
   t93 = (v6536 * v6869)
   t94 = (v6877 + v6861)
   t95 = (v6236 - v6512)
   t96 = (v6940 + v6932)
   t97 = (v6942 * v6211)
   t98 = (v6968 + v6976)
   t99 = (v7039 * v6211)
  t100 = (v7067 + v7047)
  t101 = (v7083 + v7075)
  t102 = (v7085 + v6646)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v3294)
  t188 = extract<55:48>(v3294)
  t189 = extract<47:40>(v3294)
  t190 = extract<39:32>(v3294)
  t191 = extract<31:24>(v3294)
  t192 = extract<23:16>(v3294)
  t193 = extract<15:8>(v3294)
  t194 = extract<63:56>(v3337)
  t195 = extract<55:48>(v3337)
  t196 = extract<47:40>(v3337)
  t197 = extract<39:32>(v3337)
  t198 = extract<31:24>(v3337)
  t199 = extract<23:16>(v3337)
  t200 = extract<15:8>(v3337)
  t201 = extract<63:56>(v3379)
  t202 = extract<55:48>(v3379)
  t203 = extract<47:40>(v3379)
  t204 = extract<39:32>(v3379)
  t205 = extract<31:24>(v3379)
  t206 = extract<23:16>(v3379)
  t207 = extract<15:8>(v3379)
  t208 = extract<63:56>(v3394)
  t209 = extract<55:48>(v3394)
  t210 = extract<47:40>(v3394)
  t211 = extract<39:32>(v3394)
  t212 = extract<31:24>(v3394)
  t213 = extract<23:16>(v3394)
  t214 = extract<15:8>(v3394)
  t215 = extract<31:0>((v3316 + v3413))
  t216 = (v3415 & 0x3ffffff)
  t217 = extract<63:56>(v3316)
  t218 = extract<55:48>(v3316)
  t219 = extract<47:40>(v3316)
  t220 = extract<39:32>(v3316)
  t221 = extract<31:24>(v3316)
  t222 = extract<23:16>(v3316)
  t223 = extract<15:8>(v3316)
  t224 = (v3420 - 0x1240)
  t225 = (extract<31:0>(v3441) + extract<31:0>(v3463))
  t226 = (v3465 & 0x3ffffff)
  t227 = (extract<31:0>(v3513) & extract<31:0>(v3463))
  t228 = (v3515 + extract<31:0>(v3492))
  t229 = (v6142 - v6149)
  t230 = (((v6065 == 1) ? 0x1 : 0x0) & 0x1)
  t231 = zext<?>(v6206)
  t232 = (extract<31:0>(v6166) & v6207)
  t233 = extract<63:56>(v6318)
  t234 = extract<55:48>(v6318)
  t235 = extract<47:40>(v6318)
  t236 = extract<39:32>(v6318)
  t237 = extract<31:24>(v6318)
  t238 = extract<23:16>(v6318)
  t239 = extract<15:8>(v6318)
  t240 = extract<63:56>((v3394 - v6370))
  t241 = extract<55:48>((v3394 - v6370))
  t242 = extract<47:40>((v3394 - v6370))
  t243 = extract<39:32>((v3394 - v6370))
  t244 = extract<31:24>((v3394 - v6370))
  t245 = extract<23:16>((v3394 - v6370))
  t246 = extract<15:8>((v3394 - v6370))
  t247 = extract<63:56>(v6646)
  t248 = extract<55:48>(v6646)
  t249 = extract<47:40>(v6646)
  t250 = extract<39:32>(v6646)
  t251 = extract<31:24>(v6646)
  t252 = extract<23:16>(v6646)
  t253 = extract<15:8>(v6646)
  t254 = extract<63:56>(v6642)
  t255 = extract<55:48>(v6642)
  t256 = extract<47:40>(v6642)
  t257 = extract<39:32>(v6642)
  t258 = extract<31:24>(v6642)
  t259 = extract<23:16>(v6642)
  t260 = extract<15:8>(v6642)
  t261 = extract<63:56>(v6782)
  t262 = extract<55:48>(v6782)
  t263 = extract<47:40>(v6782)
  t264 = extract<39:32>(v6782)
  t265 = extract<31:24>(v6782)
  t266 = extract<23:16>(v6782)
  t267 = extract<15:8>(v6782)
  t268 = extract<63:56>(v6881)
  t269 = extract<55:48>(v6881)
  t270 = extract<47:40>(v6881)
  t271 = extract<39:32>(v6881)
  t272 = extract<31:24>(v6881)
  t273 = extract<23:16>(v6881)
  t274 = extract<15:8>(v6881)
  t275 = extract<63:56>(v6980)
  t276 = extract<55:48>(v6980)
  t277 = extract<47:40>(v6980)
  t278 = extract<39:32>(v6980)
  t279 = extract<31:24>(v6980)
  t280 = extract<23:16>(v6980)
  t281 = extract<15:8>(v6980)
  t282 = extract<7:0>(v7159)
  t283 = (0x2 * extract<7:0>(v7159))
  t284 = (0x3 * extract<7:0>(v7159))
  t285 = (0x4 * extract<7:0>(v7159))
  t286 = (0x5 * extract<7:0>(v7159))
  t287 = (0x6 * extract<7:0>(v7159))
  t288 = (0x7 * extract<7:0>(v7159))
  t289 = (0x8 * extract<7:0>(v7159))
  t290 = (0x9 * extract<7:0>(v7159))
  t291 = (0xa * extract<7:0>(v7159))
  t292 = (0xb * extract<7:0>(v7159))
  t293 = (0xc * extract<7:0>(v7159))
  t294 = (0xd * extract<7:0>(v7159))
  t295 = (0xe * extract<7:0>(v7159))
  t296 = (0xf * extract<7:0>(v7159))
  t297 = (0x10 * extract<7:0>(v7159))
  t298 = (0x11 * extract<7:0>(v7159))
  t299 = (0x12 * extract<7:0>(v7159))
  t300 = (0x13 * extract<7:0>(v7159))
  t301 = (0x14 * extract<7:0>(v7159))
  t302 = (0x15 * extract<7:0>(v7159))
  t303 = (0x16 * extract<7:0>(v7159))
  t304 = (0x17 * extract<7:0>(v7159))
  t305 = (0x18 * extract<7:0>(v7159))
  t306 = (0x19 * extract<7:0>(v7159))
  t307 = (0x1a * extract<7:0>(v7159))
  t308 = (0x1b * extract<7:0>(v7159))
  t309 = (0x1c * extract<7:0>(v7159))
  t310 = (0x1d * extract<7:0>(v7159))
  t311 = (0x1e * extract<7:0>(v7159))
  t312 = (0x1f * extract<7:0>(v7159))
  t313 = (0x20 * extract<7:0>(v7159))
  t314 = (0x21 * extract<7:0>(v7159))
  t315 = (0x22 * extract<7:0>(v7159))
  t316 = (0x23 * extract<7:0>(v7159))
  t317 = (0x24 * extract<7:0>(v7159))
  t318 = (0x25 * extract<7:0>(v7159))
  t319 = (0x26 * extract<7:0>(v7159))
  t320 = (0x27 * extract<7:0>(v7159))
  t321 = (0x28 * extract<7:0>(v7159))
  t322 = (0x29 * extract<7:0>(v7159))
  t323 = (0x2a * extract<7:0>(v7159))
  t324 = (0x2b * extract<7:0>(v7159))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401c7d30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426c4f6c: mov rbp, rsp
    rbp = v2770;

    // 0x1426c4f76: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1426c4f85: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1426c4fb1: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1426c4fff: imul rdx, r14
    rdx = v2919;

    // 0x1426c5010: mov rax, r11
    rax = v2846;

    // 0x1426c5013: mov r8, r11
    r8 = v2846;

    // 0x1426c5016: xor r8, rdi
    r8 = v2939;

    // 0x1426c501d: mov rcx, r8
    rcx = v2952;

    // 0x1426c5024: mov rsi, r8
    rsi = v2952;

    // 0x1426c503b: mov r10, r11
    r10 = v2846;

    // 0x1426c503e: xor r10, r9
    r10 = v2988;

    // 0x1426c5045: mov rcx, r10
    rcx = v2999;

    // 0x1426c504c: mov r8, r10
    r8 = v2999;

    // 0x1426c506e: mov r10, r11
    r10 = v2846;

    // 0x1426c5071: xor r10, r9
    r10 = v3050;

    // 0x1426c5078: mov rcx, r10
    rcx = v3061;

    // 0x1426c507f: mov r11, r10
    r11 = v3061;

    // 0x1426c50b7: mov r10, rax
    r10 = v2941;

    // 0x1426c50be: xor r10, r9
    r10 = v3127;

    // 0x1426c50c5: mov rcx, r10
    rcx = v3149;

    // 0x1426c50cc: mov r11, r10
    r11 = v3149;

    // 0x1426c50ff: xor rax, r8
    rax = v3221;

    // 0x1426c5106: mov rcx, rax
    rcx = v3230;

    // 0x1426c510d: mov r10, rax
    r10 = v3230;

    // 0x1426c5130: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1426c5142: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1426c514b: mov rbx, rsi
    rbx = v3318;

    // 0x1426c5152: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1426c515a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426c5169: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1426c516d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1426c5183: add rsi, rbx
    rsi = v3350;

    // 0x1426c5194: imul r9, rax
    r9 = t1;

    // 0x1426c519f: add r8, r9
    r8 = t2;

    // 0x1426c51ab: lea esi, [r10 + rax]
    rsi = t3;

    // 0x1426c51b4: and esi, ecx
    rsi = t4;

    // 0x1426c51b6: mov rcx, r10
    rcx = v3316;

    // 0x1426c51c0: shr rcx, 0x1a
    rcx = t5;

    // 0x1426c51c8: setb bl
    rbx = t6;

    // 0x1426c51cb: add ecx, ebx
    rcx = t7;

    // 0x1426c51cd: mov rax, rcx
    rax = v3466;

    // 0x1426c51d0: shl rax, 0x1a
    rax = t8;

    // 0x1426c51d4: or rsi, rax
    rsi = t9;

    // 0x1426c51d7: mov rax, r10
    rax = v3316;

    // 0x1426c51da: shr rax, 0x34
    rax = t10;

    // 0x1426c51e7: sete r8b
    r8 = t11;

    // 0x1426c51eb: and r8d, ebx
    r8 = t12;

    // 0x1426c51ee: add r8d, eax
    r8 = t13;

    // 0x1426c51f1: shl r8, 0x34
    r8 = t14;

    // 0x1426c51ff: and rsi, rax
    rsi = t15;

    // 0x1426c520c: mov r10, r11
    r10 = v3356;

    // 0x1426c520f: xor r10, r9
    r10 = v3548;

    // 0x1426c5216: mov rcx, r10
    rcx = v3559;

    // 0x1426c521d: mov rax, r10
    rax = v3559;

    // 0x1426c5227: or rsi, r8
    rsi = t16;

    // 0x1426c523b: mov r9, r11
    r9 = v3356;

    // 0x1426c523e: xor r9, r8
    r9 = v3606;

    // 0x1426c5245: mov rcx, r9
    rcx = v3617;

    // 0x1426c524c: mov r10, r9
    r10 = v3617;

    // 0x1426c5260: mov rbx, r10
    rbx = v3653;

    // 0x1426c527a: mov r9, r11
    r9 = v3356;

    // 0x1426c527d: xor r9, rax
    r9 = v3675;

    // 0x1426c5284: mov rcx, r9
    rcx = v3686;

    // 0x1426c528b: mov r10, r9
    r10 = v3686;

    // 0x1426c52c5: mov r9, r11
    r9 = v3356;

    // 0x1426c52c8: xor r9, r8
    r9 = v3769;

    // 0x1426c52cf: mov rcx, r9
    rcx = v3780;

    // 0x1426c52d6: mov r10, r9
    r10 = v3780;

    // 0x1426c5309: sub rax, rsi
    rax = t17;

    // 0x1426c5318: sub rcx, rsi
    rcx = t18;

    // 0x1426c531b: add rsi, rax
    rsi = v3588;

    // 0x1426c531e: sub rcx, rax
    rcx = v3875;

    // 0x1426c5321: imul rcx, r14
    rcx = v3891;

    // 0x1426c5333: mov r14, r15
    r14 = v2805;

    // 0x1426c5357: mov r9, rcx
    r9 = v3903;

    // 0x1426c535a: mov r10, rcx
    r10 = v3903;

    // 0x1426c535d: xor r9, rsi
    r9 = v3953;

    // 0x1426c5364: mov rcx, r9
    rcx = v3966;

    // 0x1426c536b: mov rbx, r9
    rbx = v3966;

    // 0x1426c5393: mov rsi, r10
    rsi = v3957;

    // 0x1426c5396: xor rsi, rax
    rsi = v4016;

    // 0x1426c539d: mov rcx, rsi
    rcx = v4027;

    // 0x1426c53a4: mov r9, rsi
    r9 = v4027;

    // 0x1426c53b8: mov r15, rbx
    r15 = v4012;

    // 0x1426c53d2: mov r9, r10
    r9 = v3957;

    // 0x1426c53d5: mov rbx, r10
    rbx = v3957;

    // 0x1426c53dc: xor r9, rax
    r9 = v4085;

    // 0x1426c53e3: mov rcx, r9
    rcx = v4109;

    // 0x1426c53ea: mov r10, r9
    r10 = v4109;

    // 0x1426c5411: or rcx, rsi
    rcx = v4078;

    // 0x1426c5421: mov r9, rbx
    r9 = v4089;

    // 0x1426c5424: xor r9, rsi
    r9 = v4192;

    // 0x1426c542b: mov rcx, r9
    rcx = v4203;

    // 0x1426c5432: mov r10, r9
    r10 = v4203;

    // 0x1426c5465: imul rax, r8
    rax = v3997;

    // 0x1426c5493: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4323;

    // 0x1426c54b2: imul rcx, qword ptr [rbp - 0x60]
    rcx = v4381;

    // 0x1426c54be: mov r10, r11
    r10 = v3356;

    // 0x1426c557d: mov r15, rdx
    r15 = v4678;

    // 0x1426c5583: mov rax, rdx
    rax = v4678;

    // 0x1426c5594: mov r10, rdx
    r10 = v4723;

    // 0x1426c55a2: mov rsi, rcx
    rsi = v4736;

    // 0x1426c55b3: mov r11, rsi
    r11 = v4753;

    // 0x1426c55f9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3356;

    // 0x1426c568e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2941;

    // 0x1426c5692: mov r14, rcx
    r14 = v5133;

    // 0x1426c5698: mov r12, rcx
    r12 = v5133;

    // 0x1426c569b: mov r8, rcx
    r8 = v5133;

    // 0x1426c56ac: mov rbx, r15
    rbx = v5162;

    // 0x1426c56ba: add rbx, r11
    rbx = v5175;

    // 0x1426c56c4: mov rax, r9
    rax = v5187;

    // 0x1426c56cb: add rax, rbx
    rax = v5179;

    // 0x1426c56d8: mov r13, rax
    r13 = v5200;

    // 0x1426c56de: mov rcx, rax
    rcx = v5200;

    // 0x1426c56e1: mov rdx, rax
    rdx = v5200;

    // 0x1426c56e4: add rax, rsi
    rax = v5208;

    // 0x1426c56e7: add r13, r13
    r13 = v5212;

    // 0x1426c56ea: mov rdi, rax
    rdi = v5223;

    // 0x1426c56ed: sub rax, r13
    rax = v5223;

    // 0x1426c5706: mov rsi, r8
    rsi = v5146;

    // 0x1426c5740: mov r8, rcx
    r8 = v5330;

    // 0x1426c57a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3957;

    // 0x1426c57a4: xor rdx, rax
    rdx = v5520;

    // 0x1426c57ab: mov rcx, rdx
    rcx = v5531;

    // 0x1426c57b2: mov r11, rdx
    r11 = v5531;

    // 0x1426c57c7: mov r8, qword ptr [rbp - 0x58]
    r8 = v2805;

    // 0x1426c57ce: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2865;

    // 0x1426c57e2: mov r14, qword ptr [rbp - 0x38]
    r14 = v3318;

    // 0x1426c57e6: sub rax, r14
    rax = v5602;

    // 0x1426c57e9: imul rax, rsi
    rax = v5606;

    // 0x1426c57ed: sub r11, r14
    r11 = v5571;

    // 0x1426c57f0: mov rcx, r11
    rcx = v5618;

    // 0x1426c5803: mov r9, qword ptr [rbp - 0x10]
    r9 = v4264;

    // 0x1426c580e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3841;

    // 0x1426c5822: mov r10, qword ptr [rbp - 0x20]
    r10 = v3356;

    // 0x1426c5826: xor r10, rdx
    r10 = v5686;

    // 0x1426c582d: mov rcx, r10
    rcx = v5697;

    // 0x1426c5834: mov rbx, r10
    rbx = v5697;

    // 0x1426c584c: imul rsi, r9
    rsi = v5638;

    // 0x1426c5853: sub rbx, r14
    rbx = v5737;

    // 0x1426c585a: mov rax, rbx
    rax = v5756;

    // 0x1426c5871: lea rax, [r14 + rsi]
    rax = v5748;

    // 0x1426c5875: add rax, r9
    rax = v5799;

    // 0x1426c5882: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3316;

    // 0x1426c5889: mov r12, rbx
    r12 = v5811;

    // 0x1426c588c: xor r12, r14
    r12 = t19;

    // 0x1426c588f: imul r12, r14
    r12 = t20;

    // 0x1426c5893: mov rcx, r12
    rcx = v5822;

    // 0x1426c5896: shr rcx, 0x3c
    rcx = t21;

    // 0x1426c589a: mov r15, r12
    r15 = v5822;

    // 0x1426c589d: shr r15, 0x20
    r15 = t22;

    // 0x1426c58a1: shr r15, cl
    r15 = t23;

    // 0x1426c58b1: xor r15, r12
    r15 = t24;

    // 0x1426c58b4: imul r15, r14
    r15 = t25;

    // 0x1426c58c2: mov r12, rbx
    r12 = v5811;

    // 0x1426c58c5: xor r12, r14
    r12 = t26;

    // 0x1426c58c8: imul r12, r14
    r12 = t27;

    // 0x1426c58cc: mov rcx, r12
    rcx = v5883;

    // 0x1426c58cf: shr rcx, 0x3c
    rcx = t28;

    // 0x1426c58d3: mov rdx, r12
    rdx = v5883;

    // 0x1426c58d6: shr rdx, 0x20
    rdx = t29;

    // 0x1426c58da: shr rdx, cl
    rdx = t30;

    // 0x1426c58dd: xor rdx, r12
    rdx = t31;

    // 0x1426c58e0: imul rdx, r14
    rdx = t32;

    // 0x1426c58e4: xor r15, rdx
    r15 = t33;

    // 0x1426c58f1: mov r12, rbx
    r12 = v5811;

    // 0x1426c58f4: xor r12, r14
    r12 = t34;

    // 0x1426c58f7: imul r12, r14
    r12 = t35;

    // 0x1426c58fb: mov rcx, r12
    rcx = v5941;

    // 0x1426c58fe: shr rcx, 0x3c
    rcx = t36;

    // 0x1426c5902: mov r13, r12
    r13 = v5941;

    // 0x1426c5905: shr r13, 0x20
    r13 = t37;

    // 0x1426c5909: shr r13, cl
    r13 = t38;

    // 0x1426c5916: xor rcx, r15
    rcx = t39;

    // 0x1426c5919: xor r13, r12
    r13 = t40;

    // 0x1426c591c: imul r13, r14
    r13 = t41;

    // 0x1426c5920: xor r13, rdx
    r13 = t42;

    // 0x1426c592d: xor r14, r13
    r14 = t43;

    // 0x1426c5930: mov r15, qword ptr [rbp - 0x28]
    r15 = v5502;

    // 0x1426c5934: mov r10, qword ptr [rbp - 8]
    r10 = v5113;

    // 0x1426c593b: mov rax, qword ptr [rbp - 0x60]
    rax = v2833;

    // 0x1426c593f: imul r15, rax
    r15 = v6010;

    // 0x1426c594c: mov r8, rax
    r8 = v6018;

    // 0x1426c5957: imul rdi, rax
    rdi = v5853;

    // 0x1426c595b: or r14, rcx
    r14 = t44;

    // 0x1426c595e: sete r12b
    r12 = t45;

    // 0x1426c596c: mov rax, rbx
    rax = v5811;

    // 0x1426c596f: xor rax, r14
    rax = t46;

    // 0x1426c5972: imul rax, r14
    rax = t47;

    // 0x1426c5976: mov rcx, rax
    rcx = v6080;

    // 0x1426c5979: shr rcx, 0x3c
    rcx = t48;

    // 0x1426c597d: mov r13, rax
    r13 = v6080;

    // 0x1426c5980: shr r13, 0x20
    r13 = t49;

    // 0x1426c5984: shr r13, cl
    r13 = t50;

    // 0x1426c5987: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4352;

    // 0x1426c598e: mov r10, qword ptr [rbp - 0x88]
    r10 = v4389;

    // 0x1426c5999: and r12b, r8b
    r12 = t51;

    // 0x1426c599c: xor r13, rax
    r13 = t52;

    // 0x1426c599f: imul r13, r14
    r13 = t53;

    // 0x1426c59a3: xor r13, rdx
    r13 = t54;

    // 0x1426c59b6: sete r14b
    r14 = t55;

    // 0x1426c59c4: xor rbx, rax
    rbx = t56;

    // 0x1426c59c7: imul rbx, rax
    rbx = t57;

    // 0x1426c59cb: mov rcx, rbx
    rcx = v6177;

    // 0x1426c59ce: shr rcx, 0x3c
    rcx = t58;

    // 0x1426c59d2: mov r15, rbx
    r15 = v6177;

    // 0x1426c59d5: shr r15, 0x20
    r15 = t59;

    // 0x1426c59d9: shr r15, cl
    r15 = t60;

    // 0x1426c59dc: movzx ecx, r12b
    rcx = t61;

    // 0x1426c59e0: and r14d, ecx
    r14 = t62;

    // 0x1426c59e3: xor r15, rbx
    r15 = t63;

    // 0x1426c59e6: imul r15, rax
    r15 = t64;

    // 0x1426c59ea: xor r15, rdx
    r15 = t65;

    // 0x1426c59ed: sub r15, qword ptr [rbp - 0x38]
    r15 = v6229;

    // 0x1426c59f1: mov rax, r15
    rax = v6236;

    // 0x1426c59f4: sub rax, rsi
    rax = t66;

    // 0x1426c59f7: sub rax, r9
    rax = v6246;

    // 0x1426c59fa: sub rax, rdi
    rax = t67;

    // 0x1426c5a07: add rcx, rax
    rcx = t68;

    // 0x1426c5a0e: add rsi, r9
    rsi = v6280;

    // 0x1426c5a21: imul rcx, r14
    rcx = t69;

    // 0x1426c5a25: add rax, rcx
    rax = t70;

    // 0x1426c5a2c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3379;

    // 0x1426c5a33: add rcx, qword ptr [rbp - 0x30]
    rcx = v6337;

    // 0x1426c5a41: mov rax, qword ptr [rbp - 0xc0]
    rax = v3294;

    // 0x1426c5a48: imul rbx, rax
    rbx = t71;

    // 0x1426c5a59: imul r12, rax
    r12 = t72;

    // 0x1426c5a5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x1426c5a61: imul rcx, r8
    rcx = v6339;

    // 0x1426c5a65: add rbx, rcx
    rbx = t73;

    // 0x1426c5a68: sub r12, rcx
    r12 = t74;

    // 0x1426c5a6f: mov rax, qword ptr [rbp - 0x98]
    rax = v4678;

    // 0x1426c5a83: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5059;

    // 0x1426c5aad: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2941;

    // 0x1426c5ab1: mov rax, qword ptr [rbp - 8]
    rax = v5113;

    // 0x1426c5ab5: sub rax, rcx
    rax = v6454;

    // 0x1426c5ab8: imul rax, r8
    rax = v6456;

    // 0x1426c5ac0: add rax, rcx
    rax = v6464;

    // 0x1426c5aca: mov rax, qword ptr [rbp - 0x10]
    rax = v5648;

    // 0x1426c5ace: imul rsi, rax
    rsi = v6498;

    // 0x1426c5ad2: imul rdi, rax
    rdi = v6444;

    // 0x1426c5ad6: mov r13, qword ptr [rbp - 0x48]
    r13 = v5668;

    // 0x1426c5ada: or rax, r13
    rax = v6506;

    // 0x1426c5add: mov r11, qword ptr [rbp - 0x20]
    r11 = v6043;

    // 0x1426c5ae1: mov rdx, r11
    rdx = v6525;

    // 0x1426c5ae4: or rdx, r14
    rdx = t75;

    // 0x1426c5ae7: or rdx, rax
    rdx = t76;

    // 0x1426c5afb: imul rcx, r8
    rcx = v6545;

    // 0x1426c5b11: imul r9, rax
    r9 = v6570;

    // 0x1426c5b15: mov rcx, rax
    rcx = v6518;

    // 0x1426c5b18: imul rcx, r12
    rcx = v6382;

    // 0x1426c5b1c: add rbx, rcx
    rbx = t77;

    // 0x1426c5b1f: mov rax, qword ptr [rbp - 0x68]
    rax = t78;

    // 0x1426c5b23: sub rax, rcx
    rax = t79;

    // 0x1426c5b26: sub r12, rcx
    r12 = t80;

    // 0x1426c5b29: imul rax, r11
    rax = v6592;

    // 0x1426c5b2d: mov r8, r11
    r8 = v6525;

    // 0x1426c5b30: add rbx, rax
    rbx = t81;

    // 0x1426c5b33: sub r12, rax
    r12 = t82;

    // 0x1426c5b36: imul r12, r14
    r12 = t83;

    // 0x1426c5b3a: add r12, rbx
    r12 = t84;

    // 0x1426c5b3d: mov rcx, r12
    rcx = v6634;

    // 0x1426c5b40: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1426c5b47: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6318;

    // 0x1426c5b54: mov r11, qword ptr [rbp - 0x50]
    r11 = v2941;

    // 0x1426c5b5c: mov rcx, qword ptr [rbp - 8]
    rcx = v6464;

    // 0x1426c5b69: mov rax, rcx
    rax = v6694;

    // 0x1426c5b6c: sub rax, r11
    rax = v6702;

    // 0x1426c5b7b: sub rax, r10
    rax = v6712;

    // 0x1426c5b7e: sub rcx, r10
    rcx = v6694;

    // 0x1426c5b81: add rsi, r10
    rsi = v6720;

    // 0x1426c5b84: mov r10, r8
    r10 = v6612;

    // 0x1426c5b87: imul rax, r8
    rax = v6732;

    // 0x1426c5b91: imul rcx, r14
    rcx = t85;

    // 0x1426c5b95: add rsi, rcx
    rsi = t86;

    // 0x1426c5bc5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3337;

    // 0x1426c5bcc: mov rsi, r8
    rsi = v6822;

    // 0x1426c5bcf: imul rsi, rax
    rsi = t87;

    // 0x1426c5bd3: add rcx, rsi
    rcx = t88;

    // 0x1426c5be0: imul rsi, r8
    rsi = t89;

    // 0x1426c5be7: imul rax, r8
    rax = t90;

    // 0x1426c5beb: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x1426c5bef: imul rcx, r8
    rcx = v6830;

    // 0x1426c5bf3: add rsi, rcx
    rsi = t91;

    // 0x1426c5bf6: sub rax, rcx
    rax = t92;

    // 0x1426c5bf9: imul rdx, rax
    rdx = t93;

    // 0x1426c5bfd: add rdx, rsi
    rdx = t94;

    // 0x1426c5c08: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5756;

    // 0x1426c5c20: sub r15, rdi
    r15 = t95;

    // 0x1426c5c23: sub r15, rax
    r15 = v6924;

    // 0x1426c5c30: add rcx, r15
    rcx = t96;

    // 0x1426c5c37: add rdi, rax
    rdi = v6950;

    // 0x1426c5c47: imul rcx, r14
    rcx = t97;

    // 0x1426c5c4b: add rax, rcx
    rax = t98;

    // 0x1426c5c60: imul rax, r8
    rax = v6999;

    // 0x1426c5c64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6553;

    // 0x1426c5c78: imul rcx, r10
    rcx = v7017;

    // 0x1426c5c8c: imul rdx, r14
    rdx = t99;

    // 0x1426c5c9d: add rax, rdx
    rax = t100;

    // 0x1426c5caa: add rcx, rax
    rcx = t101;

    // 0x1426c5cad: add rcx, rbx
    rcx = t102;

    // 0x1426c5cb7: pop rbp
    rbp = v2057;

    // 0x14046b16e: mov rsp, r12
    rsp = v6644;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6642;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v6782;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v6881;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046b17e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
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
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x1403d3efa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401c7d41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401c7d52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426c4f6b: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426c4f7e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1426c4fa6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x220c77307dce5d60;

    // 0x1426c4fad: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x1426c4fc6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x72770ae7def4ab3e;

    // 0x1426c4fcd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2865;

    // 0x1426c4fdb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x72770ae7def4ab3d;

    // 0x1426c50ba: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2941;

    // 0x1426c512d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7965cac70a65f69;

    // 0x1426c5135: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t187;
    *(uint8_t*)0x7fff001fed76 = t188;
    *(uint8_t*)0x7fff001fed75 = t189;
    *(uint8_t*)0x7fff001fed74 = t190;
    *(uint8_t*)0x7fff001fed73 = t191;
    *(uint8_t*)0x7fff001fed72 = t192;
    *(uint8_t*)0x7fff001fed71 = t193;
    *(uint64_t*)0x7fff001fed70 = v3294;

    // 0x1426c514e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3318;

    // 0x1426c5162: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t194;
    *(uint8_t*)0x7fff001fed6e = t195;
    *(uint8_t*)0x7fff001fed6d = t196;
    *(uint8_t*)0x7fff001fed6c = t197;
    *(uint8_t*)0x7fff001fed6b = t198;
    *(uint8_t*)0x7fff001fed6a = t199;
    *(uint8_t*)0x7fff001fed69 = t200;
    *(uint64_t*)0x7fff001fed68 = v3337;

    // 0x1426c5186: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x6b;
    *(uint8_t*)0x7fff001fedc6 = 0x48;
    *(uint8_t*)0x7fff001fedc5 = 0xdf;
    *(uint8_t*)0x7fff001fedc4 = 0x62;
    *(uint8_t*)0x7fff001fedc3 = 0xd6;
    *(uint8_t*)0x7fff001fedc2 = 0xf7;
    *(uint8_t*)0x7fff001fedc1 = 0x31;
    *(uint64_t*)0x7fff001fedc0 = v3358;

    // 0x1426c5198: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t201;
    *(uint8_t*)0x7fff001fed7e = t202;
    *(uint8_t*)0x7fff001fed7d = t203;
    *(uint8_t*)0x7fff001fed7c = t204;
    *(uint8_t*)0x7fff001fed7b = t205;
    *(uint8_t*)0x7fff001fed7a = t206;
    *(uint8_t*)0x7fff001fed79 = t207;
    *(uint64_t*)0x7fff001fed78 = v3379;

    // 0x1426c51a2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t208;
    *(uint8_t*)0x7fff001fedce = t209;
    *(uint8_t*)0x7fff001fedcd = t210;
    *(uint8_t*)0x7fff001fedcc = t211;
    *(uint8_t*)0x7fff001fedcb = t212;
    *(uint8_t*)0x7fff001fedca = t213;
    *(uint8_t*)0x7fff001fedc9 = t214;
    *(uint64_t*)0x7fff001fedc8 = v3394;

    // 0x1426c51ab: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t215;

    // 0x1426c51b4: and esi, ecx
    *(bytes<0>*)<sym> = t216;

    // 0x1426c51b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t217;
    *(uint8_t*)0x7fff001fed8e = t218;
    *(uint8_t*)0x7fff001fed8d = t219;
    *(uint8_t*)0x7fff001fed8c = t220;
    *(uint8_t*)0x7fff001fed8b = t221;
    *(uint8_t*)0x7fff001fed8a = t222;
    *(uint8_t*)0x7fff001fed89 = t223;
    *(uint64_t*)0x7fff001fed88 = v3316;

    // 0x1426c51c6: cmp esi, eax
    *(bytes<0>*)<sym> = t224;

    // 0x1426c51cb: add ecx, ebx
    *(bytes<0>*)<sym> = t225;

    // 0x1426c51e1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t226;

    // 0x1426c51eb: and r8d, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x1426c51ee: add r8d, eax
    *(bytes<0>*)<sym> = t228;

    // 0x1426c529f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x32;
    *(uint8_t*)0x7fff001fed96 = 0xed;
    *(uint8_t*)0x7fff001fed95 = 0x14;
    *(uint8_t*)0x7fff001fed94 = 0x11;
    *(uint8_t*)0x7fff001fed93 = 0x16;
    *(uint8_t*)0x7fff001fed92 = 0x36;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3664;

    // 0x1426c52f4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x637b034e512955d;

    // 0x1426c5310: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3841;

    // 0x1426c5336: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x52;
    *(uint8_t*)0x7fff001feddc = 0xab;
    *(uint8_t*)0x7fff001feddb = 0xb5;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0x70;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1426c53d8: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3957;

    // 0x1426c53fe: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4074;

    // 0x1426c5450: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c545d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4264;

    // 0x1426c549b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v4352;

    // 0x1426c54b7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v4389;

    // 0x1426c54c1: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3356;

    // 0x1426c5501: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1426c550a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1839903;

    // 0x1426c5513: cmp ebx, 0x25dd613
    *(bytes<0>*)<sym> = 0x1839903;

    // 0x1426c551d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1426c552b: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1426c554e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffcdffa;

    // 0x1426c5571: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x3;
    *(uint8_t*)0x7fff001fed9e = 0xf9;
    *(uint8_t*)0x7fff001fed9d = 0xd9;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0xde;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v4678;

    // 0x1426c55e7: cmp r13, r11
    *(bytes<0>*)<sym> = 0xfffff3aab5400000;

    // 0x1426c55ed: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xfffff5f76c000000;

    // 0x1426c5601: cmp r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x12cecb3;

    // 0x1426c560c: cmp ebx, 0x35ab518
    *(bytes<0>*)<sym> = 0xfd2cecb3;

    // 0x1426c5618: cmp dword ptr [rbp - 0x28], 0x2d3134d
    *(bytes<0>*)<sym> = 0xfd2cecb3;

    // 0x1426c563f: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x1eeb7e0;

    // 0x1426c564c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1eeb7e0;

    // 0x1426c5669: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5059;

    // 0x1426c5685: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5113;

    // 0x1426c574a: cmp r11, rbx
    *(bytes<0>*)<sym> = v5175;

    // 0x1426c5751: cmp rcx, rbx
    *(bytes<0>*)<sym> = v5330;

    // 0x1426c5762: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c577b: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5346;

    // 0x1426c5792: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xe5;
    *(uint8_t*)0x7fff001fee0e = 0xed;
    *(uint8_t*)0x7fff001fee0d = 0x4c;
    *(uint8_t*)0x7fff001fee0c = 0xf;
    *(uint8_t*)0x7fff001fee0b = 0x95;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0x40;
    *(uint64_t*)0x7fff001fee08 = v5502;

    // 0x1426c57d4: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5584;

    // 0x1426c580a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5648;

    // 0x1426c5814: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5668;

    // 0x1426c5856: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xaf;
    *(uint8_t*)0x7fff001fedf6 = 0x3f;
    *(uint8_t*)0x7fff001fedf5 = 0x25;
    *(uint8_t*)0x7fff001fedf4 = 0x7f;
    *(uint8_t*)0x7fff001fedf3 = 0x9b;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0xcb;
    *(uint64_t*)0x7fff001fedf0 = v5756;

    // 0x1426c5953: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6043;

    // 0x1426c5995: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v6024;

    // 0x1426c59b3: cmp r13, rax
    *(bytes<0>*)<sym> = t229;

    // 0x1426c59dc: movzx ecx, r12b
    *(bytes<0>*)<sym> = t230;
    *(bytes<0>*)<sym> = t231;

    // 0x1426c59e0: and r14d, ecx
    *(bytes<0>*)<sym> = t232;

    // 0x1426c5a28: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t233;
    *(uint8_t*)0x7fff001fedfe = t234;
    *(uint8_t*)0x7fff001fedfd = t235;
    *(uint8_t*)0x7fff001fedfc = t236;
    *(uint8_t*)0x7fff001fedfb = t237;
    *(uint8_t*)0x7fff001fedfa = t238;
    *(uint8_t*)0x7fff001fedf9 = t239;
    *(uint64_t*)0x7fff001fedf8 = v6318;

    // 0x1426c5a6b: sub qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t240;
    *(uint8_t*)0x7fff001fedce = t241;
    *(uint8_t*)0x7fff001fedcd = t242;
    *(uint8_t*)0x7fff001fedcc = t243;
    *(uint8_t*)0x7fff001fedcb = t244;
    *(uint8_t*)0x7fff001fedca = t245;
    *(uint8_t*)0x7fff001fedc9 = t246;
    *(uint64_t*)0x7fff001fedc8 = t78;

    // 0x1426c5abc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x4f;
    *(uint8_t*)0x7fff001fee2e = 0x95;
    *(uint8_t*)0x7fff001fee2d = 0x74;
    *(uint8_t*)0x7fff001fee2c = 0xfd;
    *(uint8_t*)0x7fff001fee2b = 0xd5;
    *(uint8_t*)0x7fff001fee2a = 0xd3;
    *(uint8_t*)0x7fff001fee29 = 0xc4;
    *(uint64_t*)0x7fff001fee28 = v6464;

    // 0x1426c5ac3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x4f;
    *(uint8_t*)0x7fff001fee06 = 0x95;
    *(uint8_t*)0x7fff001fee05 = 0x74;
    *(uint8_t*)0x7fff001fee04 = 0xfd;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0xd3;
    *(uint8_t*)0x7fff001fee01 = 0xc4;
    *(uint64_t*)0x7fff001fee00 = v6479;

    // 0x1426c5aff: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x42;
    *(uint8_t*)0x7fff001fee26 = 0xec;
    *(uint8_t*)0x7fff001fee25 = 0xb0;
    *(uint8_t*)0x7fff001fee24 = 0xa9;
    *(uint8_t*)0x7fff001fee23 = 0xa0;
    *(uint8_t*)0x7fff001fee22 = 0xc3;
    *(uint8_t*)0x7fff001fee21 = 0xbf;
    *(uint64_t*)0x7fff001fee20 = v6553;

    // 0x1426c5b4b: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t247;
    *(uint8_t*)0x7fff001fee46 = t248;
    *(uint8_t*)0x7fff001fee45 = t249;
    *(uint8_t*)0x7fff001fee44 = t250;
    *(uint8_t*)0x7fff001fee43 = t251;
    *(uint8_t*)0x7fff001fee42 = t252;
    *(uint8_t*)0x7fff001fee41 = t253;
    *(uint64_t*)0x7fff001fee40 = v6646;

    // 0x1426c5b4f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v6642;

    // 0x1426c5b98: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
    *(uint64_t*)0x7fff001fef30 = v6782;

    // 0x1426c5c00: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
    *(uint64_t*)0x7fff001fefb0 = v6881;

    // 0x1426c5c4e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t275;
    *(uint8_t*)0x7fff001fefde = t276;
    *(uint8_t*)0x7fff001fefdd = t277;
    *(uint8_t*)0x7fff001fefdc = t278;
    *(uint8_t*)0x7fff001fefdb = t279;
    *(uint8_t*)0x7fff001fefda = t280;
    *(uint8_t*)0x7fff001fefd9 = t281;
    *(uint64_t*)0x7fff001fefd8 = v6980;

    // 0x14046b171: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x14046b176;

    // 0x14046b17e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14046b182;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t282;
    *(uint8_t*)0xe5ed4c0f957340ae = t282;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t283;
    *(uint8_t*)0xe5ed4c0f957340ae = t283;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t284;
    *(uint8_t*)0xe5ed4c0f957340ae = t284;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t285;
    *(uint8_t*)0xe5ed4c0f957340ae = t285;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t286;
    *(uint8_t*)0xe5ed4c0f957340ae = t286;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t287;
    *(uint8_t*)0xe5ed4c0f957340ae = t287;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t288;
    *(uint8_t*)0xe5ed4c0f957340ae = t288;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t289;
    *(uint8_t*)0xe5ed4c0f957340ae = t289;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t290;
    *(uint8_t*)0xe5ed4c0f957340ae = t290;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t291;
    *(uint8_t*)0xe5ed4c0f957340ae = t291;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t292;
    *(uint8_t*)0xe5ed4c0f957340ae = t292;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t293;
    *(uint8_t*)0xe5ed4c0f957340ae = t293;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t294;
    *(uint8_t*)0xe5ed4c0f957340ae = t294;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t295;
    *(uint8_t*)0xe5ed4c0f957340ae = t295;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t296;
    *(uint8_t*)0xe5ed4c0f957340ae = t296;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t297;
    *(uint8_t*)0xe5ed4c0f957340ae = t297;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t298;
    *(uint8_t*)0xe5ed4c0f957340ae = t298;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t299;
    *(uint8_t*)0xe5ed4c0f957340ae = t299;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t300;
    *(uint8_t*)0xe5ed4c0f957340ae = t300;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t301;
    *(uint8_t*)0xe5ed4c0f957340ae = t301;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t302;
    *(uint8_t*)0xe5ed4c0f957340ae = t302;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t303;
    *(uint8_t*)0xe5ed4c0f957340ae = t303;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t304;
    *(uint8_t*)0xe5ed4c0f957340ae = t304;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t305;
    *(uint8_t*)0xe5ed4c0f957340ae = t305;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t306;
    *(uint8_t*)0xe5ed4c0f957340ae = t306;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t307;
    *(uint8_t*)0xe5ed4c0f957340ae = t307;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t308;
    *(uint8_t*)0xe5ed4c0f957340ae = t308;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t309;
    *(uint8_t*)0xe5ed4c0f957340ae = t309;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t310;
    *(uint8_t*)0xe5ed4c0f957340ae = t310;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t311;
    *(uint8_t*)0xe5ed4c0f957340ae = t311;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t312;
    *(uint8_t*)0xe5ed4c0f957340ae = t312;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t313;
    *(uint8_t*)0xe5ed4c0f957340ae = t313;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t314;
    *(uint8_t*)0xe5ed4c0f957340ae = t314;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t315;
    *(uint8_t*)0xe5ed4c0f957340ae = t315;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t316;
    *(uint8_t*)0xe5ed4c0f957340ae = t316;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t317;
    *(uint8_t*)0xe5ed4c0f957340ae = t317;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t318;
    *(uint8_t*)0xe5ed4c0f957340ae = t318;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t319;
    *(uint8_t*)0xe5ed4c0f957340ae = t319;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t320;
    *(uint8_t*)0xe5ed4c0f957340ae = t320;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t321;
    *(uint8_t*)0xe5ed4c0f957340ae = t321;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t322;
    *(uint8_t*)0xe5ed4c0f957340ae = t322;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t323;
    *(uint8_t*)0xe5ed4c0f957340ae = t323;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t324;
    *(uint8_t*)0xe5ed4c0f957340ae = t324;
```
