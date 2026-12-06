# Devirtualized pseudocode — chain bdll_180409f17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409f17` |
| seed | `0x1146650a587bd81` |
| insns_emulated | `4000` |
| expected_insns | `5936` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18119b1b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3531 |
| raw mem_writes | 2470 |
| stmts after lifting | 6001 |
| constant-only writes before fold | 4919 |
| constant-only writes after fold  | 4919 |
| byte-stores coalesced | 300 |
| stmts killed by DCE | 3514 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x8e4acea44da2a76d
   rcx = 0xb
   rdx = 0xbe90c8e8
   r12 = 0x1680ac
   r13 = 0x725776989898b5db
   rsp = 0x7fff001fea70
   rip = 0x18119b1bc
```

## CSE common sub-expressions

```
    t1 = (v2815 * v2805)
    t2 = (v2898 * v2896)
    t3 = (v2900 + v2795)
    t4 = (v2904 + 0xfffffffffffffc40)
    t5 = (v2920 - v2849)
    t6 = (v2936 + v2928)
    t7 = (v2950 + v2849)
    t8 = (v2977 ^ v2057)
    t9 = (v2958 + v2946)
   t10 = (v20579 ^ v20575)
   t11 = (v20581 * v20575)
   t12 = (v20592 >> 0x3c)
   t13 = (v20601 >> 0x20)
   t14 = (v20603 >> (zext<64>(extract<7:0>(v20594)) & 0x3f))
   t15 = (v20619 ^ v20617)
   t16 = (v20621 * v20617)
   t17 = (v20632 >> 0x3c)
   t18 = (v20641 >> 0x20)
   t19 = (v20643 >> (zext<64>(extract<7:0>(v20634)) & 0x3f))
   t20 = (v20610 ^ v20588)
   t21 = (v20884 * v20891)
   t22 = (v20650 ^ v20628)
   t23 = (v20897 * v20617)
   t24 = (v20893 ^ v20904)
   t25 = concat(0x2e2e22b96d514c, ((v20945 == 1) ? 0x1 : 0x0))
   t26 = (v20949 ^ v20947)
   t27 = (v20957 * v20947)
   t28 = (v20968 >> 0x3c)
   t29 = (v20977 >> 0x20)
   t30 = (v20979 >> (zext<64>(extract<7:0>(v20970)) & 0x3f))
   t31 = (v20986 ^ v20964)
   t32 = (v20993 * v20947)
   t33 = (v21000 ^ v20904)
   t34 = concat(extract<63:8>(v20930), ((v21019 == 1) ? 0x1 : 0x0))
   t35 = (v21023 ^ v21021)
   t36 = (v21031 * v21021)
   t37 = (v21042 >> 0x3c)
   t38 = (v21051 >> 0x20)
   t39 = (v21053 >> (zext<64>(extract<7:0>(v21044)) & 0x3f))
   t40 = (v21060 ^ v21038)
   t41 = (v21067 * v21021)
   t42 = (v21074 ^ v20904)
   t43 = concat(extract<63:8>(v21044), ((v21093 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v21101)
   t45 = concat(extract<63:8>(v21102), (((v21019 == 1) ? 0x1 : 0x0) & ((v20945 == 1) ? 0x1 : 0x0)))
   t46 = concat(extract<63:8>(v21102), ((((v21019 == 1) ? 0x1 : 0x0) & ((v20945 == 1) ? 0x1 : 0x0)) & ((v21093 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v21119)
   t48 = (v20577 ^ v21122)
   t49 = (v21124 * v21122)
   t50 = (v21135 >> 0x3c)
   t51 = (v21144 >> 0x20)
   t52 = (v21146 >> (zext<64>(extract<7:0>(v21137)) & 0x3f))
   t53 = concat(extract<63:8>(v21137), 0x0)
   t54 = concat(extract<63:8>(v21137), v11326)
   t55 = (v21153 ^ v21131)
   t56 = (v21171 * v21122)
   t57 = (v21178 ^ v20904)
   t58 = (v21189 - v20250)
   t59 = (v21213 - v20918)
   t60 = (v21229 + v21221)
   t61 = zext<?>(v21239)
   t62 = (v21231 * v21240)
   t63 = (v21247 + v20922)
   t64 = (v21285 - v21283)
   t65 = (v21287 - v21276)
   t66 = (v21305 + v21303)
   t67 = (v21307 * v21340)
   t68 = (v21325 + v21358)
   t69 = (v21390 - v21283)
   t70 = (v21394 - v21383)
   t71 = (v21412 + v21410)
   t72 = (v21414 * v21340)
   t73 = (v21432 + v21440)
   t74 = (v21463 - v21465)
   t75 = (v21467 * v21340)
   t76 = (v21475 + v21465)
   t77 = (v21498 - v21500)
   t78 = (v21548 | v21251)
   t79 = (v21550 | v21530)
   t80 = (v21691 | v21557)
   t81 = (v21705 * v21698)
   t82 = (v21707 + v21500)
   t83 = (v21732 * v2805)
   t84 = (v21739 * v21698)
   t85 = (v21743 + v2817)
   t86 = (v21808 * v21557)
   t87 = (v21830 + v21816)
   t88 = extract<63:56>(v2059)
   t89 = extract<55:48>(v2059)
   t90 = extract<47:40>(v2059)
   t91 = extract<39:32>(v2059)
   t92 = extract<31:24>(v2059)
   t93 = extract<23:16>(v2059)
   t94 = extract<15:8>(v2059)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2056)
  t103 = extract<55:48>(v2056)
  t104 = extract<47:40>(v2056)
  t105 = extract<39:32>(v2056)
  t106 = extract<31:24>(v2056)
  t107 = extract<23:16>(v2056)
  t108 = extract<15:8>(v2056)
  t109 = extract<63:56>(v2048)
  t110 = extract<55:48>(v2048)
  t111 = extract<47:40>(v2048)
  t112 = extract<39:32>(v2048)
  t113 = extract<31:24>(v2048)
  t114 = extract<23:16>(v2048)
  t115 = extract<15:8>(v2048)
  t116 = extract<63:56>(v2049)
  t117 = extract<55:48>(v2049)
  t118 = extract<47:40>(v2049)
  t119 = extract<39:32>(v2049)
  t120 = extract<31:24>(v2049)
  t121 = extract<23:16>(v2049)
  t122 = extract<15:8>(v2049)
  t123 = extract<63:56>(v2055)
  t124 = extract<55:48>(v2055)
  t125 = extract<47:40>(v2055)
  t126 = extract<39:32>(v2055)
  t127 = extract<31:24>(v2055)
  t128 = extract<23:16>(v2055)
  t129 = extract<15:8>(v2055)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2051)
  t138 = extract<55:48>(v2051)
  t139 = extract<47:40>(v2051)
  t140 = extract<39:32>(v2051)
  t141 = extract<31:24>(v2051)
  t142 = extract<23:16>(v2051)
  t143 = extract<15:8>(v2051)
  t144 = extract<63:56>(v2247)
  t145 = extract<55:48>(v2247)
  t146 = extract<47:40>(v2247)
  t147 = extract<39:32>(v2247)
  t148 = extract<31:24>(v2247)
  t149 = extract<23:16>(v2247)
  t150 = extract<15:8>(v2247)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2057)
  t166 = extract<55:48>(v2057)
  t167 = extract<47:40>(v2057)
  t168 = extract<39:32>(v2057)
  t169 = extract<31:24>(v2057)
  t170 = extract<23:16>(v2057)
  t171 = extract<15:8>(v2057)
  t172 = extract<63:56>(v2817)
  t173 = extract<55:48>(v2817)
  t174 = extract<47:40>(v2817)
  t175 = extract<39:32>(v2817)
  t176 = extract<31:24>(v2817)
  t177 = extract<23:16>(v2817)
  t178 = extract<15:8>(v2817)
  t179 = extract<63:56>(v2805)
  t180 = extract<55:48>(v2805)
  t181 = extract<47:40>(v2805)
  t182 = extract<39:32>(v2805)
  t183 = extract<31:24>(v2805)
  t184 = extract<23:16>(v2805)
  t185 = extract<15:8>(v2805)
  t186 = extract<63:56>(v2985)
  t187 = extract<55:48>(v2985)
  t188 = extract<47:40>(v2985)
  t189 = extract<39:32>(v2985)
  t190 = extract<31:24>(v2985)
  t191 = extract<23:16>(v2985)
  t192 = extract<15:8>(v2985)
  t193 = extract<63:56>(v3371)
  t194 = extract<55:48>(v3371)
  t195 = extract<47:40>(v3371)
  t196 = extract<39:32>(v3371)
  t197 = extract<31:24>(v3371)
  t198 = extract<23:16>(v3371)
  t199 = extract<15:8>(v3371)
  t200 = extract<63:56>(v3384)
  t201 = extract<55:48>(v3384)
  t202 = extract<47:40>(v3384)
  t203 = extract<39:32>(v3384)
  t204 = extract<31:24>(v3384)
  t205 = extract<23:16>(v3384)
  t206 = extract<15:8>(v3384)
  t207 = extract<63:56>(v3436)
  t208 = extract<55:48>(v3436)
  t209 = extract<47:40>(v3436)
  t210 = extract<39:32>(v3436)
  t211 = extract<31:24>(v3436)
  t212 = extract<23:16>(v3436)
  t213 = extract<15:8>(v3436)
  t214 = extract<63:56>(v3449)
  t215 = extract<55:48>(v3449)
  t216 = extract<47:40>(v3449)
  t217 = extract<39:32>(v3449)
  t218 = extract<31:24>(v3449)
  t219 = extract<23:16>(v3449)
  t220 = extract<15:8>(v3449)
  t221 = extract<63:56>(v3462)
  t222 = extract<55:48>(v3462)
  t223 = extract<47:40>(v3462)
  t224 = extract<39:32>(v3462)
  t225 = extract<31:24>(v3462)
  t226 = extract<23:16>(v3462)
  t227 = extract<15:8>(v3462)
  t228 = (v20930 - v20937)
  t229 = ((v20945 == 1) ? 0x1 : 0x0)
  t230 = (v21004 - v21011)
  t231 = ((v21019 == 1) ? 0x1 : 0x0)
  t232 = (v21078 - v21085)
  t233 = ((v21093 == 1) ? 0x1 : 0x0)
  t234 = extract<31:0>(v21025)
  t235 = ((((v21019 == 1) ? 0x1 : 0x0) & ((v20945 == 1) ? 0x1 : 0x0)) & ((v21093 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v21118)
  t237 = (v21119 & 0x1)
  t238 = extract<63:56>(v21253)
  t239 = extract<55:48>(v21253)
  t240 = extract<47:40>(v21253)
  t241 = extract<39:32>(v21253)
  t242 = extract<31:24>(v21253)
  t243 = extract<23:16>(v21253)
  t244 = extract<15:8>(v21253)
  t245 = extract<63:56>(v21251)
  t246 = extract<55:48>(v21251)
  t247 = extract<47:40>(v21251)
  t248 = extract<39:32>(v21251)
  t249 = extract<31:24>(v21239)
  t250 = extract<23:16>(v21239)
  t251 = extract<15:8>(v21239)
  t252 = extract<63:56>(v21362)
  t253 = extract<55:48>(v21362)
  t254 = extract<47:40>(v21362)
  t255 = extract<39:32>(v21362)
  t256 = extract<31:24>(v21362)
  t257 = extract<23:16>(v21362)
  t258 = extract<15:8>(v21362)
  t259 = extract<63:56>(v21444)
  t260 = extract<55:48>(v21444)
  t261 = extract<47:40>(v21444)
  t262 = extract<39:32>(v21444)
  t263 = extract<31:24>(v21444)
  t264 = extract<23:16>(v21444)
  t265 = extract<15:8>(v21444)
  t266 = extract<63:56>(v21479)
  t267 = extract<55:48>(v21479)
  t268 = extract<47:40>(v21479)
  t269 = extract<39:32>(v21479)
  t270 = extract<31:24>(v21479)
  t271 = extract<23:16>(v21479)
  t272 = extract<15:8>(v21479)
  t273 = extract<63:56>(v21711)
  t274 = extract<55:48>(v21711)
  t275 = extract<47:40>(v21711)
  t276 = extract<39:32>(v21711)
  t277 = extract<31:24>(v21711)
  t278 = extract<23:16>(v21711)
  t279 = extract<15:8>(v21711)
  t280 = extract<63:56>(v21747)
  t281 = extract<55:48>(v21747)
  t282 = extract<47:40>(v21747)
  t283 = extract<39:32>(v21747)
  t284 = extract<31:24>(v21747)
  t285 = extract<23:16>(v21747)
  t286 = extract<15:8>(v21747)
  t287 = extract<63:56>(v21838)
  t288 = extract<55:48>(v21838)
  t289 = extract<47:40>(v21838)
  t290 = extract<39:32>(v21838)
  t291 = extract<31:24>(v21838)
  t292 = extract<23:16>(v21838)
  t293 = extract<15:8>(v21838)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18143c540: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811976c3: mov rbp, rsp
    rbp = v2783;

    // 0x1811976c6: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x1811976cd: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1811976d5: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1811976f5: imul rcx, r11
    rcx = t1;

    // 0x1811976f9: mov r10, rcx
    r10 = v2817;

    // 0x18119770a: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x181197732: mov r8, rsi
    r8 = v2873;

    // 0x18119773c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x18119775c: mov rsi, r11
    rsi = v2805;

    // 0x18119775f: imul rsi, r14
    rsi = t2;

    // 0x181197763: add rsi, rbp
    rsi = t3;

    // 0x181197766: add rsi, -0x3c0
    rsi = t4;

    // 0x18119776d: add rcx, rsi
    rcx = v2912;

    // 0x181197770: sub rcx, rax
    rcx = t5;

    // 0x18119777d: add rsi, rcx
    rsi = t6;

    // 0x181197780: imul rsi, r8
    rsi = v2938;

    // 0x181197784: add rdx, r10
    rdx = v2821;

    // 0x181197787: add rdx, rax
    rdx = t7;

    // 0x1811977a4: xor rcx, qword ptr [r12 + 0x178]
    rcx = t8;

    // 0x1811977b3: add rdx, rsi
    rdx = t9;

    // 0x1811977c0: mov rsi, rdi
    rsi = v2888;

    // 0x1811977c3: mov rcx, rdi
    rcx = v2888;

    // 0x1811977cd: mov r8, rsi
    r8 = v3013;

    // 0x18119780a: mov r9, r8
    r9 = v3032;

    // 0x18119781f: mov r15, r8
    r15 = v3123;

    // 0x181197830: mov r8, r9
    r8 = v3091;

    // 0x181197833: mov r11, r9
    r11 = v3091;

    // 0x18119783d: mov rcx, r8
    rcx = v3156;

    // 0x181197844: mov r14, r8
    r14 = v3156;

    // 0x181197858: mov r10, r11
    r10 = v3147;

    // 0x18119785b: mov r13, r11
    r13 = v3147;

    // 0x181197865: mov rcx, r10
    rcx = v3198;

    // 0x18119786c: mov r11, r10
    r11 = v3198;

    // 0x181197873: shr r11, cl
    r11 = v3213;

    // 0x181197891: mov r15, r14
    r15 = v3234;

    // 0x1811978bc: mov r11, r13
    r11 = v3189;

    // 0x1811978cd: mov rcx, r11
    rcx = v3318;

    // 0x1811978d4: mov r10, r11
    r10 = v3318;

    // 0x1811978e5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1811978f0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811978fc: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181197908: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18119792c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181197938: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181197947: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181197956: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1811979dc: mov r9, r13
    r9 = v3189;

    // 0x1811979e6: mov rcx, r9
    rcx = v3601;

    // 0x1811979ed: mov r10, r9
    r10 = v3601;

    // 0x181197a46: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3123;

    // 0x181197a4d: add rdx, rdi
    rdx = v3735;

    // 0x181197a50: imul rdx, qword ptr [rbp - 0x1d0]
    rdx = v3743;

    // 0x181197a58: mov rdi, rdx
    rdi = v3751;

    // 0x181197ab4: mov r8, rax
    r8 = v3851;

    // 0x181197ab7: mov rax, qword ptr [rbp - 0x70]
    rax = v3070;

    // 0x181197abb: add rax, rdx
    rax = v3822;

    // 0x181197acd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3490;

    // 0x181197add: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x181197ae2: imul r8, rsi
    r8 = v3859;

    // 0x181197af2: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3423;

    // 0x181197b50: mov rsi, r11
    rsi = v4028;

    // 0x181197bc3: mov r9, rdx
    r9 = v4276;

    // 0x181197bdb: mov r14, rcx
    r14 = v4186;

    // 0x181197bef: mov r11, qword ptr [rbp - 0x78]
    r11 = v3490;

    // 0x181197c07: mov r9, qword ptr [rbp - 0x128]
    r9 = v4103;

    // 0x181197c1f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2845;

    // 0x181197c40: mov r9, qword ptr [rbp - 0x38]
    r9 = v3968;

    // 0x181197c56: mov r12, r11
    r12 = v4339;

    // 0x181197d37: mov r8, rdx
    r8 = v4812;

    // 0x181197d3a: xor r8, rsi
    r8 = v4819;

    // 0x181197d41: mov rcx, r8
    rcx = v4830;

    // 0x181197d48: mov rdi, r8
    rdi = v4830;

    // 0x181197d63: mov r9, rdx
    r9 = v4812;

    // 0x181197d66: xor r9, r8
    r9 = v4870;

    // 0x181197d6d: mov rcx, r9
    rcx = v4881;

    // 0x181197d74: mov rsi, r9
    rsi = v4881;

    // 0x181197d92: mov r10, rdx
    r10 = v4812;

    // 0x181197d95: xor r10, r9
    r10 = v4928;

    // 0x181197d9c: mov rcx, r10
    rcx = v4939;

    // 0x181197da3: mov r8, r10
    r8 = v4939;

    // 0x181197dce: xor rdx, rdi
    rdx = v4995;

    // 0x181197dd5: mov rcx, rdx
    rcx = v5004;

    // 0x181197ddc: mov r9, rdx
    r9 = v5004;

    // 0x181197e12: mov r14, r12
    r14 = v4475;

    // 0x181197e18: mov r13, qword ptr [rbp - 0x28]
    r13 = v3890;

    // 0x181197e3c: mov r9, r13
    r9 = v5094;

    // 0x181197e45: mov r13, r12
    r13 = v4475;

    // 0x181197e65: mov r8, rax
    r8 = v5195;

    // 0x181197e93: mov rax, qword ptr [rbp - 0xa0]
    rax = v2845;

    // 0x181197ea0: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4385;

    // 0x181197ed0: mov r14, qword ptr [rbp - 0x38]
    r14 = v3968;

    // 0x181197f91: mov rsi, r13
    rsi = v5164;

    // 0x181197f98: mov r13, qword ptr [rbp - 0x28]
    r13 = v3890;

    // 0x181197f9c: mov rbx, r13
    rbx = v5716;

    // 0x181197fca: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5548;

    // 0x18119802b: mov r14, qword ptr [rbp - 0x30]
    r14 = v5195;

    // 0x1811980c3: mov r8, rdx
    r8 = v6187;

    // 0x1811980c6: xor r8, rsi
    r8 = v6194;

    // 0x1811980cd: mov rcx, r8
    rcx = v6205;

    // 0x1811980d4: mov rdi, r8
    rdi = v6205;

    // 0x1811980eb: mov r11, rdx
    r11 = v6187;

    // 0x1811980ee: xor r11, r9
    r11 = v6241;

    // 0x1811980f5: mov rcx, r11
    rcx = v6252;

    // 0x1811980fc: mov r8, r11
    r8 = v6252;

    // 0x18119811e: mov r9, rdx
    r9 = v6187;

    // 0x181198121: xor r9, rsi
    r9 = v6303;

    // 0x181198128: mov rcx, r9
    rcx = v6314;

    // 0x18119812f: mov r11, r9
    r11 = v6314;

    // 0x18119816a: xor rdx, r8
    rdx = v6386;

    // 0x181198171: mov rcx, rdx
    rcx = v6395;

    // 0x181198178: mov r9, rdx
    r9 = v6395;

    // 0x18119819e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3490;

    // 0x1811981cc: mov rdx, rdi
    rdx = v6485;

    // 0x1811981e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5291;

    // 0x181198226: mov r8, rax
    r8 = v6662;

    // 0x181198229: xor r8, rsi
    r8 = v6669;

    // 0x181198230: mov rcx, r8
    rcx = v6680;

    // 0x181198237: mov r10, r8
    r10 = v6680;

    // 0x18119824b: mov rbx, rax
    rbx = v6662;

    // 0x18119824e: xor rbx, r9
    rbx = v6709;

    // 0x181198255: mov rcx, rbx
    rcx = v6720;

    // 0x18119825c: mov r15, rbx
    r15 = v6720;

    // 0x18119828e: mov r9, rax
    r9 = v6662;

    // 0x181198291: xor r9, r8
    r9 = v6787;

    // 0x181198298: mov rcx, r9
    rcx = v6798;

    // 0x18119829f: mov rbx, r9
    rbx = v6798;

    // 0x1811982cd: xor rax, rsi
    rax = v6861;

    // 0x1811982d4: mov rcx, rax
    rcx = v6870;

    // 0x1811982db: mov r9, rax
    r9 = v6870;

    // 0x18119830b: mov rax, qword ptr [rbp - 0x98]
    rax = v5776;

    // 0x181198319: mov rdx, rax
    rdx = v6953;

    // 0x18119833b: mov r9, qword ptr [rbp - 0x128]
    r9 = v4103;

    // 0x181198369: mov r15, qword ptr [rbp - 0x120]
    r15 = v4314;

    // 0x18119839e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5548;

    // 0x181198409: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2845;

    // 0x18119846d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3490;

    // 0x181198471: mov rax, rsi
    rax = v7513;

    // 0x181198478: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3890;

    // 0x18119847c: mov rcx, rdx
    rcx = v7524;

    // 0x18119848c: mov r13, rsi
    r13 = v7513;

    // 0x18119848f: mov r14, rsi
    r14 = v7513;

    // 0x1811984a1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3968;

    // 0x1811984a5: mov rax, rdi
    rax = v7576;

    // 0x1811984b3: mov rcx, rdx
    rcx = v7524;

    // 0x1811984b6: mov rsi, rdx
    rsi = v7524;

    // 0x1811984de: mov rdx, rdi
    rdx = v7576;

    // 0x1811984ec: mov rdx, rdi
    rdx = v7576;

    // 0x1811984fa: mov rdx, rsi
    rdx = v7600;

    // 0x1811984fd: mov rdi, rsi
    rdi = v7600;

    // 0x1811985ed: mov r14, rax
    r14 = v8055;

    // 0x1811985f0: xor r14, r11
    r14 = v8062;

    // 0x1811985f7: mov rcx, r14
    rcx = v8073;

    // 0x1811985fe: mov r8, r14
    r8 = v8073;

    // 0x181198612: mov r12, rax
    r12 = v8055;

    // 0x181198615: xor r12, r15
    r12 = v8102;

    // 0x18119861c: mov rcx, r12
    rcx = v8113;

    // 0x181198623: mov r10, r12
    r10 = v8113;

    // 0x181198655: mov r14, rax
    r14 = v8055;

    // 0x181198658: xor r14, r8
    r14 = v8180;

    // 0x18119865f: mov rcx, r14
    rcx = v8191;

    // 0x181198666: mov r15, r14
    r15 = v8191;

    // 0x181198694: xor rax, r11
    rax = v8254;

    // 0x18119869b: mov rcx, rax
    rcx = v8263;

    // 0x1811986a2: mov r14, rax
    r14 = v8263;

    // 0x1811986cb: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6467;

    // 0x181198740: mov r12, qword ptr [rbp - 0x38]
    r12 = v3968;

    // 0x181198744: mov rax, r12
    rax = v8504;

    // 0x181198752: mov rcx, rdi
    rcx = v7700;

    // 0x181198759: mov r11, qword ptr [rbp - 0x78]
    r11 = v3490;

    // 0x18119875d: mov rax, r11
    rax = v8535;

    // 0x181198821: mov r10, rdi
    r10 = v7700;

    // 0x181198824: mov r14, rdi
    r14 = v7700;

    // 0x18119882b: mov rax, r11
    rax = v8535;

    // 0x181198844: mov rbx, rsi
    rbx = v8890;

    // 0x181198869: mov rax, r12
    rax = v8504;

    // 0x181198882: mov rsi, r11
    rsi = v8535;

    // 0x181198889: mov rax, r12
    rax = v8504;

    // 0x181198897: mov rax, r10
    rax = v8852;

    // 0x18119889a: mov rdi, r10
    rdi = v8852;

    // 0x1811988e9: mov rcx, r12
    rcx = v8504;

    // 0x1811988f7: mov r12, rdi
    r12 = v9033;

    // 0x1811988fa: mov r15, rdi
    r15 = v9033;

    // 0x181198901: mov rcx, r11
    rcx = v8535;

    // 0x181198926: mov r9, rsi
    r9 = v9243;

    // 0x18119895e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3477;

    // 0x18119896f: mov rsi, r15
    rsi = v9182;

    // 0x181198976: mov r15, qword ptr [rbp - 0x38]
    r15 = v3968;

    // 0x18119899a: mov r8, r15
    r8 = v9393;

    // 0x1811989e4: mov r11, qword ptr [rbp - 0x238]
    r11 = v8890;

    // 0x181198a8d: mov r10, r9
    r10 = v9801;

    // 0x181198a90: xor r10, rax
    r10 = v9808;

    // 0x181198a97: mov rcx, r10
    rcx = v9819;

    // 0x181198a9e: mov r11, r10
    r11 = v9819;

    // 0x181198ab2: mov r8, r9
    r8 = v9801;

    // 0x181198ab5: xor r8, rax
    r8 = v9848;

    // 0x181198abc: mov rcx, r8
    rcx = v9859;

    // 0x181198ac3: mov rdx, r8
    rdx = v9859;

    // 0x181198ad7: mov rdi, r9
    rdi = v9801;

    // 0x181198ada: xor rdi, rax
    rdi = v9888;

    // 0x181198ae1: mov rcx, rdi
    rcx = v9899;

    // 0x181198ae8: mov rsi, rdi
    rsi = v9899;

    // 0x181198afc: xor r9, r12
    r9 = v9928;

    // 0x181198b03: mov rcx, r9
    rcx = v9937;

    // 0x181198b0a: mov r14, r9
    r14 = v9937;

    // 0x181198b14: mov r15, qword ptr [rbp - 0x28]
    r15 = v3890;

    // 0x181198b18: mov rax, qword ptr [rbp - 0x38]
    rax = v3968;

    // 0x181198b21: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x181198b25: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3477;

    // 0x181198b40: mov r15, rax
    r15 = v9988;

    // 0x181198c1b: mov rdx, r9
    rdx = v10279;

    // 0x181198c1e: xor rdx, rax
    rdx = v10286;

    // 0x181198c25: mov rcx, rdx
    rcx = v10297;

    // 0x181198c2c: mov r14, rdx
    r14 = v10297;

    // 0x181198c40: mov r10, r9
    r10 = v10279;

    // 0x181198c43: xor r10, rsi
    r10 = v10326;

    // 0x181198c4a: mov rcx, r10
    rcx = v10337;

    // 0x181198c51: mov r15, r10
    r15 = v10337;

    // 0x181198c65: mov rbx, r9
    rbx = v10279;

    // 0x181198c68: xor rbx, r8
    rbx = v10366;

    // 0x181198c6f: mov rcx, rbx
    rcx = v10377;

    // 0x181198c76: mov r12, rbx
    r12 = v10377;

    // 0x181198c8a: xor r9, r13
    r9 = v10406;

    // 0x181198c91: mov rcx, r9
    rcx = v10415;

    // 0x181198c98: mov rax, r9
    rax = v10415;

    // 0x181198d0a: mov rax, qword ptr [rbp - 0x80]
    rax = v9319;

    // 0x181198d15: mov rsi, rax
    rsi = v10572;

    // 0x181198d25: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v8755;

    // 0x181198d6d: mov r10, qword ptr [rbp - 0x2c8]
    r10 = v8788;

    // 0x181198d7a: mov r9, qword ptr [rbp - 0x328]
    r9 = v9124;

    // 0x181198da4: mov r9, qword ptr [rbp - 0x330]
    r9 = v8632;

    // 0x181198de5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6467;

    // 0x181198df7: mov rax, qword ptr [rbp - 0xa0]
    rax = v2845;

    // 0x181198e38: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8485;

    // 0x181198e52: mov rax, rsi
    rax = v11065;

    // 0x181198f03: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3968;

    // 0x181198f09: mov rax, qword ptr [rbp - 0x88]
    rax = v3477;

    // 0x181198f15: mov r10, rsi
    r10 = v11329;

    // 0x181198f18: mov r15, rax
    r15 = v11333;

    // 0x181198f23: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3423;

    // 0x181198f47: mov rdx, r10
    rdx = v11344;

    // 0x181198f80: mov r14, r10
    r14 = v11344;

    // 0x181198f93: mov r8, qword ptr [rbp - 0x90]
    r8 = v3983;

    // 0x181198fbd: mov r9, r8
    r9 = v11573;

    // 0x181198feb: mov r8, qword ptr [rbp - 0x110]
    r8 = v4448;

    // 0x181199047: mov r11, qword ptr [rbp - 0x58]
    r11 = v4137;

    // 0x181199091: mov rdi, r11
    rdi = v11777;

    // 0x18119909a: mov r9, rdi
    r9 = v11889;

    // 0x181199136: mov r8, r13
    r8 = v12138;

    // 0x181199139: xor r8, rax
    r8 = v12145;

    // 0x181199140: mov rcx, r8
    rcx = v12156;

    // 0x181199147: mov rdi, r8
    rdi = v12156;

    // 0x18119915b: mov r10, r13
    r10 = v12138;

    // 0x18119915e: xor r10, rax
    r10 = v12185;

    // 0x181199165: mov rcx, r10
    rcx = v12196;

    // 0x18119916c: mov r11, r10
    r11 = v12196;

    // 0x181199180: mov rdx, r13
    rdx = v12138;

    // 0x181199183: xor rdx, r15
    rdx = v12225;

    // 0x18119918a: mov rcx, rdx
    rcx = v12236;

    // 0x181199191: mov r12, rdx
    r12 = v12236;

    // 0x1811991a5: xor r13, r14
    r13 = v12265;

    // 0x1811991ac: mov rcx, r13
    rcx = v12274;

    // 0x1811991b3: mov rax, r13
    rax = v12274;

    // 0x1811991ce: mov r9, qword ptr [rbp - 0x88]
    r9 = v3477;

    // 0x181199273: mov rax, qword ptr [rbp - 0xe0]
    rax = v11738;

    // 0x181199284: mov rsi, rax
    rsi = v12557;

    // 0x1811992ac: mov r13, qword ptr [rbp - 0x130]
    r13 = v5432;

    // 0x1811992b9: mov r15, r9
    r15 = v12339;

    // 0x1811992cf: mov r9, qword ptr [rbp - 0x40]
    r9 = v5396;

    // 0x181199330: mov r12, qword ptr [rbp - 0x108]
    r12 = v5595;

    // 0x181199358: mov rdi, r13
    rdi = v12667;

    // 0x181199376: mov r10, r12
    r10 = v12835;

    // 0x181199390: mov r9, rdi
    r9 = v12979;

    // 0x18119939e: mov r11, qword ptr [rbp - 0x228]
    r11 = v5832;

    // 0x1811993be: mov rax, qword ptr [rbp - 0x40]
    rax = v5396;

    // 0x1811993f5: mov rax, qword ptr [rbp - 0x288]
    rax = v12724;

    // 0x181199497: mov rbx, r11
    rbx = v13373;

    // 0x18119949a: xor rbx, rax
    rbx = v13380;

    // 0x1811994a1: mov rcx, rbx
    rcx = v13391;

    // 0x1811994a8: mov rsi, rbx
    rsi = v13391;

    // 0x1811994af: shr rsi, cl
    rsi = v13406;

    // 0x1811994bc: mov r9, r11
    r9 = v13373;

    // 0x1811994bf: xor r9, rax
    r9 = v13420;

    // 0x1811994c6: mov rcx, r9
    rcx = v13431;

    // 0x1811994cd: mov rdx, r9
    rdx = v13431;

    // 0x1811994e1: mov r8, r11
    r8 = v13373;

    // 0x1811994e4: xor r8, r13
    r8 = v13460;

    // 0x1811994eb: mov rcx, r8
    rcx = v13471;

    // 0x1811994f2: mov rdi, r8
    rdi = v13471;

    // 0x181199506: xor r11, r12
    r11 = v13500;

    // 0x18119950d: mov rcx, r11
    rcx = v13509;

    // 0x181199514: mov r10, r11
    r10 = v13509;

    // 0x181199526: mov r15, qword ptr [rbp - 0x38]
    r15 = v3968;

    // 0x18119960b: mov rsi, qword ptr [rbp - 0x280]
    rsi = v11553;

    // 0x18119962a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11573;

    // 0x181199659: mov r8, rax
    r8 = v13929;

    // 0x18119965f: mov r14, rdi
    r14 = v13939;

    // 0x181199669: mov rax, qword ptr [rbp - 0x1b8]
    rax = v12789;

    // 0x181199679: mov r11, rax
    r11 = v13969;

    // 0x1811996e8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12592;

    // 0x181199716: mov rax, qword ptr [rbp - 0xa0]
    rax = v2845;

    // 0x18119973e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11718;

    // 0x18119977c: mov rax, qword ptr [rbp - 0x188]
    rax = v12958;

    // 0x1811997cb: mov rdx, rsi
    rdx = v14465;

    // 0x1811997ce: xor rdx, rax
    rdx = v14472;

    // 0x1811997d5: mov rcx, rdx
    rcx = v14483;

    // 0x1811997dc: mov rdi, rdx
    rdi = v14483;

    // 0x1811997f0: mov r10, rsi
    r10 = v14465;

    // 0x1811997f3: xor r10, r12
    r10 = v14512;

    // 0x1811997fa: mov rcx, r10
    rcx = v14523;

    // 0x181199801: mov r8, r10
    r8 = v14523;

    // 0x181199815: mov r11, rsi
    r11 = v14465;

    // 0x181199818: xor r11, rbx
    r11 = v14552;

    // 0x18119981f: mov rcx, r11
    rcx = v14563;

    // 0x181199826: mov r15, r11
    r15 = v14563;

    // 0x18119983a: xor rsi, r9
    rsi = v14592;

    // 0x181199841: mov rcx, rsi
    rcx = v14601;

    // 0x181199848: mov rax, rsi
    rax = v14601;

    // 0x1811998df: mov rsi, qword ptr [rbp - 0x198]
    rsi = v12611;

    // 0x1811998ee: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12592;

    // 0x1811998fa: mov rax, rsi
    rax = v14847;

    // 0x18119991b: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v8611;

    // 0x181199926: mov rax, qword ptr [rbp - 0x2c8]
    rax = v8788;

    // 0x18119996e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11718;

    // 0x181199981: mov r11, qword ptr [rbp - 0xe0]
    r11 = v11738;

    // 0x1811999da: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3423;

    // 0x181199a28: mov r14, qword ptr [rbp - 0x90]
    r14 = v13993;

    // 0x181199a7e: mov r8, qword ptr [rbp - 0x88]
    r8 = v3477;

    // 0x181199a85: mov rdx, r8
    rdx = v15412;

    // 0x181199a8c: mov rax, qword ptr [rbp - 0x230]
    rax = v7580;

    // 0x181199a9a: mov rdi, rax
    rdi = v15429;

    // 0x181199aa2: mov r14, rax
    r14 = v15440;

    // 0x181199ac0: mov rsi, r8
    rsi = v15412;

    // 0x181199ac3: mov rax, r8
    rax = v15412;

    // 0x181199aca: mov r12, qword ptr [rbp - 0x200]
    r12 = v8508;

    // 0x181199b1d: mov rdi, rax
    rdi = v15497;

    // 0x181199b24: mov r15, qword ptr [rbp - 0x178]
    r15 = v7680;

    // 0x181199b71: mov r11, r15
    r11 = v15631;

    // 0x181199b93: mov r14, r9
    r14 = v15795;

    // 0x181199b9d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3477;

    // 0x181199ba8: mov r10, qword ptr [rbp - 0x180]
    r10 = v7660;

    // 0x181199bfa: mov rax, qword ptr [rbp - 0xb0]
    rax = v15440;

    // 0x181199ca8: mov rdx, rdi
    rdx = v16200;

    // 0x181199cab: xor rdx, rax
    rdx = v16207;

    // 0x181199cb2: mov rcx, rdx
    rcx = v16218;

    // 0x181199cb9: mov r8, rdx
    r8 = v16218;

    // 0x181199ccd: mov rbx, rdi
    rbx = v16200;

    // 0x181199cd0: xor rbx, rax
    rbx = v16247;

    // 0x181199cd7: mov rcx, rbx
    rcx = v16258;

    // 0x181199cde: mov r9, rbx
    r9 = v16258;

    // 0x181199cf2: mov r14, rdi
    r14 = v16200;

    // 0x181199cf5: xor r14, rsi
    r14 = v16287;

    // 0x181199cfc: mov rcx, r14
    rcx = v16298;

    // 0x181199d03: mov r15, r14
    r15 = v16298;

    // 0x181199d17: xor rdi, r12
    rdi = v16327;

    // 0x181199d1e: mov rcx, rdi
    rcx = v16336;

    // 0x181199d25: mov r13, rdi
    r13 = v16336;

    // 0x181199d37: mov r11, qword ptr [rbp - 0x38]
    r11 = v13554;

    // 0x181199de6: mov rax, qword ptr [rbp - 0x18]
    rax = v5291;

    // 0x181199dea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v15795;

    // 0x181199dfe: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3477;

    // 0x181199e05: mov r8, rdi
    r8 = v16641;

    // 0x181199e0c: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v8966;

    // 0x181199e4e: mov rax, rdi
    rax = v16641;

    // 0x181199e51: mov r14, rdi
    r14 = v16641;

    // 0x181199e58: mov r15, qword ptr [rbp - 0x170]
    r15 = v9013;

    // 0x181199eac: mov r10, r14
    r10 = v16746;

    // 0x181199eaf: mov rdx, r14
    rdx = v16746;

    // 0x181199eb6: mov r14, qword ptr [rbp - 0x208]
    r14 = v9162;

    // 0x181199efa: mov r9, r14
    r9 = v16886;

    // 0x181199f18: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v9444;

    // 0x181199feb: mov rax, qword ptr [rbp - 0x38]
    rax = v13554;

    // 0x18119a043: mov r10, r9
    r10 = v17507;

    // 0x18119a046: xor r10, rax
    r10 = v17514;

    // 0x18119a04d: mov rcx, r10
    rcx = v17525;

    // 0x18119a054: mov rbx, r10
    rbx = v17525;

    // 0x18119a068: mov r8, r9
    r8 = v17507;

    // 0x18119a06b: xor r8, r13
    r8 = v17554;

    // 0x18119a072: mov rcx, r8
    rcx = v17565;

    // 0x18119a079: mov rax, r8
    rax = v17565;

    // 0x18119a08d: mov rdi, r9
    rdi = v17507;

    // 0x18119a090: xor rdi, r15
    rdi = v17594;

    // 0x18119a097: mov rcx, rdi
    rcx = v17605;

    // 0x18119a09e: mov rsi, rdi
    rsi = v17605;

    // 0x18119a0b2: xor r9, r14
    r9 = v17634;

    // 0x18119a0b9: mov rcx, r9
    rcx = v17643;

    // 0x18119a0c0: mov rdx, r9
    rdx = v17643;

    // 0x18119a12f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17400;

    // 0x18119a13c: mov rdx, rcx
    rdx = v17791;

    // 0x18119a17c: mov rdi, rbx
    rdi = v17891;

    // 0x18119a17f: xor rdi, r10
    rdi = v17898;

    // 0x18119a186: mov rcx, rdi
    rcx = v17909;

    // 0x18119a18d: mov rdx, rdi
    rdx = v17909;

    // 0x18119a1a1: mov rsi, rbx
    rsi = v17891;

    // 0x18119a1a4: xor rsi, r14
    rsi = v17938;

    // 0x18119a1ab: mov rcx, rsi
    rcx = v17949;

    // 0x18119a1b2: mov r8, rsi
    r8 = v17949;

    // 0x18119a1c6: mov r15, rbx
    r15 = v17891;

    // 0x18119a1c9: xor r15, r11
    r15 = v17978;

    // 0x18119a1d0: mov rcx, r15
    rcx = v17989;

    // 0x18119a1d7: mov r12, r15
    r12 = v17989;

    // 0x18119a1eb: xor rbx, r13
    rbx = v18018;

    // 0x18119a1f2: mov rcx, rbx
    rcx = v18027;

    // 0x18119a1f9: mov rax, rbx
    rax = v18027;

    // 0x18119a261: mov rax, qword ptr [rbp - 0x138]
    rax = v17007;

    // 0x18119a26f: mov rdx, rax
    rdx = v18182;

    // 0x18119a283: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v15732;

    // 0x18119a29e: mov r14, qword ptr [rbp - 0x38]
    r14 = v17400;

    // 0x18119a2d5: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v16839;

    // 0x18119a342: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3477;

    // 0x18119a35a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2845;

    // 0x18119a3a0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16618;

    // 0x18119a3c3: mov rax, qword ptr [rbp - 0x130]
    rax = v13937;

    // 0x18119a418: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15795;

    // 0x18119a467: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3423;

    // 0x18119a4e4: mov r9, qword ptr [rbp - 0x70]
    r9 = v3070;

    // 0x18119a4e8: mov r10, r9
    r10 = v19105;

    // 0x18119a4eb: xor r10, rcx
    r10 = v19103;

    // 0x18119a4f2: mov rcx, r10
    rcx = v19116;

    // 0x18119a4f9: mov r13, r10
    r13 = v19116;

    // 0x18119a50d: mov r15, r9
    r15 = v19105;

    // 0x18119a510: xor r15, r14
    r15 = v19145;

    // 0x18119a517: mov rcx, r15
    rcx = v19156;

    // 0x18119a51e: mov r12, r15
    r12 = v19156;

    // 0x18119a532: mov rdx, r9
    rdx = v19105;

    // 0x18119a535: xor rdx, rdi
    rdx = v19185;

    // 0x18119a53c: mov rcx, rdx
    rcx = v19196;

    // 0x18119a543: mov rax, rdx
    rax = v19196;

    // 0x18119a55a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18960;

    // 0x18119a564: mov r11, qword ptr [rbp - 0x18]
    r11 = v18997;

    // 0x18119a57f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2845;

    // 0x18119a598: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v2873;

    // 0x18119a5ea: mov r11, qword ptr [rbp - 0x218]
    r11 = v3822;

    // 0x18119a60a: mov rdi, r9
    rdi = v19105;

    // 0x18119a60d: mov r8, r9
    r8 = v19105;

    // 0x18119a610: xor r8, rdx
    r8 = v19449;

    // 0x18119a617: mov rcx, r8
    rcx = v19462;

    // 0x18119a61e: mov r9, r8
    r9 = v19462;

    // 0x18119a628: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3871;

    // 0x18119a62c: mov r14, qword ptr [rbp - 0x210]
    r14 = v3917;

    // 0x18119a663: mov rdx, r11
    rdx = v19414;

    // 0x18119a674: lea rcx, [rdx + r10]
    rcx = v19410;

    // 0x18119a678: sub rax, rdx
    rax = v19570;

    // 0x18119a67b: imul rax, rbx
    rax = v19580;

    // 0x18119a67f: mov r12, rbx
    r12 = v19329;

    // 0x18119a690: mov rdx, rcx
    rdx = v19594;

    // 0x18119a693: mov r15, rcx
    r15 = v19594;

    // 0x18119a69d: mov rcx, rdx
    rcx = v19609;

    // 0x18119a6a4: mov r9, rdx
    r9 = v19609;

    // 0x18119a6b8: mov r8, r15
    r8 = v19600;

    // 0x18119a6c2: mov rcx, r8
    rcx = v19649;

    // 0x18119a6c9: mov r14, r8
    r14 = v19649;

    // 0x18119a6dd: mov r11, r15
    r11 = v19600;

    // 0x18119a6e7: mov rcx, r11
    rcx = v19689;

    // 0x18119a6ee: mov rbx, r11
    rbx = v19689;

    // 0x18119a742: mov rsi, r15
    rsi = v19600;

    // 0x18119a753: mov rcx, rsi
    rcx = v19821;

    // 0x18119a75a: mov r10, rsi
    r10 = v19821;

    // 0x18119a794: mov rdx, r15
    rdx = v19600;

    // 0x18119a79e: mov rcx, rdx
    rcx = v19908;

    // 0x18119a7a5: mov rsi, rdx
    rsi = v19908;

    // 0x18119a7ac: shr rsi, cl
    rsi = v19923;

    // 0x18119a7d5: mov r11, rdi
    r11 = v19451;

    // 0x18119a7df: xor r11, rax
    r11 = v19974;

    // 0x18119a7e6: mov rcx, r11
    rcx = v19989;

    // 0x18119a7ed: mov rdi, r11
    rdi = v19989;

    // 0x18119a815: mov r12, qword ptr [rbp - 0x338]
    r12 = v3189;

    // 0x18119a81c: mov rsi, r12
    rsi = v20042;

    // 0x18119a826: mov rcx, rsi
    rcx = v20053;

    // 0x18119a82d: mov rax, rsi
    rax = v20053;

    // 0x18119a841: mov r15, r12
    r15 = v20042;

    // 0x18119a84b: mov rcx, r15
    rcx = v20093;

    // 0x18119a852: mov r9, r15
    r9 = v20093;

    // 0x18119a884: sub rdi, r8
    rdi = v20153;

    // 0x18119a89c: add rdx, r8
    rdx = v20171;

    // 0x18119a8c5: sub rcx, rdx
    rcx = v20240;

    // 0x18119a8c8: imul rcx, r10
    rcx = v20242;

    // 0x18119a8f7: mov rdx, r12
    rdx = v20042;

    // 0x18119a901: mov rcx, rdx
    rcx = v20311;

    // 0x18119a908: mov rsi, rdx
    rsi = v20311;

    // 0x18119a944: mov rdx, r12
    rdx = v20042;

    // 0x18119a94e: mov rcx, rdx
    rcx = v20402;

    // 0x18119a955: mov rsi, rdx
    rsi = v20402;

    // 0x18119a98e: mov r14, r12
    r14 = v20042;

    // 0x18119a998: mov rcx, r14
    rcx = v20486;

    // 0x18119a99f: mov rsi, r14
    rsi = v20486;

    // 0x18119a9ba: mov rcx, r12
    rcx = v20524;

    // 0x18119a9c1: mov rdi, r12
    rdi = v20524;

    // 0x18119a9cb: mov rax, qword ptr [rbp - 0x2e8]
    rax = v3799;

    // 0x18119a9ec: mov r8, qword ptr [rbp - 0x298]
    r8 = v3371;

    // 0x18119a9f3: mov rax, r8
    rax = v20577;

    // 0x18119a9f6: xor rax, rcx
    rax = t10;

    // 0x18119a9f9: imul rax, rcx
    rax = t11;

    // 0x18119a9fd: mov rcx, rax
    rcx = v20588;

    // 0x18119aa00: shr rcx, 0x3c
    rcx = t12;

    // 0x18119aa04: mov r13, rax
    r13 = v20588;

    // 0x18119aa07: shr r13, 0x20
    r13 = t13;

    // 0x18119aa0b: shr r13, cl
    r13 = t14;

    // 0x18119aa18: mov r10, r8
    r10 = v20577;

    // 0x18119aa1b: xor r10, r15
    r10 = t15;

    // 0x18119aa1e: imul r10, r15
    r10 = t16;

    // 0x18119aa22: mov rcx, r10
    rcx = v20628;

    // 0x18119aa25: shr rcx, 0x3c
    rcx = t17;

    // 0x18119aa29: mov rdx, r10
    rdx = v20628;

    // 0x18119aa2c: shr rdx, 0x20
    rdx = t18;

    // 0x18119aa30: shr rdx, cl
    rdx = t19;

    // 0x18119aa3e: mov rbx, rcx
    rbx = v20666;

    // 0x18119aa48: mov rcx, rsi
    rcx = v20508;

    // 0x18119aa66: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20197;

    // 0x18119aa6a: sub rcx, rsi
    rcx = v20701;

    // 0x18119aa6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v20250;

    // 0x18119aa81: mov rcx, rdi
    rcx = v20546;

    // 0x18119aaa7: sub rcx, rsi
    rcx = v20764;

    // 0x18119aaad: sub rcx, r9
    rcx = v20794;

    // 0x18119aabd: mov rcx, qword ptr [rbp - 0x350]
    rcx = v3358;

    // 0x18119aac4: lea r11, [rsi + rcx]
    r11 = v20820;

    // 0x18119aac8: lea rcx, [r14 + r9]
    rcx = v20729;

    // 0x18119aacf: mov r12, qword ptr [rbp - 0x2d0]
    r12 = v3711;

    // 0x18119aae8: add rcx, rsi
    rcx = v20824;

    // 0x18119aaeb: add rcx, rbx
    rcx = v20858;

    // 0x18119aafb: xor r13, rax
    r13 = t20;

    // 0x18119ab08: imul r13, rax
    r13 = t21;

    // 0x18119ab0c: xor rdx, r10
    rdx = t22;

    // 0x18119ab0f: imul rdx, r15
    rdx = t23;

    // 0x18119ab13: add r11, rbx
    r11 = v20826;

    // 0x18119ab16: mov r15, qword ptr [rbp - 0x1e8]
    r15 = v20562;

    // 0x18119ab1d: imul r14, r15
    r14 = v20876;

    // 0x18119ab24: xor r13, rdx
    r13 = t24;

    // 0x18119ab3e: mov rsi, r8
    rsi = v20577;

    // 0x18119ab41: sete dil
    rdi = t25;

    // 0x18119ab4c: xor rsi, rax
    rsi = t26;

    // 0x18119ab4f: imul rsi, rax
    rsi = t27;

    // 0x18119ab53: mov rcx, rsi
    rcx = v20964;

    // 0x18119ab56: shr rcx, 0x3c
    rcx = t28;

    // 0x18119ab5a: mov r10, rsi
    r10 = v20964;

    // 0x18119ab5d: shr r10, 0x20
    r10 = t29;

    // 0x18119ab61: shr r10, cl
    r10 = t30;

    // 0x18119ab64: xor r10, rsi
    r10 = t31;

    // 0x18119ab67: imul r10, rax
    r10 = t32;

    // 0x18119ab6b: xor r10, rdx
    r10 = t33;

    // 0x18119ab85: mov rsi, r8
    rsi = v20577;

    // 0x18119ab88: sete r13b
    r13 = t34;

    // 0x18119ab93: xor rsi, rax
    rsi = t35;

    // 0x18119ab96: imul rsi, rax
    rsi = t36;

    // 0x18119ab9a: mov rcx, rsi
    rcx = v21038;

    // 0x18119ab9d: shr rcx, 0x3c
    rcx = t37;

    // 0x18119aba1: mov r10, rsi
    r10 = v21038;

    // 0x18119aba4: shr r10, 0x20
    r10 = t38;

    // 0x18119aba8: shr r10, cl
    r10 = t39;

    // 0x18119abab: xor r10, rsi
    r10 = t40;

    // 0x18119abae: imul r10, rax
    r10 = t41;

    // 0x18119abb2: xor r10, rdx
    r10 = t42;

    // 0x18119abc2: sete cl
    rcx = t43;

    // 0x18119abcb: mov eax, r13d
    rax = t44;

    // 0x18119abce: and al, dil
    rax = t45;

    // 0x18119abd1: and al, cl
    rax = t46;

    // 0x18119abd3: movzx edi, al
    rdi = t47;

    // 0x18119abe0: xor r8, rsi
    r8 = t48;

    // 0x18119abe3: imul r8, rsi
    r8 = t49;

    // 0x18119abe7: mov rcx, r8
    rcx = v21131;

    // 0x18119abea: shr rcx, 0x3c
    rcx = t50;

    // 0x18119abee: mov rax, r8
    rax = v21131;

    // 0x18119abf1: shr rax, 0x20
    rax = t51;

    // 0x18119abf5: shr rax, cl
    rax = t52;

    // 0x18119abf8: mov cl, byte ptr [rbp - 0x2a0]
    rcx = t53;

    // 0x18119abfe: or cl, byte ptr [rbp - 0xd0]
    rcx = t54;

    // 0x18119ac07: xor rax, r8
    rax = t55;

    // 0x18119ac0a: imul rax, rsi
    rax = t56;

    // 0x18119ac0e: xor rax, rdx
    rax = t57;

    // 0x18119ac11: sub rax, qword ptr [rbp - 0x18]
    rax = v21182;

    // 0x18119ac15: sub rax, qword ptr [rbp - 0x10]
    rax = t58;

    // 0x18119ac19: sub rax, r9
    rax = v21197;

    // 0x18119ac1c: sub rax, rbx
    rax = v21205;

    // 0x18119ac1f: sub rax, r14
    rax = t59;

    // 0x18119ac2c: add rdx, rax
    rdx = t60;

    // 0x18119ac2f: and edi, dword ptr [rbp - 0x2e8]
    rdi = t61;

    // 0x18119ac35: imul rdx, rdi
    rdx = t62;

    // 0x18119ac39: mov r9, rdi
    r9 = v21240;

    // 0x18119ac3c: add rdx, r11
    rdx = t63;

    // 0x18119ac50: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2845;

    // 0x18119ac5a: mov rsi, qword ptr [rbp - 0x340]
    rsi = v3397;

    // 0x18119ac61: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v3384;

    // 0x18119ac68: sub rdx, rsi
    rdx = t64;

    // 0x18119ac6b: sub rdx, rax
    rdx = t65;

    // 0x18119ac6e: mov r8, rdx
    r8 = v21295;

    // 0x18119ac7b: add rdx, r8
    rdx = t66;

    // 0x18119ac91: or rcx, r9
    rcx = v21251;

    // 0x18119ac9b: imul rdx, rcx
    rdx = t67;

    // 0x18119ac9f: add r8, rdx
    r8 = t68;

    // 0x18119acb6: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v3436;

    // 0x18119acbd: mov rdi, rsi
    rdi = v21283;

    // 0x18119acc0: sub rdx, rsi
    rdx = t69;

    // 0x18119acc3: sub rdx, rax
    rdx = t70;

    // 0x18119acc6: mov rsi, rdx
    rsi = v21402;

    // 0x18119acd3: add rdx, rsi
    rdx = t71;

    // 0x18119ace6: imul rdx, rcx
    rdx = t72;

    // 0x18119acea: add rsi, rdx
    rsi = t73;

    // 0x18119acf4: mov rax, qword ptr [rbp - 0x2d8]
    rax = v3449;

    // 0x18119acfb: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v2985;

    // 0x18119ad02: sub rax, rdx
    rax = t74;

    // 0x18119ad05: imul rax, rcx
    rax = t75;

    // 0x18119ad09: add rax, rdx
    rax = t76;

    // 0x18119ad13: mov r10, qword ptr [rbp - 0x2e0]
    r10 = v3462;

    // 0x18119ad1a: mov r13, qword ptr [rbp - 0x68]
    r13 = v19600;

    // 0x18119ad1e: sub r10, r13
    r10 = t77;

    // 0x18119ad21: mov rax, qword ptr [rbp - 0x208]
    rax = v20666;

    // 0x18119ad28: or rax, r12
    rax = v20836;

    // 0x18119ad32: or rax, qword ptr [rbp - 0x178]
    rax = v20027;

    // 0x18119ad40: mov rdi, r15
    rdi = v20916;

    // 0x18119ad43: or rdi, r9
    rdi = t78;

    // 0x18119ad46: or rdi, rax
    rdi = t79;

    // 0x18119ad5d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19522;

    // 0x18119ad7b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3070;

    // 0x18119ad7f: mov rdx, r8
    rdx = v21609;

    // 0x18119ad82: xor rdx, rax
    rdx = v21607;

    // 0x18119ad89: mov rcx, rdx
    rcx = v21620;

    // 0x18119ad90: mov r14, rdx
    r14 = v21620;

    // 0x18119ad97: shr r14, cl
    r14 = v21635;

    // 0x18119ada4: xor r8, rsi
    r8 = v21649;

    // 0x18119adab: mov rcx, r8
    rcx = v21658;

    // 0x18119adb2: mov r15, r8
    r15 = v21658;

    // 0x18119adb5: mov r9, r8
    r9 = v21658;

    // 0x18119adc5: or rcx, rdi
    rcx = t80;

    // 0x18119adc8: mov r8, r10
    r8 = v21502;

    // 0x18119adcb: imul r8, rcx
    r8 = t81;

    // 0x18119adcf: add r8, r13
    r8 = t82;

    // 0x18119ade6: imul r8, qword ptr [rbp - 0x1a8]
    r8 = t83;

    // 0x18119adee: imul r8, rcx
    r8 = t84;

    // 0x18119adf2: add r8, qword ptr [rbp - 0x1a0]
    r8 = t85;

    // 0x18119ae0a: mov r10, qword ptr [rbp - 0x118]
    r10 = v2807;

    // 0x18119ae1f: add r8, rcx
    r8 = v21774;

    // 0x18119ae22: mov r11, qword ptr [rbp - 0x180]
    r11 = v20122;

    // 0x18119ae29: or r11, qword ptr [rbp - 0xa8]
    r11 = v19544;

    // 0x18119ae3b: sub rcx, r8
    rcx = v21774;

    // 0x18119ae3e: imul rcx, rdi
    rcx = t86;

    // 0x18119ae42: add r8, r10
    r8 = v21768;

    // 0x18119ae4f: add rdi, r8
    rdi = v21828;

    // 0x18119ae52: add rdi, rcx
    rdi = t87;

    // 0x18119aeb4: mov r9, rcx
    r9 = v21993;

    // 0x18119af45: mov rsi, rdi
    rsi = v22218;

    // 0x18119af4f: mov rcx, rsi
    rcx = v22236;

    // 0x18119af56: mov rdx, rsi
    rdx = v22236;

    // 0x18119af6a: mov r10, rdi
    r10 = v22218;

    // 0x18119af70: imul r10, rcx
    r10 = 0xdcf997b7c12fbdd4;

    // 0x18119af74: mov rcx, r10
    rcx = v22276;

    // 0x18119af7b: mov r11, r10
    r11 = v22276;

    // 0x18119af8f: mov r15, rdi
    r15 = v22218;

    // 0x18119af95: imul r15, r9
    r15 = 0x8442f8a7d4527af0;

    // 0x18119af99: mov rcx, r15
    rcx = v22316;

    // 0x18119afa0: mov r12, r15
    r12 = v22316;

    // 0x18119afed: mov rcx, rdi
    rcx = v22435;

    // 0x18119aff4: mov rax, rdi
    rax = v22435;

    // 0x18119b020: xor r11, rdx
    r11 = 0xd10372da0b05075;

    // 0x18119b08b: mov rax, qword ptr [rbp - 0x68]
    rax = v21901;

    // 0x18119b09b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4385;

    // 0x18119b0f1: mov rdx, qword ptr [rbp - 0x380]
    rdx = v6096;

    // 0x18119b0fa: mov rax, qword ptr [rbp - 0x18]
    rax = v22015;

    // 0x18119b100: mov rdi, rdx
    rdi = v22795;

    // 0x18119b124: mov ebx, ecx
    rbx = 0x4;

    // 0x18119b14d: and r14d, eax
    r14 = 0x4ce9;

    // 0x18119b15a: mov r9, r14
    r9 = v22929;

    // 0x18119b160: imul r9, rax
    r9 = 0x38038c4e0e854338;

    // 0x18119b164: mov rcx, r9
    rcx = v22947;

    // 0x18119b16b: mov rdi, r9
    rdi = v22947;

    // 0x18119b172: shr rdi, cl
    rdi = 0x7007189;

    // 0x18119b175: movabs rax, 0x8e4acea44da2a76d
    rax = 0x8e4acea44da2a76d;

    // 0x18119b17f: mov r8, r14
    r8 = v22929;

    // 0x18119b185: imul r8, rax
    r8 = 0xb405651a13896334;

    // 0x18119b189: mov rcx, r8
    rcx = v22987;

    // 0x18119b190: mov r12, r8
    r12 = v22987;

    // 0x18119b197: shr r12, cl
    r12 = 0x1680ac;

    // 0x18119b19a: movabs r13, 0x725776989898b5db
    r13 = 0x725776989898b5db;

    // 0x18119b1a4: mov rsi, r14
    rsi = v22929;

    // 0x18119b1aa: imul rsi, r13
    rsi = 0xbe90c8e858bd87c6;

    // 0x18119b1ae: mov rcx, rsi
    rcx = v23027;

    // 0x18119b1b1: shr rcx, 0x3c
    rcx = 0xb;

    // 0x18119b1b5: mov rdx, rsi
    rdx = v23027;

    // 0x18119b1b8: shr rdx, 0x20
    rdx = 0xbe90c8e8;

    // 0x180409f1f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x180409f24;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee7f = t95;
    *(uint8_t*)0x7fff001fee7e = t96;
    *(uint8_t*)0x7fff001fee7d = t97;
    *(uint8_t*)0x7fff001fee7c = t98;
    *(uint8_t*)0x7fff001fee7b = t99;
    *(uint8_t*)0x7fff001fee7a = t100;
    *(uint8_t*)0x7fff001fee79 = t101;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t102;
    *(uint8_t*)0x7fff001fee26 = t103;
    *(uint8_t*)0x7fff001fee25 = t104;
    *(uint8_t*)0x7fff001fee24 = t105;
    *(uint8_t*)0x7fff001fee23 = t106;
    *(uint8_t*)0x7fff001fee22 = t107;
    *(uint8_t*)0x7fff001fee21 = t108;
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
    *(uint8_t*)0x7fff001feebf = t109;
    *(uint8_t*)0x7fff001feebe = t110;
    *(uint8_t*)0x7fff001feebd = t111;
    *(uint8_t*)0x7fff001feebc = t112;
    *(uint8_t*)0x7fff001feebb = t113;
    *(uint8_t*)0x7fff001feeba = t114;
    *(uint8_t*)0x7fff001feeb9 = t115;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t116;
    *(uint8_t*)0x7fff001feec6 = t117;
    *(uint8_t*)0x7fff001feec5 = t118;
    *(uint8_t*)0x7fff001feec4 = t119;
    *(uint8_t*)0x7fff001feec3 = t120;
    *(uint8_t*)0x7fff001feec2 = t121;
    *(uint8_t*)0x7fff001feec1 = t122;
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
    *(uint8_t*)0x7fff001feee7 = t123;
    *(uint8_t*)0x7fff001feee6 = t124;
    *(uint8_t*)0x7fff001feee5 = t125;
    *(uint8_t*)0x7fff001feee4 = t126;
    *(uint8_t*)0x7fff001feee3 = t127;
    *(uint8_t*)0x7fff001feee2 = t128;
    *(uint8_t*)0x7fff001feee1 = t129;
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
    *(uint8_t*)0x7fff001feeff = t130;
    *(uint8_t*)0x7fff001feefe = t131;
    *(uint8_t*)0x7fff001feefd = t132;
    *(uint8_t*)0x7fff001feefc = t133;
    *(uint8_t*)0x7fff001feefb = t134;
    *(uint8_t*)0x7fff001feefa = t135;
    *(uint8_t*)0x7fff001feef9 = t136;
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
    *(uint8_t*)0x7fff001fef0f = t137;
    *(uint8_t*)0x7fff001fef0e = t138;
    *(uint8_t*)0x7fff001fef0d = t139;
    *(uint8_t*)0x7fff001fef0c = t140;
    *(uint8_t*)0x7fff001fef0b = t141;
    *(uint8_t*)0x7fff001fef0a = t142;
    *(uint8_t*)0x7fff001fef09 = t143;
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
    *(uint8_t*)0x7fff001fef37 = t144;
    *(uint8_t*)0x7fff001fef36 = t145;
    *(uint8_t*)0x7fff001fef35 = t146;
    *(uint8_t*)0x7fff001fef34 = t147;
    *(uint8_t*)0x7fff001fef33 = t148;
    *(uint8_t*)0x7fff001fef32 = t149;
    *(uint8_t*)0x7fff001fef31 = t150;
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
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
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
    *(uint8_t*)0x7fff001fef7f = t158;
    *(uint8_t*)0x7fff001fef7e = t159;
    *(uint8_t*)0x7fff001fef7d = t160;
    *(uint8_t*)0x7fff001fef7c = t161;
    *(uint8_t*)0x7fff001fef7b = t162;
    *(uint8_t*)0x7fff001fef7a = t163;
    *(uint8_t*)0x7fff001fef79 = t164;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t165;
    *(uint8_t*)0x7fff001fefbe = t166;
    *(uint8_t*)0x7fff001fefbd = t167;
    *(uint8_t*)0x7fff001fefbc = t168;
    *(uint8_t*)0x7fff001fefbb = t169;
    *(uint8_t*)0x7fff001fefba = t170;
    *(uint8_t*)0x7fff001fefb9 = t171;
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

    // 0x180409f2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18143c551: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0xcc;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x65;
    *(uint8_t*)0x7fff001fee41 = 0xe3;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18143c55f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf9;
    *(uint8_t*)0x7fff001fefde = 0x4e;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0x48;
    *(uint8_t*)0x7fff001fefdb = 0xb6;
    *(uint8_t*)0x7fff001fefda = 0x81;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18143c574: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb5;
    *(uint8_t*)0x7fff001fefe6 = 0xc6;
    *(uint8_t*)0x7fff001fefe5 = 0x4b;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x8b;
    *(uint8_t*)0x7fff001fefe2 = 0xd;
    *(uint8_t*)0x7fff001fefe1 = 0xe0;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1811976c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811976fc: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t172;
    *(uint8_t*)0x7fff001fec96 = t173;
    *(uint8_t*)0x7fff001fec95 = t174;
    *(uint8_t*)0x7fff001fec94 = t175;
    *(uint8_t*)0x7fff001fec93 = t176;
    *(uint8_t*)0x7fff001fec92 = t177;
    *(uint8_t*)0x7fff001fec91 = t178;
    *(uint64_t*)0x7fff001fec90 = v2817;

    // 0x181197703: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t179;
    *(uint8_t*)0x7fff001fec8e = t180;
    *(uint8_t*)0x7fff001fec8d = t181;
    *(uint8_t*)0x7fff001fec8c = t182;
    *(uint8_t*)0x7fff001fec8b = t183;
    *(uint8_t*)0x7fff001fec8a = t184;
    *(uint8_t*)0x7fff001fec89 = t185;
    *(uint64_t*)0x7fff001fec88 = v2805;

    // 0x18119772b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x61b722f2f0605d20;

    // 0x181197735: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2873;

    // 0x1811977ac: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t186;
    *(uint8_t*)0x7fff001feb76 = t187;
    *(uint8_t*)0x7fff001feb75 = t188;
    *(uint8_t*)0x7fff001feb74 = t189;
    *(uint8_t*)0x7fff001feb73 = t190;
    *(uint8_t*)0x7fff001feb72 = t191;
    *(uint8_t*)0x7fff001feb71 = t192;
    *(uint64_t*)0x7fff001feb70 = v2985;

    // 0x1811977ed: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x1811977f8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3070;

    // 0x181197811: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x181197822: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3123;

    // 0x1811978a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa68aab17768ab393;

    // 0x1811978ab: mov dword ptr [rbp - 0x318], r8d
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x1811978bf: mov qword ptr [rbp - 0x338], r13
    *(uint8_t*)0x7fff001feaff = 0xf9;
    *(uint8_t*)0x7fff001feafe = 0x4e;
    *(uint8_t*)0x7fff001feafd = 0xb3;
    *(uint8_t*)0x7fff001feafc = 0x48;
    *(uint8_t*)0x7fff001feafb = 0xb6;
    *(uint8_t*)0x7fff001feafa = 0x81;
    *(uint8_t*)0x7fff001feaf9 = 0xae;
    *(uint64_t*)0x7fff001feaf8 = v3189;

    // 0x1811978de: mov qword ptr [rbp - 0x390], r12
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x7f;
    *(uint8_t*)0x7fff001feaa4 = 0xff;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x1f;
    *(uint8_t*)0x7fff001feaa1 = 0xee;
    *(uint64_t*)0x7fff001feaa0 = v2673;

    // 0x1811978e9: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0xe4;
    *(uint8_t*)0x7fff001feae6 = 0x48;
    *(uint8_t*)0x7fff001feae5 = 0xdc;
    *(uint8_t*)0x7fff001feae4 = 0xcc;
    *(uint8_t*)0x7fff001feae3 = 0x1b;
    *(uint8_t*)0x7fff001feae2 = 0x65;
    *(uint8_t*)0x7fff001feae1 = 0xe3;
    *(uint64_t*)0x7fff001feae0 = v3358;

    // 0x1811978f5: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t193;
    *(uint8_t*)0x7fff001feb9e = t194;
    *(uint8_t*)0x7fff001feb9d = t195;
    *(uint8_t*)0x7fff001feb9c = t196;
    *(uint8_t*)0x7fff001feb9b = t197;
    *(uint8_t*)0x7fff001feb9a = t198;
    *(uint8_t*)0x7fff001feb99 = t199;
    *(uint64_t*)0x7fff001feb98 = v3371;

    // 0x181197901: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t200;
    *(uint8_t*)0x7fff001feb8e = t201;
    *(uint8_t*)0x7fff001feb8d = t202;
    *(uint8_t*)0x7fff001feb8c = t203;
    *(uint8_t*)0x7fff001feb8b = t204;
    *(uint8_t*)0x7fff001feb8a = t205;
    *(uint8_t*)0x7fff001feb89 = t206;
    *(uint64_t*)0x7fff001feb88 = v3384;

    // 0x18119790d: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x7f;
    *(uint8_t*)0x7fff001feaf2 = 0xff;
    *(uint8_t*)0x7fff001feaf1 = 0xb6;
    *(uint64_t*)0x7fff001feaf0 = v3397;

    // 0x181197919: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3410;

    // 0x181197925: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3423;

    // 0x181197931: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t207;
    *(uint8_t*)0x7fff001feb86 = t208;
    *(uint8_t*)0x7fff001feb85 = t209;
    *(uint8_t*)0x7fff001feb84 = t210;
    *(uint8_t*)0x7fff001feb83 = t211;
    *(uint8_t*)0x7fff001feb82 = t212;
    *(uint8_t*)0x7fff001feb81 = t213;
    *(uint64_t*)0x7fff001feb80 = v3436;

    // 0x181197940: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t214;
    *(uint8_t*)0x7fff001feb5e = t215;
    *(uint8_t*)0x7fff001feb5d = t216;
    *(uint8_t*)0x7fff001feb5c = t217;
    *(uint8_t*)0x7fff001feb5b = t218;
    *(uint8_t*)0x7fff001feb5a = t219;
    *(uint8_t*)0x7fff001feb59 = t220;
    *(uint64_t*)0x7fff001feb58 = v3449;

    // 0x18119794f: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t221;
    *(uint8_t*)0x7fff001feb56 = t222;
    *(uint8_t*)0x7fff001feb55 = t223;
    *(uint8_t*)0x7fff001feb54 = t224;
    *(uint8_t*)0x7fff001feb53 = t225;
    *(uint8_t*)0x7fff001feb52 = t226;
    *(uint8_t*)0x7fff001feb51 = t227;
    *(uint64_t*)0x7fff001feb50 = v3462;

    // 0x181197966: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3477;

    // 0x181197975: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3490;

    // 0x181197981: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3503;

    // 0x181197990: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3516;

    // 0x1811979b0: mov qword ptr [rbp - 0x290], r15
    *(uint64_t*)0x7fff001feba0 = v3266;

    // 0x1811979c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa86aa4aa52318de;

    // 0x1811979cc: mov dword ptr [rbp - 0x31c], edx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x181197a14: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc533890143a19d7a;

    // 0x181197a1b: mov dword ptr [rbp - 0x314], r9d
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x181197a3b: mov qword ptr [rbp - 0x2d0], rdx
    *(uint64_t*)0x7fff001feb60 = v3711;

    // 0x181197a65: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xb5;
    *(uint8_t*)0x7fff001fed96 = 0xc6;
    *(uint8_t*)0x7fff001fed95 = 0x4b;
    *(uint8_t*)0x7fff001fed94 = 0x61;
    *(uint8_t*)0x7fff001fed93 = 0x8b;
    *(uint8_t*)0x7fff001fed92 = 0xd;
    *(uint8_t*)0x7fff001fed91 = 0xe0;
    *(uint64_t*)0x7fff001fed90 = v2845;

    // 0x181197a6c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1409fcf900b2b985;

    // 0x181197a82: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1409fcf900b2b986;

    // 0x181197a89: mov qword ptr [rbp - 0x2e8], rsi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3799;

    // 0x181197aa0: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0xa7;
    *(uint8_t*)0x7fff001fec1e = 0xb7;
    *(uint8_t*)0x7fff001fec1d = 0x94;
    *(uint8_t*)0x7fff001fec1c = 0xb0;
    *(uint8_t*)0x7fff001fec1b = 0x86;
    *(uint8_t*)0x7fff001fec1a = 0xba;
    *(uint8_t*)0x7fff001fec19 = 0x79;
    *(uint64_t*)0x7fff001fec18 = v3822;

    // 0x181197ac1: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3871;

    // 0x181197ae6: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x6;
    *(uint8_t*)0x7fff001fec26 = 0xb1;
    *(uint8_t*)0x7fff001fec25 = 0xcc;
    *(uint8_t*)0x7fff001fec24 = 0xb6;
    *(uint8_t*)0x7fff001fec23 = 0x49;
    *(uint8_t*)0x7fff001fec22 = 0x9e;
    *(uint8_t*)0x7fff001fec21 = 0x3b;
    *(uint64_t*)0x7fff001fec20 = v3917;

    // 0x181197afb: mov dword ptr [rbp - 0x1b0], esi
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x181197b14: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3968;

    // 0x181197b1b: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3983;

    // 0x181197b3c: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197b4a: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197b69: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4103;

    // 0x181197b7d: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4137;

    // 0x181197b84: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3890;

    // 0x181197b95: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197b9f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197bad: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197bb8: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197bc6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4276;

    // 0x181197be4: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181197c18: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4385;

    // 0x181197c2a: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0xb5;
    *(uint8_t*)0x7fff001feb7e = 0xc6;
    *(uint8_t*)0x7fff001feb7d = 0x4b;
    *(uint8_t*)0x7fff001feb7c = 0x61;
    *(uint8_t*)0x7fff001feb7b = 0x8b;
    *(uint8_t*)0x7fff001feb7a = 0xd;
    *(uint8_t*)0x7fff001feb79 = 0xe0;
    *(uint64_t*)0x7fff001feb78 = v4405;

    // 0x181197c48: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4448;

    // 0x181197c60: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197c71: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197c7b: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197c90: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197ca0: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v4314;

    // 0x181197cbc: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181197cc9: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197cde: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197cef: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181197cf5: mov dword ptr [rbp - 0x310], ecx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x181197cff: mov dword ptr [rbp - 0x30c], edx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x181197d14: mov dword ptr [rbp - 0x164], ecx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x181197e5b: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181197e68: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x181197e90: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181197e9c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5291;

    // 0x181197ec5: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181197eda: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5396;

    // 0x181197eec: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v5432;

    // 0x181197f0c: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197f18: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197f34: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5548;

    // 0x181197f52: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5595;

    // 0x181197f66: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197f70: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197f7d: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197f89: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181197fbe: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5776;

    // 0x181197fe4: mov qword ptr [rbp - 0x228], r14
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v5832;

    // 0x181197ffb: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119800f: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198019: test r15b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119803c: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119804d: cmp dil, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x181198057: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198064: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198073: cmp al, r11b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x18119807a: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v6096;

    // 0x181198085: mov dword ptr [rbp - 0x304], edi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x18119809e: mov dword ptr [rbp - 0x308], ecx
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x1811981a5: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6467;

    // 0x1811981cf: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6485;

    // 0x1811981eb: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x8b0de08e;

    // 0x18119831c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6953;

    // 0x181198332: mov byte ptr [rbp - 0x5f], r12b
    *(uint8_t*)0x7fff001fedd1 = 0x0;

    // 0x181198378: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7083;

    // 0x1811983d1: cmp dil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1811983db: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1811983ea: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198403: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1811984ac: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7580;

    // 0x1811984e5: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v7660;

    // 0x1811984f3: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v7680;

    // 0x181198516: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119851d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7747;

    // 0x18119852f: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119853a: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198555: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198570: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18119857e: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119858c: test r15b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119859d: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1811985a3: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v7966;

    // 0x1811985b9: mov dword ptr [rbp - 0x1dc], esi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1811985c8: mov dword ptr [rbp - 0x300], ecx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x1811986f7: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8335;

    // 0x181198739: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v8485;

    // 0x18119874b: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8508;

    // 0x181198771: cmp byte ptr [rbp - 0xd0], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198782: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811987a0: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001fec38 = v8611;

    // 0x1811987aa: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v8632;

    // 0x1811987b1: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811987bb: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811987d6: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811987e0: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811987eb: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v8755;

    // 0x1811987ff: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8788;

    // 0x18119883b: mov dword ptr [rbp - 0x248], edi
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x181198847: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8890;

    // 0x181198851: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v8825;

    // 0x181198870: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8966;

    // 0x181198890: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9013;

    // 0x1811988af: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811988ba: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811988d5: mov qword ptr [rbp - 0x328], r13
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v9124;

    // 0x1811988f0: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v9162;

    // 0x18119890e: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198918: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198929: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198934: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119894d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9319;

    // 0x1811989a1: mov qword ptr [rbp - 0x1e8], r8
    *(uint64_t*)0x7fff001fec48 = v9444;

    // 0x1811989b9: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811989c8: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811989d2: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811989f2: mov byte ptr [rbp - 0x5e], r10b
    *(uint8_t*)0x7fff001fedd2 = 0x0;

    // 0x1811989fe: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198a0f: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181198a1c: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198a1f: mov byte ptr [rbp - 0x5d], r9b
    *(uint8_t*)0x7fff001fedd3 = 0x0;

    // 0x181198a2c: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198a3a: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181198a40: mov dword ptr [rbp - 0x2fc], eax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x181198a4a: mov dword ptr [rbp - 0x2f8], esi
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x181198a53: mov dword ptr [rbp - 0x2f4], edx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x181198bc5: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10025;

    // 0x181198d18: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10572;

    // 0x181198d30: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10611;

    // 0x181198dd7: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x181198de0: cmp bl, sil
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181198df0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10896;

    // 0x181198efc: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11316;

    // 0x181198f4e: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v11427;

    // 0x181198f5c: mov dword ptr [rbp - 0x15c], esi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x181198f65: mov dword ptr [rbp - 0x160], r11d
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x181198f77: mov dword ptr [rbp - 0x278], esi
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x181198faf: mov qword ptr [rbp - 0x280], r9
    *(uint64_t*)0x7fff001febb0 = v11553;

    // 0x181198fc0: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v11573;

    // 0x181198fc7: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198fd4: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181198fd9: mov byte ptr [rbp - 0x60], dil
    *(uint8_t*)0x7fff001fedd0 = 0x0;

    // 0x181199010: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v11684;

    // 0x181199028: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11718;

    // 0x181199034: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11738;

    // 0x18119905b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199066: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11814;

    // 0x181199077: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199082: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119909d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v11889;

    // 0x1811990a7: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811990b5: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811990bc: mov qword ptr [rbp - 0x248], r13
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11961;

    // 0x1811990cc: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811990d7: cmp dil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1811990e1: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811990f1: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811990f8: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v12068;

    // 0x181199110: mov dword ptr [rbp - 0x2f0], eax
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x181199261: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x181199281: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181199291: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v12592;

    // 0x18119929b: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12611;

    // 0x1811992e2: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811992f0: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12724;

    // 0x1811992ff: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199316: mov qword ptr [rbp - 0x1b8], r8
    *(uint64_t*)0x7fff001fec78 = v12789;

    // 0x18119933d: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199346: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199352: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199361: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119937f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12958;

    // 0x181199393: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v12979;

    // 0x1811993c7: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811993d7: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811993e1: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119940a: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119941a: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x181199428: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199433: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199441: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181199448: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v13282;

    // 0x181199452: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x18119945c: mov dword ptr [rbp - 0x288], ecx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x181199531: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13554;

    // 0x1811995ba: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13572;

    // 0x1811995fa: cmp byte ptr [rbp - 0x220], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199615: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199623: cmp byte ptr [rbp - 0x1c], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119963b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199662: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v13939;

    // 0x181199690: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13993;

    // 0x1811996bc: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13977;

    // 0x1811996d0: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13937;

    // 0x1811996f5: cmp dil, byte ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = 0x1;

    // 0x181199702: cmp cl, al
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181199710: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x181199767: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v14284;

    // 0x1811999ff: cmp word ptr [rbp - 0x1b0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199a0c: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x181199a1a: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199a22: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181199a63: mov dword ptr [rbp - 0x140], r8d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x181199a70: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x181199a7b: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181199aa5: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15440;

    // 0x181199ab0: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v15461;

    // 0x181199adf: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199aec: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199b0f: mov dword ptr [rbp - 0x200], edi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x181199b31: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199b3b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199b48: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199b55: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199b66: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v15732;

    // 0x181199b96: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15795;

    // 0x181199bd0: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199be0: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199bea: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199c07: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199c0d: mov byte ptr [rbp - 0x160], dil
    *(uint8_t*)0x7fff001fecd0 = 0x0;

    // 0x181199c2d: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181199c3a: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199c3d: mov byte ptr [rbp - 0x15c], r9b
    *(uint8_t*)0x7fff001fecd4 = 0x0;

    // 0x181199c4c: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199c59: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181199c60: mov dword ptr [rbp - 0x154], ecx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x181199c69: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x181199c72: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x181199dc0: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16381;

    // 0x181199df8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16618;

    // 0x181199e35: mov dword ptr [rbp - 0x250], ecx
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x181199e6d: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199e79: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199e96: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16839;

    // 0x181199ec3: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199ecd: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199ed8: cmp r13b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199ee5: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199f03: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v17007;

    // 0x181199f3d: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199f4b: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199f55: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199f74: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181199f78: cmp sil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181199f83: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199f8d: mov dword ptr [rbp - 0x268], r9d
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x181199fa9: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199fbb: cmp sil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199fc6: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199fd0: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181199ff3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17400;

    // 0x18119a007: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x18119a011: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x18119a166: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18119a272: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v18182;

    // 0x18119a291: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18221;

    // 0x18119a332: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18119a33d: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x18119a353: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18511;

    // 0x18119a479: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v18960;

    // 0x18119a485: cmp word ptr [rbp - 0x278], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119a492: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18997;

    // 0x18119a4a6: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119a4b6: cmp word ptr [rbp - 0xbc], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119a4d1: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119a5f9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v19429;

    // 0x18119a633: mov dword ptr [r14 + rcx], esi
    *(uint8_t*)0x7fff001fea73 = 0xe8;
    *(uint8_t*)0x7fff001fea72 = 0x84;
    *(uint8_t*)0x7fff001fea71 = 0x5b;
    *(uint8_t*)0x7fff001fea70 = 0xa0;
    *(uint32_t*)0x7fff001fea70 = 0xe8845ba0;

    // 0x18119a64e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x44;
    *(uint8_t*)0x7fff001fee0e = 0xd;
    *(uint8_t*)0x7fff001fee0d = 0x18;
    *(uint8_t*)0x7fff001fee0c = 0x4;
    *(uint64_t*)0x7fff001fee08 = v19522;

    // 0x18119a65c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19544;

    // 0x18119a710: mov qword ptr [rbp - 0x278], r14
    *(uint8_t*)0x7fff001febbf = 0xab;
    *(uint8_t*)0x7fff001febbe = 0xce;
    *(uint8_t*)0x7fff001febbd = 0x91;
    *(uint8_t*)0x7fff001febbc = 0x18;
    *(uint8_t*)0x7fff001febbb = 0x3e;
    *(uint8_t*)0x7fff001febba = 0xd;
    *(uint8_t*)0x7fff001febb9 = 0xf5;
    *(uint64_t*)0x7fff001febb8 = v19751;

    // 0x18119a73e: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v19600;

    // 0x18119a7c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xaddc9f084686a4d;

    // 0x18119a804: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v20027;

    // 0x18119a85e: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v20122;

    // 0x18119a879: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = 0x7;
    *(uint8_t*)0x7fff001febc6 = 0x6;
    *(uint8_t*)0x7fff001febc5 = 0xc3;
    *(uint8_t*)0x7fff001febc4 = 0x21;
    *(uint8_t*)0x7fff001febc3 = 0xab;
    *(uint8_t*)0x7fff001febc2 = 0x57;
    *(uint8_t*)0x7fff001febc1 = 0x40;
    *(uint64_t*)0x7fff001febc0 = v20153;

    // 0x18119a89f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v20197;

    // 0x18119a8cc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20250;

    // 0x18119a8df: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3c3abbf3648cf61a;

    // 0x18119a8e7: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x18119a92e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x36c755ec0d03d5ac;

    // 0x18119a934: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x18119a976: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x78ecd079a7d8fb98;

    // 0x18119a97d: mov dword ptr [rbp - 0xc0], r11d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18119a9db: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v20562;

    // 0x18119aa41: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20666;

    // 0x18119aa5f: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xca;
    *(uint8_t*)0x7fff001feca6 = 0x7e;
    *(uint8_t*)0x7fff001feca5 = 0xc5;
    *(uint8_t*)0x7fff001feca4 = 0xb8;
    *(uint8_t*)0x7fff001feca3 = 0x11;
    *(uint8_t*)0x7fff001feca2 = 0x71;
    *(uint8_t*)0x7fff001feca1 = 0x18;
    *(uint64_t*)0x7fff001feca0 = v20701;

    // 0x18119aa9c: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0xcf;
    *(uint8_t*)0x7fff001feba6 = 0x77;
    *(uint8_t*)0x7fff001feba5 = 0x77;
    *(uint8_t*)0x7fff001feba4 = 0x62;
    *(uint8_t*)0x7fff001feba3 = 0xb0;
    *(uint8_t*)0x7fff001feba2 = 0xe1;
    *(uint8_t*)0x7fff001feba1 = 0xd1;
    *(uint64_t*)0x7fff001feba0 = v20764;

    // 0x18119aae1: mov qword ptr [rbp - 0x2d0], r12
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v20836;

    // 0x18119ab31: cmp r13, rax
    *(bytes<0>*)<sym> = t228;

    // 0x18119ab45: mov byte ptr [rbp - 0xbc], dil
    *(uint8_t*)0x7fff001fed74 = t229;
    *(uint8_t*)0x7fff001fed74 = t229;

    // 0x18119ab78: cmp r10, rax
    *(bytes<0>*)<sym> = t230;

    // 0x18119ab8c: mov byte ptr [rbp - 0x144], r13b
    *(uint8_t*)0x7fff001fecec = t231;
    *(uint8_t*)0x7fff001fecec = t231;

    // 0x18119abbf: cmp r10, rax
    *(bytes<0>*)<sym> = t232;

    // 0x18119abc5: mov byte ptr [rbp - 0x140], cl
    *(uint8_t*)0x7fff001fecf0 = t233;
    *(uint8_t*)0x7fff001fecf0 = t233;

    // 0x18119abcb: mov eax, r13d
    *(bytes<0>*)<sym> = t234;

    // 0x18119abd3: movzx edi, al
    *(bytes<0>*)<sym> = t235;
    *(bytes<0>*)<sym> = t236;

    // 0x18119ac2f: and edi, dword ptr [rbp - 0x2e8]
    *(bytes<0>*)<sym> = t237;

    // 0x18119ac3f: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = t238;
    *(uint8_t*)0x7fff001feb9e = t239;
    *(uint8_t*)0x7fff001feb9d = t240;
    *(uint8_t*)0x7fff001feb9c = t241;
    *(uint8_t*)0x7fff001feb9b = t242;
    *(uint8_t*)0x7fff001feb9a = t243;
    *(uint8_t*)0x7fff001feb99 = t244;
    *(uint64_t*)0x7fff001feb98 = v21253;

    // 0x18119ac94: mov qword ptr [rbp - 0x2a0], r9
    *(uint8_t*)0x7fff001feb97 = t245;
    *(uint8_t*)0x7fff001feb96 = t246;
    *(uint8_t*)0x7fff001feb95 = t247;
    *(uint8_t*)0x7fff001feb94 = t248;
    *(uint8_t*)0x7fff001feb93 = t249;
    *(uint8_t*)0x7fff001feb92 = t250;
    *(uint8_t*)0x7fff001feb91 = t251;
    *(uint64_t*)0x7fff001feb90 = v21251;

    // 0x18119aca2: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = t252;
    *(uint8_t*)0x7fff001feb8e = t253;
    *(uint8_t*)0x7fff001feb8d = t254;
    *(uint8_t*)0x7fff001feb8c = t255;
    *(uint8_t*)0x7fff001feb8b = t256;
    *(uint8_t*)0x7fff001feb8a = t257;
    *(uint8_t*)0x7fff001feb89 = t258;
    *(uint64_t*)0x7fff001feb88 = v21362;

    // 0x18119aced: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = t259;
    *(uint8_t*)0x7fff001febd6 = t260;
    *(uint8_t*)0x7fff001febd5 = t261;
    *(uint8_t*)0x7fff001febd4 = t262;
    *(uint8_t*)0x7fff001febd3 = t263;
    *(uint8_t*)0x7fff001febd2 = t264;
    *(uint8_t*)0x7fff001febd1 = t265;
    *(uint64_t*)0x7fff001febd0 = v21444;

    // 0x18119ad0c: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t266;
    *(uint8_t*)0x7fff001feb5e = t267;
    *(uint8_t*)0x7fff001feb5d = t268;
    *(uint8_t*)0x7fff001feb5c = t269;
    *(uint8_t*)0x7fff001feb5b = t270;
    *(uint8_t*)0x7fff001feb5a = t271;
    *(uint8_t*)0x7fff001feb59 = t272;
    *(uint64_t*)0x7fff001feb58 = v21479;

    // 0x18119ad2b: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v21512;

    // 0x18119ad39: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21530;

    // 0x18119ad6b: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint32_t*)0x7fff001fecf4 = 0x1;

    // 0x18119add2: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = t273;
    *(uint8_t*)0x7fff001feb56 = t274;
    *(uint8_t*)0x7fff001feb55 = t275;
    *(uint8_t*)0x7fff001feb54 = t276;
    *(uint8_t*)0x7fff001feb53 = t277;
    *(uint8_t*)0x7fff001feb52 = t278;
    *(uint8_t*)0x7fff001feb51 = t279;
    *(uint64_t*)0x7fff001feb50 = v21711;

    // 0x18119adf9: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = t280;
    *(uint8_t*)0x7fff001febe6 = t281;
    *(uint8_t*)0x7fff001febe5 = t282;
    *(uint8_t*)0x7fff001febe4 = t283;
    *(uint8_t*)0x7fff001febe3 = t284;
    *(uint8_t*)0x7fff001febe2 = t285;
    *(uint8_t*)0x7fff001febe1 = t286;
    *(uint64_t*)0x7fff001febe0 = v21747;

    // 0x18119ae30: mov qword ptr [rbp - 0x258], r11
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v21786;

    // 0x18119ae55: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001fead7 = t287;
    *(uint8_t*)0x7fff001fead6 = t288;
    *(uint8_t*)0x7fff001fead5 = t289;
    *(uint8_t*)0x7fff001fead4 = t290;
    *(uint8_t*)0x7fff001fead3 = t291;
    *(uint8_t*)0x7fff001fead2 = t292;
    *(uint8_t*)0x7fff001fead1 = t293;
    *(uint64_t*)0x7fff001fead0 = v21838;

    // 0x18119ae63: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xe1;
    *(uint8_t*)0x7fff001fedde = 0x80;
    *(uint8_t*)0x7fff001feddd = 0x4b;
    *(uint8_t*)0x7fff001feddc = 0xf4;
    *(uint8_t*)0x7fff001feddb = 0xa2;
    *(uint8_t*)0x7fff001fedda = 0xa2;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint64_t*)0x7fff001fedd8 = v21864;

    // 0x18119ae6e: mov qword ptr [rbp - 0x358], r15
    *(uint8_t*)0x7fff001feadf = 0x1d;
    *(uint8_t*)0x7fff001feade = 0x92;
    *(uint8_t*)0x7fff001feadd = 0x18;
    *(uint8_t*)0x7fff001feadc = 0x53;
    *(uint8_t*)0x7fff001feadb = 0x1c;
    *(uint8_t*)0x7fff001feada = 0x2c;
    *(uint8_t*)0x7fff001fead9 = 0xda;
    *(uint64_t*)0x7fff001fead8 = v21886;

    // 0x18119ae78: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v21901;

    // 0x18119aea4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x41;
    *(uint8_t*)0x7fff001fee22 = 0x71;
    *(uint8_t*)0x7fff001fee21 = 0x4c;
    *(uint64_t*)0x7fff001fee20 = v21963;

    // 0x18119aeb7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21993;

    // 0x18119aec2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x1;
    *(uint8_t*)0x7fff001fee1a = 0x5;
    *(uint8_t*)0x7fff001fee19 = 0xc5;
    *(uint64_t*)0x7fff001fee18 = v22015;

    // 0x18119aec9: mov byte ptr [rbp - 0x48], dl
    *(uint8_t*)0x7fff001fede8 = 0x33;

    // 0x18119aee1: cmp byte ptr [rbp - 0x168], al
    *(bytes<0>*)<sym> = 0xd7;

    // 0x18119aefa: cmp byte ptr [rbp - 5], dl
    *(bytes<0>*)<sym> = 0xcd;

    // 0x18119af00: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x33;

    // 0x18119afc3: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x18119b07a: mov dword ptr [rbp - 0x5c], r8d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x18119b097: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xbe;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0xb5;
    *(uint64_t*)0x7fff001fedc8 = v22639;

    // 0x18119b0b1: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18119b0ba: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x18119b0da: mov byte ptr [rbp - 0x1c], al
    *(uint8_t*)0x7fff001fee14 = 0x1;

    // 0x18119b0eb: cmp byte ptr [rbp - 0x40], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119b108: cmp byte ptr [rbp - 0x48], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119b10e: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;
```
