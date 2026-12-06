# Devirtualized pseudocode — chain bdll_18039f4a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f4a7` |
| seed | `0xee6969de02e97002` |
| insns_emulated | `1007` |
| expected_insns | `915` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 893 |
| raw mem_writes | 1218 |
| stmts after lifting | 2111 |
| constant-only writes before fold | 1329 |
| constant-only writes after fold  | 1329 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 652 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
    t1 = (v2848 - v2844)
    t2 = (v3102 + v3189)
    t3 = (v3104 + v3299)
    t4 = (v3462 - v3464)
    t5 = (v3809 - v3811)
    t6 = (v3813 - v3829)
    t7 = (v3844 + v3836)
    t8 = (v3829 + v3811)
    t9 = (v3858 + v3854)
   t10 = (v5320 ^ v5316)
   t11 = (v5322 * v5316)
   t12 = (v5333 >> 0x3c)
   t13 = (v5342 >> 0x20)
   t14 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t15 = (v5351 ^ v5329)
   t16 = (v5367 ^ v5365)
   t17 = (v5369 * v5365)
   t18 = (v5380 >> 0x3c)
   t19 = (v5389 >> 0x20)
   t20 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t21 = (v5358 * v5316)
   t22 = (v5398 ^ v5376)
   t23 = (v5409 * v5365)
   t24 = (v5405 ^ v5416)
   t25 = (v5429 ^ v5427)
   t26 = (v5431 * v5427)
   t27 = (v5442 >> 0x3c)
   t28 = (v5451 >> 0x20)
   t29 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t30 = (v5467 ^ v5420)
   t31 = (v5460 ^ v5438)
   t32 = (v5476 * v5427)
   t33 = (v5483 ^ v5416)
   t34 = (v5494 ^ v5487)
   t35 = (v5496 | v5469)
   t36 = (v5512 ^ v5510)
   t37 = (v5514 * v5510)
   t38 = (v5525 >> 0x3c)
   t39 = (v5534 >> 0x20)
   t40 = (v5536 >> (zext<64>(extract<7:0>(v5527)) & 0x3f))
   t41 = (v5543 ^ v5521)
   t42 = (v5550 * v5510)
   t43 = (v5557 ^ v5416)
   t44 = (v5568 ^ v5561)
   t45 = (v5570 | v5503)
   t46 = concat(0x0, ((v5641 == 1) ? 0x1 : 0x0))
   t47 = (v5670 ^ v5668)
   t48 = (v5672 * v5668)
   t49 = (v5683 >> 0x3c)
   t50 = (v5692 >> 0x20)
   t51 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
   t52 = (v5701 ^ v5679)
   t53 = (v5715 * v5668)
   t54 = (v5722 ^ v5416)
   t55 = (v5726 - v4874)
   t56 = (v5744 - v5105)
   t57 = (v5776 + v5768)
   t58 = (v5645 - v5843)
   t59 = (v5855 + v5843)
   t60 = (v5839 - v5859)
   t61 = (v5318 - v5859)
   t62 = (v5889 - v5859)
   t63 = (v5899 + v5923)
   t64 = (v5911 - v5923)
   t65 = (v5903 - v5923)
   t66 = (v6120 * v6122)
   t67 = (v6122 + v6112)
   t68 = (v6236 - v2805)
   t69 = (v6124 + v6136)
   t70 = (v6289 - v6285)
   t71 = (v6128 - v6285)
   t72 = (v6331 - v6285)
   t73 = (v6333 - v6327)
   t74 = (v6349 + v6357)
   t75 = (v6285 + v6379)
   t76 = (v6317 - v6327)
   t77 = (v6395 + v6327)
   t78 = (v6550 - v6588)
   t79 = (v6592 + v6616)
   t80 = (v6701 + v6703)
   t81 = (v6705 + v3247)
   t82 = (v6730 + v6528)
   t83 = (v6250 + v2805)
   t84 = (v6238 - v6753)
   t85 = (v6763 - v6753)
   t86 = (v6800 + v6792)
   t87 = (v6810 - v6753)
   t88 = (v6820 - v6753)
   t89 = (v6830 + v6850)
   t90 = (v6832 - v6850)
   t91 = (v6840 - v6850)
   t92 = (v6955 + v2844)
   t93 = (v6965 + v6379)
   t94 = (v7090 - v7088)
   t95 = (v7134 + v7132)
   t96 = (v7580 * v7578)
   t97 = (v7586 >> 0x20)
   t98 = (v7595 >> 0x3c)
   t99 = (v7588 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
  t100 = (v7604 ^ v7582)
  t101 = (v7611 * v7578)
  t102 = (v7618 ^ v7576)
  t103 = (v7629 * v7622)
  t104 = (v7635 ^ v7631)
  t105 = (v7622 * v7652)
  t106 = (v7658 ^ v7654)
  t107 = extract<63:0>(bvudiv(0x0, zext<?>(v7466)))
  t108 = extract<63:0>(bvurem(0x0, zext<?>(v7466)))
  t109 = extract<63:56>(v2059)
  t110 = extract<55:48>(v2059)
  t111 = extract<47:40>(v2059)
  t112 = extract<39:32>(v2059)
  t113 = extract<31:24>(v2059)
  t114 = extract<23:16>(v2059)
  t115 = extract<15:8>(v2059)
  t116 = extract<63:56>(v2050)
  t117 = extract<55:48>(v2050)
  t118 = extract<47:40>(v2050)
  t119 = extract<39:32>(v2050)
  t120 = extract<31:24>(v2050)
  t121 = extract<23:16>(v2050)
  t122 = extract<15:8>(v2050)
  t123 = extract<63:56>(v2056)
  t124 = extract<55:48>(v2056)
  t125 = extract<47:40>(v2056)
  t126 = extract<39:32>(v2056)
  t127 = extract<31:24>(v2056)
  t128 = extract<23:16>(v2056)
  t129 = extract<15:8>(v2056)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2049)
  t138 = extract<55:48>(v2049)
  t139 = extract<47:40>(v2049)
  t140 = extract<39:32>(v2049)
  t141 = extract<31:24>(v2049)
  t142 = extract<23:16>(v2049)
  t143 = extract<15:8>(v2049)
  t144 = extract<63:56>(v2055)
  t145 = extract<55:48>(v2055)
  t146 = extract<47:40>(v2055)
  t147 = extract<39:32>(v2055)
  t148 = extract<31:24>(v2055)
  t149 = extract<23:16>(v2055)
  t150 = extract<15:8>(v2055)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2051)
  t159 = extract<55:48>(v2051)
  t160 = extract<47:40>(v2051)
  t161 = extract<39:32>(v2051)
  t162 = extract<31:24>(v2051)
  t163 = extract<23:16>(v2051)
  t164 = extract<15:8>(v2051)
  t165 = extract<63:56>(v2247)
  t166 = extract<55:48>(v2247)
  t167 = extract<47:40>(v2247)
  t168 = extract<39:32>(v2247)
  t169 = extract<31:24>(v2247)
  t170 = extract<23:16>(v2247)
  t171 = extract<15:8>(v2247)
  t172 = extract<63:56>(v2058)
  t173 = extract<55:48>(v2058)
  t174 = extract<47:40>(v2058)
  t175 = extract<39:32>(v2058)
  t176 = extract<31:24>(v2058)
  t177 = extract<23:16>(v2058)
  t178 = extract<15:8>(v2058)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2805)
  t194 = extract<55:48>(v2805)
  t195 = extract<47:40>(v2805)
  t196 = extract<39:32>(v2805)
  t197 = extract<31:24>(v2805)
  t198 = extract<23:16>(v2805)
  t199 = extract<15:8>(v2805)
  t200 = extract<63:56>(v2818)
  t201 = extract<55:48>(v2818)
  t202 = extract<47:40>(v2818)
  t203 = extract<39:32>(v2818)
  t204 = extract<31:24>(v2818)
  t205 = extract<23:16>(v2818)
  t206 = extract<15:8>(v2818)
  t207 = extract<63:56>(v2844)
  t208 = extract<55:48>(v2844)
  t209 = extract<47:40>(v2844)
  t210 = extract<39:32>(v2844)
  t211 = extract<31:24>(v2844)
  t212 = extract<23:16>(v2844)
  t213 = extract<15:8>(v2844)
  t214 = extract<63:56>(v2972)
  t215 = extract<55:48>(v2972)
  t216 = extract<47:40>(v2972)
  t217 = extract<39:32>(v2972)
  t218 = extract<31:24>(v2972)
  t219 = extract<23:16>(v2972)
  t220 = extract<15:8>(v2972)
  t221 = extract<63:56>(v2985)
  t222 = extract<55:48>(v2985)
  t223 = extract<47:40>(v2985)
  t224 = extract<39:32>(v2985)
  t225 = extract<31:24>(v2985)
  t226 = extract<23:16>(v2985)
  t227 = extract<15:8>(v2985)
  t228 = extract<63:56>(v3011)
  t229 = extract<55:48>(v3011)
  t230 = extract<47:40>(v3011)
  t231 = extract<39:32>(v3011)
  t232 = extract<31:24>(v3011)
  t233 = extract<23:16>(v3011)
  t234 = extract<15:8>(v3011)
  t235 = extract<63:56>(v3037)
  t236 = extract<55:48>(v3037)
  t237 = extract<47:40>(v3037)
  t238 = extract<39:32>(v3037)
  t239 = extract<31:24>(v3037)
  t240 = extract<23:16>(v3037)
  t241 = extract<15:8>(v3037)
  t242 = extract<63:56>(v3050)
  t243 = extract<55:48>(v3050)
  t244 = extract<47:40>(v3050)
  t245 = extract<39:32>(v3050)
  t246 = extract<31:24>(v3050)
  t247 = extract<23:16>(v3050)
  t248 = extract<15:8>(v3050)
  t249 = extract<63:56>(v3076)
  t250 = extract<55:48>(v3076)
  t251 = extract<47:40>(v3076)
  t252 = extract<39:32>(v3076)
  t253 = extract<31:24>(v3076)
  t254 = extract<23:16>(v3076)
  t255 = extract<15:8>(v3076)
  t256 = extract<63:56>(v3208)
  t257 = extract<55:48>(v3208)
  t258 = extract<47:40>(v3208)
  t259 = extract<39:32>(v3208)
  t260 = extract<31:24>(v3208)
  t261 = extract<23:16>(v3208)
  t262 = extract<15:8>(v3208)
  t263 = extract<63:56>(v3318)
  t264 = extract<55:48>(v3318)
  t265 = extract<47:40>(v3318)
  t266 = extract<39:32>(v3318)
  t267 = extract<31:24>(v3318)
  t268 = extract<23:16>(v3318)
  t269 = extract<15:8>(v3318)
  t270 = extract<63:56>(v5726)
  t271 = extract<55:48>(v5726)
  t272 = extract<47:40>(v5726)
  t273 = extract<39:32>(v5726)
  t274 = extract<31:24>(v5726)
  t275 = extract<23:16>(v5726)
  t276 = extract<15:8>(v5726)
  t277 = extract<63:56>(v6011)
  t278 = extract<55:48>(v6011)
  t279 = extract<47:40>(v6011)
  t280 = extract<39:32>(v6011)
  t281 = extract<31:24>(v6011)
  t282 = extract<23:16>(v6011)
  t283 = extract<15:8>(v6011)
  t284 = extract<63:56>(v6475)
  t285 = extract<55:48>(v6475)
  t286 = extract<47:40>(v6475)
  t287 = extract<39:32>(v6475)
  t288 = extract<31:24>(v6475)
  t289 = extract<23:16>(v6475)
  t290 = extract<15:8>(v6475)
  t291 = extract<63:56>(v6734)
  t292 = extract<55:48>(v6734)
  t293 = extract<47:40>(v6734)
  t294 = extract<39:32>(v6734)
  t295 = extract<31:24>(v6734)
  t296 = extract<23:16>(v6734)
  t297 = extract<15:8>(v6734)
  t298 = extract<63:56>(v6936)
  t299 = extract<55:48>(v6936)
  t300 = extract<47:40>(v6936)
  t301 = extract<39:32>(v6936)
  t302 = extract<31:24>(v6936)
  t303 = extract<23:16>(v6936)
  t304 = extract<15:8>(v6936)
  t305 = extract<63:56>(v6969)
  t306 = extract<55:48>(v6969)
  t307 = extract<47:40>(v6969)
  t308 = extract<39:32>(v6969)
  t309 = extract<31:24>(v6969)
  t310 = extract<23:16>(v6969)
  t311 = extract<15:8>(v6969)
  t312 = extract<63:56>(v7502)
  t313 = extract<55:48>(v7502)
  t314 = extract<47:40>(v7502)
  t315 = extract<39:32>(v7502)
  t316 = extract<31:24>(v7502)
  t317 = extract<23:16>(v7502)
  t318 = extract<15:8>(v7502)
  t319 = extract<63:56>(v7460)
  t320 = extract<55:48>(v7460)
  t321 = extract<47:40>(v7460)
  t322 = extract<39:32>(v7460)
  t323 = extract<31:24>(v7460)
  t324 = extract<23:16>(v7460)
  t325 = extract<15:8>(v7460)
  t326 = extract<63:56>(v7494)
  t327 = extract<55:48>(v7494)
  t328 = extract<47:40>(v7494)
  t329 = extract<39:32>(v7494)
  t330 = extract<31:24>(v7494)
  t331 = extract<23:16>(v7494)
  t332 = extract<15:8>(v7494)
  t333 = (v7488 & v7637)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e88ccb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18049eda2: mov rbp, rsp
    rbp = v2770;

    // 0x18049edac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18049edb7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18049edc3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18049edcc: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18049edd5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18049eddd: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18049edec: sub rsi, r8
    rsi = t1;

    // 0x18049ee08: mov rdx, rcx
    rdx = v2886;

    // 0x18049ee42: or r13, rdx
    r13 = v2888;

    // 0x18049ee45: imul rsi, r13
    rsi = v2850;

    // 0x18049ee49: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18049ee58: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18049ee67: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18049ee76: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18049ee94: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18049eea3: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18049eeaf: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18049eebb: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18049eed6: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x18049eedb: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18049eef1: mov rbx, r8
    rbx = v3106;

    // 0x18049ef29: mov rax, rdx
    rax = v2998;

    // 0x18049ef2f: mov rdx, rax
    rdx = v3179;

    // 0x18049ef39: add r9, rdx
    r9 = t2;

    // 0x18049ef71: imul rdx, rsi
    rdx = v3276;

    // 0x18049ef86: add rdi, rax
    rdi = t3;

    // 0x18049ef9f: or r8, r11
    r8 = v3121;

    // 0x18049efb9: mov r14, qword ptr [rbp - 0x80]
    r14 = v2831;

    // 0x18049efca: mov r11, rcx
    r11 = v3403;

    // 0x18049efd0: mov rdx, r13
    rdx = v2961;

    // 0x18049efd3: imul r11, r13
    r11 = v3407;

    // 0x18049eff9: mov r8, rcx
    r8 = v3403;

    // 0x18049effc: mov r13, qword ptr [rbp - 0x88]
    r13 = v2972;

    // 0x18049f003: sub r8, r13
    r8 = t4;

    // 0x18049f006: imul r8, rdx
    r8 = v3466;

    // 0x18049f01e: mov r11, rcx
    r11 = v3403;

    // 0x18049f021: mov r13, rcx
    r13 = v3403;

    // 0x18049f034: imul rbx, rdx
    rbx = v3520;

    // 0x18049f080: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3591;

    // 0x18049f0a5: mov r10, qword ptr [rbp - 8]
    r10 = v2886;

    // 0x18049f0a9: imul r11, r10
    r11 = v3630;

    // 0x18049f0e4: mov rax, r14
    rax = v3385;

    // 0x18049f0f2: add rsi, rbx
    rsi = v3708;

    // 0x18049f102: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3063;

    // 0x18049f106: mov r11, rdi
    r11 = v3748;

    // 0x18049f126: mov rcx, rdx
    rcx = v3415;

    // 0x18049f129: imul rbx, rdx
    rbx = v3762;

    // 0x18049f13e: mov rdx, r13
    rdx = v3508;

    // 0x18049f141: mov rsi, r13
    rsi = v3508;

    // 0x18049f144: mov r14, qword ptr [rbp - 0x18]
    r14 = v3076;

    // 0x18049f148: sub rsi, r14
    rsi = t5;

    // 0x18049f14b: mov r8, rcx
    r8 = v3780;

    // 0x18049f14e: imul r8, rsi
    r8 = v3813;

    // 0x18049f15f: sub rsi, r13
    rsi = t6;

    // 0x18049f16c: add r11, rsi
    r11 = t7;

    // 0x18049f16f: imul r11, rcx
    r11 = v3846;

    // 0x18049f173: add r13, r14
    r13 = t8;

    // 0x18049f176: add r13, r11
    r13 = t9;

    // 0x18049f18a: mov rsi, rax
    rsi = v3706;

    // 0x18049f1b0: imul r11, r10
    r11 = v3914;

    // 0x18049f1cb: mov rdx, rax
    rdx = v3972;

    // 0x18049f1d8: mov r11, rdi
    r11 = v3748;

    // 0x18049f1db: xor r11, rsi
    r11 = v3982;

    // 0x18049f1e2: mov rcx, r11
    rcx = v3993;

    // 0x18049f1e9: mov rbx, r11
    rbx = v3993;

    // 0x18049f204: mov r12, rdi
    r12 = v3748;

    // 0x18049f207: mov r10, rdi
    r10 = v3748;

    // 0x18049f20a: xor r12, r15
    r12 = v4029;

    // 0x18049f211: mov rcx, r12
    rcx = v4053;

    // 0x18049f218: mov r11, r12
    r11 = v4053;

    // 0x18049f23a: mov rax, rdi
    rax = v3748;

    // 0x18049f23d: xor rax, r15
    rax = v4104;

    // 0x18049f244: mov rcx, rax
    rcx = v4115;

    // 0x18049f24b: mov r12, rax
    r12 = v4115;

    // 0x18049f283: mov r15, rdi
    r15 = v3748;

    // 0x18049f286: xor r15, rbx
    r15 = v4181;

    // 0x18049f28d: mov rcx, r15
    rcx = v4192;

    // 0x18049f294: mov r12, r15
    r12 = v4192;

    // 0x18049f2cf: mov r15, rdi
    r15 = v3748;

    // 0x18049f2d2: xor r15, rax
    r15 = v4279;

    // 0x18049f2d9: mov rcx, r15
    rcx = v4290;

    // 0x18049f2e0: mov r12, r15
    r12 = v4290;

    // 0x18049f303: mov r15, qword ptr [r8 + r14]
    r15 = v3542;

    // 0x18049f30a: mov rdi, rcx
    rdi = v4356;

    // 0x18049f317: mov r8, r15
    r8 = v4354;

    // 0x18049f321: mov rcx, r8
    rcx = v4371;

    // 0x18049f328: mov rdx, r8
    rdx = v4371;

    // 0x18049f349: mov r8, r15
    r8 = v4354;

    // 0x18049f353: mov rcx, r8
    rcx = v4440;

    // 0x18049f35a: mov rbx, r8
    rbx = v4440;

    // 0x18049f379: sub r8, rsi
    r8 = v4484;

    // 0x18049f37c: imul r8, qword ptr [rbp - 0x68]
    r8 = v4486;

    // 0x18049f3a7: mov rdi, r15
    rdi = v4354;

    // 0x18049f3aa: mov rbx, r15
    rbx = v4354;

    // 0x18049f3b4: mov rcx, rbx
    rcx = v4547;

    // 0x18049f3bb: mov r15, rbx
    r15 = v4547;

    // 0x18049f3f8: mov rbx, rdi
    rbx = v4536;

    // 0x18049f3fb: mov r12, rdi
    r12 = v4536;

    // 0x18049f40c: mov rcx, rbx
    rcx = v4656;

    // 0x18049f413: mov r15, rbx
    r15 = v4656;

    // 0x18049f424: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2918;

    // 0x18049f44c: mov r9, rdi
    r9 = v4749;

    // 0x18049f459: mov r11, r12
    r11 = v4636;

    // 0x18049f463: mov rcx, r11
    rcx = v4764;

    // 0x18049f46a: mov rdi, r11
    rdi = v4764;

    // 0x18049f492: add r8, rsi
    r8 = v4494;

    // 0x18049f495: mov rcx, rdi
    rcx = v4824;

    // 0x18049f4ac: add r14, r8
    r14 = v4842;

    // 0x18049f4b9: mov r11, r10
    r11 = v4044;

    // 0x18049f4bc: xor r11, r8
    r11 = v4882;

    // 0x18049f4c3: mov rcx, r11
    rcx = v4893;

    // 0x18049f4ca: mov rdx, r11
    rdx = v4893;

    // 0x18049f4de: mov rbx, r10
    rbx = v4044;

    // 0x18049f4e1: xor rbx, r9
    rbx = v4922;

    // 0x18049f4e8: mov rcx, rbx
    rcx = v4933;

    // 0x18049f4ef: mov rsi, rbx
    rsi = v4933;

    // 0x18049f521: mov r9, r10
    r9 = v4044;

    // 0x18049f524: mov rax, r10
    rax = v4044;

    // 0x18049f527: xor r9, rdx
    r9 = v5000;

    // 0x18049f52e: mov rcx, r9
    rcx = v5013;

    // 0x18049f535: mov r11, r9
    r11 = v5013;

    // 0x18049f556: mov r12, qword ptr [rbp - 0x70]
    r12 = v2846;

    // 0x18049f55d: mov r10, qword ptr [rbp - 8]
    r10 = v2886;

    // 0x18049f578: imul rdi, rdx
    rdi = v5084;

    // 0x18049f58c: mov r9, rax
    r9 = v5004;

    // 0x18049f58f: xor r9, r8
    r9 = v5118;

    // 0x18049f596: mov rcx, r9
    rcx = v5129;

    // 0x18049f59d: mov r11, r9
    r11 = v5129;

    // 0x18049f5d1: mov rdx, r8
    rdx = v5199;

    // 0x18049f5e2: mov r9, rax
    r9 = v5004;

    // 0x18049f5e5: xor r9, r8
    r9 = v5219;

    // 0x18049f5ec: mov rcx, r9
    rcx = v5230;

    // 0x18049f5f3: mov r10, r9
    r10 = v5230;

    // 0x18049f60e: mov rcx, r10
    rcx = v5270;

    // 0x18049f62e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2985;

    // 0x18049f635: mov r8, r10
    r8 = v5318;

    // 0x18049f638: xor r8, r11
    r8 = t10;

    // 0x18049f63b: imul r8, r11
    r8 = t11;

    // 0x18049f63f: mov rcx, r8
    rcx = v5329;

    // 0x18049f642: shr rcx, 0x3c
    rcx = t12;

    // 0x18049f646: mov r9, r8
    r9 = v5329;

    // 0x18049f649: shr r9, 0x20
    r9 = t13;

    // 0x18049f64d: shr r9, cl
    r9 = t14;

    // 0x18049f650: xor r9, r8
    r9 = t15;

    // 0x18049f65d: mov r15, r10
    r15 = v5318;

    // 0x18049f660: xor r15, rbx
    r15 = t16;

    // 0x18049f663: imul r15, rbx
    r15 = t17;

    // 0x18049f667: mov rcx, r15
    rcx = v5376;

    // 0x18049f66a: shr rcx, 0x3c
    rcx = t18;

    // 0x18049f66e: mov r8, r15
    r8 = v5376;

    // 0x18049f671: shr r8, 0x20
    r8 = t19;

    // 0x18049f675: shr r8, cl
    r8 = t20;

    // 0x18049f678: imul r9, r11
    r9 = t21;

    // 0x18049f67c: xor r8, r15
    r8 = t22;

    // 0x18049f67f: imul r8, rbx
    r8 = t23;

    // 0x18049f683: xor r9, r8
    r9 = t24;

    // 0x18049f690: mov rbx, r10
    rbx = v5318;

    // 0x18049f693: xor rbx, r11
    rbx = t25;

    // 0x18049f696: imul rbx, r11
    rbx = t26;

    // 0x18049f69a: mov rcx, rbx
    rcx = v5438;

    // 0x18049f69d: shr rcx, 0x3c
    rcx = t27;

    // 0x18049f6a1: mov r15, rbx
    r15 = v5438;

    // 0x18049f6a4: shr r15, 0x20
    r15 = t28;

    // 0x18049f6a8: shr r15, cl
    r15 = t29;

    // 0x18049f6b5: xor rcx, r9
    rcx = t30;

    // 0x18049f6b8: xor r15, rbx
    r15 = t31;

    // 0x18049f6bb: imul r15, r11
    r15 = t32;

    // 0x18049f6bf: xor r15, r8
    r15 = t33;

    // 0x18049f6cc: xor r9, r15
    r9 = t34;

    // 0x18049f6cf: or r9, rcx
    r9 = t35;

    // 0x18049f6dc: mov rbx, r10
    rbx = v5318;

    // 0x18049f6df: xor rbx, r11
    rbx = t36;

    // 0x18049f6e2: imul rbx, r11
    rbx = t37;

    // 0x18049f6e6: mov rcx, rbx
    rcx = v5521;

    // 0x18049f6e9: shr rcx, 0x3c
    rcx = t38;

    // 0x18049f6ed: mov r15, rbx
    r15 = v5521;

    // 0x18049f6f0: shr r15, 0x20
    r15 = t39;

    // 0x18049f6f4: shr r15, cl
    r15 = t40;

    // 0x18049f6f7: xor r15, rbx
    r15 = t41;

    // 0x18049f6fa: imul r15, r11
    r15 = t42;

    // 0x18049f6fe: xor r15, r8
    r15 = t43;

    // 0x18049f70b: xor rcx, r15
    rcx = t44;

    // 0x18049f712: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3661;

    // 0x18049f71b: lea r11, [rdi + rsi]
    r11 = v5105;

    // 0x18049f73c: or rcx, r9
    rcx = t45;

    // 0x18049f749: mov r9, qword ptr [rcx + r13]
    r9 = v3542;

    // 0x18049f74d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3943;

    // 0x18049f751: mov rax, qword ptr [rbp - 0x30]
    rax = v4248;

    // 0x18049f75f: sete bl
    rbx = t46;

    // 0x18049f762: mov r13, rbx
    r13 = v5664;

    // 0x18049f76f: mov rax, r10
    rax = v5318;

    // 0x18049f772: xor rax, rbx
    rax = t47;

    // 0x18049f775: imul rax, rbx
    rax = t48;

    // 0x18049f779: mov rcx, rax
    rcx = v5679;

    // 0x18049f77c: shr rcx, 0x3c
    rcx = t49;

    // 0x18049f780: mov r12, rax
    r12 = v5679;

    // 0x18049f783: shr r12, 0x20
    r12 = t50;

    // 0x18049f787: shr r12, cl
    r12 = t51;

    // 0x18049f78d: xor r12, rax
    r12 = t52;

    // 0x18049f790: imul r12, rbx
    r12 = t53;

    // 0x18049f794: xor r12, r8
    r12 = t54;

    // 0x18049f79b: sub r12, r14
    r12 = t55;

    // 0x18049f79e: sub r12, rdi
    r12 = t56;

    // 0x18049f7a1: sub r12, rsi
    r12 = v5752;

    // 0x18049f7a4: sub r12, r15
    r12 = v5760;

    // 0x18049f7b1: add rax, r12
    rax = t57;

    // 0x18049f7bb: add r11, r15
    r11 = v5786;

    // 0x18049f7cf: add rcx, rax
    rcx = v5804;

    // 0x18049f7d2: mov r11, rcx
    r11 = v5816;

    // 0x18049f7e7: mov rax, qword ptr [rbp - 0xd8]
    rax = v3037;

    // 0x18049f7ee: sub r9, rax
    r9 = t58;

    // 0x18049f7f1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3139;

    // 0x18049f7f5: imul r9, rdx
    r9 = v5845;

    // 0x18049f7f9: add r9, rax
    r9 = t59;

    // 0x18049f7fc: sub rcx, r9
    rcx = t60;

    // 0x18049f7ff: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4795;

    // 0x18049f80a: sub r10, r9
    r10 = t61;

    // 0x18049f80d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x18049f811: sub rsi, r9
    rsi = t62;

    // 0x18049f814: lea rax, [r9 + rcx]
    rax = v5859;

    // 0x18049f818: mov r8, r10
    r8 = v5881;

    // 0x18049f81b: sub r8, rcx
    r8 = v5901;

    // 0x18049f81e: sub rsi, rcx
    rsi = v5891;

    // 0x18049f821: mov rcx, r8
    rcx = v5903;

    // 0x18049f824: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5092;

    // 0x18049f828: imul rcx, rdi
    rcx = v5919;

    // 0x18049f82c: add rax, rcx
    rax = t63;

    // 0x18049f82f: sub rsi, rcx
    rsi = t64;

    // 0x18049f832: sub r8, rcx
    r8 = t65;

    // 0x18049f835: mov rcx, rsi
    rcx = v5935;

    // 0x18049f838: mov r10, qword ptr [rbp - 0x60]
    r10 = v5199;

    // 0x18049f840: add rax, rcx
    rax = v5927;

    // 0x18049f843: sub r8, rcx
    r8 = v5943;

    // 0x18049f846: sub rsi, rcx
    rsi = v5935;

    // 0x18049f849: mov r15, qword ptr [rbp - 8]
    r15 = v5612;

    // 0x18049f851: add rax, r8
    rax = v5959;

    // 0x18049f854: sub rsi, r8
    rsi = v5975;

    // 0x18049f85b: mov r9, r13
    r9 = v5708;

    // 0x18049f85e: add rsi, rax
    rsi = v5989;

    // 0x18049f861: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x18049f86c: mov rax, qword ptr [rbp - 0x20]
    rax = v3063;

    // 0x18049f870: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3443;

    // 0x18049f874: sub rcx, rax
    rcx = v6045;

    // 0x18049f877: imul rcx, rdx
    rcx = v6047;

    // 0x18049f87b: add rax, rcx
    rax = v6055;

    // 0x18049f88f: add rax, rbx
    rax = v6059;

    // 0x18049f896: add rbx, rcx
    rbx = v6055;

    // 0x18049f8a3: mov rax, qword ptr [rbp - 0x58]
    rax = v3189;

    // 0x18049f8b4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3050;

    // 0x18049f8b8: imul rsi, rcx
    rsi = t66;

    // 0x18049f8bc: add rcx, rax
    rcx = t67;

    // 0x18049f8bf: mov r12, rax
    r12 = v6112;

    // 0x18049f8c6: mov r8, rdi
    r8 = v5921;

    // 0x18049f8c9: mov r11, rdi
    r11 = v5921;

    // 0x18049f8cc: or r11, r15
    r11 = v6151;

    // 0x18049f8cf: mov r13, r10
    r13 = v5953;

    // 0x18049f8d2: mov rax, r10
    rax = v5953;

    // 0x18049f8d5: mov r15, r9
    r15 = v6009;

    // 0x18049f8dc: or rax, r9
    rax = v6009;

    // 0x18049f8e3: or r11, rax
    r11 = v6153;

    // 0x18049f8e9: imul rbx, r11
    rbx = v6202;

    // 0x18049f8ed: mov rax, rdx
    rax = v5853;

    // 0x18049f901: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4536;

    // 0x18049f90c: sub r10, qword ptr [rbp - 0x90]
    r10 = t68;

    // 0x18049f913: imul r10, rdx
    r10 = v6242;

    // 0x18049f930: add rdx, rdi
    rdx = v6260;

    // 0x18049f933: imul rdx, rax
    rdx = v6262;

    // 0x18049f93b: imul rax, rcx
    rax = v6128;

    // 0x18049f93f: add rsi, r12
    rsi = t69;

    // 0x18049f942: sub rsi, rax
    rsi = t70;

    // 0x18049f949: sub rcx, rax
    rcx = t71;

    // 0x18049f94c: sub rcx, rsi
    rcx = v6309;

    // 0x18049f94f: mov r12, rcx
    r12 = v6317;

    // 0x18049f952: imul r12, r8
    r12 = v6325;

    // 0x18049f956: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3208;

    // 0x18049f95d: sub rdx, rax
    rdx = t72;

    // 0x18049f960: sub rdx, r12
    rdx = t73;

    // 0x18049f963: sub rdx, rsi
    rdx = v6341;

    // 0x18049f970: add rdx, r8
    rdx = t74;

    // 0x18049f97d: mov r8, qword ptr [rbp - 0x100]
    r8 = v2998;

    // 0x18049f98e: add rax, r9
    rax = t75;

    // 0x18049f991: add rax, rsi
    rax = v6387;

    // 0x18049f994: sub rcx, r12
    rcx = t76;

    // 0x18049f997: add rax, r12
    rax = t77;

    // 0x18049f99a: mov rsi, rdx
    rsi = v6359;

    // 0x18049f9a1: sub rcx, rsi
    rcx = v6403;

    // 0x18049f9a4: sub rdx, rsi
    rdx = v6359;

    // 0x18049f9a7: add rax, rsi
    rax = v6411;

    // 0x18049f9aa: mov r12, qword ptr [rbp - 8]
    r12 = v5612;

    // 0x18049f9b2: sub rdx, rcx
    rdx = v6433;

    // 0x18049f9b5: add rax, rcx
    rax = v6441;

    // 0x18049f9bc: add rax, rdx
    rax = v6463;

    // 0x18049f9bf: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x18049f9d1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3299;

    // 0x18049f9db: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5651;

    // 0x18049f9e2: add rdx, rcx
    rdx = v6498;

    // 0x18049f9fd: sub rdx, rax
    rdx = v6510;

    // 0x18049fa00: mov r8, qword ptr [rbp - 0x110]
    r8 = v3318;

    // 0x18049fa07: sub r8, rax
    r8 = v6548;

    // 0x18049fa0a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3284;

    // 0x18049fa14: add rsi, rax
    rsi = v6560;

    // 0x18049fa24: mov rax, rdx
    rax = v6578;

    // 0x18049fa27: imul rax, qword ptr [rbp - 0x10]
    rax = v6586;

    // 0x18049fa2c: sub r8, rax
    r8 = t78;

    // 0x18049fa3f: add r8, rax
    r8 = t79;

    // 0x18049fa42: mov rax, r8
    rax = v6618;

    // 0x18049fa49: sub rdx, rax
    rdx = v6600;

    // 0x18049fa4c: sub r8, rax
    r8 = v6618;

    // 0x18049fa4f: add rsi, rax
    rsi = v6628;

    // 0x18049fa56: sub r8, rdx
    r8 = v6640;

    // 0x18049fa59: add rsi, rdx
    rsi = v6656;

    // 0x18049fa5c: mov r12, qword ptr [rbp - 0x28]
    r12 = v6009;

    // 0x18049fa64: add rsi, r8
    rsi = v6678;

    // 0x18049fa6e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2972;

    // 0x18049fa7f: add rdx, rsi
    rdx = t80;

    // 0x18049fa82: add rdx, qword ptr [rbp - 0x128]
    rdx = t81;

    // 0x18049fa89: mov r13, qword ptr [rbp - 0x48]
    r13 = v6216;

    // 0x18049fa8d: or r13, r14
    r13 = v6721;

    // 0x18049fa90: imul rdx, r13
    rdx = v6713;

    // 0x18049fa94: add rdx, rcx
    rdx = t82;

    // 0x18049fa9e: add r10, qword ptr [rbp - 0x90]
    r10 = t83;

    // 0x18049fab3: sub r11, r10
    r11 = t84;

    // 0x18049faba: mov r8, r14
    r8 = v5875;

    // 0x18049fabd: sub rax, r10
    rax = t85;

    // 0x18049fac0: sub rax, r11
    rax = v6784;

    // 0x18049facd: add rcx, rax
    rcx = t86;

    // 0x18049fad0: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3011;

    // 0x18049fad7: sub rdx, r10
    rdx = t87;

    // 0x18049fada: mov r14, qword ptr [rbp - 0x138]
    r14 = v3024;

    // 0x18049fae1: sub r14, r10
    r14 = t88;

    // 0x18049fae4: lea rax, [r10 + r11]
    rax = v6753;

    // 0x18049fae8: sub rdx, r11
    rdx = v6812;

    // 0x18049faeb: sub r14, r11
    r14 = v6822;

    // 0x18049faee: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5092;

    // 0x18049faf2: imul rcx, rsi
    rcx = v6802;

    // 0x18049faf6: add rax, rcx
    rax = t89;

    // 0x18049faf9: sub rdx, rcx
    rdx = t90;

    // 0x18049fafc: sub r14, rcx
    r14 = t91;

    // 0x18049faff: mov rcx, rdx
    rcx = v6862;

    // 0x18049fb02: mov r10, qword ptr [rbp - 0x60]
    r10 = v5199;

    // 0x18049fb0a: add rax, rcx
    rax = v6854;

    // 0x18049fb0d: sub r14, rcx
    r14 = v6870;

    // 0x18049fb10: sub rdx, rcx
    rdx = v6862;

    // 0x18049fb13: mov r11, qword ptr [rbp - 8]
    r11 = v5612;

    // 0x18049fb1b: add rax, r14
    rax = v6886;

    // 0x18049fb1e: sub rdx, r14
    rdx = v6902;

    // 0x18049fb25: add rdx, rax
    rdx = v6916;

    // 0x18049fb2f: mov rax, qword ptr [rbp - 0x58]
    rax = v6112;

    // 0x18049fb33: add rax, qword ptr [rbp - 0x130]
    rax = t92;

    // 0x18049fb3a: imul rax, r13
    rax = v6957;

    // 0x18049fb3e: add rax, r9
    rax = t93;

    // 0x18049fb53: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4521;

    // 0x18049fb61: mov rax, qword ptr [rbp - 0x150]
    rax = v2948;

    // 0x18049fb68: or rax, r11
    rax = v6910;

    // 0x18049fb6b: or rax, rsi
    rax = v6848;

    // 0x18049fb6e: mov r9, rsi
    r9 = v6848;

    // 0x18049fb71: or rax, qword ptr [rbp - 0x50]
    rax = v7025;

    // 0x18049fb7c: or rax, rcx
    rax = v7041;

    // 0x18049fb7f: mov rcx, rax
    rcx = v7048;

    // 0x18049fb8c: imul rax, rcx
    rax = v7057;

    // 0x18049fbac: mov rax, qword ptr [rbp - 0xc8]
    rax = v4824;

    // 0x18049fbb3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5726;

    // 0x18049fbb7: sub rdx, rax
    rdx = t94;

    // 0x18049fbba: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x18049fbd5: sub rdx, rcx
    rdx = v7092;

    // 0x18049fbd8: mov rbx, rdx
    rbx = v7124;

    // 0x18049fbe5: add rdx, rbx
    rdx = t95;

    // 0x18049fbe8: add rcx, rax
    rcx = v7102;

    // 0x18049fbfc: add rax, rdx
    rax = v7154;

    // 0x18049fc52: mov r14, qword ptr [rbp - 0x40]
    r14 = v6270;

    // 0x18049fc6a: sub rdi, rdx
    rdi = v7248;

    // 0x18049fc7a: imul rsi, r9
    rsi = v7280;

    // 0x18049fc92: sub rdi, rax
    rdi = v7292;

    // 0x18049fca6: sub rdi, r8
    rdi = v7314;

    // 0x18049fcba: add rcx, qword ptr [rbp - 0x80]
    rcx = v2831;

    // 0x18049fcc1: add rcx, rdx
    rcx = v7366;

    // 0x18049fcc7: add rcx, rax
    rcx = v7382;

    // 0x18049fcca: add rcx, r8
    rcx = v7390;

    // 0x18049fccd: add rcx, r9
    rcx = v7398;

    // 0x18049fce1: mov r12, r15
    r12 = v6483;

    // 0x18049fceb: pop rbp
    rbp = v2057;

    // 0x18039d341: mov rsp, r12
    rsp = v7432;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6011;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6475;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6682;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6734;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6936;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6969;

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
    rax = v6988;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7073;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7476;

    // 0x18014a178: mov rax, rcx
    rax = v7474;

    // 0x18014a185: mov rsi, rcx
    rsi = v7474;

    // 0x18014a188: imul rsi, r11
    rsi = t96;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7582;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t97;

    // 0x18014a193: mov rcx, rsi
    rcx = v7582;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t98;

    // 0x18014a19a: shr rdx, cl
    rdx = t99;

    // 0x18014a19d: xor rdx, rsi
    rdx = t100;

    // 0x18014a1a0: imul rdx, r11
    rdx = t101;

    // 0x18014a1a4: xor rdx, rax
    rdx = t102;

    // 0x18014a1b1: imul rax, rdx
    rax = t103;

    // 0x18014a1bf: xor rcx, rax
    rcx = t104;

    // 0x18014a1d1: imul rdx, rax
    rdx = t105;

    // 0x18014a1df: xor rsi, rdx
    rsi = t106;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7637;

    // 0x18014a1ea: mov rax, r11
    rax = v7667;

    // 0x18014a1f0: div r8
    rax = t107;
    rdx = t108;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t109;
    *(uint8_t*)0x7fff001fee4e = t110;
    *(uint8_t*)0x7fff001fee4d = t111;
    *(uint8_t*)0x7fff001fee4c = t112;
    *(uint8_t*)0x7fff001fee4b = t113;
    *(uint8_t*)0x7fff001fee4a = t114;
    *(uint8_t*)0x7fff001fee49 = t115;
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
    *(uint8_t*)0x7fff001fee7f = t116;
    *(uint8_t*)0x7fff001fee7e = t117;
    *(uint8_t*)0x7fff001fee7d = t118;
    *(uint8_t*)0x7fff001fee7c = t119;
    *(uint8_t*)0x7fff001fee7b = t120;
    *(uint8_t*)0x7fff001fee7a = t121;
    *(uint8_t*)0x7fff001fee79 = t122;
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
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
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
    *(uint8_t*)0x7fff001feebf = t130;
    *(uint8_t*)0x7fff001feebe = t131;
    *(uint8_t*)0x7fff001feebd = t132;
    *(uint8_t*)0x7fff001feebc = t133;
    *(uint8_t*)0x7fff001feebb = t134;
    *(uint8_t*)0x7fff001feeba = t135;
    *(uint8_t*)0x7fff001feeb9 = t136;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t137;
    *(uint8_t*)0x7fff001feec6 = t138;
    *(uint8_t*)0x7fff001feec5 = t139;
    *(uint8_t*)0x7fff001feec4 = t140;
    *(uint8_t*)0x7fff001feec3 = t141;
    *(uint8_t*)0x7fff001feec2 = t142;
    *(uint8_t*)0x7fff001feec1 = t143;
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
    *(uint8_t*)0x7fff001feee7 = t144;
    *(uint8_t*)0x7fff001feee6 = t145;
    *(uint8_t*)0x7fff001feee5 = t146;
    *(uint8_t*)0x7fff001feee4 = t147;
    *(uint8_t*)0x7fff001feee3 = t148;
    *(uint8_t*)0x7fff001feee2 = t149;
    *(uint8_t*)0x7fff001feee1 = t150;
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
    *(uint8_t*)0x7fff001feeff = t151;
    *(uint8_t*)0x7fff001feefe = t152;
    *(uint8_t*)0x7fff001feefd = t153;
    *(uint8_t*)0x7fff001feefc = t154;
    *(uint8_t*)0x7fff001feefb = t155;
    *(uint8_t*)0x7fff001feefa = t156;
    *(uint8_t*)0x7fff001feef9 = t157;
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
    *(uint8_t*)0x7fff001fef0f = t158;
    *(uint8_t*)0x7fff001fef0e = t159;
    *(uint8_t*)0x7fff001fef0d = t160;
    *(uint8_t*)0x7fff001fef0c = t161;
    *(uint8_t*)0x7fff001fef0b = t162;
    *(uint8_t*)0x7fff001fef0a = t163;
    *(uint8_t*)0x7fff001fef09 = t164;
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
    *(uint8_t*)0x7fff001fef37 = t165;
    *(uint8_t*)0x7fff001fef36 = t166;
    *(uint8_t*)0x7fff001fef35 = t167;
    *(uint8_t*)0x7fff001fef34 = t168;
    *(uint8_t*)0x7fff001fef33 = t169;
    *(uint8_t*)0x7fff001fef32 = t170;
    *(uint8_t*)0x7fff001fef31 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef7f = t179;
    *(uint8_t*)0x7fff001fef7e = t180;
    *(uint8_t*)0x7fff001fef7d = t181;
    *(uint8_t*)0x7fff001fef7c = t182;
    *(uint8_t*)0x7fff001fef7b = t183;
    *(uint8_t*)0x7fff001fef7a = t184;
    *(uint8_t*)0x7fff001fef79 = t185;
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
    *(uint8_t*)0x7fff001fefbf = t186;
    *(uint8_t*)0x7fff001fefbe = t187;
    *(uint8_t*)0x7fff001fefbd = t188;
    *(uint8_t*)0x7fff001fefbc = t189;
    *(uint8_t*)0x7fff001fefbb = t190;
    *(uint8_t*)0x7fff001fefba = t191;
    *(uint8_t*)0x7fff001fefb9 = t192;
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

    // 0x18039f4be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e88cdc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e88ced: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18049eda1: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18049edb0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xfe;
    *(uint8_t*)0x7fff001fed9e = 0x42;
    *(uint8_t*)0x7fff001fed9d = 0xf6;
    *(uint8_t*)0x7fff001fed9c = 0x7f;
    *(uint8_t*)0x7fff001fed9b = 0x23;
    *(uint8_t*)0x7fff001fed9a = 0x99;
    *(uint8_t*)0x7fff001fed99 = 0x99;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x18049edbc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t193;
    *(uint8_t*)0x7fff001feda6 = t194;
    *(uint8_t*)0x7fff001feda5 = t195;
    *(uint8_t*)0x7fff001feda4 = t196;
    *(uint8_t*)0x7fff001feda3 = t197;
    *(uint8_t*)0x7fff001feda2 = t198;
    *(uint8_t*)0x7fff001feda1 = t199;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x18049edc8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t200;
    *(uint8_t*)0x7fff001fedf6 = t201;
    *(uint8_t*)0x7fff001fedf5 = t202;
    *(uint8_t*)0x7fff001fedf4 = t203;
    *(uint8_t*)0x7fff001fedf3 = t204;
    *(uint8_t*)0x7fff001fedf2 = t205;
    *(uint8_t*)0x7fff001fedf1 = t206;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x18049edd1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x18049edef: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t207;
    *(uint8_t*)0x7fff001fed06 = t208;
    *(uint8_t*)0x7fff001fed05 = t209;
    *(uint8_t*)0x7fff001fed04 = t210;
    *(uint8_t*)0x7fff001fed03 = t211;
    *(uint8_t*)0x7fff001fed02 = t212;
    *(uint8_t*)0x7fff001fed01 = t213;
    *(uint64_t*)0x7fff001fed00 = v2844;

    // 0x18049ee02: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2ace016bbc633620;

    // 0x18049ee0b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x18049ee1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f8d86e168afb8ee;

    // 0x18049ee23: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x18049ee34: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f8d86e168afb8ed;

    // 0x18049ee3b: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2948;

    // 0x18049ee51: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t214;
    *(uint8_t*)0x7fff001fedae = t215;
    *(uint8_t*)0x7fff001fedad = t216;
    *(uint8_t*)0x7fff001fedac = t217;
    *(uint8_t*)0x7fff001fedab = t218;
    *(uint8_t*)0x7fff001fedaa = t219;
    *(uint8_t*)0x7fff001feda9 = t220;
    *(uint64_t*)0x7fff001feda8 = v2972;

    // 0x18049ee60: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t221;
    *(uint8_t*)0x7fff001fed7e = t222;
    *(uint8_t*)0x7fff001fed7d = t223;
    *(uint8_t*)0x7fff001fed7c = t224;
    *(uint8_t*)0x7fff001fed7b = t225;
    *(uint8_t*)0x7fff001fed7a = t226;
    *(uint8_t*)0x7fff001fed79 = t227;
    *(uint64_t*)0x7fff001fed78 = v2985;

    // 0x18049ee6f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2998;

    // 0x18049ee7e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t228;
    *(uint8_t*)0x7fff001fecf6 = t229;
    *(uint8_t*)0x7fff001fecf5 = t230;
    *(uint8_t*)0x7fff001fecf4 = t231;
    *(uint8_t*)0x7fff001fecf3 = t232;
    *(uint8_t*)0x7fff001fecf2 = t233;
    *(uint8_t*)0x7fff001fecf1 = t234;
    *(uint64_t*)0x7fff001fecf0 = v3011;

    // 0x18049ee8d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3024;

    // 0x18049ee9c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t235;
    *(uint8_t*)0x7fff001fed5e = t236;
    *(uint8_t*)0x7fff001fed5d = t237;
    *(uint8_t*)0x7fff001fed5c = t238;
    *(uint8_t*)0x7fff001fed5b = t239;
    *(uint8_t*)0x7fff001fed5a = t240;
    *(uint8_t*)0x7fff001fed59 = t241;
    *(uint64_t*)0x7fff001fed58 = v3037;

    // 0x18049eeab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t242;
    *(uint8_t*)0x7fff001fede6 = t243;
    *(uint8_t*)0x7fff001fede5 = t244;
    *(uint8_t*)0x7fff001fede4 = t245;
    *(uint8_t*)0x7fff001fede3 = t246;
    *(uint8_t*)0x7fff001fede2 = t247;
    *(uint8_t*)0x7fff001fede1 = t248;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x18049eeb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3063;

    // 0x18049eec3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t249;
    *(uint8_t*)0x7fff001fee1e = t250;
    *(uint8_t*)0x7fff001fee1d = t251;
    *(uint8_t*)0x7fff001fee1c = t252;
    *(uint8_t*)0x7fff001fee1b = t253;
    *(uint8_t*)0x7fff001fee1a = t254;
    *(uint8_t*)0x7fff001fee19 = t255;
    *(uint64_t*)0x7fff001fee18 = v3076;

    // 0x18049eecf: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3089;

    // 0x18049ef11: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3139;

    // 0x18049ef22: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x18;
    *(uint8_t*)0x7fff001fed3e = 0xf2;
    *(uint8_t*)0x7fff001fed3d = 0x35;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0xb3;
    *(uint8_t*)0x7fff001fed3a = 0x51;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3159;

    // 0x18049ef35: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3189;

    // 0x18049ef3c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t256;
    *(uint8_t*)0x7fff001fed46 = t257;
    *(uint8_t*)0x7fff001fed45 = t258;
    *(uint8_t*)0x7fff001fed44 = t259;
    *(uint8_t*)0x7fff001fed43 = t260;
    *(uint8_t*)0x7fff001fed42 = t261;
    *(uint8_t*)0x7fff001fed41 = t262;
    *(uint64_t*)0x7fff001fed40 = v3208;

    // 0x18049ef50: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x1f;
    *(uint8_t*)0x7fff001fed16 = 0x31;
    *(uint8_t*)0x7fff001fed15 = 0xd4;
    *(uint8_t*)0x7fff001fed14 = 0xf3;
    *(uint8_t*)0x7fff001fed13 = 0xdd;
    *(uint8_t*)0x7fff001fed12 = 0xa7;
    *(uint8_t*)0x7fff001fed11 = 0x4f;
    *(uint64_t*)0x7fff001fed10 = v3229;

    // 0x18049ef5a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xe0;
    *(uint8_t*)0x7fff001fed0e = 0xcd;
    *(uint8_t*)0x7fff001fed0d = 0xab;
    *(uint8_t*)0x7fff001fed0c = 0xd;
    *(uint8_t*)0x7fff001fed0b = 0x22;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0xc0;
    *(uint64_t*)0x7fff001fed08 = v3247;

    // 0x18049ef75: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xf6;
    *(uint8_t*)0x7fff001fed1e = 0xb4;
    *(uint8_t*)0x7fff001fed1d = 0x3;
    *(uint8_t*)0x7fff001fed1c = 0x32;
    *(uint8_t*)0x7fff001fed1b = 0x8a;
    *(uint8_t*)0x7fff001fed1a = 0x25;
    *(uint8_t*)0x7fff001fed19 = 0x99;
    *(uint64_t*)0x7fff001fed18 = v3284;

    // 0x18049ef7f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0x19;
    *(uint8_t*)0x7fff001fed2d = 0xa7;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0x98;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0x27;
    *(uint64_t*)0x7fff001fed28 = v3299;

    // 0x18049ef89: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t263;
    *(uint8_t*)0x7fff001fed26 = t264;
    *(uint8_t*)0x7fff001fed25 = t265;
    *(uint8_t*)0x7fff001fed24 = t266;
    *(uint8_t*)0x7fff001fed23 = t267;
    *(uint8_t*)0x7fff001fed22 = t268;
    *(uint8_t*)0x7fff001fed21 = t269;
    *(uint64_t*)0x7fff001fed20 = v3318;

    // 0x18049ef94: cmp r11, rbx
    *(bytes<0>*)<sym> = v3121;

    // 0x18049efd7: mov qword ptr [r11 + r8], rbx
    *(uint64_t*)0x7fff001fecd8 = v3395;

    // 0x18049eff5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3443;

    // 0x18049f00a: mov qword ptr [r8 + r13], rax
    *(uint64_t*)0x7fff001fecd8 = v3443;

    // 0x18049f052: mov qword ptr [rsi + rbx], r8
    *(uint8_t*)0x7fff001fecdf = 0x1d;
    *(uint8_t*)0x7fff001fecde = 0x10;
    *(uint8_t*)0x7fff001fecdd = 0xb6;
    *(uint8_t*)0x7fff001fecdc = 0x3e;
    *(uint8_t*)0x7fff001fecdb = 0x2a;
    *(uint8_t*)0x7fff001fecda = 0x6d;
    *(uint8_t*)0x7fff001fecd9 = 0xf6;
    *(uint64_t*)0x7fff001fecd8 = v3542;

    // 0x18049f0ba: cmp r15, r8
    *(bytes<0>*)<sym> = 0xe3d8b2094a6421ce;

    // 0x18049f0ee: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3661;

    // 0x18049f13a: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x180320d2f = 0x0;
    *(uint8_t*)0x180320d2e = 0x0;
    *(uint8_t*)0x180320d2d = 0x0;
    *(uint8_t*)0x180320d2c = 0x0;
    *(uint8_t*)0x180320d2b = 0x0;
    *(uint8_t*)0x180320d2a = 0x0;
    *(uint8_t*)0x180320d29 = 0x0;
    *(uint64_t*)0x180320d28 = v3786;

    // 0x18049f186: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xbe;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xcc;
    *(uint8_t*)0x7fff001fedc4 = 0xc8;
    *(uint8_t*)0x7fff001fedc3 = 0x7d;
    *(uint8_t*)0x7fff001fedc2 = 0xd5;
    *(uint8_t*)0x7fff001fedc1 = 0x6c;
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x18049f1b7: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3943;

    // 0x18049f200: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x18049f2b9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4248;

    // 0x18049f300: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1131c7c388854eb9;

    // 0x18049f334: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4400;

    // 0x18049f396: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4521;

    // 0x18049f3e1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4610;

    // 0x18049f3fe: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x1d;
    *(uint8_t*)0x7fff001fed86 = 0x10;
    *(uint8_t*)0x7fff001fed85 = 0xb6;
    *(uint8_t*)0x7fff001fed84 = 0x3e;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x6d;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v4536;

    // 0x18049f43b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x24def3507fbea060;

    // 0x18049f441: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4736;

    // 0x18049f47a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4795;

    // 0x18049f48b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8d;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0xb;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0x22;
    *(uint64_t*)0x7fff001fed68 = v4824;

    // 0x18049f574: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5092;

    // 0x18049f5be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc74172658a620a4f;

    // 0x18049f5d4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5199;

    // 0x18049f607: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xee;
    *(uint8_t*)0x7fff001fed76 = 0x71;
    *(uint8_t*)0x7fff001fed75 = 0x6f;
    *(uint8_t*)0x7fff001fed74 = 0x67;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0xd5;
    *(uint8_t*)0x7fff001fed71 = 0x48;
    *(uint64_t*)0x7fff001fed70 = v5270;

    // 0x18049f732: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5612;

    // 0x18049f758: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5651;

    // 0x18049f797: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t270;
    *(uint8_t*)0x7fff001fedfe = t271;
    *(uint8_t*)0x7fff001fedfd = t272;
    *(uint8_t*)0x7fff001fedfc = t273;
    *(uint8_t*)0x7fff001fedfb = t274;
    *(uint8_t*)0x7fff001fedfa = t275;
    *(uint8_t*)0x7fff001fedf9 = t276;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x18049f7d5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x76;
    *(uint8_t*)0x7fff001fee06 = 0xfa;
    *(uint8_t*)0x7fff001fee05 = 0x6d;
    *(uint8_t*)0x7fff001fee04 = 0x72;
    *(uint8_t*)0x7fff001fee03 = 0x3f;
    *(uint8_t*)0x7fff001fee02 = 0xc;
    *(uint8_t*)0x7fff001fee01 = 0xe3;
    *(uint64_t*)0x7fff001fee00 = v5816;

    // 0x18049f865: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = 0x76;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0x72;
    *(uint8_t*)0x7fff001fee43 = 0x3f;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0xe3;
    *(uint64_t*)0x7fff001fee40 = v5824;

    // 0x18049f868: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
    *(uint64_t*)0x7fff001fee78 = v6011;

    // 0x18049f892: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xc6;
    *(uint8_t*)0x7fff001fee16 = 0x28;
    *(uint8_t*)0x7fff001fee15 = 0x85;
    *(uint8_t*)0x7fff001fee14 = 0x45;
    *(uint8_t*)0x7fff001fee13 = 0x42;
    *(uint8_t*)0x7fff001fee12 = 0x46;
    *(uint8_t*)0x7fff001fee11 = 0x51;
    *(uint64_t*)0x7fff001fee10 = v6081;

    // 0x18049f8c2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0x23;
    *(uint8_t*)0x7fff001feddd = 0x8a;
    *(uint8_t*)0x7fff001feddc = 0xec;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0x16;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v6112;

    // 0x18049f8d8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6009;

    // 0x18049f8df: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6177;

    // 0x18049f8f3: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6216;

    // 0x18049f937: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x4e;
    *(uint8_t*)0x7fff001fedf6 = 0x91;
    *(uint8_t*)0x7fff001fedf5 = 0x7;
    *(uint8_t*)0x7fff001fedf4 = 0x11;
    *(uint8_t*)0x7fff001fedf3 = 0x25;
    *(uint8_t*)0x7fff001fedf2 = 0xd1;
    *(uint8_t*)0x7fff001fedf1 = 0x60;
    *(uint64_t*)0x7fff001fedf0 = v6270;

    // 0x18049f9c3: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v6475;

    // 0x18049fa67: mov qword ptr [r15 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6682;

    // 0x18049fa97: mov qword ptr [r15 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t291;
    *(uint8_t*)0x7fff001feee6 = t292;
    *(uint8_t*)0x7fff001feee5 = t293;
    *(uint8_t*)0x7fff001feee4 = t294;
    *(uint8_t*)0x7fff001feee3 = t295;
    *(uint8_t*)0x7fff001feee2 = t296;
    *(uint8_t*)0x7fff001feee1 = t297;
    *(uint64_t*)0x7fff001feee0 = v6734;

    // 0x18049fb28: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
    *(uint64_t*)0x7fff001fef08 = v6936;

    // 0x18049fb41: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
    *(uint64_t*)0x7fff001fef30 = v6969;

    // 0x18049fb4c: mov qword ptr [r15 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6988;

    // 0x18049fba5: mov qword ptr [r15 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7073;

    // 0x18049fbff: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0x19;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0xdc;
    *(uint8_t*)0x7fff001fefdb = 0x95;
    *(uint8_t*)0x7fff001fefda = 0x91;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v7166;

    // 0x18049fc10: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7185;

    // 0x18049fc21: mov qword ptr [r15 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7198;

    // 0x18049fc3c: mov qword ptr [r15 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7221;

    // 0x18039d344: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x18039d349;

    // 0x18039d351: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x18039d356;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t312;
    *(uint8_t*)0x7fff001feff6 = t313;
    *(uint8_t*)0x7fff001feff5 = t314;
    *(uint8_t*)0x7fff001feff4 = t315;
    *(uint8_t*)0x7fff001feff3 = t316;
    *(uint8_t*)0x7fff001feff2 = t317;
    *(uint8_t*)0x7fff001feff1 = t318;
    *(uint64_t*)0x7fff001feff0 = v7502;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t319;
    *(uint8_t*)0x7fff001fefee = t320;
    *(uint8_t*)0x7fff001fefed = t321;
    *(uint8_t*)0x7fff001fefec = t322;
    *(uint8_t*)0x7fff001fefeb = t323;
    *(uint8_t*)0x7fff001fefea = t324;
    *(uint8_t*)0x7fff001fefe9 = t325;
    *(uint64_t*)0x7fff001fefe8 = v7460;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t326;
    *(uint8_t*)0x7fff001fefe6 = t327;
    *(uint8_t*)0x7fff001fefe5 = t328;
    *(uint8_t*)0x7fff001fefe4 = t329;
    *(uint8_t*)0x7fff001fefe3 = t330;
    *(uint8_t*)0x7fff001fefe2 = t331;
    *(uint8_t*)0x7fff001fefe1 = t332;
    *(uint64_t*)0x7fff001fefe0 = v7494;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7488;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t333;
```
