# Devirtualized pseudocode — chain bdll_18040c6ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c6ec` |
| seed | `0xd033bcb41df76838` |
| insns_emulated | `4000` |
| expected_insns | `1075` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6c1b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1055 |
| raw mem_writes | 6888 |
| stmts after lifting | 7943 |
| constant-only writes before fold | 7110 |
| constant-only writes after fold  | 7110 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6475 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6c1d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2792)
    t2 = (v2810 ^ v2808)
    t3 = (v2814 * v2808)
    t4 = (v2855 >> 0x1c)
    t5 = (v2870 >> 0x20)
    t6 = zext<?>(v2879)
    t7 = (v2872 >> (zext<64>(extract<7:0>(v2859)) & 0x3f))
    t8 = (v2882 ^ v2821)
    t9 = (v2907 ^ v2905)
   t10 = (v2909 * v2905)
   t11 = (v2920 >> 0x1c)
   t12 = (v2898 * v2808)
   t13 = (v2937 >> 0x20)
   t14 = zext<?>(v2946)
   t15 = (v2939 >> (zext<64>(extract<7:0>(v2926)) & 0x3f))
   t16 = (v2949 ^ v2916)
   t17 = (v2956 * v2905)
   t18 = (v2933 ^ v2963)
   t19 = (v2812 ^ v2978)
   t20 = (v2993 * v2978)
   t21 = (v3004 >> 0x1c)
   t22 = (v2976 ^ v2967)
   t23 = (v3026 >> 0x20)
   t24 = zext<?>(v3035)
   t25 = (v3028 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
   t26 = (v2896 - v2866)
   t27 = (v3038 ^ v3000)
   t28 = (v3064 * v2978)
   t29 = (v3081 ^ v2974)
   t30 = (v3105 ^ v3085)
   t31 = (v3107 | v3019)
   t32 = concat(0x0, ((v3126 == 1) ? 0x1 : 0x0))
   t33 = (v2980 ^ v3130)
   t34 = (v3132 * v3130)
   t35 = (v3143 >> 0x1c)
   t36 = (v3154 >> 0x20)
   t37 = zext<?>(v3163)
   t38 = (v3156 >> (zext<64>(extract<7:0>(v3147)) & 0x3f))
   t39 = (v3166 ^ v3139)
   t40 = (v3173 * v3130)
   t41 = (v3180 ^ v3092)
   t42 = (v3073 + v3045)
   t43 = concat(0x0, ((v3199 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3207)
   t45 = (v3201 * v3208)
   t46 = concat(extract<63:8>(v3092), 0x1)
   t47 = (v3320 - v2866)
   t48 = (v3073 + v3333)
   t49 = (v3352 - v3226)
   t50 = (v2889 + v2866)
   t51 = (v3368 + v3226)
   t52 = (v3376 + v3473)
   t53 = (v3955 * v3990)
   t54 = (v3982 + v3992)
   t55 = concat(extract<63:8>(v3477), 0x5c)
   t56 = zext<?>(v4084)
   t57 = zext<?>(v4137)
   t58 = zext<?>(v4234)
   t59 = zext<?>(v4326)
   t60 = (v4407 + v4399)
   t61 = (v4431 | v3990)
   t62 = (v4433 * v4409)
   t63 = (v4399 + v3333)
   t64 = (v4444 - v4440)
   t65 = (v4390 + v2866)
   t66 = (v4464 + v4440)
   t67 = (v4472 + v4460)
   t68 = (v5082 ^ v5080)
   t69 = (v5084 * v5080)
   t70 = (v5095 >> 0x1c)
   t71 = (v5126 >> 0x20)
   t72 = zext<?>(v5135)
   t73 = (v5128 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
   t74 = (v5138 ^ v5091)
   t75 = (v5145 * v5080)
   t76 = (v5152 ^ v2974)
   t77 = (v5286 + v5260)
   t78 = (v6788 - v6780)
   t79 = (v6798 + v6790)
   t80 = (v7014 >> 0x27)
   t81 = (v7023 - v7016)
   t82 = (v7270 & v7012)
   t83 = (v7355 - v7348)
   t84 = (v7388 * v7012)
   t85 = (v7485 - v7477)
   t86 = (v7495 + v7487)
   t87 = (v8171 << 0x27)
   t88 = (v8191 | v8004)
   t89 = extract<63:56>(v2059)
   t90 = extract<55:48>(v2059)
   t91 = extract<47:40>(v2059)
   t92 = extract<39:32>(v2059)
   t93 = extract<31:24>(v2059)
   t94 = extract<23:16>(v2059)
   t95 = extract<15:8>(v2059)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2048)
  t111 = extract<55:48>(v2048)
  t112 = extract<47:40>(v2048)
  t113 = extract<39:32>(v2048)
  t114 = extract<31:24>(v2048)
  t115 = extract<23:16>(v2048)
  t116 = extract<15:8>(v2048)
  t117 = extract<63:56>(v2049)
  t118 = extract<55:48>(v2049)
  t119 = extract<47:40>(v2049)
  t120 = extract<39:32>(v2049)
  t121 = extract<31:24>(v2049)
  t122 = extract<23:16>(v2049)
  t123 = extract<15:8>(v2049)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2054)
  t132 = extract<55:48>(v2054)
  t133 = extract<47:40>(v2054)
  t134 = extract<39:32>(v2054)
  t135 = extract<31:24>(v2054)
  t136 = extract<23:16>(v2054)
  t137 = extract<15:8>(v2054)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2247)
  t146 = extract<55:48>(v2247)
  t147 = extract<47:40>(v2247)
  t148 = extract<39:32>(v2247)
  t149 = extract<31:24>(v2247)
  t150 = extract<23:16>(v2247)
  t151 = extract<15:8>(v2247)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2053)
  t160 = extract<55:48>(v2053)
  t161 = extract<47:40>(v2053)
  t162 = extract<39:32>(v2053)
  t163 = extract<31:24>(v2053)
  t164 = extract<23:16>(v2053)
  t165 = extract<15:8>(v2053)
  t166 = extract<63:56>(v2057)
  t167 = extract<55:48>(v2057)
  t168 = extract<47:40>(v2057)
  t169 = extract<39:32>(v2057)
  t170 = extract<31:24>(v2057)
  t171 = extract<23:16>(v2057)
  t172 = extract<15:8>(v2057)
  t173 = zext<?>(v2082)
  t174 = extract<31:0>(v2859)
  t175 = extract<31:0>(v2926)
  t176 = extract<63:56>(v2812)
  t177 = extract<55:48>(v2812)
  t178 = extract<47:40>(v2812)
  t179 = extract<39:32>(v2812)
  t180 = extract<31:24>(v2792)
  t181 = extract<23:16>(v2792)
  t182 = extract<15:8>(v2792)
  t183 = extract<31:0>(v3012)
  t184 = extract<63:56>(v3045)
  t185 = extract<55:48>(v3045)
  t186 = extract<47:40>(v3045)
  t187 = extract<39:32>(v3045)
  t188 = extract<31:24>(v3045)
  t189 = extract<23:16>(v3045)
  t190 = extract<15:8>(v3045)
  t191 = extract<63:56>(v2974)
  t192 = extract<55:48>(v2974)
  t193 = extract<47:40>(v2974)
  t194 = extract<39:32>(v2974)
  t195 = extract<31:24>(v2974)
  t196 = extract<23:16>(v2974)
  t197 = extract<15:8>(v2974)
  t198 = extract<31:0>(v3147)
  t199 = (v3184 - v3191)
  t200 = (extract<31:0>(v3205) & extract<31:0>(v3128))
  t201 = extract<63:56>(v3208)
  t202 = extract<55:48>(v3208)
  t203 = extract<47:40>(v3208)
  t204 = extract<39:32>(v3208)
  t205 = extract<31:24>(v3207)
  t206 = extract<23:16>(v3207)
  t207 = extract<15:8>(v3207)
  t208 = extract<63:56>(v2866)
  t209 = extract<55:48>(v2866)
  t210 = extract<47:40>(v2866)
  t211 = extract<39:32>(v2866)
  t212 = extract<31:24>(v2866)
  t213 = extract<23:16>(v2866)
  t214 = extract<15:8>(v2866)
  t215 = extract<63:56>(v3333)
  t216 = extract<55:48>(v3333)
  t217 = extract<47:40>(v3333)
  t218 = extract<39:32>(v3333)
  t219 = extract<31:24>(v3333)
  t220 = extract<23:16>(v3333)
  t221 = extract<15:8>(v3333)
  t222 = extract<63:56>(v3842)
  t223 = extract<55:48>(v3842)
  t224 = extract<47:40>(v3842)
  t225 = extract<39:32>(v3842)
  t226 = extract<31:24>(v3842)
  t227 = extract<23:16>(v3842)
  t228 = extract<15:8>(v3842)
  t229 = extract<63:56>(v3855)
  t230 = extract<55:48>(v3855)
  t231 = extract<47:40>(v3855)
  t232 = extract<39:32>(v3855)
  t233 = extract<31:24>(v3855)
  t234 = extract<23:16>(v3855)
  t235 = extract<15:8>(v3855)
  t236 = extract<63:56>(v3868)
  t237 = extract<55:48>(v3868)
  t238 = extract<47:40>(v3868)
  t239 = extract<39:32>(v3868)
  t240 = extract<31:24>(v3868)
  t241 = extract<23:16>(v3868)
  t242 = extract<15:8>(v3868)
  t243 = extract<63:56>(v3896)
  t244 = extract<55:48>(v3896)
  t245 = extract<47:40>(v3896)
  t246 = extract<39:32>(v3896)
  t247 = extract<31:24>(v3896)
  t248 = extract<23:16>(v3896)
  t249 = extract<15:8>(v3896)
  t250 = extract<63:56>(v3909)
  t251 = extract<55:48>(v3909)
  t252 = extract<47:40>(v3909)
  t253 = extract<39:32>(v3909)
  t254 = extract<31:24>(v3909)
  t255 = extract<23:16>(v3909)
  t256 = extract<15:8>(v3909)
  t257 = extract<31:0>(v4082)
  t258 = extract<63:56>(v4480)
  t259 = extract<55:48>(v4480)
  t260 = extract<47:40>(v4480)
  t261 = extract<39:32>(v4480)
  t262 = extract<31:24>(v4480)
  t263 = extract<23:16>(v4480)
  t264 = extract<15:8>(v4480)
  t265 = extract<31:0>(v5101)
  t266 = extract<63:56>(v5156)
  t267 = extract<55:48>(v5156)
  t268 = extract<47:40>(v5156)
  t269 = extract<39:32>(v5156)
  t270 = extract<31:24>(v5156)
  t271 = extract<23:16>(v5156)
  t272 = extract<15:8>(v5156)
  t273 = extract<63:56>(v7083)
  t274 = extract<55:48>(v7083)
  t275 = extract<47:40>(v7083)
  t276 = extract<39:32>(v7083)
  t277 = extract<31:24>(v7083)
  t278 = extract<23:16>(v7083)
  t279 = extract<15:8>(v7083)
  t280 = extract<63:56>(v7369)
  t281 = extract<55:48>(v7369)
  t282 = extract<47:40>(v7369)
  t283 = extract<39:32>(v7369)
  t284 = extract<31:24>(v7369)
  t285 = extract<23:16>(v7369)
  t286 = extract<15:8>(v7369)
  t287 = extract<63:56>(v7409)
  t288 = extract<55:48>(v7409)
  t289 = extract<47:40>(v7409)
  t290 = extract<39:32>(v7409)
  t291 = extract<31:24>(v7409)
  t292 = extract<23:16>(v7409)
  t293 = extract<15:8>(v7409)
  t294 = extract<63:56>(v7998)
  t295 = extract<55:48>(v7998)
  t296 = extract<47:40>(v7998)
  t297 = extract<39:32>(v7998)
  t298 = extract<31:24>(v7998)
  t299 = extract<23:16>(v7998)
  t300 = extract<15:8>(v7998)
  t301 = extract<63:56>(v8002)
  t302 = extract<55:48>(v8002)
  t303 = extract<47:40>(v8002)
  t304 = extract<39:32>(v8002)
  t305 = extract<31:24>(v8002)
  t306 = extract<23:16>(v8002)
  t307 = extract<15:8>(v8002)
  t308 = extract<63:56>(v8018)
  t309 = extract<55:48>(v8018)
  t310 = extract<47:40>(v8018)
  t311 = extract<39:32>(v8018)
  t312 = extract<31:24>(v8018)
  t313 = extract<23:16>(v8018)
  t314 = extract<15:8>(v8018)
  t315 = extract<63:56>(v7976)
  t316 = extract<55:48>(v7976)
  t317 = extract<47:40>(v7976)
  t318 = extract<39:32>(v7976)
  t319 = extract<31:24>(v7976)
  t320 = extract<23:16>(v7976)
  t321 = extract<15:8>(v7976)
  t322 = extract<63:56>(v8032)
  t323 = extract<55:48>(v8032)
  t324 = extract<47:40>(v8032)
  t325 = extract<39:32>(v8032)
  t326 = extract<31:24>(v8032)
  t327 = extract<23:16>(v8032)
  t328 = extract<15:8>(v8032)
  t329 = extract<63:56>(v8010)
  t330 = extract<55:48>(v8010)
  t331 = extract<47:40>(v8010)
  t332 = extract<39:32>(v8010)
  t333 = extract<31:24>(v8010)
  t334 = extract<23:16>(v8010)
  t335 = extract<15:8>(v8010)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18010f685: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a65b69: mov rbp, rsp
    rbp = v2770;

    // 0x180a65b73: movzx eax, byte ptr [r12 + 8]
    rax = t1;

    // 0x180a65b79: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180a65b92: mov rsi, rax
    rsi = v2793;

    // 0x180a65b95: mov r10, rax
    r10 = v2793;

    // 0x180a65b98: xor rsi, rdi
    rsi = t2;

    // 0x180a65b9b: imul rsi, rdi
    rsi = t3;

    // 0x180a65ba2: mov r9, rdx
    r9 = v2795;

    // 0x180a65bb1: mov rdx, rsi
    rdx = v2821;

    // 0x180a65bb7: shr rdx, cl
    rdx = t4;

    // 0x180a65bba: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180a65bcc: mov rax, rsi
    rax = v2821;

    // 0x180a65bcf: shr rax, 0x20
    rax = t5;

    // 0x180a65bd3: mov ecx, edx
    rcx = t6;

    // 0x180a65bd5: shr rax, cl
    rax = t7;

    // 0x180a65be2: xor rax, rsi
    rax = t8;

    // 0x180a65bef: mov r8, r10
    r8 = v2812;

    // 0x180a65bf2: xor r8, rsi
    r8 = t9;

    // 0x180a65bf5: imul r8, rsi
    r8 = t10;

    // 0x180a65bf9: mov rdx, r8
    rdx = v2916;

    // 0x180a65c02: shr rdx, cl
    rdx = t11;

    // 0x180a65c05: imul rax, rdi
    rax = t12;

    // 0x180a65c09: mov rdi, r8
    rdi = v2916;

    // 0x180a65c0c: shr rdi, 0x20
    rdi = t13;

    // 0x180a65c10: mov ecx, edx
    rcx = t14;

    // 0x180a65c12: shr rdi, cl
    rdi = t15;

    // 0x180a65c15: xor rdi, r8
    rdi = t16;

    // 0x180a65c18: imul rdi, rsi
    rdi = t17;

    // 0x180a65c1c: xor rax, rdi
    rax = t18;

    // 0x180a65c1f: mov rsi, rdi
    rsi = v2963;

    // 0x180a65c36: mov r8, r10
    r8 = v2812;

    // 0x180a65c3d: xor r10, rbx
    r10 = t19;

    // 0x180a65c40: imul r10, rbx
    r10 = t20;

    // 0x180a65c44: mov rdx, r10
    rdx = v3000;

    // 0x180a65c4e: shr rdx, cl
    rdx = t21;

    // 0x180a65c51: xor rdi, rax
    rdi = t22;

    // 0x180a65c54: mov rax, r10
    rax = v3000;

    // 0x180a65c57: shr rax, 0x20
    rax = t23;

    // 0x180a65c5b: mov ecx, edx
    rcx = t24;

    // 0x180a65c5d: shr rax, cl
    rax = t25;

    // 0x180a65c60: sub r15, r13
    r15 = t26;

    // 0x180a65c6a: xor rax, r10
    rax = t27;

    // 0x180a65c7a: imul rax, rbx
    rax = t28;

    // 0x180a65c7e: xor rax, rsi
    rax = t29;

    // 0x180a65c81: mov r14, rsi
    r14 = v2974;

    // 0x180a65c92: xor rcx, rax
    rcx = t30;

    // 0x180a65c97: or rcx, rdi
    rcx = t31;

    // 0x180a65c9a: sete sil
    rsi = t32;

    // 0x180a65ca8: xor r8, rax
    r8 = t33;

    // 0x180a65cab: imul r8, rax
    r8 = t34;

    // 0x180a65caf: mov rdx, r8
    rdx = v3139;

    // 0x180a65cb5: shr rdx, cl
    rdx = t35;

    // 0x180a65cb8: mov r10, r8
    r10 = v3139;

    // 0x180a65cbb: shr r10, 0x20
    r10 = t36;

    // 0x180a65cbf: mov ecx, edx
    rcx = t37;

    // 0x180a65cc1: shr r10, cl
    r10 = t38;

    // 0x180a65cc4: xor r10, r8
    r10 = t39;

    // 0x180a65cc7: imul r10, rax
    r10 = t40;

    // 0x180a65ccb: xor r10, r14
    r10 = t41;

    // 0x180a65cdb: lea rax, [r11 + r15]
    rax = t42;

    // 0x180a65ce4: sete cl
    rcx = t43;

    // 0x180a65ce7: and ecx, esi
    rcx = t44;

    // 0x180a65ced: imul rax, rcx
    rax = t45;

    // 0x180a65cfb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2795;

    // 0x180a65d18: mov rdi, rdx
    rdi = v3263;

    // 0x180a65d44: setb r14b
    r14 = t46;

    // 0x180a65d53: sub rdx, r13
    rdx = t47;

    // 0x180a65d5d: add r11, rdx
    r11 = t48;

    // 0x180a65d60: sub r11, rax
    r11 = t49;

    // 0x180a65d63: add r12, r13
    r12 = t50;

    // 0x180a65d66: add r12, rax
    r12 = t51;

    // 0x180a65d6f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x180a65d76: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2411;

    // 0x180a65d87: mov rsi, rcx
    rsi = v3403;

    // 0x180a65d8a: mov r10, rcx
    r10 = v3403;

    // 0x180a65d8d: xor rsi, r8
    rsi = v3405;

    // 0x180a65d94: mov rdx, rsi
    rdx = v3418;

    // 0x180a65d9c: or r14b, dil
    r14 = t46;

    // 0x180a65d9f: mov rdi, r9
    rdi = v3401;

    // 0x180a65da2: mov r9, rsi
    r9 = v3418;

    // 0x180a65db9: imul r11, rcx
    r11 = v3360;

    // 0x180a65dbd: add r12, r11
    r12 = t52;

    // 0x180a65dcd: mov r11, r10
    r11 = v3409;

    // 0x180a65dd0: xor r10, rsi
    r10 = v3492;

    // 0x180a65dd7: mov rdx, r10
    rdx = v3503;

    // 0x180a65de6: mov rax, r10
    rax = v3503;

    // 0x180a65e06: mov r10, r11
    r10 = v3494;

    // 0x180a65e09: mov r8, r11
    r8 = v3494;

    // 0x180a65e13: xor r10, rsi
    r10 = v3560;

    // 0x180a65e1a: mov rdx, r10
    rdx = v3584;

    // 0x180a65e34: mov rax, r10
    rax = v3584;

    // 0x180a65e70: mov r10, r8
    r10 = v3564;

    // 0x180a65e73: xor r10, rsi
    r10 = v3684;

    // 0x180a65e7a: mov rdx, r10
    rdx = v3695;

    // 0x180a65e83: mov r11, r10
    r11 = v3695;

    // 0x180a65ec2: add rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180a65ed8: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180a65eed: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180a65ef8: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180a65f03: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180a65f1f: mov r10, qword ptr [rdi + 0xc0]
    r10 = v2398;

    // 0x180a65f26: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x180a65f34: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x180a65f95: mov r13, qword ptr [rbp - 0x30]
    r13 = v3208;

    // 0x180a65f99: imul rdx, r13
    rdx = t53;

    // 0x180a65f9d: add r9, rdx
    r9 = t54;

    // 0x180a65fb5: sub rax, r9
    rax = v4029;

    // 0x180a65fc8: mov r8, rcx
    r8 = v4055;

    // 0x180a65fd5: mov rdx, r11
    rdx = v3924;

    // 0x180a65fd8: xor rdx, rdi
    rdx = v4065;

    // 0x180a65fdf: mov rsi, rdx
    rsi = v4076;

    // 0x180a65fe2: mov r12b, byte ptr [rbp - 0x20]
    r12 = t55;

    // 0x180a65fe6: mov ecx, r12d
    rcx = t56;

    // 0x180a65fec: add r8, r9
    r8 = v4063;

    // 0x180a65fef: mov r9, rdx
    r9 = v4076;

    // 0x180a66005: mov r10, r11
    r10 = v3924;

    // 0x180a66008: xor r10, rsi
    r10 = v4120;

    // 0x180a6600f: mov r15, r10
    r15 = v4131;

    // 0x180a66012: mov ecx, r12d
    rcx = t57;

    // 0x180a6601d: add r8, r14
    r8 = v4094;

    // 0x180a66024: mov r14, r10
    r14 = v4131;

    // 0x180a66031: xor r9, rdx
    r9 = v4076;

    // 0x180a66049: mov r10, r11
    r10 = v3924;

    // 0x180a6604c: xor r10, rax
    r10 = v4206;

    // 0x180a66053: mov rdx, r10
    rdx = v4228;

    // 0x180a66056: mov ecx, r12d
    rcx = t58;

    // 0x180a66063: mov rsi, r10
    rsi = v4228;

    // 0x180a6607c: xor rsi, r10
    rsi = v4228;

    // 0x180a6609d: mov r10, r11
    r10 = v3924;

    // 0x180a660a0: xor r10, rsi
    r10 = v4309;

    // 0x180a660a7: mov rdx, r10
    rdx = v4320;

    // 0x180a660aa: mov ecx, r12d
    rcx = t59;

    // 0x180a660b3: mov r14, r10
    r14 = v4320;

    // 0x180a660bf: xor r14, r10
    r14 = v4320;

    // 0x180a660f0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3045;

    // 0x180a660f7: add rdi, rdx
    rdi = t60;

    // 0x180a66103: or rsi, r13
    rsi = t61;

    // 0x180a66106: imul rsi, rdi
    rsi = t62;

    // 0x180a6610a: add rdx, qword ptr [rbp - 0x98]
    rdx = t63;

    // 0x180a66111: sub rdx, rsi
    rdx = t64;

    // 0x180a66114: imul rdx, qword ptr [rbp - 0x88]
    rdx = v4452;

    // 0x180a6611c: add r8, qword ptr [rbp - 0xa0]
    r8 = t65;

    // 0x180a66123: add r8, rsi
    r8 = t66;

    // 0x180a66126: add r8, rdx
    r8 = t67;

    // 0x180a66137: mov r13, rbx
    r13 = v3232;

    // 0x180a6613d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3894;

    // 0x180a66144: mov rcx, r14
    rcx = v4510;

    // 0x180a66168: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3494;

    // 0x180a6616f: mov r10, rdx
    r10 = v4544;

    // 0x180a66172: xor r10, r11
    r10 = v4542;

    // 0x180a6617f: mov rsi, r10
    rsi = v4555;

    // 0x180a66194: mov rdi, r10
    rdi = v4555;

    // 0x180a661b7: mov rsi, rdx
    rsi = v4544;

    // 0x180a661ba: mov rax, rdx
    rax = v4544;

    // 0x180a661bd: xor rsi, r15
    rsi = v4630;

    // 0x180a661c4: mov rdx, rsi
    rdx = v4643;

    // 0x180a661d9: xor rdi, r10
    rdi = v4555;

    // 0x180a661dc: mov r10, rsi
    r10 = v4643;

    // 0x180a661ec: mov r11, rdi
    r11 = v4693;

    // 0x180a66200: mov rdi, rax
    rdi = v4634;

    // 0x180a66203: xor rdi, rdx
    rdi = v4710;

    // 0x180a6620a: mov rsi, rdi
    rsi = v4721;

    // 0x180a66218: mov r14, rdi
    r14 = v4721;

    // 0x180a66231: mov rsi, rcx
    rsi = v4767;

    // 0x180a6628e: mov r14, rax
    r14 = v4634;

    // 0x180a66291: xor r14, rdi
    r14 = v4898;

    // 0x180a66298: mov rsi, r14
    rsi = v4909;

    // 0x180a662a0: mov r15, r14
    r15 = v4909;

    // 0x180a662ac: xor r15, r14
    r15 = v4909;

    // 0x180a662d0: mov r9, rsi
    r9 = v4987;

    // 0x180a662dd: mov r14, rax
    r14 = v4634;

    // 0x180a662e0: xor r14, rdi
    r14 = v4991;

    // 0x180a662e7: mov rsi, r14
    rsi = v5002;

    // 0x180a662f7: mov rdx, r14
    rdx = v5002;

    // 0x180a66307: add r12, r8
    r12 = v4874;

    // 0x180a6630a: mov rax, r12
    rax = v5057;

    // 0x180a66314: mov rdi, rdx
    rdi = v5074;

    // 0x180a66321: mov r14, qword ptr [rbp - 0x38]
    r14 = v2812;

    // 0x180a66325: xor r14, rdx
    r14 = t68;

    // 0x180a66328: imul r14, rdx
    r14 = t69;

    // 0x180a6632c: mov rsi, r14
    rsi = v5091;

    // 0x180a66336: shr rsi, cl
    rsi = t70;

    // 0x180a66347: mov r15, r14
    r15 = v5091;

    // 0x180a6634a: shr r15, 0x20
    r15 = t71;

    // 0x180a6634e: mov ecx, esi
    rcx = t72;

    // 0x180a66350: shr r15, cl
    r15 = t73;

    // 0x180a66353: xor r15, r14
    r15 = t74;

    // 0x180a66356: imul r15, rdx
    r15 = t75;

    // 0x180a6635a: xor r15, qword ptr [rbp - 0x40]
    r15 = t76;

    // 0x180a6637a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3295;

    // 0x180a6638f: sub r13, rcx
    r13 = v5210;

    // 0x180a66396: add r13, rcx
    r13 = v5184;

    // 0x180a663a3: mov r11, qword ptr [rbp - 0x70]
    r11 = v3924;

    // 0x180a663a7: mov r14, r11
    r14 = v5234;

    // 0x180a663aa: xor r14, rdi
    r14 = v5232;

    // 0x180a663b1: mov rsi, r14
    rsi = v5245;

    // 0x180a663ba: sub r15, r13
    r15 = v5156;

    // 0x180a663bd: mov rdx, r14
    rdx = v5245;

    // 0x180a663d3: add rcx, r15
    rcx = t77;

    // 0x180a663d6: mov r9, rcx
    r9 = v5288;

    // 0x180a663e6: mov r15, r11
    r15 = v5234;

    // 0x180a663e9: xor r15, r14
    r15 = v5305;

    // 0x180a663f0: mov rsi, r15
    rsi = v5316;

    // 0x180a663fd: mov r12, r15
    r12 = v5316;

    // 0x180a6641d: mov r14, r11
    r14 = v5234;

    // 0x180a66420: xor r14, rdi
    r14 = v5371;

    // 0x180a66427: mov rsi, r14
    rsi = v5382;

    // 0x180a6643d: mov rdx, r14
    rdx = v5382;

    // 0x180a66446: shr rdx, cl
    rdx = v5408;

    // 0x180a66465: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3208;

    // 0x180a66474: mov r14, r9
    r14 = v5475;

    // 0x180a66484: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4151;

    // 0x180a664a0: mov rbx, r11
    rbx = v5234;

    // 0x180a664a3: xor rbx, rdi
    rbx = v5507;

    // 0x180a664aa: mov rsi, rbx
    rsi = v5518;

    // 0x180a664bd: mov r9, qword ptr [rbp - 0x78]
    r9 = v4480;

    // 0x180a664c9: mov r9, rbx
    r9 = v5518;

    // 0x180a664d5: xor r9, rbx
    r9 = v5518;

    // 0x180a664f4: mov r9, rdx
    r9 = v5603;

    // 0x180a66501: xor r11, rdx
    r11 = v5607;

    // 0x180a66508: mov rsi, r11
    rsi = v5616;

    // 0x180a66511: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3494;

    // 0x180a6651c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4857;

    // 0x180a6652b: mov r8, r11
    r8 = v5616;

    // 0x180a66542: xor r8, r11
    r8 = v5616;

    // 0x180a66550: add r14, r13
    r14 = v5224;

    // 0x180a6655d: mov rsi, rdi
    rsi = v5631;

    // 0x180a66560: xor rsi, rdx
    rsi = v5725;

    // 0x180a66567: mov rax, rsi
    rax = v5736;

    // 0x180a66574: mov rdi, r8
    rdi = v5699;

    // 0x180a66577: sub rdi, r14
    rdi = v5753;

    // 0x180a6657a: mov r8, rsi
    r8 = v5736;

    // 0x180a6659e: mov rdx, r8
    rdx = v5802;

    // 0x180a665a9: mov rax, qword ptr [rbp - 0x48]
    rax = v2795;

    // 0x180a665ad: mov r12, qword ptr [rbp - 0x10]
    r12 = v3263;

    // 0x180a665c6: sub rbx, r10
    rbx = v5850;

    // 0x180a665d4: sub rdx, r14
    rdx = v5809;

    // 0x180a665d7: sub rdx, r13
    rdx = v5877;

    // 0x180a665e4: mov rdi, r15
    rdi = v5648;

    // 0x180a665e7: mov r8, r15
    r8 = v5648;

    // 0x180a665ea: xor r8, rax
    r8 = v5893;

    // 0x180a665f1: mov rax, r8
    rax = v5906;

    // 0x180a665fa: sub rdx, rbx
    rdx = v5885;

    // 0x180a665fd: mov rsi, r8
    rsi = v5906;

    // 0x180a66613: xor r15, r14
    r15 = v5947;

    // 0x180a6661a: mov rax, r15
    rax = v5956;

    // 0x180a66630: mov rdx, r15
    rdx = v5956;

    // 0x180a6664d: xor rdx, r15
    rdx = v5956;

    // 0x180a66654: mov r15, r12
    r15 = v5828;

    // 0x180a66657: mov rax, qword ptr [rbp - 0x28]
    rax = v5017;

    // 0x180a6668a: mov r12, rdi
    r12 = v5895;

    // 0x180a6668d: xor rdi, r14
    rdi = v6084;

    // 0x180a66694: mov rax, rdi
    rax = v6095;

    // 0x180a6669d: mov r8, rdi
    r8 = v6095;

    // 0x180a666a9: xor r8, rdi
    r8 = v6095;

    // 0x180a666d7: mov rdi, r12
    rdi = v6086;

    // 0x180a666de: xor rdi, rsi
    rdi = v6174;

    // 0x180a666e5: mov rax, rdi
    rax = v6196;

    // 0x180a666ee: mov r8, rdi
    r8 = v6196;

    // 0x180a66721: mov rax, r12
    rax = v6086;

    // 0x180a66724: xor rax, r8
    rax = v6266;

    // 0x180a6672b: mov r12, rax
    r12 = v6277;

    // 0x180a66734: mov r11, rax
    r11 = v6277;

    // 0x180a66749: mov rsi, rcx
    rsi = v6319;

    // 0x180a6674c: xor r11, rax
    r11 = v6277;

    // 0x180a66756: mov rax, r11
    rax = v6339;

    // 0x180a66759: sub rax, qword ptr [rbp - 0x18]
    rax = v6346;

    // 0x180a6675d: sub rax, r13
    rax = v6348;

    // 0x180a66760: sub rax, rbx
    rax = v6356;

    // 0x180a66763: sub rax, r9
    rax = v6364;

    // 0x180a66773: add r10, qword ptr [rbp - 0xd0]
    r10 = v3816;

    // 0x180a6677a: add r10, rbx
    r10 = v6390;

    // 0x180a6677d: add r10, r9
    r10 = v6398;

    // 0x180a66791: mov r13, rsi
    r13 = v6326;

    // 0x180a66794: add rax, rcx
    rax = v6416;

    // 0x180a667a9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3829;

    // 0x180a667b0: mov rax, r9
    rax = v6472;

    // 0x180a667d2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3803;

    // 0x180a667e1: add r10, rdx
    r10 = v6489;

    // 0x180a667e4: add r10, rdi
    r10 = v6482;

    // 0x180a667e7: add rax, r9
    rax = v6472;

    // 0x180a667f1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3842;

    // 0x180a667f8: mov rax, qword ptr [rbp - 0xe8]
    rax = v5492;

    // 0x180a667ff: sub r15, rax
    r15 = v6546;

    // 0x180a66802: mov r14, qword ptr [rbp - 0x50]
    r14 = v3760;

    // 0x180a66806: mov rdx, r14
    rdx = v6558;

    // 0x180a6681b: sub rcx, rdx
    rcx = v6568;

    // 0x180a6681e: mov r12, qword ptr [rbp - 0x40]
    r12 = v5192;

    // 0x180a66826: add rcx, rdx
    rcx = v6562;

    // 0x180a66829: sub r15, rcx
    r15 = v6550;

    // 0x180a66833: mov rdi, r15
    rdi = v6594;

    // 0x180a66836: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5457;

    // 0x180a6683e: mov r8, rcx
    r8 = v6604;

    // 0x180a66841: sub r8, rdi
    r8 = v6620;

    // 0x180a6684d: add rdx, rbx
    rdx = v6634;

    // 0x180a66850: sub r15, rbx
    r15 = v6594;

    // 0x180a66862: sub rcx, rax
    rcx = v6604;

    // 0x180a66865: add rcx, rbx
    rcx = v6654;

    // 0x180a66868: sub rcx, rdi
    rcx = v6666;

    // 0x180a6686b: sub rcx, r8
    rcx = v6674;

    // 0x180a6686e: mov rdi, r15
    rdi = v6644;

    // 0x180a66876: add rdx, rdi
    rdx = v6692;

    // 0x180a66879: sub rcx, rdi
    rcx = v6682;

    // 0x180a6687c: sub r15, rdi
    r15 = v6644;

    // 0x180a6687f: mov rax, qword ptr [rbp - 0x28]
    rax = v6027;

    // 0x180a66887: add rdx, rcx
    rdx = v6722;

    // 0x180a6688a: mov rdi, r15
    rdi = v6712;

    // 0x180a6688d: sub rdi, rcx
    rdi = v6734;

    // 0x180a66890: mov r15, r13
    r15 = v6428;

    // 0x180a66897: add rdi, rdx
    rdi = v6726;

    // 0x180a668ab: mov r9, qword ptr [rbp - 0x48]
    r9 = v2795;

    // 0x180a668b9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3855;

    // 0x180a668c0: sub rdx, r8
    rdx = t78;

    // 0x180a668cd: add rcx, rdx
    rcx = t79;

    // 0x180a668d0: mov rbx, r14
    rbx = v6558;

    // 0x180a668d7: lea rdi, [r8 + rbx]
    rdi = v6780;

    // 0x180a668ec: sub rcx, rbx
    rcx = v6800;

    // 0x180a668ef: sub rcx, rdx
    rcx = v6830;

    // 0x180a66902: sub r14, rbx
    r14 = v6855;

    // 0x180a66905: mov r8, rcx
    r8 = v6838;

    // 0x180a66908: mov r9, rsi
    r9 = v6614;

    // 0x180a6690f: sub r14, rdx
    r14 = v6863;

    // 0x180a66912: sub r14, r8
    r14 = v6879;

    // 0x180a66922: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5670;

    // 0x180a6692a: mov r14, rax
    r14 = v6720;

    // 0x180a6692d: mov r12, rax
    r12 = v6720;

    // 0x180a66930: mov rax, qword ptr [rbp - 0x38]
    rax = v5860;

    // 0x180a66934: or r14, rax
    r14 = v6915;

    // 0x180a66937: or r14, r13
    r14 = v6428;

    // 0x180a6693a: sub rcx, r8
    rcx = v6838;

    // 0x180a6693d: sub rcx, rbx
    rcx = v6931;

    // 0x180a66944: add rdx, rdi
    rdx = v6814;

    // 0x180a66947: add rdx, r8
    rdx = v6951;

    // 0x180a6694a: add rdx, rbx
    rdx = v6959;

    // 0x180a6695a: add rdi, rcx
    rdi = v6977;

    // 0x180a6695d: mov r14, qword ptr [rbp - 0x48]
    r14 = v2795;

    // 0x180a6696a: mov r13, qword ptr [rbp - 0x108]
    r13 = v3909;

    // 0x180a66971: mov r8, r13
    r8 = v7012;

    // 0x180a66974: shr r8, cl
    r8 = t80;

    // 0x180a66977: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3868;

    // 0x180a6697e: sub rbx, r8
    rbx = t81;

    // 0x180a66981: mov rdx, rax
    rdx = v6915;

    // 0x180a66984: or rdx, qword ptr [rbp - 0x40]
    rdx = v5192;

    // 0x180a66988: or rdx, qword ptr [rbp - 0x50]
    rdx = v3760;

    // 0x180a6698c: or rdx, r9
    rdx = v6873;

    // 0x180a6698f: or rdx, rsi
    rdx = v6905;

    // 0x180a66992: mov rcx, r12
    rcx = v6913;

    // 0x180a66995: or rcx, r15
    rcx = v6744;

    // 0x180a66998: or rcx, rdx
    rcx = v7056;

    // 0x180a6699f: add rbx, r8
    rbx = v7016;

    // 0x180a669a2: mov r8, qword ptr [rbp - 0x88]
    r8 = v4969;

    // 0x180a669b7: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x180a669be: mov rax, qword ptr [rbp - 0x18]
    rax = v6430;

    // 0x180a669c6: mov rax, qword ptr [rbp - 0x10]
    rax = v6519;

    // 0x180a669d4: mov rax, qword ptr [rbp - 0xb8]
    rax = v6750;

    // 0x180a669f6: or rax, r15
    rax = v7190;

    // 0x180a669f9: mov rsi, r15
    rsi = v6744;

    // 0x180a66a06: imul rdi, rax
    rdi = v7201;

    // 0x180a66a41: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3494;

    // 0x180a66a48: lea rax, [r8 + r15]
    rax = v7243;

    // 0x180a66a6a: add rdi, rax
    rdi = v7234;

    // 0x180a66a8b: add rdi, r8
    rdi = v7243;

    // 0x180a66a8e: mov r15, qword ptr [rbp - 0x28]
    r15 = v6027;

    // 0x180a66a96: sub rdi, rdx
    rdi = v7310;

    // 0x180a66a99: sub rdi, rax
    rdi = v7324;

    // 0x180a66a9c: add rax, rbx
    rax = v7270;

    // 0x180a66a9f: and rbx, r13
    rbx = t82;

    // 0x180a66aa2: mov r10, qword ptr [rbp - 0x120]
    r10 = v3896;

    // 0x180a66aa9: sub r10, rbx
    r10 = t83;

    // 0x180a66ab0: add r10, rbx
    r10 = v7348;

    // 0x180a66ac5: imul rcx, r13
    rcx = t84;

    // 0x180a66ad1: add rcx, r13
    rcx = v7012;

    // 0x180a66adc: add rax, rdx
    rax = v7340;

    // 0x180a66ae3: add rax, rdi
    rax = v7428;

    // 0x180a66af8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5108;

    // 0x180a66b02: mov r14, qword ptr [rbp - 0x40]
    r14 = v5192;

    // 0x180a66b0a: add rax, rcx
    rax = v7461;

    // 0x180a66b0d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5156;

    // 0x180a66b14: sub rdx, rax
    rdx = t85;

    // 0x180a66b21: add rcx, rdx
    rcx = t86;

    // 0x180a66b29: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5699;

    // 0x180a66b30: sub rdx, rcx
    rdx = v7511;

    // 0x180a66b40: mov r9, qword ptr [rbp - 0x20]
    r9 = v5670;

    // 0x180a66b48: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3816;

    // 0x180a66b53: add rdx, rcx
    rdx = v7545;

    // 0x180a66b56: add rdx, r10
    rdx = v7547;

    // 0x180a66b66: mov r13, qword ptr [rbp - 0x38]
    r13 = v5860;

    // 0x180a66b6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5802;

    // 0x180a66b75: sub rsi, rcx
    rsi = v7581;

    // 0x180a66b78: sub rsi, r10
    rsi = v7589;

    // 0x180a66b7b: sub rsi, rdi
    rsi = v7597;

    // 0x180a66b8e: sub r11, rcx
    r11 = v7623;

    // 0x180a66b91: sub r11, r10
    r11 = v7631;

    // 0x180a66b98: sub r11, rdi
    r11 = v7639;

    // 0x180a66b9b: sub r11, r8
    r11 = v7651;

    // 0x180a66bab: add rdi, rdx
    rdi = v7555;

    // 0x180a66bae: add rdi, r8
    rdi = v7677;

    // 0x180a66bbe: mov r11, qword ptr [rbp - 0x60]
    r11 = v7199;

    // 0x180a66bc6: add rcx, rax
    rcx = v7695;

    // 0x180a66c11: lea rax, [rcx + rdx]
    rax = v7768;

    // 0x180a66c19: sub rcx, rax
    rcx = v7764;

    // 0x180a66c26: add rsi, rcx
    rsi = v7784;

    // 0x180a66c2e: sub rcx, rsi
    rcx = v7776;

    // 0x180a66c3b: add rdi, rcx
    rdi = v7806;

    // 0x180a66c42: sub rcx, rdi
    rcx = v7798;

    // 0x180a66c4f: add r8, rcx
    r8 = v7828;

    // 0x180a66c56: sub rcx, r8
    rcx = v7820;

    // 0x180a66c63: add r10, rcx
    r10 = v7850;

    // 0x180a66c6a: sub rcx, r10
    rcx = v7842;

    // 0x180a66c6d: add rcx, rdx
    rcx = v7768;

    // 0x180a66c74: add rax, qword ptr [rbp - 0x128]
    rax = v3784;

    // 0x180a66c7b: add rax, rsi
    rax = v7884;

    // 0x180a66c7e: add rax, rdi
    rax = v7892;

    // 0x180a66c81: add rax, r8
    rax = v7900;

    // 0x180a66c84: add rax, r10
    rax = v7908;

    // 0x180a66c87: add rax, rcx
    rax = v7916;

    // 0x180a66ca2: pop rbp
    rbp = v2057;

    // 0x1803b97d3: mov rsp, r12
    rsp = v7107;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7146;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6985;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7083;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7217;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7369;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7409;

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
    rax = v7440;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18012540a: mov rdi, r8
    rdi = v7982;

    // 0x18012540d: mov rsi, rcx
    rsi = v7990;

    // 0x18012541a: mov r10, r8
    r10 = v7982;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v8142;

    // 0x180125428: mov rcx, r10
    rcx = v8142;

    // 0x180125432: mov r8, rdx
    r8 = v7992;

    // 0x180125435: xor rbx, r10
    rbx = v8164;

    // 0x18012543c: xor rbx, rdi
    rbx = v8180;

    // 0x18012543f: shl r8, 0x27
    r8 = t87;

    // 0x180125443: or r8, r9
    r8 = t88;

    // 0x18012545e: xor rcx, rdi
    rcx = v8211;

    // 0x180125461: xor rcx, rax
    rcx = v8213;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v8233;

    // 0x18012547c: mov rdx, rsi
    rdx = v8136;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee7f = t96;
    *(uint8_t*)0x7fff001fee7e = t97;
    *(uint8_t*)0x7fff001fee7d = t98;
    *(uint8_t*)0x7fff001fee7c = t99;
    *(uint8_t*)0x7fff001fee7b = t100;
    *(uint8_t*)0x7fff001fee7a = t101;
    *(uint8_t*)0x7fff001fee79 = t102;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001feebf = t110;
    *(uint8_t*)0x7fff001feebe = t111;
    *(uint8_t*)0x7fff001feebd = t112;
    *(uint8_t*)0x7fff001feebc = t113;
    *(uint8_t*)0x7fff001feebb = t114;
    *(uint8_t*)0x7fff001feeba = t115;
    *(uint8_t*)0x7fff001feeb9 = t116;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t117;
    *(uint8_t*)0x7fff001feec6 = t118;
    *(uint8_t*)0x7fff001feec5 = t119;
    *(uint8_t*)0x7fff001feec4 = t120;
    *(uint8_t*)0x7fff001feec3 = t121;
    *(uint8_t*)0x7fff001feec2 = t122;
    *(uint8_t*)0x7fff001feec1 = t123;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t124;
    *(uint8_t*)0x7fff001feee6 = t125;
    *(uint8_t*)0x7fff001feee5 = t126;
    *(uint8_t*)0x7fff001feee4 = t127;
    *(uint8_t*)0x7fff001feee3 = t128;
    *(uint8_t*)0x7fff001feee2 = t129;
    *(uint8_t*)0x7fff001feee1 = t130;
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
    *(uint8_t*)0x7fff001feeff = t131;
    *(uint8_t*)0x7fff001feefe = t132;
    *(uint8_t*)0x7fff001feefd = t133;
    *(uint8_t*)0x7fff001feefc = t134;
    *(uint8_t*)0x7fff001feefb = t135;
    *(uint8_t*)0x7fff001feefa = t136;
    *(uint8_t*)0x7fff001feef9 = t137;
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
    *(uint8_t*)0x7fff001fef0f = t138;
    *(uint8_t*)0x7fff001fef0e = t139;
    *(uint8_t*)0x7fff001fef0d = t140;
    *(uint8_t*)0x7fff001fef0c = t141;
    *(uint8_t*)0x7fff001fef0b = t142;
    *(uint8_t*)0x7fff001fef0a = t143;
    *(uint8_t*)0x7fff001fef09 = t144;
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
    *(uint8_t*)0x7fff001fef37 = t145;
    *(uint8_t*)0x7fff001fef36 = t146;
    *(uint8_t*)0x7fff001fef35 = t147;
    *(uint8_t*)0x7fff001fef34 = t148;
    *(uint8_t*)0x7fff001fef33 = t149;
    *(uint8_t*)0x7fff001fef32 = t150;
    *(uint8_t*)0x7fff001fef31 = t151;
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
    *(uint8_t*)0x7fff001fef67 = t152;
    *(uint8_t*)0x7fff001fef66 = t153;
    *(uint8_t*)0x7fff001fef65 = t154;
    *(uint8_t*)0x7fff001fef64 = t155;
    *(uint8_t*)0x7fff001fef63 = t156;
    *(uint8_t*)0x7fff001fef62 = t157;
    *(uint8_t*)0x7fff001fef61 = t158;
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
    *(uint8_t*)0x7fff001fef7f = t159;
    *(uint8_t*)0x7fff001fef7e = t160;
    *(uint8_t*)0x7fff001fef7d = t161;
    *(uint8_t*)0x7fff001fef7c = t162;
    *(uint8_t*)0x7fff001fef7b = t163;
    *(uint8_t*)0x7fff001fef7a = t164;
    *(uint8_t*)0x7fff001fef79 = t165;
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
    *(uint8_t*)0x7fff001fefbf = t166;
    *(uint8_t*)0x7fff001fefbe = t167;
    *(uint8_t*)0x7fff001fefbd = t168;
    *(uint8_t*)0x7fff001fefbc = t169;
    *(uint8_t*)0x7fff001fefbb = t170;
    *(uint8_t*)0x7fff001fefba = t171;
    *(uint8_t*)0x7fff001fefb9 = t172;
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

    // 0x18040c703: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18010f696: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18010f6a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a65b68: push rbp
    *(uint8_t*)0x7fff001fee37 = t166;
    *(uint8_t*)0x7fff001fee36 = t167;
    *(uint8_t*)0x7fff001fee35 = t168;
    *(uint8_t*)0x7fff001fee34 = t169;
    *(uint8_t*)0x7fff001fee33 = t170;
    *(uint8_t*)0x7fff001fee32 = t171;
    *(uint8_t*)0x7fff001fee31 = t172;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a65b73: movzx eax, byte ptr [r12 + 8]
    *(bytes<0>*)<sym> = t173;

    // 0x180a65b81: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180a65ba5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0xc9;
    *(uint8_t*)0x7fff001feded = 0xcb;
    *(uint8_t*)0x7fff001fedec = 0xcf;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x75;
    *(uint64_t*)0x7fff001fede8 = v2795;

    // 0x180a65bd3: mov ecx, edx
    *(bytes<0>*)<sym> = t174;

    // 0x180a65c10: mov ecx, edx
    *(bytes<0>*)<sym> = t175;

    // 0x180a65c39: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t176;
    *(uint8_t*)0x7fff001fedfe = t177;
    *(uint8_t*)0x7fff001fedfd = t178;
    *(uint8_t*)0x7fff001fedfc = t179;
    *(uint8_t*)0x7fff001fedfb = t180;
    *(uint8_t*)0x7fff001fedfa = t181;
    *(uint8_t*)0x7fff001fedf9 = t182;
    *(uint64_t*)0x7fff001fedf8 = v2812;

    // 0x180a65c5b: mov ecx, edx
    *(bytes<0>*)<sym> = t183;

    // 0x180a65c63: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t184;
    *(uint8_t*)0x7fff001fed8e = t185;
    *(uint8_t*)0x7fff001fed8d = t186;
    *(uint8_t*)0x7fff001fed8c = t187;
    *(uint8_t*)0x7fff001fed8b = t188;
    *(uint8_t*)0x7fff001fed8a = t189;
    *(uint8_t*)0x7fff001fed89 = t190;
    *(uint64_t*)0x7fff001fed88 = v3045;

    // 0x180a65c84: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t191;
    *(uint8_t*)0x7fff001fedf6 = t192;
    *(uint8_t*)0x7fff001fedf5 = t193;
    *(uint8_t*)0x7fff001fedf4 = t194;
    *(uint8_t*)0x7fff001fedf3 = t195;
    *(uint8_t*)0x7fff001fedf2 = t196;
    *(uint8_t*)0x7fff001fedf1 = t197;
    *(uint64_t*)0x7fff001fedf0 = v2974;

    // 0x180a65cbf: mov ecx, edx
    *(bytes<0>*)<sym> = t198;

    // 0x180a65cd8: cmp r10, rax
    *(bytes<0>*)<sym> = t199;

    // 0x180a65ce7: and ecx, esi
    *(bytes<0>*)<sym> = t200;

    // 0x180a65ce9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t201;
    *(uint8_t*)0x7fff001fee06 = t202;
    *(uint8_t*)0x7fff001fee05 = t203;
    *(uint8_t*)0x7fff001fee04 = t204;
    *(uint8_t*)0x7fff001fee03 = t205;
    *(uint8_t*)0x7fff001fee02 = t206;
    *(uint8_t*)0x7fff001fee01 = t207;
    *(uint64_t*)0x7fff001fee00 = v3208;

    // 0x180a65cff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbef7de9c8c73c3b3;

    // 0x180a65d02: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a65d12: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbef7de9c8c73c3b4;

    // 0x180a65d1b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3263;

    // 0x180a65d2c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcc8349204b016d70;

    // 0x180a65d33: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3295;

    // 0x180a65d41: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcc8349204b016d6f;

    // 0x180a65d4c: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t208;
    *(uint8_t*)0x7fff001fed96 = t209;
    *(uint8_t*)0x7fff001fed95 = t210;
    *(uint8_t*)0x7fff001fed94 = t211;
    *(uint8_t*)0x7fff001fed93 = t212;
    *(uint8_t*)0x7fff001fed92 = t213;
    *(uint8_t*)0x7fff001fed91 = t214;
    *(uint64_t*)0x7fff001fed90 = v2866;

    // 0x180a65d56: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t215;
    *(uint8_t*)0x7fff001fed9e = t216;
    *(uint8_t*)0x7fff001fed9d = t217;
    *(uint8_t*)0x7fff001fed9c = t218;
    *(uint8_t*)0x7fff001fed9b = t219;
    *(uint8_t*)0x7fff001fed9a = t220;
    *(uint8_t*)0x7fff001fed99 = t221;
    *(uint64_t*)0x7fff001fed98 = v3333;

    // 0x180a65db2: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3460;

    // 0x180a65e0c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3494;

    // 0x180a65e4a: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3520;

    // 0x180a65ea3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x72dcbe5146e0682;

    // 0x180a65eb0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3760;

    // 0x180a65ec6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3784;

    // 0x180a65ed1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3803;

    // 0x180a65edb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x95;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x28;
    *(uint8_t*)0x7fff001fed64 = 0x1e;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xfa;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v3816;

    // 0x180a65ee6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3829;

    // 0x180a65ef1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t222;
    *(uint8_t*)0x7fff001fed7e = t223;
    *(uint8_t*)0x7fff001fed7d = t224;
    *(uint8_t*)0x7fff001fed7c = t225;
    *(uint8_t*)0x7fff001fed7b = t226;
    *(uint8_t*)0x7fff001fed7a = t227;
    *(uint8_t*)0x7fff001fed79 = t228;
    *(uint64_t*)0x7fff001fed78 = v3842;

    // 0x180a65efc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t229;
    *(uint8_t*)0x7fff001fed36 = t230;
    *(uint8_t*)0x7fff001fed35 = t231;
    *(uint8_t*)0x7fff001fed34 = t232;
    *(uint8_t*)0x7fff001fed33 = t233;
    *(uint8_t*)0x7fff001fed32 = t234;
    *(uint8_t*)0x7fff001fed31 = t235;
    *(uint64_t*)0x7fff001fed30 = v3855;

    // 0x180a65f0a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t236;
    *(uint8_t*)0x7fff001fed26 = t237;
    *(uint8_t*)0x7fff001fed25 = t238;
    *(uint8_t*)0x7fff001fed24 = t239;
    *(uint8_t*)0x7fff001fed23 = t240;
    *(uint8_t*)0x7fff001fed22 = t241;
    *(uint8_t*)0x7fff001fed21 = t242;
    *(uint64_t*)0x7fff001fed20 = v3868;

    // 0x180a65f18: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3881;

    // 0x180a65f2d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t243;
    *(uint8_t*)0x7fff001fed16 = t244;
    *(uint8_t*)0x7fff001fed15 = t245;
    *(uint8_t*)0x7fff001fed14 = t246;
    *(uint8_t*)0x7fff001fed13 = t247;
    *(uint8_t*)0x7fff001fed12 = t248;
    *(uint8_t*)0x7fff001fed11 = t249;
    *(uint64_t*)0x7fff001fed10 = v3896;

    // 0x180a65f3b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t250;
    *(uint8_t*)0x7fff001fed2e = t251;
    *(uint8_t*)0x7fff001fed2d = t252;
    *(uint8_t*)0x7fff001fed2c = t253;
    *(uint8_t*)0x7fff001fed2b = t254;
    *(uint8_t*)0x7fff001fed2a = t255;
    *(uint8_t*)0x7fff001fed29 = t256;
    *(uint64_t*)0x7fff001fed28 = v3909;

    // 0x180a65fa8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3894;

    // 0x180a65fe6: mov ecx, r12d
    *(bytes<0>*)<sym> = t257;

    // 0x180a66012: mov ecx, r12d
    *(bytes<0>*)<sym> = t257;

    // 0x180a66020: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4151;

    // 0x180a66045: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3924;

    // 0x180a66056: mov ecx, r12d
    *(bytes<0>*)<sym> = t257;

    // 0x180a660aa: mov ecx, r12d
    *(bytes<0>*)<sym> = t257;

    // 0x180a66129: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t258;
    *(uint8_t*)0x7fff001fedbe = t259;
    *(uint8_t*)0x7fff001fedbd = t260;
    *(uint8_t*)0x7fff001fedbc = t261;
    *(uint8_t*)0x7fff001fedbb = t262;
    *(uint8_t*)0x7fff001fedba = t263;
    *(uint8_t*)0x7fff001fedb9 = t264;
    *(uint64_t*)0x7fff001fedb8 = v4480;

    // 0x180a66234: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa9;
    *(uint8_t*)0x7fff001fed96 = 0x4d;
    *(uint8_t*)0x7fff001fed95 = 0xbf;
    *(uint8_t*)0x7fff001fed94 = 0x2e;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0xef;
    *(uint8_t*)0x7fff001fed91 = 0xbe;
    *(uint64_t*)0x7fff001fed90 = v4767;

    // 0x180a66245: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x54;
    *(uint8_t*)0x7fff001fedce = 0x50;
    *(uint8_t*)0x7fff001fedcd = 0x36;
    *(uint8_t*)0x7fff001fedcc = 0xe3;
    *(uint64_t*)0x7fff001fedc8 = v4697;

    // 0x180a66256: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7e;
    *(uint8_t*)0x7fff001fed8e = 0xa9;
    *(uint8_t*)0x7fff001fed8d = 0xa4;
    *(uint8_t*)0x7fff001fed8c = 0x66;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v4818;

    // 0x180a66266: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180a6626e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4857;

    // 0x180a662c5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x25;
    *(uint8_t*)0x7fff001fedae = 0xd;
    *(uint8_t*)0x7fff001fedad = 0xd2;
    *(uint8_t*)0x7fff001fedac = 0x96;
    *(uint8_t*)0x7fff001fedab = 0x32;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0x20;
    *(uint64_t*)0x7fff001feda8 = v4969;

    // 0x180a662f3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5017;

    // 0x180a66340: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x9a;
    *(uint8_t*)0x7fff001fed9e = 0x2;
    *(uint8_t*)0x7fff001fed9d = 0xc3;
    *(uint8_t*)0x7fff001fed9c = 0xa6;
    *(uint8_t*)0x7fff001fed9b = 0x73;
    *(uint8_t*)0x7fff001fed9a = 0xfc;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v5108;

    // 0x180a6634e: mov ecx, esi
    *(bytes<0>*)<sym> = t265;

    // 0x180a6635e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t266;
    *(uint8_t*)0x7fff001feda6 = t267;
    *(uint8_t*)0x7fff001feda5 = t268;
    *(uint8_t*)0x7fff001feda4 = t269;
    *(uint8_t*)0x7fff001feda3 = t270;
    *(uint8_t*)0x7fff001feda2 = t271;
    *(uint8_t*)0x7fff001feda1 = t272;
    *(uint64_t*)0x7fff001feda0 = v5156;

    // 0x180a66381: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5192;

    // 0x180a6646c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5457;

    // 0x180a6648c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5492;

    // 0x180a664ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3b503a3e137bef29;

    // 0x180a66523: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5631;

    // 0x180a6653e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5670;

    // 0x180a6654c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x4f;
    *(uint8_t*)0x7fff001fedb6 = 0x70;
    *(uint8_t*)0x7fff001fedb5 = 0xf5;
    *(uint8_t*)0x7fff001fedb4 = 0x8a;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x6;
    *(uint8_t*)0x7fff001fedb1 = 0x6f;
    *(uint64_t*)0x7fff001fedb0 = v5699;

    // 0x180a665a1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x5f;
    *(uint8_t*)0x7fff001fedbe = 0xca;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0xd6;
    *(uint8_t*)0x7fff001fedbb = 0xf3;
    *(uint8_t*)0x7fff001fedba = 0x46;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v5802;

    // 0x180a665b4: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5717;

    // 0x180a665cc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5860;

    // 0x180a6665e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6027;

    // 0x180a66675: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe7d74c5eebce1536;

    // 0x180a6667d: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180a666c6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd817473a5cad3237;

    // 0x180a666da: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6086;

    // 0x180a66710: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8d09c26f364e83ca;

    // 0x180a66797: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x8b;
    *(uint8_t*)0x7fff001fee1e = 0x65;
    *(uint8_t*)0x7fff001fee1d = 0xa2;
    *(uint8_t*)0x7fff001fee1c = 0x44;
    *(uint8_t*)0x7fff001fee1b = 0x2;
    *(uint8_t*)0x7fff001fee1a = 0xb5;
    *(uint8_t*)0x7fff001fee19 = 0xfb;
    *(uint64_t*)0x7fff001fee18 = v6430;

    // 0x180a667ea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6519;

    // 0x180a6689a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6750;

    // 0x180a669c2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v7109;

    // 0x180a669ca: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7122;

    // 0x180a669cf: mov qword ptr [r12 + 0x20], r10
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6538;

    // 0x180a669db: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7146;

    // 0x180a669e0: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v6985;

    // 0x180a669e5: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
    *(uint64_t*)0x7fff001feec0 = v7083;

    // 0x180a66a1f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7217;

    // 0x180a66ab3: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t280;
    *(uint8_t*)0x7fff001fef0e = t281;
    *(uint8_t*)0x7fff001fef0d = t282;
    *(uint8_t*)0x7fff001fef0c = t283;
    *(uint8_t*)0x7fff001fef0b = t284;
    *(uint8_t*)0x7fff001fef0a = t285;
    *(uint8_t*)0x7fff001fef09 = t286;
    *(uint64_t*)0x7fff001fef08 = v7369;

    // 0x180a66ac9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7199;

    // 0x180a66ad4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
    *(uint64_t*)0x7fff001fef60 = v7409;

    // 0x180a66ae6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7440;

    // 0x180a66bc9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7709;

    // 0x180a66bdb: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7728;

    // 0x180a66bf0: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7743;

    // 0x1803b97d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1803b97db;

    // 0x1803b97e3: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1803b97e8;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t294;
    *(uint8_t*)0x7fff001feff6 = t295;
    *(uint8_t*)0x7fff001feff5 = t296;
    *(uint8_t*)0x7fff001feff4 = t297;
    *(uint8_t*)0x7fff001feff3 = t298;
    *(uint8_t*)0x7fff001feff2 = t299;
    *(uint8_t*)0x7fff001feff1 = t300;
    *(uint64_t*)0x7fff001feff0 = v7998;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t301;
    *(uint8_t*)0x7fff001fefee = t302;
    *(uint8_t*)0x7fff001fefed = t303;
    *(uint8_t*)0x7fff001fefec = t304;
    *(uint8_t*)0x7fff001fefeb = t305;
    *(uint8_t*)0x7fff001fefea = t306;
    *(uint8_t*)0x7fff001fefe9 = t307;
    *(uint64_t*)0x7fff001fefe8 = v8002;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t308;
    *(uint8_t*)0x7fff001fefe6 = t309;
    *(uint8_t*)0x7fff001fefe5 = t310;
    *(uint8_t*)0x7fff001fefe4 = t311;
    *(uint8_t*)0x7fff001fefe3 = t312;
    *(uint8_t*)0x7fff001fefe2 = t313;
    *(uint8_t*)0x7fff001fefe1 = t314;
    *(uint64_t*)0x7fff001fefe0 = v8018;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t315;
    *(uint8_t*)0x7fff001fefde = t316;
    *(uint8_t*)0x7fff001fefdd = t317;
    *(uint8_t*)0x7fff001fefdc = t318;
    *(uint8_t*)0x7fff001fefdb = t319;
    *(uint8_t*)0x7fff001fefda = t320;
    *(uint8_t*)0x7fff001fefd9 = t321;
    *(uint64_t*)0x7fff001fefd8 = v7976;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t322;
    *(uint8_t*)0x7fff001fefd6 = t323;
    *(uint8_t*)0x7fff001fefd5 = t324;
    *(uint8_t*)0x7fff001fefd4 = t325;
    *(uint8_t*)0x7fff001fefd3 = t326;
    *(uint8_t*)0x7fff001fefd2 = t327;
    *(uint8_t*)0x7fff001fefd1 = t328;
    *(uint64_t*)0x7fff001fefd0 = v8032;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t329;
    *(uint8_t*)0x7fff001fefce = t330;
    *(uint8_t*)0x7fff001fefcd = t331;
    *(uint8_t*)0x7fff001fefcc = t332;
    *(uint8_t*)0x7fff001fefcb = t333;
    *(uint8_t*)0x7fff001fefca = t334;
    *(uint8_t*)0x7fff001fefc9 = t335;
    *(uint64_t*)0x7fff001fefc8 = v8010;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a6c1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
