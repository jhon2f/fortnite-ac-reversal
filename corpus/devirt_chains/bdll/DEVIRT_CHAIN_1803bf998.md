# Devirtualized pseudocode — chain bdll_1803bf998

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf998` |
| seed | `0xd301bf4e655ecfcf` |
| insns_emulated | `809` |
| expected_insns | `717` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 723 |
| raw mem_writes | 954 |
| stmts after lifting | 1677 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 513 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2809)
    t2 = (v3156 - v2807)
    t3 = (v2813 - v2961)
    t4 = (v3695 - v3711)
    t5 = (v3726 + v3718)
    t6 = (v3711 + v3682)
    t7 = (v3740 + v3736)
    t8 = (v5098 ^ v5094)
    t9 = (v5100 * v5094)
   t10 = (v5111 >> 0x3c)
   t11 = (v5120 >> 0x20)
   t12 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t13 = (v5129 ^ v5107)
   t14 = (v5146 * v5094)
   t15 = (v5159 ^ v5157)
   t16 = (v5161 * v5157)
   t17 = (v5172 >> 0x3c)
   t18 = (v5181 >> 0x20)
   t19 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t20 = (v5190 ^ v5168)
   t21 = (v5197 * v5157)
   t22 = (v5153 ^ v5204)
   t23 = (v5215 ^ v5208)
   t24 = (v5226 ^ v5224)
   t25 = (v5228 * v5224)
   t26 = (v5239 >> 0x3c)
   t27 = (v5248 >> 0x20)
   t28 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t29 = (v5257 ^ v5235)
   t30 = (v5264 * v5224)
   t31 = (v5271 ^ v5204)
   t32 = (v5282 ^ v5275)
   t33 = (v5284 | v5217)
   t34 = concat(0x5f18f, ((v5348 == 1) ? 0x1 : 0x0))
   t35 = (v5354 ^ v5352)
   t36 = (v5356 * v5352)
   t37 = (v5367 >> 0x3c)
   t38 = (v5376 >> 0x20)
   t39 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t40 = concat(0x5f18f, (((v5348 == 1) ? 0x1 : 0x0) & 0x1))
   t41 = (v5385 ^ v5363)
   t42 = (v5399 * v5352)
   t43 = (v5406 ^ v5204)
   t44 = concat(0x0, ((v5432 == 1) ? 0x1 : 0x0))
   t45 = (v5446 ^ v5444)
   t46 = (v5448 * v5444)
   t47 = (v5459 >> 0x3c)
   t48 = (v5468 >> 0x20)
   t49 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
   t50 = zext<?>(v5485)
   t51 = zext<?>(v5488)
   t52 = (v5477 ^ v5455)
   t53 = (v5496 * v5444)
   t54 = (v5503 ^ v5204)
   t55 = (v5507 - v4637)
   t56 = (v5514 - v4863)
   t57 = (v5530 - v5339)
   t58 = (v5546 + v5538)
   t59 = (v5548 * v5489)
   t60 = (v5574 + v5593)
   t61 = (v5096 - v5438)
   t62 = (v5641 | v5326)
   t63 = concat(extract<63:8>(v5486), 0x0)
   t64 = (v5633 * v5684)
   t65 = (v5691 + v5438)
   t66 = (v5752 * v5684)
   t67 = (v5760 + v3264)
   t68 = (v5838 - v5836)
   t69 = (v5848 + v5836)
   t70 = (v5939 - v5852)
   t71 = (v5957 - v5852)
   t72 = (v5852 + v5949)
   t73 = (v5964 - v5949)
   t74 = (v5988 + v5980)
   t75 = (v5990 * v5643)
   t76 = (v5998 + v5972)
   t77 = (v6044 * v5684)
   t78 = (v6058 + v6052)
   t79 = (v6160 * v5489)
   t80 = (v6212 + v6168)
   t81 = (v6228 + v6220)
   t82 = (v6230 + v5597)
   t83 = (v6394 * v6392)
   t84 = (v6400 >> 0x20)
   t85 = (v6409 >> 0x3c)
   t86 = (v6402 >> (zext<64>(extract<7:0>(v6411)) & 0x3f))
   t87 = (v6418 ^ v6396)
   t88 = (v6425 * v6392)
   t89 = (v6432 ^ v6390)
   t90 = (v6443 * v6436)
   t91 = (v6449 ^ v6445)
   t92 = (v6436 * v6466)
   t93 = (v6472 ^ v6468)
   t94 = (v6491 * v6388)
   t95 = extract<127:64>((zext<?>(v6491) * zext<?>(v6388)))
   t96 = extract<63:0>(bvudiv(concat(v6494, v6493), zext<?>(v6280)))
   t97 = extract<63:0>(bvurem(concat(v6494, v6493), zext<?>(v6280)))
   t98 = extract<63:56>(v2059)
   t99 = extract<55:48>(v2059)
  t100 = extract<47:40>(v2059)
  t101 = extract<39:32>(v2059)
  t102 = extract<31:24>(v2059)
  t103 = extract<23:16>(v2059)
  t104 = extract<15:8>(v2059)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2054)
  t141 = extract<55:48>(v2054)
  t142 = extract<47:40>(v2054)
  t143 = extract<39:32>(v2054)
  t144 = extract<31:24>(v2054)
  t145 = extract<23:16>(v2054)
  t146 = extract<15:8>(v2054)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2247)
  t155 = extract<55:48>(v2247)
  t156 = extract<47:40>(v2247)
  t157 = extract<39:32>(v2247)
  t158 = extract<31:24>(v2247)
  t159 = extract<23:16>(v2247)
  t160 = extract<15:8>(v2247)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2844)
  t183 = extract<55:48>(v2844)
  t184 = extract<47:40>(v2844)
  t185 = extract<39:32>(v2844)
  t186 = extract<31:24>(v2844)
  t187 = extract<23:16>(v2844)
  t188 = extract<15:8>(v2844)
  t189 = extract<63:56>(v2933)
  t190 = extract<55:48>(v2933)
  t191 = extract<47:40>(v2933)
  t192 = extract<39:32>(v2933)
  t193 = extract<31:24>(v2933)
  t194 = extract<23:16>(v2933)
  t195 = extract<15:8>(v2933)
  t196 = extract<63:56>(v2946)
  t197 = extract<55:48>(v2946)
  t198 = extract<47:40>(v2946)
  t199 = extract<39:32>(v2946)
  t200 = extract<31:24>(v2946)
  t201 = extract<23:16>(v2946)
  t202 = extract<15:8>(v2946)
  t203 = extract<63:56>(v2961)
  t204 = extract<55:48>(v2961)
  t205 = extract<47:40>(v2961)
  t206 = extract<39:32>(v2961)
  t207 = extract<31:24>(v2961)
  t208 = extract<23:16>(v2961)
  t209 = extract<15:8>(v2961)
  t210 = extract<63:56>(v3748)
  t211 = extract<55:48>(v3748)
  t212 = extract<47:40>(v3748)
  t213 = extract<39:32>(v3748)
  t214 = extract<31:24>(v3748)
  t215 = extract<23:16>(v3748)
  t216 = extract<15:8>(v3748)
  t217 = (v5410 - v5417)
  t218 = (((v5348 == 1) ? 0x1 : 0x0) & 0x1)
  t219 = zext<?>(v5484)
  t220 = (extract<31:0>(v5442) & v5485)
  t221 = extract<63:56>(v5489)
  t222 = extract<55:48>(v5489)
  t223 = extract<47:40>(v5489)
  t224 = extract<39:32>(v5489)
  t225 = extract<31:24>(v5488)
  t226 = extract<23:16>(v5488)
  t227 = extract<15:8>(v5488)
  t228 = extract<63:56>(v5597)
  t229 = extract<55:48>(v5597)
  t230 = extract<47:40>(v5597)
  t231 = extract<39:32>(v5597)
  t232 = extract<31:24>(v5597)
  t233 = extract<23:16>(v5597)
  t234 = extract<15:8>(v5597)
  t235 = extract<63:56>(v5605)
  t236 = extract<55:48>(v5605)
  t237 = extract<47:40>(v5605)
  t238 = extract<39:32>(v5605)
  t239 = extract<31:24>(v5605)
  t240 = extract<23:16>(v5605)
  t241 = extract<15:8>(v5605)
  t242 = extract<63:56>(v5695)
  t243 = extract<55:48>(v5695)
  t244 = extract<47:40>(v5695)
  t245 = extract<39:32>(v5695)
  t246 = extract<31:24>(v5695)
  t247 = extract<23:16>(v5695)
  t248 = extract<15:8>(v5695)
  t249 = extract<63:56>(v5727)
  t250 = extract<55:48>(v5727)
  t251 = extract<47:40>(v5727)
  t252 = extract<39:32>(v5727)
  t253 = extract<31:24>(v5727)
  t254 = extract<23:16>(v5727)
  t255 = extract<15:8>(v5727)
  t256 = extract<63:56>(v5764)
  t257 = extract<55:48>(v5764)
  t258 = extract<47:40>(v5764)
  t259 = extract<39:32>(v5764)
  t260 = extract<31:24>(v5764)
  t261 = extract<23:16>(v5764)
  t262 = extract<15:8>(v5764)
  t263 = extract<63:56>(v6002)
  t264 = extract<55:48>(v6002)
  t265 = extract<47:40>(v6002)
  t266 = extract<39:32>(v6002)
  t267 = extract<31:24>(v6002)
  t268 = extract<23:16>(v6002)
  t269 = extract<15:8>(v6002)
  t270 = extract<63:56>(v6066)
  t271 = extract<55:48>(v6066)
  t272 = extract<47:40>(v6066)
  t273 = extract<39:32>(v6066)
  t274 = extract<31:24>(v6066)
  t275 = extract<23:16>(v6066)
  t276 = extract<15:8>(v6066)
  t277 = extract<63:56>(v6316)
  t278 = extract<55:48>(v6316)
  t279 = extract<47:40>(v6316)
  t280 = extract<39:32>(v6316)
  t281 = extract<31:24>(v6316)
  t282 = extract<23:16>(v6316)
  t283 = extract<15:8>(v6316)
  t284 = extract<63:56>(v6274)
  t285 = extract<55:48>(v6274)
  t286 = extract<47:40>(v6274)
  t287 = extract<39:32>(v6274)
  t288 = extract<31:24>(v6274)
  t289 = extract<23:16>(v6274)
  t290 = extract<15:8>(v6274)
  t291 = extract<63:56>(v6308)
  t292 = extract<55:48>(v6308)
  t293 = extract<47:40>(v6308)
  t294 = extract<39:32>(v6308)
  t295 = extract<31:24>(v6308)
  t296 = extract<23:16>(v6308)
  t297 = extract<15:8>(v6308)
  t298 = (v6302 & v6451)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181592040: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181407c27: mov rbp, rsp
    rbp = v2770;

    // 0x181407c31: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181407c39: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x181407c3e: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181407c46: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181407c4e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181407c5d: mov r8, rcx
    r8 = v2813;

    // 0x181407c60: sub r8, rdi
    r8 = t1;

    // 0x181407c76: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181407c8f: mov r9, r12
    r9 = v2673;

    // 0x181407cb2: mov r13, rsi
    r13 = v2842;

    // 0x181407cb8: imul r8, rsi
    r8 = v2817;

    // 0x181407cce: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x181407cdc: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x181407cea: mov r15, qword ptr [r9 + 0x170]
    r15 = v2411;

    // 0x181407cf1: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x181407d06: mov r9, r8
    r9 = v2963;

    // 0x181407d18: mov r10, r9
    r10 = v3000;

    // 0x181407d1f: or rdi, r10
    rdi = v2967;

    // 0x181407d4b: or r8, r10
    r8 = v3064;

    // 0x181407d6b: mov rdi, rcx
    rdi = v2813;

    // 0x181407d71: imul rdi, rsi
    rdi = v3114;

    // 0x181407d93: mov rdi, rcx
    rdi = v2813;

    // 0x181407d96: sub rdi, rdx
    rdi = t2;

    // 0x181407d99: imul rdi, rsi
    rdi = v3158;

    // 0x181407dae: mov rdx, rcx
    rdx = v2813;

    // 0x181407db4: mov r8, rdx
    r8 = v3192;

    // 0x181407dc7: imul r9, rsi
    r9 = v3212;

    // 0x181407dce: mov rbx, r11
    rbx = v2805;

    // 0x181407df5: mov r11, r8
    r11 = v3264;

    // 0x181407e4b: imul rdi, r9
    rdi = v3345;

    // 0x181407e6f: imul r10, r12
    r10 = v3384;

    // 0x181407ea4: imul r11, r13
    r11 = v3423;

    // 0x181407eb8: mov r10, r15
    r10 = v2959;

    // 0x181407ed8: imul r11, rsi
    r11 = v3502;

    // 0x181407f17: imul rdi, r9
    rdi = v3573;

    // 0x181407f2e: imul r8, r12
    r8 = v3603;

    // 0x181407f58: imul r10, r13
    r10 = v3642;

    // 0x181407f6d: mov r10, rax
    r10 = v2961;

    // 0x181407f74: sub rcx, rax
    rcx = t3;

    // 0x181407f77: mov rdx, rsi
    rdx = v2903;

    // 0x181407f7a: imul rdx, rcx
    rdx = v3695;

    // 0x181407f8b: sub rcx, rax
    rcx = t4;

    // 0x181407f98: add rdi, rcx
    rdi = t5;

    // 0x181407f9b: imul rdi, rsi
    rdi = v3728;

    // 0x181407f9f: add rax, r10
    rax = t6;

    // 0x181407fa2: add rax, rdi
    rax = t7;

    // 0x181407fb3: mov rdi, r8
    rdi = v3680;

    // 0x181407fb6: xor r8, rsi
    r8 = v3767;

    // 0x181407fbd: mov rcx, r8
    rcx = v3778;

    // 0x181407fc4: mov rbx, r8
    rbx = v3778;

    // 0x181407fd8: mov r11, rdi
    r11 = v3769;

    // 0x181407fdb: mov r13, rdi
    r13 = v3769;

    // 0x181407fde: xor r11, r10
    r11 = v3807;

    // 0x181407fe5: mov rcx, r11
    rcx = v3820;

    // 0x181407fec: mov rdi, r11
    rdi = v3820;

    // 0x18140800e: mov r10, r13
    r10 = v3811;

    // 0x181408011: xor r10, r8
    r10 = v3871;

    // 0x181408018: mov rcx, r10
    rcx = v3882;

    // 0x18140801f: mov rsi, r10
    rsi = v3882;

    // 0x18140803d: mov r10, r13
    r10 = v3811;

    // 0x181408047: xor r10, r8
    r10 = v3929;

    // 0x18140804e: mov rcx, r10
    rcx = v3951;

    // 0x181408055: mov r11, r10
    r11 = v3951;

    // 0x1814080ac: mov r10, r13
    r10 = v3811;

    // 0x1814080af: xor r10, r8
    r10 = v4060;

    // 0x1814080b6: mov rcx, r10
    rcx = v4071;

    // 0x1814080bd: mov r11, r10
    r11 = v4071;

    // 0x1814080e8: mov r13, rcx
    r13 = v4132;

    // 0x1814080f9: mov rax, r15
    rax = v2959;

    // 0x1814080fc: mov r11, r15
    r11 = v2959;

    // 0x1814080ff: xor r11, r10
    r11 = v4152;

    // 0x181408106: mov rcx, r11
    rcx = v4165;

    // 0x18140810d: mov r8, r11
    r8 = v4165;

    // 0x181408121: xor r15, rbx
    r15 = v4194;

    // 0x181408128: mov rcx, r15
    rcx = v4203;

    // 0x18140812f: mov rdi, r15
    rdi = v4203;

    // 0x181408161: mov r15, rax
    r15 = v4154;

    // 0x181408164: mov r11, rax
    r11 = v4154;

    // 0x181408167: xor r11, r8
    r11 = v4270;

    // 0x18140816e: mov rcx, r11
    rcx = v4283;

    // 0x181408175: mov rbx, r11
    rbx = v4283;

    // 0x1814081b1: sub r8, rsi
    r8 = v4363;

    // 0x1814081b4: imul r8, rax
    r8 = v4365;

    // 0x1814081c8: mov r11, r15
    r11 = v4272;

    // 0x1814081cb: mov r13, r15
    r13 = v4272;

    // 0x1814081d5: xor r11, r10
    r11 = v4386;

    // 0x1814081dc: mov rcx, r11
    rcx = v4410;

    // 0x1814081e3: mov r15, r11
    r15 = v4410;

    // 0x181408209: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2961;

    // 0x18140820d: mov r10, qword ptr [rdx + rcx]
    r10 = v3272;

    // 0x181408214: mov rbx, rax
    rbx = v4485;

    // 0x181408225: mov r9, r13
    r9 = v4390;

    // 0x181408228: xor r9, rdx
    r9 = v4491;

    // 0x18140822f: mov rcx, r9
    rcx = v4502;

    // 0x181408236: mov r11, r9
    r11 = v4502;

    // 0x181408250: add r8, rsi
    r8 = v4373;

    // 0x18140826d: mov rsi, r10
    rsi = v4483;

    // 0x181408277: mov rcx, rsi
    rcx = v4604;

    // 0x18140827e: mov rdx, rsi
    rdx = v4604;

    // 0x18140828c: add r13, r8
    r13 = v4567;

    // 0x1814082a0: mov rdi, r10
    rdi = v4483;

    // 0x1814082aa: mov rcx, rdi
    rcx = v4667;

    // 0x1814082b1: mov rax, rdi
    rax = v4667;

    // 0x1814082cf: mov rdi, r10
    rdi = v4483;

    // 0x1814082d9: mov rcx, rdi
    rcx = v4725;

    // 0x1814082e0: mov r8, rdi
    r8 = v4725;

    // 0x1814082f7: mov rdx, rcx
    rdx = v4756;

    // 0x181408319: mov r8, r14
    r8 = v2811;

    // 0x18140833a: imul rdi, rcx
    rdi = v4838;

    // 0x18140833e: mov r11, rdi
    r11 = v4859;

    // 0x181408341: mov rcx, rdx
    rcx = v4763;

    // 0x181408357: mov rdi, r10
    rdi = v4483;

    // 0x181408365: mov rcx, rdi
    rcx = v4905;

    // 0x18140836c: mov r9, rdi
    r9 = v4905;

    // 0x181408396: mov r9, rcx
    r9 = v4979;

    // 0x1814083a3: mov rdi, r10
    rdi = v4483;

    // 0x1814083ad: mov rcx, rdi
    rcx = v4994;

    // 0x1814083b4: mov r12, rdi
    r12 = v4994;

    // 0x1814083c4: mov r10, r9
    r10 = v5025;

    // 0x1814083d5: mov rax, r12
    rax = v5056;

    // 0x1814083de: mov r15, r11
    r15 = v4863;

    // 0x1814083ef: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2844;

    // 0x1814083f6: mov r11, r14
    r11 = v5096;

    // 0x1814083f9: xor r11, rsi
    r11 = t8;

    // 0x1814083fc: imul r11, rsi
    r11 = t9;

    // 0x181408400: mov rcx, r11
    rcx = v5107;

    // 0x181408403: shr rcx, 0x3c
    rcx = t10;

    // 0x181408407: mov rdx, r11
    rdx = v5107;

    // 0x18140840a: shr rdx, 0x20
    rdx = t11;

    // 0x18140840e: shr rdx, cl
    rdx = t12;

    // 0x18140841e: xor rdx, r11
    rdx = t13;

    // 0x181408421: imul rdx, rsi
    rdx = t14;

    // 0x18140842f: mov r11, r14
    r11 = v5096;

    // 0x181408432: xor r11, rsi
    r11 = t15;

    // 0x181408435: imul r11, rsi
    r11 = t16;

    // 0x181408439: mov rcx, r11
    rcx = v5168;

    // 0x18140843c: shr rcx, 0x3c
    rcx = t17;

    // 0x181408440: mov rdi, r11
    rdi = v5168;

    // 0x181408443: shr rdi, 0x20
    rdi = t18;

    // 0x181408447: shr rdi, cl
    rdi = t19;

    // 0x18140844a: xor rdi, r11
    rdi = t20;

    // 0x18140844d: imul rdi, rsi
    rdi = t21;

    // 0x181408451: xor rdx, rdi
    rdx = t22;

    // 0x18140845e: xor r11, rdx
    r11 = t23;

    // 0x18140846b: mov rsi, r14
    rsi = v5096;

    // 0x18140846e: xor rsi, rdx
    rsi = t24;

    // 0x181408471: imul rsi, rdx
    rsi = t25;

    // 0x181408475: mov rcx, rsi
    rcx = v5235;

    // 0x181408478: shr rcx, 0x3c
    rcx = t26;

    // 0x18140847c: mov rbx, rsi
    rbx = v5235;

    // 0x18140847f: shr rbx, 0x20
    rbx = t27;

    // 0x181408483: shr rbx, cl
    rbx = t28;

    // 0x181408486: xor rbx, rsi
    rbx = t29;

    // 0x181408489: imul rbx, rdx
    rbx = t30;

    // 0x18140848d: xor rbx, rdi
    rbx = t31;

    // 0x18140849a: xor rcx, rbx
    rcx = t32;

    // 0x1814084a4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2901;

    // 0x1814084aa: lea rsi, [r15 + r9]
    rsi = v5081;

    // 0x1814084c5: imul r8, rax
    r8 = v5318;

    // 0x1814084c9: or rcx, r11
    rcx = t33;

    // 0x1814084cc: sete bl
    rbx = t34;

    // 0x1814084d9: mov rax, r14
    rax = v5096;

    // 0x1814084dc: xor rax, r11
    rax = t35;

    // 0x1814084df: imul rax, r11
    rax = t36;

    // 0x1814084e3: mov rcx, rax
    rcx = v5363;

    // 0x1814084e6: shr rcx, 0x3c
    rcx = t37;

    // 0x1814084ea: mov r15, rax
    r15 = v5363;

    // 0x1814084ed: shr r15, 0x20
    r15 = t38;

    // 0x1814084f1: shr r15, cl
    r15 = t39;

    // 0x1814084f4: and bl, dl
    rbx = t40;

    // 0x1814084f6: xor r15, rax
    r15 = t41;

    // 0x1814084f9: imul r15, r11
    r15 = t42;

    // 0x1814084fd: xor r15, rdi
    r15 = t43;

    // 0x181408519: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3748;

    // 0x18140851d: mov r15, qword ptr [rax + rcx]
    r15 = v3272;

    // 0x181408521: sete dl
    rdx = t44;

    // 0x181408524: mov r11, rdx
    r11 = v5440;

    // 0x181408531: mov rdx, r14
    rdx = v5096;

    // 0x181408534: xor rdx, r10
    rdx = t45;

    // 0x181408537: imul rdx, r10
    rdx = t46;

    // 0x18140853b: mov rcx, rdx
    rcx = v5455;

    // 0x18140853e: shr rcx, 0x3c
    rcx = t47;

    // 0x181408542: mov rax, rdx
    rax = v5455;

    // 0x181408545: shr rax, 0x20
    rax = t48;

    // 0x181408549: shr rax, cl
    rax = t49;

    // 0x18140854c: movzx ecx, bl
    rcx = t50;

    // 0x18140854f: and r11d, ecx
    r11 = t51;

    // 0x181408552: xor rax, rdx
    rax = t52;

    // 0x181408555: imul rax, r10
    rax = t53;

    // 0x181408559: xor rax, rdi
    rax = t54;

    // 0x18140855c: sub rax, r13
    rax = t55;

    // 0x18140855f: sub rax, qword ptr [rbp - 0x48]
    rax = t56;

    // 0x181408563: sub rax, r9
    rax = v5522;

    // 0x181408566: sub rax, r8
    rax = t57;

    // 0x181408573: add rdx, rax
    rdx = t58;

    // 0x18140858e: imul rdx, r11
    rdx = t59;

    // 0x181408592: add rax, rdx
    rax = t60;

    // 0x181408595: mov rdi, rax
    rdi = v5597;

    // 0x18140859c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4961;

    // 0x1814085a4: mov rax, qword ptr [rbp - 0x28]
    rax = v2811;

    // 0x1814085ac: sub r14, r15
    r14 = t61;

    // 0x1814085af: mov rax, r11
    rax = v5489;

    // 0x1814085b2: or rax, qword ptr [rbp - 0x10]
    rax = t62;

    // 0x1814085b6: mov cl, byte ptr [rbp - 1]
    rcx = t63;

    // 0x1814085ca: or r13, rax
    r13 = v5643;

    // 0x1814085cd: imul r14, r13
    r14 = t64;

    // 0x1814085d1: add r14, r15
    r14 = t65;

    // 0x1814085d4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2859;

    // 0x1814085df: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2946;

    // 0x1814085ea: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3811;

    // 0x181408605: imul rsi, r13
    rsi = t66;

    // 0x181408609: add rsi, qword ptr [rbp - 0xb0]
    rsi = t67;

    // 0x181408630: add rsi, r8
    rsi = v5789;

    // 0x181408633: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4345;

    // 0x18140863a: imul rsi, rcx
    rsi = v5791;

    // 0x18140864e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4531;

    // 0x181408656: or r14, rcx
    r14 = v5799;

    // 0x181408659: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2920;

    // 0x181408660: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2933;

    // 0x181408667: sub r10, r9
    r10 = t68;

    // 0x18140866a: imul r14, r10
    r14 = v5840;

    // 0x18140866e: add r14, r9
    r14 = t69;

    // 0x181408671: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4016;

    // 0x181408688: mov r15, qword ptr [rbp - 0x58]
    r15 = v5025;

    // 0x181408690: sub r8, rdi
    r8 = v5805;

    // 0x1814086a0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4846;

    // 0x1814086a4: imul r9, rcx
    r9 = v5896;

    // 0x1814086bc: or r15, rcx
    r15 = v5904;

    // 0x1814086bf: mov r12, qword ptr [rbp - 0x70]
    r12 = v4483;

    // 0x1814086c3: sub r12, r14
    r12 = t70;

    // 0x1814086c6: imul r12, r15
    r12 = v5941;

    // 0x1814086d4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2811;

    // 0x1814086db: sub r15, r14
    r15 = t71;

    // 0x1814086de: add r14, r12
    r14 = t72;

    // 0x1814086e1: sub r15, r12
    r15 = t73;

    // 0x1814086ee: add r12, r15
    r12 = t74;

    // 0x1814086f1: imul r12, rax
    r12 = t75;

    // 0x1814086f5: add r12, r14
    r12 = t76;

    // 0x1814086f8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2859;

    // 0x181408710: mov r15, qword ptr [rbp - 0x90]
    r15 = v4272;

    // 0x181408727: imul r14, r13
    r14 = t77;

    // 0x181408738: add rdx, r14
    rdx = t78;

    // 0x181408753: add rax, rbx
    rax = v6095;

    // 0x18140876c: sub r8, r10
    r8 = v5910;

    // 0x18140877c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6138;

    // 0x181408791: imul rbx, qword ptr [rbp - 0x18]
    rbx = t79;

    // 0x181408796: add rax, qword ptr [rbp - 0xc0]
    rax = v3232;

    // 0x1814087a0: add rax, rdi
    rax = v6180;

    // 0x1814087a6: add rax, r10
    rax = v6196;

    // 0x1814087ac: add rax, rbx
    rax = t80;

    // 0x1814087b9: add rdx, rax
    rdx = t81;

    // 0x1814087bc: add rdx, qword ptr [rbp - 0x20]
    rdx = t82;

    // 0x1814087c0: mov r12, rcx
    r12 = v6010;

    // 0x1814087ca: pop rbp
    rbp = v2057;

    // 0x1803bc3c6: mov rsp, r12
    rsp = v6246;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5695;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5727;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5764;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6002;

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
    rax = v6066;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6290;

    // 0x18014a178: mov rax, rcx
    rax = v6288;

    // 0x18014a185: mov rsi, rcx
    rsi = v6288;

    // 0x18014a188: imul rsi, r11
    rsi = t83;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6396;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t84;

    // 0x18014a193: mov rcx, rsi
    rcx = v6396;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t85;

    // 0x18014a19a: shr rdx, cl
    rdx = t86;

    // 0x18014a19d: xor rdx, rsi
    rdx = t87;

    // 0x18014a1a0: imul rdx, r11
    rdx = t88;

    // 0x18014a1a4: xor rdx, rax
    rdx = t89;

    // 0x18014a1b1: imul rax, rdx
    rax = t90;

    // 0x18014a1bf: xor rcx, rax
    rcx = t91;

    // 0x18014a1d1: imul rdx, rax
    rdx = t92;

    // 0x18014a1df: xor rsi, rdx
    rsi = t93;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6451;

    // 0x18014a1ea: mov rax, r11
    rax = v6481;

    // 0x18014a1ed: mul r10
    rax = t94;
    rdx = t95;

    // 0x18014a1f0: div r8
    rax = t96;
    rdx = t97;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee7f = t105;
    *(uint8_t*)0x7fff001fee7e = t106;
    *(uint8_t*)0x7fff001fee7d = t107;
    *(uint8_t*)0x7fff001fee7c = t108;
    *(uint8_t*)0x7fff001fee7b = t109;
    *(uint8_t*)0x7fff001fee7a = t110;
    *(uint8_t*)0x7fff001fee79 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001feebf = t119;
    *(uint8_t*)0x7fff001feebe = t120;
    *(uint8_t*)0x7fff001feebd = t121;
    *(uint8_t*)0x7fff001feebc = t122;
    *(uint8_t*)0x7fff001feebb = t123;
    *(uint8_t*)0x7fff001feeba = t124;
    *(uint8_t*)0x7fff001feeb9 = t125;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t126;
    *(uint8_t*)0x7fff001feec6 = t127;
    *(uint8_t*)0x7fff001feec5 = t128;
    *(uint8_t*)0x7fff001feec4 = t129;
    *(uint8_t*)0x7fff001feec3 = t130;
    *(uint8_t*)0x7fff001feec2 = t131;
    *(uint8_t*)0x7fff001feec1 = t132;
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
    *(uint8_t*)0x7fff001feee7 = t133;
    *(uint8_t*)0x7fff001feee6 = t134;
    *(uint8_t*)0x7fff001feee5 = t135;
    *(uint8_t*)0x7fff001feee4 = t136;
    *(uint8_t*)0x7fff001feee3 = t137;
    *(uint8_t*)0x7fff001feee2 = t138;
    *(uint8_t*)0x7fff001feee1 = t139;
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
    *(uint8_t*)0x7fff001feeff = t140;
    *(uint8_t*)0x7fff001feefe = t141;
    *(uint8_t*)0x7fff001feefd = t142;
    *(uint8_t*)0x7fff001feefc = t143;
    *(uint8_t*)0x7fff001feefb = t144;
    *(uint8_t*)0x7fff001feefa = t145;
    *(uint8_t*)0x7fff001feef9 = t146;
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
    *(uint8_t*)0x7fff001fef0f = t147;
    *(uint8_t*)0x7fff001fef0e = t148;
    *(uint8_t*)0x7fff001fef0d = t149;
    *(uint8_t*)0x7fff001fef0c = t150;
    *(uint8_t*)0x7fff001fef0b = t151;
    *(uint8_t*)0x7fff001fef0a = t152;
    *(uint8_t*)0x7fff001fef09 = t153;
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
    *(uint8_t*)0x7fff001fef37 = t154;
    *(uint8_t*)0x7fff001fef36 = t155;
    *(uint8_t*)0x7fff001fef35 = t156;
    *(uint8_t*)0x7fff001fef34 = t157;
    *(uint8_t*)0x7fff001fef33 = t158;
    *(uint8_t*)0x7fff001fef32 = t159;
    *(uint8_t*)0x7fff001fef31 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef7f = t168;
    *(uint8_t*)0x7fff001fef7e = t169;
    *(uint8_t*)0x7fff001fef7d = t170;
    *(uint8_t*)0x7fff001fef7c = t171;
    *(uint8_t*)0x7fff001fef7b = t172;
    *(uint8_t*)0x7fff001fef7a = t173;
    *(uint8_t*)0x7fff001fef79 = t174;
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
    *(uint8_t*)0x7fff001fefbf = t175;
    *(uint8_t*)0x7fff001fefbe = t176;
    *(uint8_t*)0x7fff001fefbd = t177;
    *(uint8_t*)0x7fff001fefbc = t178;
    *(uint8_t*)0x7fff001fefbb = t179;
    *(uint8_t*)0x7fff001fefba = t180;
    *(uint8_t*)0x7fff001fefb9 = t181;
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

    // 0x1803bf9af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181592051: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181592062: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181407c26: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181407c35: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x73;
    *(uint8_t*)0x7fff001fedf6 = 0xd1;
    *(uint8_t*)0x7fff001fedf5 = 0xf;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x2a;
    *(uint8_t*)0x7fff001fedf2 = 0x2b;
    *(uint8_t*)0x7fff001fedf1 = 0x9;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x181407c6f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x135e97756291acaa;

    // 0x181407c7e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t182;
    *(uint8_t*)0x7fff001fed8e = t183;
    *(uint8_t*)0x7fff001fed8d = t184;
    *(uint8_t*)0x7fff001fed8c = t185;
    *(uint8_t*)0x7fff001fed8b = t186;
    *(uint8_t*)0x7fff001fed8a = t187;
    *(uint8_t*)0x7fff001fed89 = t188;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x181407c95: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6f29b086dbeacd70;

    // 0x181407ca6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6f29b086dbeacd6f;

    // 0x181407cac: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181407cbc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2859;

    // 0x181407cc7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2920;

    // 0x181407cd5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t189;
    *(uint8_t*)0x7fff001fed66 = t190;
    *(uint8_t*)0x7fff001fed65 = t191;
    *(uint8_t*)0x7fff001fed64 = t192;
    *(uint8_t*)0x7fff001fed63 = t193;
    *(uint8_t*)0x7fff001fed62 = t194;
    *(uint8_t*)0x7fff001fed61 = t195;
    *(uint64_t*)0x7fff001fed60 = v2933;

    // 0x181407ce3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t196;
    *(uint8_t*)0x7fff001fed6e = t197;
    *(uint8_t*)0x7fff001fed6d = t198;
    *(uint8_t*)0x7fff001fed6c = t199;
    *(uint8_t*)0x7fff001fed6b = t200;
    *(uint8_t*)0x7fff001fed6a = t201;
    *(uint8_t*)0x7fff001fed69 = t202;
    *(uint64_t*)0x7fff001fed68 = v2946;

    // 0x181407d0f: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181407d29: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181407d75: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fed50 = v3104;

    // 0x181407d9d: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed50 = v3148;

    // 0x181407de1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xe5;
    *(uint8_t*)0x7fff001fed7e = 0x56;
    *(uint8_t*)0x7fff001fed7d = 0x6;
    *(uint8_t*)0x7fff001fed7c = 0x1b;
    *(uint8_t*)0x7fff001fed7b = 0x3b;
    *(uint8_t*)0x7fff001fed7a = 0x24;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v3244;

    // 0x181407df8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x94;
    *(uint8_t*)0x7fff001fed86 = 0xcb;
    *(uint8_t*)0x7fff001fed85 = 0xb2;
    *(uint8_t*)0x7fff001fed84 = 0x29;
    *(uint8_t*)0x7fff001fed83 = 0x8;
    *(uint8_t*)0x7fff001fed82 = 0x55;
    *(uint8_t*)0x7fff001fed81 = 0x16;
    *(uint64_t*)0x7fff001fed80 = v3264;

    // 0x181407e19: cmp r14, r10
    *(bytes<0>*)<sym> = 0xa3d8d08f1d9cc3f8;

    // 0x181407e2a: mov qword ptr [r10 + rdi], r11
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0xcb;
    *(uint8_t*)0x7fff001fed55 = 0xb2;
    *(uint8_t*)0x7fff001fed54 = 0x29;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0x55;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v3272;

    // 0x181407e96: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3232;

    // 0x181407ea0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2901;

    // 0x181407ee9: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x18033107f = 0x0;
    *(uint8_t*)0x18033107e = 0x0;
    *(uint8_t*)0x18033107d = 0x0;
    *(uint8_t*)0x18033107c = 0x0;
    *(uint8_t*)0x18033107b = 0x0;
    *(uint8_t*)0x18033107a = 0x0;
    *(uint8_t*)0x180331079 = 0x0;
    *(uint64_t*)0x180331078 = v3524;

    // 0x181407f70: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x181407fa5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t210;
    *(uint8_t*)0x7fff001fee16 = t211;
    *(uint8_t*)0x7fff001fee15 = t212;
    *(uint8_t*)0x7fff001fee14 = t213;
    *(uint8_t*)0x7fff001fee13 = t214;
    *(uint8_t*)0x7fff001fee12 = t215;
    *(uint8_t*)0x7fff001fee11 = t216;
    *(uint64_t*)0x7fff001fee10 = v3748;

    // 0x181408040: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3811;

    // 0x181408086: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xe;
    *(uint8_t*)0x7fff001fed96 = 0x40;
    *(uint8_t*)0x7fff001fed95 = 0x41;
    *(uint8_t*)0x7fff001fed94 = 0x2c;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v4016;

    // 0x1814080db: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7e6cb77f65f9393;

    // 0x1814080eb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4132;

    // 0x1814081a0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4345;

    // 0x1814081ce: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4272;

    // 0x181408206: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbdd3204b077a87f5;

    // 0x181408242: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4531;

    // 0x1814082fa: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x8d;
    *(uint8_t*)0x7fff001fedce = 0x32;
    *(uint8_t*)0x7fff001fedcd = 0xc7;
    *(uint8_t*)0x7fff001fedcc = 0x6;
    *(uint8_t*)0x7fff001fedcb = 0xc3;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xd;
    *(uint64_t*)0x7fff001fedc8 = v4756;

    // 0x181408315: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0xb9;
    *(uint8_t*)0x7fff001fedd5 = 0x11;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0x77;
    *(uint8_t*)0x7fff001fedd2 = 0x56;
    *(uint8_t*)0x7fff001fedd1 = 0x73;
    *(uint64_t*)0x7fff001fedd0 = v4796;

    // 0x18140831c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xcb;
    *(uint8_t*)0x7fff001fee0e = 0x2c;
    *(uint8_t*)0x7fff001fee0d = 0xa2;
    *(uint8_t*)0x7fff001fee0c = 0xe5;
    *(uint8_t*)0x7fff001fee0b = 0x5;
    *(uint8_t*)0x7fff001fee0a = 0xf1;
    *(uint8_t*)0x7fff001fee09 = 0x8f;
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x181408336: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4846;

    // 0x18140835a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x94;
    *(uint8_t*)0x7fff001fedc6 = 0xcb;
    *(uint8_t*)0x7fff001fedc5 = 0xb2;
    *(uint8_t*)0x7fff001fedc4 = 0x29;
    *(uint8_t*)0x7fff001fedc3 = 0x8;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0x16;
    *(uint64_t*)0x7fff001fedc0 = v4483;

    // 0x18140838f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x9a;
    *(uint8_t*)0x7fff001fede6 = 0x25;
    *(uint8_t*)0x7fff001fede5 = 0x26;
    *(uint8_t*)0x7fff001fede4 = 0x96;
    *(uint8_t*)0x7fff001fede3 = 0x55;
    *(uint8_t*)0x7fff001fede2 = 0x5c;
    *(uint8_t*)0x7fff001fede1 = 0x3b;
    *(uint64_t*)0x7fff001fede0 = v4961;

    // 0x1814083c7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5025;

    // 0x1814083e1: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xc6;
    *(uint8_t*)0x7fff001fedee = 0x4e;
    *(uint8_t*)0x7fff001feded = 0x73;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v4863;

    // 0x1814084c1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x18140850c: cmp r15, rax
    *(bytes<0>*)<sym> = t217;

    // 0x18140854c: movzx ecx, bl
    *(bytes<0>*)<sym> = t218;
    *(bytes<0>*)<sym> = t219;

    // 0x18140854f: and r11d, ecx
    *(bytes<0>*)<sym> = t220;

    // 0x18140858a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t221;
    *(uint8_t*)0x7fff001fee1e = t222;
    *(uint8_t*)0x7fff001fee1d = t223;
    *(uint8_t*)0x7fff001fee1c = t224;
    *(uint8_t*)0x7fff001fee1b = t225;
    *(uint8_t*)0x7fff001fee1a = t226;
    *(uint8_t*)0x7fff001fee19 = t227;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x181408598: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t228;
    *(uint8_t*)0x7fff001fee16 = t229;
    *(uint8_t*)0x7fff001fee15 = t230;
    *(uint8_t*)0x7fff001fee14 = t231;
    *(uint8_t*)0x7fff001fee13 = t232;
    *(uint8_t*)0x7fff001fee12 = t233;
    *(uint8_t*)0x7fff001fee11 = t234;
    *(uint64_t*)0x7fff001fee10 = v5597;

    // 0x1814085d8: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t235;
    *(uint8_t*)0x7fff001fee46 = t236;
    *(uint8_t*)0x7fff001fee45 = t237;
    *(uint8_t*)0x7fff001fee44 = t238;
    *(uint8_t*)0x7fff001fee43 = t239;
    *(uint8_t*)0x7fff001fee42 = t240;
    *(uint8_t*)0x7fff001fee41 = t241;
    *(uint64_t*)0x7fff001fee40 = v5605;

    // 0x1814085db: mov qword ptr [rdx + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
    *(uint64_t*)0x7fff001fee78 = v5695;

    // 0x1814085e6: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v5727;

    // 0x181408610: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
    *(uint64_t*)0x7fff001feec0 = v5764;

    // 0x1814086fc: mov qword ptr [rcx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
    *(uint64_t*)0x7fff001fef08 = v6002;

    // 0x18140873b: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
    *(uint64_t*)0x7fff001fefb0 = v6066;

    // 0x181408756: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0x4b;
    *(uint8_t*)0x7fff001fefdd = 0x3f;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0x2a;
    *(uint8_t*)0x7fff001fefd9 = 0x4a;
    *(uint64_t*)0x7fff001fefd8 = v6103;

    // 0x1803bc3c9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc3ce;

    // 0x1803bc3d6: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc3db;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t277;
    *(uint8_t*)0x7fff001feff6 = t278;
    *(uint8_t*)0x7fff001feff5 = t279;
    *(uint8_t*)0x7fff001feff4 = t280;
    *(uint8_t*)0x7fff001feff3 = t281;
    *(uint8_t*)0x7fff001feff2 = t282;
    *(uint8_t*)0x7fff001feff1 = t283;
    *(uint64_t*)0x7fff001feff0 = v6316;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t284;
    *(uint8_t*)0x7fff001fefee = t285;
    *(uint8_t*)0x7fff001fefed = t286;
    *(uint8_t*)0x7fff001fefec = t287;
    *(uint8_t*)0x7fff001fefeb = t288;
    *(uint8_t*)0x7fff001fefea = t289;
    *(uint8_t*)0x7fff001fefe9 = t290;
    *(uint64_t*)0x7fff001fefe8 = v6274;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t291;
    *(uint8_t*)0x7fff001fefe6 = t292;
    *(uint8_t*)0x7fff001fefe5 = t293;
    *(uint8_t*)0x7fff001fefe4 = t294;
    *(uint8_t*)0x7fff001fefe3 = t295;
    *(uint8_t*)0x7fff001fefe2 = t296;
    *(uint8_t*)0x7fff001fefe1 = t297;
    *(uint64_t*)0x7fff001fefe0 = v6308;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6302;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t298;
```
