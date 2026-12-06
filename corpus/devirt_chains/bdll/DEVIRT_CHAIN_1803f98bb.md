# Devirtualized pseudocode — chain bdll_1803f98bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f98bb` |
| seed | `0xec413c6d25592e9a` |
| insns_emulated | `787` |
| expected_insns | `695` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 703 |
| raw mem_writes | 948 |
| stmts after lifting | 1651 |
| constant-only writes before fold | 1048 |
| constant-only writes after fold  | 1048 |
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
    t1 = (v2886 - v2861)
    t2 = (v2954 + v2969)
    t3 = (v3198 - v2833)
    t4 = (v3611 - v3613)
    t5 = (v3615 - v3631)
    t6 = (v3646 + v3638)
    t7 = (v3631 + v3613)
    t8 = (v3660 + v3656)
    t9 = (v5098 ^ v5094)
   t10 = (v5100 * v5094)
   t11 = (v5111 >> 0x3c)
   t12 = (v5120 >> 0x20)
   t13 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t14 = (v5138 ^ v5136)
   t15 = (v5140 * v5136)
   t16 = (v5151 >> 0x3c)
   t17 = (v5160 >> 0x20)
   t18 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t19 = (v5129 ^ v5107)
   t20 = (v5176 * v5094)
   t21 = (v5169 ^ v5147)
   t22 = (v5187 * v5136)
   t23 = (v5183 ^ v5194)
   t24 = (v5205 ^ v5198)
   t25 = (v5216 ^ v5214)
   t26 = (v5218 * v5214)
   t27 = (v5229 >> 0x3c)
   t28 = (v5238 >> 0x20)
   t29 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t30 = (v5247 ^ v5225)
   t31 = (v5254 * v5214)
   t32 = (v5261 ^ v5194)
   t33 = (v5272 ^ v5265)
   t34 = (v5283 ^ v5281)
   t35 = (v5285 * v5281)
   t36 = (v5296 >> 0x3c)
   t37 = (v5305 >> 0x20)
   t38 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t39 = (v5274 | v5207)
   t40 = (v5314 ^ v5292)
   t41 = (v5328 * v5281)
   t42 = (v5335 ^ v5194)
   t43 = (v5346 ^ v5339)
   t44 = (v5348 | v5321)
   t45 = concat(0x0, ((v5397 == 1) ? 0x1 : 0x0))
   t46 = (v5096 ^ v5401)
   t47 = (v5403 * v5401)
   t48 = (v5414 >> 0x3c)
   t49 = (v5423 >> 0x20)
   t50 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
   t51 = (v5432 ^ v5410)
   t52 = (v5459 * v5401)
   t53 = (v5466 ^ v5194)
   t54 = (v5481 + v5470)
   t55 = (v5470 - v4702)
   t56 = (v5508 - v4889)
   t57 = (v5540 + v5532)
   t58 = (v5689 - v5691)
   t59 = (v5691 + v5710)
   t60 = (v5722 - v5714)
   t61 = (v5710 + v5732)
   t62 = (v5693 - v5747)
   t63 = (v5810 - v5812)
   t64 = (v5826 - v5812)
   t65 = (v5812 + v5822)
   t66 = (v5828 - v5822)
   t67 = (v5890 - v5892)
   t68 = (v5939 - v5935)
   t69 = (v5980 - v5714)
   t70 = (v5982 - v5990)
   t71 = (v5990 + v5714)
   t72 = (v6340 * v6338)
   t73 = (v6346 >> 0x20)
   t74 = (v6355 >> 0x3c)
   t75 = (v6348 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
   t76 = (v6364 ^ v6342)
   t77 = (v6371 * v6338)
   t78 = (v6378 ^ v6336)
   t79 = (v6389 * v6382)
   t80 = (v6395 ^ v6391)
   t81 = (v6382 * v6412)
   t82 = (v6418 ^ v6414)
   t83 = extract<63:0>(bvudiv(0x0, zext<?>(v6226)))
   t84 = extract<63:0>(bvurem(0x0, zext<?>(v6226)))
   t85 = extract<63:56>(v2059)
   t86 = extract<55:48>(v2059)
   t87 = extract<47:40>(v2059)
   t88 = extract<39:32>(v2059)
   t89 = extract<31:24>(v2059)
   t90 = extract<23:16>(v2059)
   t91 = extract<15:8>(v2059)
   t92 = extract<63:56>(v2050)
   t93 = extract<55:48>(v2050)
   t94 = extract<47:40>(v2050)
   t95 = extract<39:32>(v2050)
   t96 = extract<31:24>(v2050)
   t97 = extract<23:16>(v2050)
   t98 = extract<15:8>(v2050)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2048)
  t107 = extract<55:48>(v2048)
  t108 = extract<47:40>(v2048)
  t109 = extract<39:32>(v2048)
  t110 = extract<31:24>(v2048)
  t111 = extract<23:16>(v2048)
  t112 = extract<15:8>(v2048)
  t113 = extract<63:56>(v2049)
  t114 = extract<55:48>(v2049)
  t115 = extract<47:40>(v2049)
  t116 = extract<39:32>(v2049)
  t117 = extract<31:24>(v2049)
  t118 = extract<23:16>(v2049)
  t119 = extract<15:8>(v2049)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2051)
  t135 = extract<55:48>(v2051)
  t136 = extract<47:40>(v2051)
  t137 = extract<39:32>(v2051)
  t138 = extract<31:24>(v2051)
  t139 = extract<23:16>(v2051)
  t140 = extract<15:8>(v2051)
  t141 = extract<63:56>(v2247)
  t142 = extract<55:48>(v2247)
  t143 = extract<47:40>(v2247)
  t144 = extract<39:32>(v2247)
  t145 = extract<31:24>(v2247)
  t146 = extract<23:16>(v2247)
  t147 = extract<15:8>(v2247)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2057)
  t163 = extract<55:48>(v2057)
  t164 = extract<47:40>(v2057)
  t165 = extract<39:32>(v2057)
  t166 = extract<31:24>(v2057)
  t167 = extract<23:16>(v2057)
  t168 = extract<15:8>(v2057)
  t169 = extract<63:56>(v2805)
  t170 = extract<55:48>(v2805)
  t171 = extract<47:40>(v2805)
  t172 = extract<39:32>(v2805)
  t173 = extract<31:24>(v2805)
  t174 = extract<23:16>(v2805)
  t175 = extract<15:8>(v2805)
  t176 = extract<63:56>(v2820)
  t177 = extract<55:48>(v2820)
  t178 = extract<47:40>(v2820)
  t179 = extract<39:32>(v2820)
  t180 = extract<31:24>(v2820)
  t181 = extract<23:16>(v2820)
  t182 = extract<15:8>(v2820)
  t183 = extract<63:56>(v2835)
  t184 = extract<55:48>(v2835)
  t185 = extract<47:40>(v2835)
  t186 = extract<39:32>(v2835)
  t187 = extract<31:24>(v2835)
  t188 = extract<23:16>(v2835)
  t189 = extract<15:8>(v2835)
  t190 = extract<63:56>(v2848)
  t191 = extract<55:48>(v2848)
  t192 = extract<47:40>(v2848)
  t193 = extract<39:32>(v2848)
  t194 = extract<31:24>(v2848)
  t195 = extract<23:16>(v2848)
  t196 = extract<15:8>(v2848)
  t197 = extract<63:56>(v2913)
  t198 = extract<55:48>(v2913)
  t199 = extract<47:40>(v2913)
  t200 = extract<39:32>(v2913)
  t201 = extract<31:24>(v2913)
  t202 = extract<23:16>(v2913)
  t203 = extract<15:8>(v2913)
  t204 = extract<63:56>(v2926)
  t205 = extract<55:48>(v2926)
  t206 = extract<47:40>(v2926)
  t207 = extract<39:32>(v2926)
  t208 = extract<31:24>(v2926)
  t209 = extract<23:16>(v2926)
  t210 = extract<15:8>(v2926)
  t211 = extract<63:56>(v2941)
  t212 = extract<55:48>(v2941)
  t213 = extract<47:40>(v2941)
  t214 = extract<39:32>(v2941)
  t215 = extract<31:24>(v2941)
  t216 = extract<23:16>(v2941)
  t217 = extract<15:8>(v2941)
  t218 = extract<63:56>(v2988)
  t219 = extract<55:48>(v2988)
  t220 = extract<47:40>(v2988)
  t221 = extract<39:32>(v2988)
  t222 = extract<31:24>(v2988)
  t223 = extract<23:16>(v2988)
  t224 = extract<15:8>(v2988)
  t225 = extract<63:56>(v5489)
  t226 = extract<55:48>(v5489)
  t227 = extract<47:40>(v5489)
  t228 = extract<39:32>(v5489)
  t229 = extract<31:24>(v5489)
  t230 = extract<23:16>(v5489)
  t231 = extract<15:8>(v5489)
  t232 = extract<63:56>(v5732)
  t233 = extract<55:48>(v5732)
  t234 = extract<47:40>(v5732)
  t235 = extract<39:32>(v5732)
  t236 = extract<31:24>(v5732)
  t237 = extract<23:16>(v5732)
  t238 = extract<15:8>(v5732)
  t239 = extract<63:56>(v5858)
  t240 = extract<55:48>(v5858)
  t241 = extract<47:40>(v5858)
  t242 = extract<39:32>(v5858)
  t243 = extract<31:24>(v5858)
  t244 = extract<23:16>(v5858)
  t245 = extract<15:8>(v5858)
  t246 = extract<63:56>(v5906)
  t247 = extract<55:48>(v5906)
  t248 = extract<47:40>(v5906)
  t249 = extract<39:32>(v5906)
  t250 = extract<31:24>(v5906)
  t251 = extract<23:16>(v5906)
  t252 = extract<15:8>(v5906)
  t253 = extract<63:56>(v6028)
  t254 = extract<55:48>(v6028)
  t255 = extract<47:40>(v6028)
  t256 = extract<39:32>(v6028)
  t257 = extract<31:24>(v6028)
  t258 = extract<23:16>(v6028)
  t259 = extract<15:8>(v6028)
  t260 = extract<63:56>(v6079)
  t261 = extract<55:48>(v6079)
  t262 = extract<47:40>(v6079)
  t263 = extract<39:32>(v6079)
  t264 = extract<31:24>(v6079)
  t265 = extract<23:16>(v6079)
  t266 = extract<15:8>(v6079)
  t267 = extract<63:56>(v6262)
  t268 = extract<55:48>(v6262)
  t269 = extract<47:40>(v6262)
  t270 = extract<39:32>(v6262)
  t271 = extract<31:24>(v6262)
  t272 = extract<23:16>(v6262)
  t273 = extract<15:8>(v6262)
  t274 = extract<63:56>(v6220)
  t275 = extract<55:48>(v6220)
  t276 = extract<47:40>(v6220)
  t277 = extract<39:32>(v6220)
  t278 = extract<31:24>(v6220)
  t279 = extract<23:16>(v6220)
  t280 = extract<15:8>(v6220)
  t281 = extract<63:56>(v6254)
  t282 = extract<55:48>(v6254)
  t283 = extract<47:40>(v6254)
  t284 = extract<39:32>(v6254)
  t285 = extract<31:24>(v6254)
  t286 = extract<23:16>(v6254)
  t287 = extract<15:8>(v6254)
  t288 = (v6248 & v6397)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b2fddc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ffe22b: mov rbp, rsp
    rbp = v2770;

    // 0x180ffe235: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ffe240: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ffe24c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180ffe251: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ffe25d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ffe265: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ffe271: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ffe280: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180ffe288: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ffe2a9: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe2ac: sub rdx, rcx
    rdx = t1;

    // 0x180ffe2af: imul rdx, rbx
    rdx = v2888;

    // 0x180ffe2bf: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180ffe2ce: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ffe2dd: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180ffe2e5: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180ffe2f1: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ffe31e: add rsi, r9
    rsi = t2;

    // 0x180ffe333: mov rsi, rdx
    rsi = v2956;

    // 0x180ffe348: mov r11, rsi
    r11 = v3042;

    // 0x180ffe34f: or r10, r11
    r10 = v3009;

    // 0x180ffe37a: or rdx, r11
    rdx = v3106;

    // 0x180ffe39a: mov rsi, rdi
    rsi = v2884;

    // 0x180ffe3a0: imul rsi, rbx
    rsi = v3156;

    // 0x180ffe3c2: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe3c5: sub rdx, rax
    rdx = t3;

    // 0x180ffe3c8: imul rdx, rbx
    rdx = v3200;

    // 0x180ffe3e0: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe3f3: imul rsi, rbx
    rsi = v3252;

    // 0x180ffe446: imul rax, rbx
    rax = v3334;

    // 0x180ffe47d: imul rdx, rsi
    rdx = v3392;

    // 0x180ffe481: mov r14, rsi
    r14 = v3363;

    // 0x180ffe49b: mov r9, rsi
    r9 = v3434;

    // 0x180ffe4d0: add rax, rsi
    rax = v3503;

    // 0x180ffe4e0: mov rdx, r13
    rdx = v2939;

    // 0x180ffe508: mov rcx, rsi
    rcx = v3544;

    // 0x180ffe50b: imul rcx, rbx
    rcx = v3584;

    // 0x180ffe520: mov rax, rdi
    rax = v2884;

    // 0x180ffe523: mov rdx, qword ptr [rbp - 8]
    rdx = v2941;

    // 0x180ffe527: sub rax, rdx
    rax = t4;

    // 0x180ffe52a: mov r9, rbx
    r9 = v2882;

    // 0x180ffe52d: imul r9, rax
    r9 = v3615;

    // 0x180ffe53e: sub rax, rsi
    rax = t5;

    // 0x180ffe54b: add rcx, rax
    rcx = t6;

    // 0x180ffe54e: imul rcx, rbx
    rcx = v3648;

    // 0x180ffe552: add rsi, rdx
    rsi = t7;

    // 0x180ffe555: add rsi, rcx
    rsi = t8;

    // 0x180ffe565: mov rcx, r8
    rcx = v2818;

    // 0x180ffe57b: imul r10, rbx
    r10 = v3705;

    // 0x180ffe5b5: imul r11, r14
    r11 = v3744;

    // 0x180ffe5c9: mov r10, r13
    r10 = v2939;

    // 0x180ffe5cc: xor r10, rax
    r10 = v3805;

    // 0x180ffe5d3: mov rcx, r10
    rcx = v3816;

    // 0x180ffe5da: mov r14, r10
    r14 = v3816;

    // 0x180ffe602: mov r10, r13
    r10 = v2939;

    // 0x180ffe605: xor r10, rdx
    r10 = v3866;

    // 0x180ffe60c: mov rcx, r10
    rcx = v3877;

    // 0x180ffe613: mov rax, r10
    rax = v3877;

    // 0x180ffe635: mov r12, r13
    r12 = v2939;

    // 0x180ffe638: xor r12, rdx
    r12 = v3924;

    // 0x180ffe63f: mov rcx, r12
    rcx = v3946;

    // 0x180ffe646: mov r10, r12
    r10 = v3946;

    // 0x180ffe671: mov rdx, r13
    rdx = v2939;

    // 0x180ffe674: xor rdx, rax
    rdx = v4003;

    // 0x180ffe67b: mov rcx, rdx
    rcx = v4014;

    // 0x180ffe682: mov r12, rdx
    r12 = v4014;

    // 0x180ffe6c9: mov rdx, r13
    rdx = v2939;

    // 0x180ffe6cc: xor rdx, rax
    rdx = v4099;

    // 0x180ffe6d3: mov rcx, rdx
    rcx = v4110;

    // 0x180ffe6da: mov r12, rdx
    r12 = v4110;

    // 0x180ffe6fb: mov rax, qword ptr [rbp - 8]
    rax = v2941;

    // 0x180ffe6ff: mov rax, qword ptr [r9 + rax]
    rax = v3274;

    // 0x180ffe711: mov rax, qword ptr [rax + rsi]
    rax = v3274;

    // 0x180ffe728: mov r10, rax
    r10 = v4203;

    // 0x180ffe739: mov rdx, r9
    rdx = v4197;

    // 0x180ffe73c: xor rdx, rdi
    rdx = v4223;

    // 0x180ffe743: mov rcx, rdx
    rcx = v4234;

    // 0x180ffe74a: mov rax, rdx
    rax = v4234;

    // 0x180ffe761: mov rsi, r9
    rsi = v4197;

    // 0x180ffe764: mov r11, r9
    r11 = v4197;

    // 0x180ffe767: xor rsi, rdx
    rsi = v4270;

    // 0x180ffe76e: mov rcx, rsi
    rcx = v4283;

    // 0x180ffe775: mov r9, rsi
    r9 = v4283;

    // 0x180ffe797: mov rsi, r11
    rsi = v4274;

    // 0x180ffe79a: xor rsi, rdx
    rsi = v4334;

    // 0x180ffe7a1: mov rcx, rsi
    rcx = v4345;

    // 0x180ffe7a8: mov rdi, rsi
    rdi = v4345;

    // 0x180ffe7ed: sub rdi, r8
    rdi = v4434;

    // 0x180ffe7f0: imul rdi, rsi
    rdi = v4436;

    // 0x180ffe804: mov r9, r11
    r9 = v4274;

    // 0x180ffe80b: xor r9, rsi
    r9 = v4457;

    // 0x180ffe812: mov rcx, r9
    rcx = v4479;

    // 0x180ffe819: mov r10, r9
    r10 = v4479;

    // 0x180ffe841: mov r14, rdx
    r14 = v4550;

    // 0x180ffe851: mov r9, r11
    r9 = v4274;

    // 0x180ffe854: xor r9, rsi
    r9 = v4556;

    // 0x180ffe85b: mov rcx, r9
    rcx = v4567;

    // 0x180ffe862: mov r10, r9
    r10 = v4567;

    // 0x180ffe87d: add rdi, r8
    rdi = v4444;

    // 0x180ffe89a: mov rsi, r13
    rsi = v2939;

    // 0x180ffe89d: xor rsi, rdx
    rsi = v4658;

    // 0x180ffe8a4: mov rcx, rsi
    rcx = v4669;

    // 0x180ffe8ab: mov rax, rsi
    rax = v4669;

    // 0x180ffe8b9: add r9, rdi
    r9 = v4632;

    // 0x180ffe8cd: mov rdi, r13
    rdi = v2939;

    // 0x180ffe8d0: xor rdi, rsi
    rdi = v4721;

    // 0x180ffe8d7: mov rcx, rdi
    rcx = v4732;

    // 0x180ffe8de: mov rdx, rdi
    rdx = v4732;

    // 0x180ffe8fc: mov rdi, r13
    rdi = v2939;

    // 0x180ffe8ff: xor rdi, rsi
    rdi = v4779;

    // 0x180ffe906: mov rcx, rdi
    rcx = v4790;

    // 0x180ffe90d: mov r8, rdi
    r8 = v4790;

    // 0x180ffe93e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3363;

    // 0x180ffe959: imul r11, rdi
    r11 = v4868;

    // 0x180ffe970: mov rdi, r13
    rdi = v2939;

    // 0x180ffe973: xor rdi, rsi
    rdi = v4909;

    // 0x180ffe97a: mov rcx, rdi
    rcx = v4920;

    // 0x180ffe981: mov r8, rdi
    r8 = v4920;

    // 0x180ffe9be: xor r13, rdx
    r13 = v5001;

    // 0x180ffe9c5: mov rcx, r13
    rcx = v5010;

    // 0x180ffe9cc: mov rsi, r13
    rsi = v5010;

    // 0x180ffe9f3: mov r13, qword ptr [rbp - 0x18]
    r13 = v3434;

    // 0x180ffea07: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x180ffea0b: mov rdi, r12
    rdi = v5096;

    // 0x180ffea0e: xor rdi, rsi
    rdi = t9;

    // 0x180ffea11: imul rdi, rsi
    rdi = t10;

    // 0x180ffea15: mov rcx, rdi
    rcx = v5107;

    // 0x180ffea18: shr rcx, 0x3c
    rcx = t11;

    // 0x180ffea1c: mov rdx, rdi
    rdx = v5107;

    // 0x180ffea1f: shr rdx, 0x20
    rdx = t12;

    // 0x180ffea23: shr rdx, cl
    rdx = t13;

    // 0x180ffea30: mov r15, r12
    r15 = v5096;

    // 0x180ffea33: xor r15, rbx
    r15 = t14;

    // 0x180ffea36: imul r15, rbx
    r15 = t15;

    // 0x180ffea3a: mov rcx, r15
    rcx = v5147;

    // 0x180ffea3d: shr rcx, 0x3c
    rcx = t16;

    // 0x180ffea41: mov rax, r15
    rax = v5147;

    // 0x180ffea44: shr rax, 0x20
    rax = t17;

    // 0x180ffea48: shr rax, cl
    rax = t18;

    // 0x180ffea4b: xor rdx, rdi
    rdx = t19;

    // 0x180ffea4e: imul rdx, rsi
    rdx = t20;

    // 0x180ffea52: xor rax, r15
    rax = t21;

    // 0x180ffea55: imul rax, rbx
    rax = t22;

    // 0x180ffea59: xor rdx, rax
    rdx = t23;

    // 0x180ffea66: xor rsi, rdx
    rsi = t24;

    // 0x180ffea73: mov rdi, r12
    rdi = v5096;

    // 0x180ffea76: xor rdi, rdx
    rdi = t25;

    // 0x180ffea79: imul rdi, rdx
    rdi = t26;

    // 0x180ffea7d: mov rcx, rdi
    rcx = v5225;

    // 0x180ffea80: shr rcx, 0x3c
    rcx = t27;

    // 0x180ffea84: mov rbx, rdi
    rbx = v5225;

    // 0x180ffea87: shr rbx, 0x20
    rbx = t28;

    // 0x180ffea8b: shr rbx, cl
    rbx = t29;

    // 0x180ffea8e: xor rbx, rdi
    rbx = t30;

    // 0x180ffea91: imul rbx, rdx
    rbx = t31;

    // 0x180ffea95: xor rbx, rax
    rbx = t32;

    // 0x180ffeaa2: xor rdx, rbx
    rdx = t33;

    // 0x180ffeaaf: mov rbx, r12
    rbx = v5096;

    // 0x180ffeab2: xor rbx, rdi
    rbx = t34;

    // 0x180ffeab5: imul rbx, rdi
    rbx = t35;

    // 0x180ffeab9: mov rcx, rbx
    rcx = v5292;

    // 0x180ffeabc: shr rcx, 0x3c
    rcx = t36;

    // 0x180ffeac0: mov r15, rbx
    r15 = v5292;

    // 0x180ffeac3: shr r15, 0x20
    r15 = t37;

    // 0x180ffeac7: shr r15, cl
    r15 = t38;

    // 0x180ffeaca: or rdx, rsi
    rdx = t39;

    // 0x180ffeacd: xor r15, rbx
    r15 = t40;

    // 0x180ffead0: imul r15, rdi
    r15 = t41;

    // 0x180ffead4: xor r15, rax
    r15 = t42;

    // 0x180ffeae1: xor rcx, r15
    rcx = t43;

    // 0x180ffeae9: lea rbx, [r11 + r10]
    rbx = v4889;

    // 0x180ffeb07: or rcx, rdx
    rcx = t44;

    // 0x180ffeb0a: sete sil
    rsi = t45;

    // 0x180ffeb18: xor r12, r15
    r12 = t46;

    // 0x180ffeb1b: imul r12, r15
    r12 = t47;

    // 0x180ffeb1f: mov rcx, r12
    rcx = v5410;

    // 0x180ffeb22: shr rcx, 0x3c
    rcx = t48;

    // 0x180ffeb26: mov rdx, r12
    rdx = v5410;

    // 0x180ffeb29: shr rdx, 0x20
    rdx = t49;

    // 0x180ffeb2d: shr rdx, cl
    rdx = t50;

    // 0x180ffeb33: mov rcx, rsi
    rcx = v5439;

    // 0x180ffeb3a: xor rdx, r12
    rdx = t51;

    // 0x180ffeb3d: imul rdx, r15
    rdx = t52;

    // 0x180ffeb41: xor rdx, rax
    rdx = t53;

    // 0x180ffeb4e: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x180ffeb58: add rsi, rdx
    rsi = t54;

    // 0x180ffeb5f: sub rdx, r9
    rdx = t55;

    // 0x180ffeb62: sub rdx, r11
    rdx = t56;

    // 0x180ffeb65: sub rdx, r10
    rdx = v5516;

    // 0x180ffeb68: sub rdx, rdi
    rdx = v5524;

    // 0x180ffeb75: add r8, rdx
    r8 = t57;

    // 0x180ffeb7b: add rbx, rdi
    rbx = v5550;

    // 0x180ffeb8f: add rsi, r8
    rsi = v5568;

    // 0x180ffebab: add rdx, rdi
    rdx = v5594;

    // 0x180ffebae: mov r12, qword ptr [rbp - 0x48]
    r12 = v4416;

    // 0x180ffebb2: imul rdx, r12
    rdx = v5596;

    // 0x180ffebc6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4596;

    // 0x180ffebce: sub rdi, r8
    rdi = v5610;

    // 0x180ffebde: mov rax, qword ptr [rbp - 0x38]
    rax = v4876;

    // 0x180ffebe2: imul r9, rax
    r9 = v5644;

    // 0x180ffebf6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4983;

    // 0x180ffebfe: or rbx, rax
    rbx = v5652;

    // 0x180ffec01: mov r13, qword ptr [rbp - 0x98]
    r13 = v2913;

    // 0x180ffec08: mov rax, qword ptr [rbp - 0x58]
    rax = v4169;

    // 0x180ffec0c: sub r13, rax
    r13 = t58;

    // 0x180ffec0f: mov r11, rcx
    r11 = v5628;

    // 0x180ffec12: or r11, r12
    r11 = v5604;

    // 0x180ffec15: imul r11, r13
    r11 = v5693;

    // 0x180ffec19: add rax, r11
    rax = t59;

    // 0x180ffec1c: mov r15, qword ptr [rbp - 0x20]
    r15 = v2900;

    // 0x180ffec20: sub r15, rax
    r15 = t60;

    // 0x180ffec23: imul r15, rbx
    r15 = v5724;

    // 0x180ffec2b: add r11, r15
    r11 = t61;

    // 0x180ffec2e: sub r13, r11
    r13 = t62;

    // 0x180ffec35: sub rdi, r10
    rdi = v5658;

    // 0x180ffec49: or r14, r12
    r14 = v5604;

    // 0x180ffec4c: or r14, rbx
    r14 = v5789;

    // 0x180ffec4f: or r14, rcx
    r14 = v5796;

    // 0x180ffec52: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x180ffec56: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4184;

    // 0x180ffec5a: sub r12, rbx
    r12 = t63;

    // 0x180ffec5d: imul r12, r14
    r12 = v5814;

    // 0x180ffec61: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x180ffec68: sub r15, rbx
    r15 = t64;

    // 0x180ffec6b: add rbx, r12
    rbx = t65;

    // 0x180ffec6e: sub r15, r12
    r15 = t66;

    // 0x180ffec71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5439;

    // 0x180ffec79: add r15, rbx
    r15 = v5836;

    // 0x180ffec7c: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180ffec89: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2820;

    // 0x180ffec90: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2926;

    // 0x180ffec97: sub rbx, r15
    rbx = t67;

    // 0x180ffec9e: add rbx, r15
    rbx = v5892;

    // 0x180ffeca6: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2969;

    // 0x180ffecad: add r15, qword ptr [rbp - 0x50]
    r15 = v5925;

    // 0x180ffecb1: imul r15, r14
    r15 = v5927;

    // 0x180ffecb5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2988;

    // 0x180ffecbc: sub rbx, r15
    rbx = t68;

    // 0x180ffecca: add r15, rbx
    r15 = v5957;

    // 0x180ffecd5: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2848;

    // 0x180ffecdc: sub rbx, rax
    rbx = t69;

    // 0x180ffecdf: mov r15, qword ptr [rbp - 0x20]
    r15 = v5732;

    // 0x180ffece3: sub rbx, r15
    rbx = t70;

    // 0x180ffece6: add r15, rax
    r15 = t71;

    // 0x180ffece9: sub rbx, r13
    rbx = v5992;

    // 0x180ffecec: add r15, r13
    r15 = v6000;

    // 0x180ffecf3: add r15, rbx
    r15 = v6016;

    // 0x180ffecfe: or r14, rcx
    r14 = v5803;

    // 0x180ffed01: mov rax, rcx
    rax = v5852;

    // 0x180ffed04: imul r14, qword ptr [rbp - 0x80]
    r14 = v3544;

    // 0x180ffed15: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5489;

    // 0x180ffed30: sub rdi, r11
    rdi = v5767;

    // 0x180ffed44: add rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x180ffed4b: add rcx, r8
    rcx = v6128;

    // 0x180ffed51: add rcx, r10
    rcx = v6144;

    // 0x180ffed54: add rcx, r11
    rcx = v6152;

    // 0x180ffed57: add rcx, rbx
    rcx = v6160;

    // 0x180ffed71: pop rbp
    rbp = v2057;

    // 0x1803f76ee: mov rsp, r12
    rsp = v5866;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5858;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5906;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5961;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6028;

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
    rax = v6060;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6236;

    // 0x18014a178: mov rax, rcx
    rax = v6234;

    // 0x18014a185: mov rsi, rcx
    rsi = v6234;

    // 0x18014a188: imul rsi, r11
    rsi = t72;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6342;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t73;

    // 0x18014a193: mov rcx, rsi
    rcx = v6342;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t74;

    // 0x18014a19a: shr rdx, cl
    rdx = t75;

    // 0x18014a19d: xor rdx, rsi
    rdx = t76;

    // 0x18014a1a0: imul rdx, r11
    rdx = t77;

    // 0x18014a1a4: xor rdx, rax
    rdx = t78;

    // 0x18014a1b1: imul rax, rdx
    rax = t79;

    // 0x18014a1bf: xor rcx, rax
    rcx = t80;

    // 0x18014a1d1: imul rdx, rax
    rdx = t81;

    // 0x18014a1df: xor rsi, rdx
    rsi = t82;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6397;

    // 0x18014a1ea: mov rax, r11
    rax = v6427;

    // 0x18014a1f0: div r8
    rax = t83;
    rdx = t84;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t85;
    *(uint8_t*)0x7fff001fee4e = t86;
    *(uint8_t*)0x7fff001fee4d = t87;
    *(uint8_t*)0x7fff001fee4c = t88;
    *(uint8_t*)0x7fff001fee4b = t89;
    *(uint8_t*)0x7fff001fee4a = t90;
    *(uint8_t*)0x7fff001fee49 = t91;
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
    *(uint8_t*)0x7fff001fee7f = t92;
    *(uint8_t*)0x7fff001fee7e = t93;
    *(uint8_t*)0x7fff001fee7d = t94;
    *(uint8_t*)0x7fff001fee7c = t95;
    *(uint8_t*)0x7fff001fee7b = t96;
    *(uint8_t*)0x7fff001fee7a = t97;
    *(uint8_t*)0x7fff001fee79 = t98;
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
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint8_t*)0x7fff001feebf = t106;
    *(uint8_t*)0x7fff001feebe = t107;
    *(uint8_t*)0x7fff001feebd = t108;
    *(uint8_t*)0x7fff001feebc = t109;
    *(uint8_t*)0x7fff001feebb = t110;
    *(uint8_t*)0x7fff001feeba = t111;
    *(uint8_t*)0x7fff001feeb9 = t112;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t113;
    *(uint8_t*)0x7fff001feec6 = t114;
    *(uint8_t*)0x7fff001feec5 = t115;
    *(uint8_t*)0x7fff001feec4 = t116;
    *(uint8_t*)0x7fff001feec3 = t117;
    *(uint8_t*)0x7fff001feec2 = t118;
    *(uint8_t*)0x7fff001feec1 = t119;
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
    *(uint8_t*)0x7fff001feee7 = t120;
    *(uint8_t*)0x7fff001feee6 = t121;
    *(uint8_t*)0x7fff001feee5 = t122;
    *(uint8_t*)0x7fff001feee4 = t123;
    *(uint8_t*)0x7fff001feee3 = t124;
    *(uint8_t*)0x7fff001feee2 = t125;
    *(uint8_t*)0x7fff001feee1 = t126;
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
    *(uint8_t*)0x7fff001feeff = t127;
    *(uint8_t*)0x7fff001feefe = t128;
    *(uint8_t*)0x7fff001feefd = t129;
    *(uint8_t*)0x7fff001feefc = t130;
    *(uint8_t*)0x7fff001feefb = t131;
    *(uint8_t*)0x7fff001feefa = t132;
    *(uint8_t*)0x7fff001feef9 = t133;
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
    *(uint8_t*)0x7fff001fef0f = t134;
    *(uint8_t*)0x7fff001fef0e = t135;
    *(uint8_t*)0x7fff001fef0d = t136;
    *(uint8_t*)0x7fff001fef0c = t137;
    *(uint8_t*)0x7fff001fef0b = t138;
    *(uint8_t*)0x7fff001fef0a = t139;
    *(uint8_t*)0x7fff001fef09 = t140;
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
    *(uint8_t*)0x7fff001fef37 = t141;
    *(uint8_t*)0x7fff001fef36 = t142;
    *(uint8_t*)0x7fff001fef35 = t143;
    *(uint8_t*)0x7fff001fef34 = t144;
    *(uint8_t*)0x7fff001fef33 = t145;
    *(uint8_t*)0x7fff001fef32 = t146;
    *(uint8_t*)0x7fff001fef31 = t147;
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
    *(uint8_t*)0x7fff001fef67 = t148;
    *(uint8_t*)0x7fff001fef66 = t149;
    *(uint8_t*)0x7fff001fef65 = t150;
    *(uint8_t*)0x7fff001fef64 = t151;
    *(uint8_t*)0x7fff001fef63 = t152;
    *(uint8_t*)0x7fff001fef62 = t153;
    *(uint8_t*)0x7fff001fef61 = t154;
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
    *(uint8_t*)0x7fff001fef7f = t155;
    *(uint8_t*)0x7fff001fef7e = t156;
    *(uint8_t*)0x7fff001fef7d = t157;
    *(uint8_t*)0x7fff001fef7c = t158;
    *(uint8_t*)0x7fff001fef7b = t159;
    *(uint8_t*)0x7fff001fef7a = t160;
    *(uint8_t*)0x7fff001fef79 = t161;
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
    *(uint8_t*)0x7fff001fefbf = t162;
    *(uint8_t*)0x7fff001fefbe = t163;
    *(uint8_t*)0x7fff001fefbd = t164;
    *(uint8_t*)0x7fff001fefbc = t165;
    *(uint8_t*)0x7fff001fefbb = t166;
    *(uint8_t*)0x7fff001fefba = t167;
    *(uint8_t*)0x7fff001fefb9 = t168;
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

    // 0x1803f98d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b2fded: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b2fdfe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ffe22a: push rbp
    *(uint8_t*)0x7fff001fee37 = t162;
    *(uint8_t*)0x7fff001fee36 = t163;
    *(uint8_t*)0x7fff001fee35 = t164;
    *(uint8_t*)0x7fff001fee34 = t165;
    *(uint8_t*)0x7fff001fee33 = t166;
    *(uint8_t*)0x7fff001fee32 = t167;
    *(uint8_t*)0x7fff001fee31 = t168;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ffe239: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x6d;
    *(uint8_t*)0x7fff001feda6 = 0xf;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0xd;
    *(uint8_t*)0x7fff001feda3 = 0x2b;
    *(uint8_t*)0x7fff001feda2 = 0xda;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180ffe245: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t169;
    *(uint8_t*)0x7fff001fed7e = t170;
    *(uint8_t*)0x7fff001fed7d = t171;
    *(uint8_t*)0x7fff001fed7c = t172;
    *(uint8_t*)0x7fff001fed7b = t173;
    *(uint8_t*)0x7fff001fed7a = t174;
    *(uint8_t*)0x7fff001fed79 = t175;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x180ffe256: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t176;
    *(uint8_t*)0x7fff001fed76 = t177;
    *(uint8_t*)0x7fff001fed75 = t178;
    *(uint8_t*)0x7fff001fed74 = t179;
    *(uint8_t*)0x7fff001fed73 = t180;
    *(uint8_t*)0x7fff001fed72 = t181;
    *(uint8_t*)0x7fff001fed71 = t182;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x180ffe26d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t183;
    *(uint8_t*)0x7fff001fee0e = t184;
    *(uint8_t*)0x7fff001fee0d = t185;
    *(uint8_t*)0x7fff001fee0c = t186;
    *(uint8_t*)0x7fff001fee0b = t187;
    *(uint8_t*)0x7fff001fee0a = t188;
    *(uint8_t*)0x7fff001fee09 = t189;
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x180ffe279: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t190;
    *(uint8_t*)0x7fff001fed6e = t191;
    *(uint8_t*)0x7fff001fed6d = t192;
    *(uint8_t*)0x7fff001fed6c = t193;
    *(uint8_t*)0x7fff001fed6b = t194;
    *(uint8_t*)0x7fff001fed6a = t195;
    *(uint8_t*)0x7fff001fed69 = t196;
    *(uint64_t*)0x7fff001fed68 = v2848;

    // 0x180ffe29c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x36e06dfe123ed256;

    // 0x180ffe2bb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x180ffe2c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t197;
    *(uint8_t*)0x7fff001fed9e = t198;
    *(uint8_t*)0x7fff001fed9d = t199;
    *(uint8_t*)0x7fff001fed9c = t200;
    *(uint8_t*)0x7fff001fed9b = t201;
    *(uint8_t*)0x7fff001fed9a = t202;
    *(uint8_t*)0x7fff001fed99 = t203;
    *(uint64_t*)0x7fff001fed98 = v2913;

    // 0x180ffe2d6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t204;
    *(uint8_t*)0x7fff001fed86 = t205;
    *(uint8_t*)0x7fff001fed85 = t206;
    *(uint8_t*)0x7fff001fed84 = t207;
    *(uint8_t*)0x7fff001fed83 = t208;
    *(uint8_t*)0x7fff001fed82 = t209;
    *(uint8_t*)0x7fff001fed81 = t210;
    *(uint64_t*)0x7fff001fed80 = v2926;

    // 0x180ffe2ed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t211;
    *(uint8_t*)0x7fff001fee2e = t212;
    *(uint8_t*)0x7fff001fee2d = t213;
    *(uint8_t*)0x7fff001fee2c = t214;
    *(uint8_t*)0x7fff001fee2b = t215;
    *(uint8_t*)0x7fff001fee2a = t216;
    *(uint8_t*)0x7fff001fee29 = t217;
    *(uint64_t*)0x7fff001fee28 = v2941;

    // 0x180ffe317: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x4a;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0x21;
    *(uint8_t*)0x7fff001fed94 = 0x45;
    *(uint8_t*)0x7fff001fed93 = 0x30;
    *(uint8_t*)0x7fff001fed92 = 0x7;
    *(uint8_t*)0x7fff001fed91 = 0xa8;
    *(uint64_t*)0x7fff001fed90 = v2969;

    // 0x180ffe321: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t218;
    *(uint8_t*)0x7fff001fed8e = t219;
    *(uint8_t*)0x7fff001fed8d = t220;
    *(uint8_t*)0x7fff001fed8c = t221;
    *(uint8_t*)0x7fff001fed8b = t222;
    *(uint8_t*)0x7fff001fed8a = t223;
    *(uint8_t*)0x7fff001fed89 = t224;
    *(uint64_t*)0x7fff001fed88 = v2988;

    // 0x180ffe33d: cmp r10d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffe359: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffe3a4: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001fed60 = v3146;

    // 0x180ffe3cc: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed60 = v3190;

    // 0x180ffe407: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xb5;
    *(uint8_t*)0x7fff001fedae = 0x80;
    *(uint8_t*)0x7fff001fedad = 0xde;
    *(uint8_t*)0x7fff001fedac = 0xba;
    *(uint8_t*)0x7fff001fedab = 0xcf;
    *(uint8_t*)0x7fff001fedaa = 0xf8;
    *(uint8_t*)0x7fff001feda9 = 0x57;
    *(uint64_t*)0x7fff001feda8 = v3274;

    // 0x180ffe418: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fed67 = 0xb5;
    *(uint8_t*)0x7fff001fed66 = 0x80;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0xba;
    *(uint8_t*)0x7fff001fed63 = 0xcf;
    *(uint8_t*)0x7fff001fed62 = 0xf8;
    *(uint8_t*)0x7fff001fed61 = 0x57;
    *(uint64_t*)0x7fff001fed60 = v3274;

    // 0x180ffe456: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x18d6088ce5aef44;

    // 0x180ffe484: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3363;

    // 0x180ffe494: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcf5aaf368bcb03da;

    // 0x180ffe49e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3434;

    // 0x180ffe4c5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180ffe4f3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0x7e;
    *(uint8_t*)0x7fff001fedb5 = 0xe0;
    *(uint8_t*)0x7fff001fedb4 = 0x39;
    *(uint8_t*)0x7fff001fedb3 = 0x8;
    *(uint8_t*)0x7fff001fedb2 = 0xdf;
    *(uint8_t*)0x7fff001fedb1 = 0x35;
    *(uint64_t*)0x7fff001fedb0 = v3544;

    // 0x180ffe504: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0x81;
    *(uint8_t*)0x7fff001fedbd = 0x1f;
    *(uint8_t*)0x7fff001fedbc = 0xc6;
    *(uint8_t*)0x7fff001fedbb = 0xf7;
    *(uint8_t*)0x7fff001fedba = 0x20;
    *(uint8_t*)0x7fff001fedb9 = 0xca;
    *(uint64_t*)0x7fff001fedb8 = v3565;

    // 0x180ffe51c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x180330fcf = 0x0;
    *(uint8_t*)0x180330fce = 0x0;
    *(uint8_t*)0x180330fcd = 0x0;
    *(uint8_t*)0x180330fcc = 0x0;
    *(uint8_t*)0x180330fcb = 0x0;
    *(uint8_t*)0x180330fca = 0x0;
    *(uint8_t*)0x180330fc9 = 0x0;
    *(uint64_t*)0x180330fc8 = v3590;

    // 0x180ffe631: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180ffe6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x461ca7013f23f761;

    // 0x180ffe703: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0x80;
    *(uint8_t*)0x7fff001feddd = 0xde;
    *(uint8_t*)0x7fff001feddc = 0xba;
    *(uint8_t*)0x7fff001feddb = 0xcf;
    *(uint8_t*)0x7fff001fedda = 0xf8;
    *(uint8_t*)0x7fff001fedd9 = 0x57;
    *(uint64_t*)0x7fff001fedd8 = v4169;

    // 0x180ffe715: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xb5;
    *(uint8_t*)0x7fff001fedd6 = 0x80;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0xcf;
    *(uint8_t*)0x7fff001fedd2 = 0xf8;
    *(uint8_t*)0x7fff001fedd1 = 0x57;
    *(uint64_t*)0x7fff001fedd0 = v4184;

    // 0x180ffe72b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4203;

    // 0x180ffe7df: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4416;

    // 0x180ffe807: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4274;

    // 0x180ffe83b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa48a3d4e6c622487;

    // 0x180ffe86f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4596;

    // 0x180ffe955: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4876;

    // 0x180ffe99f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2018adf5f6c54ff;

    // 0x180ffe9b0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x180ffeb36: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5439;

    // 0x180ffeb5b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t225;
    *(uint8_t*)0x7fff001fee1e = t226;
    *(uint8_t*)0x7fff001fee1d = t227;
    *(uint8_t*)0x7fff001fee1c = t228;
    *(uint8_t*)0x7fff001fee1b = t229;
    *(uint8_t*)0x7fff001fee1a = t230;
    *(uint8_t*)0x7fff001fee19 = t231;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x180ffec27: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t232;
    *(uint8_t*)0x7fff001fee16 = t233;
    *(uint8_t*)0x7fff001fee15 = t234;
    *(uint8_t*)0x7fff001fee14 = t235;
    *(uint8_t*)0x7fff001fee13 = t236;
    *(uint8_t*)0x7fff001fee12 = t237;
    *(uint8_t*)0x7fff001fee11 = t238;
    *(uint64_t*)0x7fff001fee10 = v5732;

    // 0x180ffec80: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x33;
    *(uint8_t*)0x7fff001fee46 = 0x45;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0x9f;
    *(uint8_t*)0x7fff001fee41 = 0x37;
    *(uint64_t*)0x7fff001fee40 = v5580;

    // 0x180ffec84: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
    *(uint64_t*)0x7fff001fee78 = v5858;

    // 0x180ffeca1: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v5906;

    // 0x180ffeccd: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5961;

    // 0x180ffecf6: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t253;
    *(uint8_t*)0x7fff001fef0e = t254;
    *(uint8_t*)0x7fff001fef0d = t255;
    *(uint8_t*)0x7fff001fef0c = t256;
    *(uint8_t*)0x7fff001fef0b = t257;
    *(uint8_t*)0x7fff001fef0a = t258;
    *(uint8_t*)0x7fff001fef09 = t259;
    *(uint64_t*)0x7fff001fef08 = v6028;

    // 0x180ffed0d: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6060;

    // 0x180ffed19: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t260;
    *(uint8_t*)0x7fff001fefde = t261;
    *(uint8_t*)0x7fff001fefdd = t262;
    *(uint8_t*)0x7fff001fefdc = t263;
    *(uint8_t*)0x7fff001fefdb = t264;
    *(uint8_t*)0x7fff001fefda = t265;
    *(uint8_t*)0x7fff001fefd9 = t266;
    *(uint64_t*)0x7fff001fefd8 = v6079;

    // 0x1803f76f1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1803f76f6;

    // 0x1803f76fe: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7703;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t267;
    *(uint8_t*)0x7fff001feff6 = t268;
    *(uint8_t*)0x7fff001feff5 = t269;
    *(uint8_t*)0x7fff001feff4 = t270;
    *(uint8_t*)0x7fff001feff3 = t271;
    *(uint8_t*)0x7fff001feff2 = t272;
    *(uint8_t*)0x7fff001feff1 = t273;
    *(uint64_t*)0x7fff001feff0 = v6262;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t274;
    *(uint8_t*)0x7fff001fefee = t275;
    *(uint8_t*)0x7fff001fefed = t276;
    *(uint8_t*)0x7fff001fefec = t277;
    *(uint8_t*)0x7fff001fefeb = t278;
    *(uint8_t*)0x7fff001fefea = t279;
    *(uint8_t*)0x7fff001fefe9 = t280;
    *(uint64_t*)0x7fff001fefe8 = v6220;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t281;
    *(uint8_t*)0x7fff001fefe6 = t282;
    *(uint8_t*)0x7fff001fefe5 = t283;
    *(uint8_t*)0x7fff001fefe4 = t284;
    *(uint8_t*)0x7fff001fefe3 = t285;
    *(uint8_t*)0x7fff001fefe2 = t286;
    *(uint8_t*)0x7fff001fefe1 = t287;
    *(uint64_t*)0x7fff001fefe0 = v6254;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6248;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t288;
```
