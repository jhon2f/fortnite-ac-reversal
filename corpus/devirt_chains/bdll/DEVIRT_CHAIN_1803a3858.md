# Devirtualized pseudocode — chain bdll_1803a3858

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a3858` |
| seed | `0x6443a1f1d84f4ca3` |
| insns_emulated | `852` |
| expected_insns | `760` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 750 |
| raw mem_writes | 1119 |
| stmts after lifting | 1869 |
| constant-only writes before fold | 1155 |
| constant-only writes after fold  | 1155 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 526 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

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
    t1 = (v3094 + v3086)
    t2 = (v3076 + v2048)
    t3 = (v3165 + v2049)
    t4 = (v3086 + v2247)
    t5 = (v3319 + v3175)
    t6 = concat(extract<63:8>(v3749), 0x0)
    t7 = (v4346 ^ v4342)
    t8 = (v4348 * v4342)
    t9 = (v4359 >> 0x3c)
   t10 = (v4368 >> 0x20)
   t11 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
   t12 = (v4377 ^ v4355)
   t13 = (v4392 * v4342)
   t14 = (v4405 ^ v4403)
   t15 = (v4409 * v4403)
   t16 = (v4420 >> 0x3c)
   t17 = (v4429 >> 0x20)
   t18 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t19 = (v4438 ^ v4416)
   t20 = (v4445 * v4403)
   t21 = (v4452 ^ v4399)
   t22 = (v4463 ^ v4456)
   t23 = (v4474 ^ v4472)
   t24 = (v4476 * v4472)
   t25 = (v4487 >> 0x3c)
   t26 = (v4496 >> 0x20)
   t27 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
   t28 = (v4505 ^ v4483)
   t29 = (v4512 * v4472)
   t30 = (v4519 ^ v4399)
   t31 = (v4532 ^ v4530)
   t32 = (v4536 * v4530)
   t33 = (v4547 >> 0x3c)
   t34 = (v4556 >> 0x20)
   t35 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t36 = (v4572 ^ v4523)
   t37 = (v4574 | v4465)
   t38 = (v4565 ^ v4543)
   t39 = (v4588 * v4530)
   t40 = (v4595 ^ v4399)
   t41 = (v4606 ^ v4599)
   t42 = (v4608 | v4581)
   t43 = concat(0x0, ((v4667 == 1) ? 0x1 : 0x0))
   t44 = (v4675 ^ v4673)
   t45 = (v4677 * v4673)
   t46 = (v4688 >> 0x3c)
   t47 = (v4697 >> 0x20)
   t48 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t49 = (v4706 ^ v4684)
   t50 = (v4733 * v4673)
   t51 = (v4740 ^ v4399)
   t52 = (v4809 + v4761)
   t53 = (v5302 - v5300)
   t54 = (v5376 - v5359)
   t55 = (v5378 + v5386)
   t56 = (v5434 - v5417)
   t57 = (v5436 + v5444)
   t58 = (v4744 - v4292)
   t59 = (v5548 + v5540)
   t60 = (v5560 + v5300)
   t61 = (v5572 - v5574)
   t62 = (v5300 - v5612)
   t63 = (v5693 - v5564)
   t64 = (v5744 - v5628)
   t65 = (v5610 - v5564)
   t66 = (v5980 - v5982)
   t67 = (v5982 + v5972)
   t68 = (v6090 - v6213)
   t69 = (v6211 - v6213)
   t70 = (v6213 + v6108)
   t71 = (v5952 - v6389)
   t72 = (v6385 - v6389)
   t73 = (v6389 + v5972)
   t74 = (v6771 * v6769)
   t75 = (v6777 >> 0x20)
   t76 = (v6786 >> 0x3c)
   t77 = (v6779 >> (zext<64>(extract<7:0>(v6788)) & 0x3f))
   t78 = (v6795 ^ v6773)
   t79 = (v6802 * v6769)
   t80 = (v6809 ^ v6767)
   t81 = (v6820 * v6813)
   t82 = (v6826 ^ v6822)
   t83 = (v6813 * v6843)
   t84 = (v6849 ^ v6845)
   t85 = extract<63:0>(bvudiv(0x0, zext<?>(v6657)))
   t86 = extract<63:0>(bvurem(0x0, zext<?>(v6657)))
   t87 = extract<63:56>(v2059)
   t88 = extract<55:48>(v2059)
   t89 = extract<47:40>(v2059)
   t90 = extract<39:32>(v2059)
   t91 = extract<31:24>(v2059)
   t92 = extract<23:16>(v2059)
   t93 = extract<15:8>(v2059)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2049)
  t116 = extract<55:48>(v2049)
  t117 = extract<47:40>(v2049)
  t118 = extract<39:32>(v2049)
  t119 = extract<31:24>(v2049)
  t120 = extract<23:16>(v2049)
  t121 = extract<15:8>(v2049)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2247)
  t144 = extract<55:48>(v2247)
  t145 = extract<47:40>(v2247)
  t146 = extract<39:32>(v2247)
  t147 = extract<31:24>(v2247)
  t148 = extract<23:16>(v2247)
  t149 = extract<15:8>(v2247)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v3096)
  t172 = extract<55:48>(v3096)
  t173 = extract<47:40>(v3096)
  t174 = extract<39:32>(v3096)
  t175 = extract<31:24>(v3096)
  t176 = extract<23:16>(v3096)
  t177 = extract<15:8>(v3096)
  t178 = extract<63:56>(v3115)
  t179 = extract<55:48>(v3115)
  t180 = extract<47:40>(v3115)
  t181 = extract<39:32>(v3115)
  t182 = extract<31:24>(v3115)
  t183 = extract<23:16>(v3115)
  t184 = extract<15:8>(v3115)
  t185 = extract<63:56>(v3188)
  t186 = extract<55:48>(v3188)
  t187 = extract<47:40>(v3188)
  t188 = extract<39:32>(v3188)
  t189 = extract<31:24>(v3188)
  t190 = extract<23:16>(v3188)
  t191 = extract<15:8>(v3188)
  t192 = extract<63:56>(v3207)
  t193 = extract<55:48>(v3207)
  t194 = extract<47:40>(v3207)
  t195 = extract<39:32>(v3207)
  t196 = extract<31:24>(v3207)
  t197 = extract<23:16>(v3207)
  t198 = extract<15:8>(v3207)
  t199 = extract<63:56>(v3239)
  t200 = extract<55:48>(v3239)
  t201 = extract<47:40>(v3239)
  t202 = extract<39:32>(v3239)
  t203 = extract<31:24>(v3239)
  t204 = extract<23:16>(v3239)
  t205 = extract<15:8>(v3239)
  t206 = extract<63:56>(v3252)
  t207 = extract<55:48>(v3252)
  t208 = extract<47:40>(v3252)
  t209 = extract<39:32>(v3252)
  t210 = extract<31:24>(v3252)
  t211 = extract<23:16>(v3252)
  t212 = extract<15:8>(v3252)
  t213 = extract<63:56>(v3265)
  t214 = extract<55:48>(v3265)
  t215 = extract<47:40>(v3265)
  t216 = extract<39:32>(v3265)
  t217 = extract<31:24>(v3265)
  t218 = extract<23:16>(v3265)
  t219 = extract<15:8>(v3265)
  t220 = extract<63:56>(v3278)
  t221 = extract<55:48>(v3278)
  t222 = extract<47:40>(v3278)
  t223 = extract<39:32>(v3278)
  t224 = extract<31:24>(v3278)
  t225 = extract<23:16>(v3278)
  t226 = extract<15:8>(v3278)
  t227 = extract<63:56>(v3304)
  t228 = extract<55:48>(v3304)
  t229 = extract<47:40>(v3304)
  t230 = extract<39:32>(v3304)
  t231 = extract<31:24>(v3304)
  t232 = extract<23:16>(v3304)
  t233 = extract<15:8>(v3304)
  t234 = extract<63:56>(v3749)
  t235 = extract<55:48>(v3749)
  t236 = extract<47:40>(v3749)
  t237 = extract<39:32>(v3749)
  t238 = extract<31:24>(v3749)
  t239 = extract<23:16>(v3749)
  t240 = extract<15:8>(v3749)
  t241 = extract<63:56>(v5359)
  t242 = extract<55:48>(v5359)
  t243 = extract<47:40>(v5359)
  t244 = extract<39:32>(v5359)
  t245 = extract<31:24>(v5359)
  t246 = extract<23:16>(v5359)
  t247 = extract<15:8>(v5359)
  t248 = extract<63:56>(v5388)
  t249 = extract<55:48>(v5388)
  t250 = extract<47:40>(v5388)
  t251 = extract<39:32>(v5388)
  t252 = extract<31:24>(v5388)
  t253 = extract<23:16>(v5388)
  t254 = extract<15:8>(v5388)
  t255 = extract<63:56>(v5446)
  t256 = extract<55:48>(v5446)
  t257 = extract<47:40>(v5446)
  t258 = extract<39:32>(v5446)
  t259 = extract<31:24>(v5446)
  t260 = extract<23:16>(v5446)
  t261 = extract<15:8>(v5446)
  t262 = extract<63:56>(v5576)
  t263 = extract<55:48>(v5576)
  t264 = extract<47:40>(v5576)
  t265 = extract<39:32>(v5576)
  t266 = extract<31:24>(v5576)
  t267 = extract<23:16>(v5576)
  t268 = extract<15:8>(v5576)
  t269 = extract<63:56>(v5895)
  t270 = extract<55:48>(v5895)
  t271 = extract<47:40>(v5895)
  t272 = extract<39:32>(v5895)
  t273 = extract<31:24>(v5895)
  t274 = extract<23:16>(v5895)
  t275 = extract<15:8>(v5895)
  t276 = extract<63:56>(v6050)
  t277 = extract<55:48>(v6050)
  t278 = extract<47:40>(v6050)
  t279 = extract<39:32>(v6050)
  t280 = extract<31:24>(v6050)
  t281 = extract<23:16>(v6050)
  t282 = extract<15:8>(v6050)
  t283 = extract<63:56>(v6267)
  t284 = extract<55:48>(v6267)
  t285 = extract<47:40>(v6267)
  t286 = extract<39:32>(v6267)
  t287 = extract<31:24>(v6267)
  t288 = extract<23:16>(v6267)
  t289 = extract<15:8>(v6267)
  t290 = extract<63:56>(v6441)
  t291 = extract<55:48>(v6441)
  t292 = extract<47:40>(v6441)
  t293 = extract<39:32>(v6441)
  t294 = extract<31:24>(v6441)
  t295 = extract<23:16>(v6441)
  t296 = extract<15:8>(v6441)
  t297 = extract<63:56>(v6693)
  t298 = extract<55:48>(v6693)
  t299 = extract<47:40>(v6693)
  t300 = extract<39:32>(v6693)
  t301 = extract<31:24>(v6693)
  t302 = extract<23:16>(v6693)
  t303 = extract<15:8>(v6693)
  t304 = extract<63:56>(v6651)
  t305 = extract<55:48>(v6651)
  t306 = extract<47:40>(v6651)
  t307 = extract<39:32>(v6651)
  t308 = extract<31:24>(v6651)
  t309 = extract<23:16>(v6651)
  t310 = extract<15:8>(v6651)
  t311 = extract<63:56>(v6685)
  t312 = extract<55:48>(v6685)
  t313 = extract<47:40>(v6685)
  t314 = extract<39:32>(v6685)
  t315 = extract<31:24>(v6685)
  t316 = extract<23:16>(v6685)
  t317 = extract<15:8>(v6685)
  t318 = (v6679 & v6828)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18100d662: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181645005: mov rbp, rsp
    rbp = v2770;

    // 0x18164500f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x181645049: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181645090: add rcx, rdx
    rcx = v2796;

    // 0x1816450bd: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1816450dc: sub rsi, rdx
    rsi = v2979;

    // 0x1816450f0: mov r11, rax
    r11 = v2955;

    // 0x1816450fa: add rcx, rdx
    rcx = v3022;

    // 0x1816450fd: add rcx, rdi
    rcx = v3030;

    // 0x181645117: mov rdi, r9
    rdi = v3066;

    // 0x18164512a: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x181645132: add rsi, rdx
    rsi = t1;

    // 0x181645139: add rdi, qword ptr [r12 + 0x78]
    rdi = t2;

    // 0x18164516f: add r9, qword ptr [r12 + 0x80]
    r9 = t3;

    // 0x18164517e: add rdx, qword ptr [r12 + 0xf0]
    rdx = t4;

    // 0x18164518d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x181645198: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1816451a4: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1816451ad: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816451b9: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816451d4: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1816451e0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1816451e8: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x181645215: mov r9, r8
    r9 = v2836;

    // 0x18164522f: mov rsi, rdx
    rsi = v3376;

    // 0x181645246: sub rdi, rsi
    rdi = v3399;

    // 0x181645256: sub rdx, rsi
    rdx = v3376;

    // 0x18164525c: add rcx, rsi
    rcx = v3433;

    // 0x181645263: sub rdx, r8
    rdx = v3425;

    // 0x181645266: add rcx, r8
    rcx = v3441;

    // 0x18164526d: add rcx, rdx
    rcx = v3461;

    // 0x181645287: mov rsi, rax
    rsi = v3483;

    // 0x18164528a: xor rsi, rdx
    rsi = v3485;

    // 0x181645291: mov rcx, rsi
    rcx = v3496;

    // 0x181645298: mov rdi, rsi
    rdi = v3496;

    // 0x1816452b3: mov r8, rax
    r8 = v3483;

    // 0x1816452b6: xor r8, rsi
    r8 = v3536;

    // 0x1816452bd: mov rcx, r8
    rcx = v3547;

    // 0x1816452c4: mov rdx, r8
    rdx = v3547;

    // 0x1816452e2: mov r10, rax
    r10 = v3483;

    // 0x1816452e5: xor r10, rsi
    r10 = v3594;

    // 0x1816452ec: mov rcx, r10
    rcx = v3605;

    // 0x1816452f3: mov r8, r10
    r8 = v3605;

    // 0x18164531e: mov r9, rax
    r9 = v3483;

    // 0x181645325: xor r9, rdi
    r9 = v3662;

    // 0x18164532c: mov rcx, r9
    rcx = v3684;

    // 0x181645333: mov r10, r9
    r10 = v3684;

    // 0x181645361: add rbx, qword ptr [rbp - 0x18]
    rbx = t5;

    // 0x18164537f: xor rax, r8
    rax = v3784;

    // 0x181645386: mov rcx, rax
    rcx = v3793;

    // 0x18164538d: mov r10, rax
    r10 = v3793;

    // 0x1816453b8: mov rax, rcx
    rax = v3854;

    // 0x1816453cc: mov rdx, r14
    rdx = v3317;

    // 0x1816453cf: xor rdx, r8
    rdx = v3874;

    // 0x1816453d6: mov rcx, rdx
    rcx = v3885;

    // 0x1816453dd: mov rdi, rdx
    rdi = v3885;

    // 0x1816453f4: mov r10, r14
    r10 = v3317;

    // 0x1816453f7: xor r10, r9
    r10 = v3921;

    // 0x1816453fe: mov rcx, r10
    rcx = v3932;

    // 0x181645405: mov rdx, r10
    rdx = v3932;

    // 0x181645427: mov r9, r14
    r9 = v3317;

    // 0x18164542a: xor r9, r8
    r9 = v3983;

    // 0x181645431: mov rcx, r9
    rcx = v3994;

    // 0x181645438: mov r10, r9
    r10 = v3994;

    // 0x181645472: mov r15, qword ptr [rbp - 0x70]
    r15 = v2792;

    // 0x18164548a: sub r8, r11
    r8 = v4107;

    // 0x181645494: sete bl
    rbx = t6;

    // 0x1816454a1: mov r9, r14
    r9 = v3317;

    // 0x1816454a4: xor r9, rdi
    r9 = v4130;

    // 0x1816454ab: mov rcx, r9
    rcx = v4141;

    // 0x1816454b2: mov r10, r9
    r10 = v4141;

    // 0x1816454eb: mov rsi, rcx
    rsi = v4221;

    // 0x1816454fc: mov rdi, r14
    rdi = v3317;

    // 0x1816454ff: xor rdi, rax
    rdi = v4241;

    // 0x181645506: mov rcx, rdi
    rcx = v4252;

    // 0x18164550d: mov r9, rdi
    r9 = v4252;

    // 0x181645528: add r8, r11
    r8 = v4081;

    // 0x18164552b: mov rax, r9
    rax = v4292;

    // 0x18164552e: sub rax, r8
    rax = v4318;

    // 0x18164554c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3265;

    // 0x181645550: mov rsi, rdi
    rsi = v4344;

    // 0x181645553: xor rsi, rdx
    rsi = t7;

    // 0x181645556: imul rsi, rdx
    rsi = t8;

    // 0x18164555a: mov rcx, rsi
    rcx = v4355;

    // 0x18164555d: shr rcx, 0x3c
    rcx = t9;

    // 0x181645561: mov rax, rsi
    rax = v4355;

    // 0x181645564: shr rax, 0x20
    rax = t10;

    // 0x181645568: shr rax, cl
    rax = t11;

    // 0x18164556b: add r9, r8
    r9 = v4310;

    // 0x18164556e: xor rax, rsi
    rax = t12;

    // 0x181645571: imul rax, rdx
    rax = t13;

    // 0x18164557f: mov rsi, rdi
    rsi = v4344;

    // 0x181645582: mov r10, rdi
    r10 = v4344;

    // 0x181645585: xor rsi, rdx
    rsi = t14;

    // 0x181645588: imul rsi, rdx
    rsi = t15;

    // 0x18164558c: mov rcx, rsi
    rcx = v4416;

    // 0x18164558f: shr rcx, 0x3c
    rcx = t16;

    // 0x181645593: mov rdi, rsi
    rdi = v4416;

    // 0x181645596: shr rdi, 0x20
    rdi = t17;

    // 0x18164559a: shr rdi, cl
    rdi = t18;

    // 0x18164559d: xor rdi, rsi
    rdi = t19;

    // 0x1816455a0: imul rdi, rdx
    rdi = t20;

    // 0x1816455a4: xor rdi, rax
    rdi = t21;

    // 0x1816455b1: xor rdx, rdi
    rdx = t22;

    // 0x1816455be: mov r8, r10
    r8 = v4407;

    // 0x1816455c1: xor r8, rdi
    r8 = t23;

    // 0x1816455c4: imul r8, rdi
    r8 = t24;

    // 0x1816455c8: mov rcx, r8
    rcx = v4483;

    // 0x1816455cb: shr rcx, 0x3c
    rcx = t25;

    // 0x1816455cf: mov rsi, r8
    rsi = v4483;

    // 0x1816455d2: shr rsi, 0x20
    rsi = t26;

    // 0x1816455d6: shr rsi, cl
    rsi = t27;

    // 0x1816455d9: xor rsi, r8
    rsi = t28;

    // 0x1816455dc: imul rsi, rdi
    rsi = t29;

    // 0x1816455e0: xor rsi, rax
    rsi = t30;

    // 0x1816455ed: mov r8, r10
    r8 = v4407;

    // 0x1816455f0: mov r11, r10
    r11 = v4407;

    // 0x1816455f3: xor r8, rdi
    r8 = t31;

    // 0x1816455f6: imul r8, rdi
    r8 = t32;

    // 0x1816455fa: mov rcx, r8
    rcx = v4543;

    // 0x1816455fd: shr rcx, 0x3c
    rcx = t33;

    // 0x181645601: mov r10, r8
    r10 = v4543;

    // 0x181645604: shr r10, 0x20
    r10 = t34;

    // 0x181645608: shr r10, cl
    r10 = t35;

    // 0x181645615: xor rcx, rsi
    rcx = t36;

    // 0x181645618: or rcx, rdx
    rcx = t37;

    // 0x18164561b: xor r10, r8
    r10 = t38;

    // 0x18164561e: imul r10, rdi
    r10 = t39;

    // 0x181645622: xor r10, rax
    r10 = t40;

    // 0x18164562f: xor rdx, r10
    rdx = t41;

    // 0x181645632: mov r8, qword ptr [rbp - 0x38]
    r8 = v2886;

    // 0x181645639: mov r10, r15
    r10 = v4085;

    // 0x181645649: sub rdi, r9
    rdi = v4628;

    // 0x18164565c: or rdx, rcx
    rdx = t42;

    // 0x18164565f: sete sil
    rsi = t43;

    // 0x181645663: mov rbx, rsi
    rbx = v4669;

    // 0x181645670: mov rsi, r11
    rsi = v4534;

    // 0x181645673: xor rsi, rdx
    rsi = t44;

    // 0x181645676: imul rsi, rdx
    rsi = t45;

    // 0x18164567a: mov rcx, rsi
    rcx = v4684;

    // 0x18164567d: shr rcx, 0x3c
    rcx = t46;

    // 0x181645681: mov r15, rsi
    r15 = v4684;

    // 0x181645684: shr r15, 0x20
    r15 = t47;

    // 0x181645688: shr r15, cl
    r15 = t48;

    // 0x18164568e: mov r11, rbx
    r11 = v4713;

    // 0x181645698: xor r15, rsi
    r15 = t49;

    // 0x18164569b: imul r15, rdx
    r15 = t50;

    // 0x18164569f: xor r15, rax
    r15 = t51;

    // 0x1816456a2: mov rdx, r15
    rdx = v4744;

    // 0x1816456a5: sub rdx, r9
    rdx = v4751;

    // 0x1816456a8: sub rdx, rdi
    rdx = v4753;

    // 0x1816456b5: mov rbx, r14
    rbx = v3317;

    // 0x1816456b8: xor rbx, rsi
    rbx = v4769;

    // 0x1816456bf: mov rcx, rbx
    rcx = v4780;

    // 0x1816456c6: mov rax, rbx
    rax = v4780;

    // 0x1816456da: add r8, rdx
    r8 = t52;

    // 0x1816456ee: mov rsi, r14
    rsi = v3317;

    // 0x1816456f1: xor rsi, rdx
    rsi = v4830;

    // 0x1816456f8: mov rcx, rsi
    rcx = v4841;

    // 0x181645703: mov r12, rsi
    r12 = v4841;

    // 0x18164572e: mov rsi, r14
    rsi = v3317;

    // 0x181645731: xor rsi, rdx
    rsi = v4908;

    // 0x181645738: mov rcx, rsi
    rcx = v4919;

    // 0x18164573f: mov r12, rsi
    r12 = v4919;

    // 0x181645767: mov r10, qword ptr [rbp - 8]
    r10 = v2955;

    // 0x181645772: add rdx, r9
    rdx = v4384;

    // 0x18164577f: sub rsi, rdx
    rsi = v5000;

    // 0x1816457a1: mov r11, r14
    r11 = v3317;

    // 0x1816457a4: xor r11, r12
    r11 = v5036;

    // 0x1816457ab: mov rcx, r11
    rcx = v5047;

    // 0x1816457b2: mov r13, r11
    r13 = v5047;

    // 0x1816457e7: xor r14, r11
    r14 = v5120;

    // 0x1816457ee: mov rcx, r14
    rcx = v5129;

    // 0x1816457f5: mov r13, r14
    r13 = v5129;

    // 0x181645816: sub r13, r9
    r13 = v5189;

    // 0x181645819: sub r13, rdi
    r13 = v5196;

    // 0x18164581c: sub r13, r8
    r13 = v5204;

    // 0x18164581f: sub r13, rsi
    r13 = v5212;

    // 0x18164582f: add rdx, qword ptr [rbp - 0xb0]
    rdx = v3226;

    // 0x181645836: add rdx, rsi
    rdx = v5238;

    // 0x18164584a: add rcx, rax
    rcx = v5256;

    // 0x181645851: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4197;

    // 0x18164585c: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x181645862: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3304;

    // 0x181645866: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3265;

    // 0x18164586a: sub rsi, rdx
    rsi = t53;

    // 0x18164587d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4638;

    // 0x18164588c: mov rax, qword ptr [rbp - 0x80]
    rax = v3096;

    // 0x181645890: imul rax, rcx
    rax = v5357;

    // 0x181645898: mov rdi, rcx
    rdi = v5355;

    // 0x18164589b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3115;

    // 0x18164589f: sub rcx, rax
    rcx = t54;

    // 0x1816458ac: add rcx, rax
    rcx = t55;

    // 0x1816458b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3175;

    // 0x1816458b7: add rcx, qword ptr [rbp - 0x48]
    rcx = v5407;

    // 0x1816458bb: imul rcx, rdi
    rcx = v5409;

    // 0x1816458c3: mov r14, rdi
    r14 = v5374;

    // 0x1816458c6: mov r12, qword ptr [rbp - 0x88]
    r12 = v3188;

    // 0x1816458cd: sub r12, rcx
    r12 = t56;

    // 0x1816458da: add r12, rcx
    r12 = t57;

    // 0x181645900: add rcx, rdi
    rcx = v5471;

    // 0x181645903: mov rax, qword ptr [rbp - 0x50]
    rax = v4089;

    // 0x18164590f: sub rdi, rcx
    rdi = v5467;

    // 0x18164591c: add r9, rdi
    r9 = v5506;

    // 0x18164591f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4221;

    // 0x18164592b: or r10, rax
    r10 = v5481;

    // 0x18164592e: sub r15, qword ptr [rbp - 0xa0]
    r15 = t58;

    // 0x18164593f: add r8, r15
    r8 = t59;

    // 0x181645942: mov rbx, rsi
    rbx = v5304;

    // 0x181645945: imul rbx, r14
    rbx = v5558;

    // 0x181645949: add rbx, rdx
    rbx = t60;

    // 0x18164594c: mov rax, qword ptr [rbp - 0x98]
    rax = v3239;

    // 0x181645953: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3291;

    // 0x18164595a: sub rax, rcx
    rax = t61;

    // 0x18164596c: mov r11, rcx
    r11 = v5574;

    // 0x18164596f: add rcx, r10
    rcx = v5574;

    // 0x181645972: sub rdx, rcx
    rdx = t62;

    // 0x181645975: mov r10, rcx
    r10 = v5612;

    // 0x181645983: mov rsi, rdx
    rsi = v5641;

    // 0x18164598a: sub rdi, r9
    rdi = v5498;

    // 0x181645997: add rcx, rdi
    rcx = v5666;

    // 0x18164599e: mov rdx, rcx
    rdx = v5676;

    // 0x1816459a5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3252;

    // 0x1816459a9: sub rcx, rbx
    rcx = t63;

    // 0x1816459ac: mov r13, qword ptr [rbp - 0x20]
    r13 = v5388;

    // 0x1816459b0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4713;

    // 0x1816459c3: or r14, r15
    r14 = v5432;

    // 0x1816459ca: mov rax, qword ptr [rbp - 0x68]
    rax = v3278;

    // 0x1816459ce: sub rax, r10
    rax = t64;

    // 0x1816459d1: sub rax, rsi
    rax = v5746;

    // 0x1816459d4: mov rsi, rax
    rsi = v5754;

    // 0x1816459d7: mov r10, rax
    r10 = v5754;

    // 0x1816459ea: sub rdi, rdx
    rdi = v5658;

    // 0x1816459f7: add rax, rdi
    rax = v5804;

    // 0x181645a02: mov rax, rcx
    rax = v5695;

    // 0x181645a09: sub r11, rbx
    r11 = t65;

    // 0x181645a0c: sub r11, r15
    r11 = v5835;

    // 0x181645a0f: sub rax, r15
    rax = v5829;

    // 0x181645a12: add r15, rbx
    r15 = v5564;

    // 0x181645a15: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5010;

    // 0x181645a20: sub rax, r11
    rax = v5851;

    // 0x181645a23: add r15, r11
    r15 = v5859;

    // 0x181645a26: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5160;

    // 0x181645a31: add r15, rax
    r15 = v5881;

    // 0x181645a34: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x181645a38: mov rax, qword ptr [rbp - 8]
    rax = v5268;

    // 0x181645a4f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2792;

    // 0x181645a56: mov rax, qword ptr [rbp - 0xe8]
    rax = v3048;

    // 0x181645a77: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2957;

    // 0x181645a84: mov r11, rsi
    r11 = v5952;

    // 0x181645a87: mov rax, qword ptr [rbp - 0x80]
    rax = v5359;

    // 0x181645a8b: sub r11, rax
    r11 = t66;

    // 0x181645a8e: sub r11, r13
    r11 = v5984;

    // 0x181645a91: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5388;

    // 0x181645a95: sub rcx, r13
    rcx = v6000;

    // 0x181645a98: add rax, r15
    rax = t67;

    // 0x181645a9b: add rax, r13
    rax = v6010;

    // 0x181645aa2: sub rcx, r11
    rcx = v6002;

    // 0x181645aa5: add rax, r11
    rax = v6018;

    // 0x181645aac: add rax, rcx
    rax = v6038;

    // 0x181645ac1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3136;

    // 0x181645ae8: mov r13, rax
    r13 = v6090;

    // 0x181645aeb: mov r9, qword ptr [rbp - 0x18]
    r9 = v5417;

    // 0x181645af2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5711;

    // 0x181645af6: sub r13, rcx
    r13 = v6120;

    // 0x181645af9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5446;

    // 0x181645b00: sub rdx, rcx
    rdx = v6138;

    // 0x181645b06: add r9, rcx
    r9 = v6128;

    // 0x181645b0d: sub rdx, r13
    rdx = v6140;

    // 0x181645b10: add r9, r13
    r9 = v6164;

    // 0x181645b17: add r9, rdx
    r9 = v6184;

    // 0x181645b22: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5726;

    // 0x181645b26: mov rdx, rbx
    rdx = v6207;

    // 0x181645b29: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3749;

    // 0x181645b30: imul rdx, r9
    rdx = v6211;

    // 0x181645b34: sub rax, rdx
    rax = t68;

    // 0x181645b37: sub r9, rdx
    r9 = t69;

    // 0x181645b3a: add rdx, r11
    rdx = t70;

    // 0x181645b41: sub r9, rax
    r9 = v6225;

    // 0x181645b44: add rdx, rax
    rdx = v6233;

    // 0x181645b4b: mov r11, r8
    r11 = v5889;

    // 0x181645b4e: add rdx, r9
    rdx = v6253;

    // 0x181645b59: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5641;

    // 0x181645b5d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5595;

    // 0x181645b61: add rcx, rdx
    rcx = v6286;

    // 0x181645b64: mov rax, qword ptr [rbp - 0x98]
    rax = v5576;

    // 0x181645b6b: sub rax, rcx
    rax = v6298;

    // 0x181645b6e: add rdx, qword ptr [rbp - 0x90]
    rdx = v5612;

    // 0x181645b75: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5766;

    // 0x181645b79: sub rax, rcx
    rax = v6300;

    // 0x181645b7c: sub r10, rcx
    r10 = v5764;

    // 0x181645b7f: add rdx, rcx
    rdx = v6308;

    // 0x181645b86: sub r10, rax
    r10 = v6326;

    // 0x181645b89: add rdx, rax
    rdx = v6334;

    // 0x181645b90: add rdx, r10
    rdx = v6354;

    // 0x181645b9b: mov rax, qword ptr [rbp - 0x108]
    rax = v3207;

    // 0x181645ba2: mov r8, rbx
    r8 = v6207;

    // 0x181645ba5: imul r8, rax
    r8 = v6385;

    // 0x181645ba9: sub rsi, r8
    rsi = t71;

    // 0x181645bac: sub rax, r8
    rax = t72;

    // 0x181645baf: add r8, r15
    r8 = t73;

    // 0x181645bb6: sub rax, rsi
    rax = v6401;

    // 0x181645bb9: add r8, rsi
    r8 = v6409;

    // 0x181645bc0: add r8, rax
    r8 = v6429;

    // 0x181645bcb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4292;

    // 0x181645be6: add rax, qword ptr [rbp - 0x68]
    rax = v6472;

    // 0x181645c04: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5814;

    // 0x181645c08: sub rdi, rsi
    rdi = v5796;

    // 0x181645c15: add rcx, rdi
    rcx = v6515;

    // 0x181645c1c: sub rdi, rcx
    rdi = v6507;

    // 0x181645c29: add rdx, rdi
    rdx = v6537;

    // 0x181645c30: add rax, qword ptr [rbp - 0x100]
    rax = v2836;

    // 0x181645c37: add rax, qword ptr [rbp - 0x10]
    rax = v6551;

    // 0x181645c3b: add rax, qword ptr [rbp - 0x58]
    rax = v6559;

    // 0x181645c3f: add rax, qword ptr [rbp - 0x50]
    rax = v6567;

    // 0x181645c43: add rax, rsi
    rax = v6575;

    // 0x181645c46: add rax, rcx
    rax = v6583;

    // 0x181645c49: add rax, rdx
    rax = v6591;

    // 0x181645c64: pop rbp
    rbp = v2057;

    // 0x1803e9a9c: mov rsp, r12
    rsp = v5903;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5895;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6050;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6188;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6267;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6366;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6441;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6667;

    // 0x18014a178: mov rax, rcx
    rax = v6665;

    // 0x18014a185: mov rsi, rcx
    rsi = v6665;

    // 0x18014a188: imul rsi, r11
    rsi = t74;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6773;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t75;

    // 0x18014a193: mov rcx, rsi
    rcx = v6773;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t76;

    // 0x18014a19a: shr rdx, cl
    rdx = t77;

    // 0x18014a19d: xor rdx, rsi
    rdx = t78;

    // 0x18014a1a0: imul rdx, r11
    rdx = t79;

    // 0x18014a1a4: xor rdx, rax
    rdx = t80;

    // 0x18014a1b1: imul rax, rdx
    rax = t81;

    // 0x18014a1bf: xor rcx, rax
    rcx = t82;

    // 0x18014a1d1: imul rdx, rax
    rdx = t83;

    // 0x18014a1df: xor rsi, rdx
    rsi = t84;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6828;

    // 0x18014a1ea: mov rax, r11
    rax = v6858;

    // 0x18014a1f0: div r8
    rax = t85;
    rdx = t86;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee7f = t94;
    *(uint8_t*)0x7fff001fee7e = t95;
    *(uint8_t*)0x7fff001fee7d = t96;
    *(uint8_t*)0x7fff001fee7c = t97;
    *(uint8_t*)0x7fff001fee7b = t98;
    *(uint8_t*)0x7fff001fee7a = t99;
    *(uint8_t*)0x7fff001fee79 = t100;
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
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001feebf = t108;
    *(uint8_t*)0x7fff001feebe = t109;
    *(uint8_t*)0x7fff001feebd = t110;
    *(uint8_t*)0x7fff001feebc = t111;
    *(uint8_t*)0x7fff001feebb = t112;
    *(uint8_t*)0x7fff001feeba = t113;
    *(uint8_t*)0x7fff001feeb9 = t114;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t115;
    *(uint8_t*)0x7fff001feec6 = t116;
    *(uint8_t*)0x7fff001feec5 = t117;
    *(uint8_t*)0x7fff001feec4 = t118;
    *(uint8_t*)0x7fff001feec3 = t119;
    *(uint8_t*)0x7fff001feec2 = t120;
    *(uint8_t*)0x7fff001feec1 = t121;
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
    *(uint8_t*)0x7fff001feee7 = t122;
    *(uint8_t*)0x7fff001feee6 = t123;
    *(uint8_t*)0x7fff001feee5 = t124;
    *(uint8_t*)0x7fff001feee4 = t125;
    *(uint8_t*)0x7fff001feee3 = t126;
    *(uint8_t*)0x7fff001feee2 = t127;
    *(uint8_t*)0x7fff001feee1 = t128;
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
    *(uint8_t*)0x7fff001feeff = t129;
    *(uint8_t*)0x7fff001feefe = t130;
    *(uint8_t*)0x7fff001feefd = t131;
    *(uint8_t*)0x7fff001feefc = t132;
    *(uint8_t*)0x7fff001feefb = t133;
    *(uint8_t*)0x7fff001feefa = t134;
    *(uint8_t*)0x7fff001feef9 = t135;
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
    *(uint8_t*)0x7fff001fef0f = t136;
    *(uint8_t*)0x7fff001fef0e = t137;
    *(uint8_t*)0x7fff001fef0d = t138;
    *(uint8_t*)0x7fff001fef0c = t139;
    *(uint8_t*)0x7fff001fef0b = t140;
    *(uint8_t*)0x7fff001fef0a = t141;
    *(uint8_t*)0x7fff001fef09 = t142;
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
    *(uint8_t*)0x7fff001fef37 = t143;
    *(uint8_t*)0x7fff001fef36 = t144;
    *(uint8_t*)0x7fff001fef35 = t145;
    *(uint8_t*)0x7fff001fef34 = t146;
    *(uint8_t*)0x7fff001fef33 = t147;
    *(uint8_t*)0x7fff001fef32 = t148;
    *(uint8_t*)0x7fff001fef31 = t149;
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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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
    *(uint8_t*)0x7fff001fef7f = t157;
    *(uint8_t*)0x7fff001fef7e = t158;
    *(uint8_t*)0x7fff001fef7d = t159;
    *(uint8_t*)0x7fff001fef7c = t160;
    *(uint8_t*)0x7fff001fef7b = t161;
    *(uint8_t*)0x7fff001fef7a = t162;
    *(uint8_t*)0x7fff001fef79 = t163;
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
    *(uint8_t*)0x7fff001fefbf = t164;
    *(uint8_t*)0x7fff001fefbe = t165;
    *(uint8_t*)0x7fff001fefbd = t166;
    *(uint8_t*)0x7fff001fefbc = t167;
    *(uint8_t*)0x7fff001fefbb = t168;
    *(uint8_t*)0x7fff001fefba = t169;
    *(uint8_t*)0x7fff001fefb9 = t170;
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

    // 0x1803a386f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18100d673: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18100d684: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181645004: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18164502e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9c935527a7ff6efb;

    // 0x181645042: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c935527a7ff6efc;

    // 0x18164507c: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x6248fc30120bc14c;

    // 0x1816450a7: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2886;

    // 0x1816450b7: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x29ba7213fd096d2a;

    // 0x1816450c5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2957;

    // 0x1816450f3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2955;

    // 0x18164510d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x53;
    *(uint8_t*)0x7fff001fed4e = 0x8d;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0xa5;
    *(uint8_t*)0x7fff001fed4b = 0x44;
    *(uint8_t*)0x7fff001fed4a = 0xe9;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x181645135: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t171;
    *(uint8_t*)0x7fff001fedb6 = t172;
    *(uint8_t*)0x7fff001fedb5 = t173;
    *(uint8_t*)0x7fff001fedb4 = t174;
    *(uint8_t*)0x7fff001fedb3 = t175;
    *(uint8_t*)0x7fff001fedb2 = t176;
    *(uint8_t*)0x7fff001fedb1 = t177;
    *(uint64_t*)0x7fff001fedb0 = v3096;

    // 0x18164513e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t178;
    *(uint8_t*)0x7fff001fee16 = t179;
    *(uint8_t*)0x7fff001fee15 = t180;
    *(uint8_t*)0x7fff001fee14 = t181;
    *(uint8_t*)0x7fff001fee13 = t182;
    *(uint8_t*)0x7fff001fee12 = t183;
    *(uint8_t*)0x7fff001fee11 = t184;
    *(uint64_t*)0x7fff001fee10 = v3115;

    // 0x18164514f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x1c;
    *(uint8_t*)0x7fff001fed3e = 0x8e;
    *(uint8_t*)0x7fff001fed3d = 0x5e;
    *(uint8_t*)0x7fff001fed3c = 0x46;
    *(uint8_t*)0x7fff001fed3b = 0x49;
    *(uint8_t*)0x7fff001fed3a = 0xe3;
    *(uint8_t*)0x7fff001fed39 = 0xd8;
    *(uint64_t*)0x7fff001fed38 = v3136;

    // 0x181645156: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xb;
    *(uint8_t*)0x7fff001fedc6 = 0xa8;
    *(uint8_t*)0x7fff001fedc5 = 0x33;
    *(uint8_t*)0x7fff001fedc4 = 0xac;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0x8b;
    *(uint8_t*)0x7fff001fedc1 = 0x58;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18164516b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3175;

    // 0x181645177: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t185;
    *(uint8_t*)0x7fff001fedae = t186;
    *(uint8_t*)0x7fff001fedad = t187;
    *(uint8_t*)0x7fff001fedac = t188;
    *(uint8_t*)0x7fff001fedab = t189;
    *(uint8_t*)0x7fff001fedaa = t190;
    *(uint8_t*)0x7fff001feda9 = t191;
    *(uint64_t*)0x7fff001feda8 = v3188;

    // 0x181645186: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t192;
    *(uint8_t*)0x7fff001fed2e = t193;
    *(uint8_t*)0x7fff001fed2d = t194;
    *(uint8_t*)0x7fff001fed2c = t195;
    *(uint8_t*)0x7fff001fed2b = t196;
    *(uint8_t*)0x7fff001fed2a = t197;
    *(uint8_t*)0x7fff001fed29 = t198;
    *(uint64_t*)0x7fff001fed28 = v3207;

    // 0x181645191: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x37;
    *(uint8_t*)0x7fff001fed86 = 0x3a;
    *(uint8_t*)0x7fff001fed85 = 0xed;
    *(uint8_t*)0x7fff001fed84 = 0x8e;
    *(uint8_t*)0x7fff001fed83 = 0xa5;
    *(uint8_t*)0x7fff001fed82 = 0xf5;
    *(uint8_t*)0x7fff001fed81 = 0x40;
    *(uint64_t*)0x7fff001fed80 = v3226;

    // 0x18164519d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t199;
    *(uint8_t*)0x7fff001fed9e = t200;
    *(uint8_t*)0x7fff001fed9d = t201;
    *(uint8_t*)0x7fff001fed9c = t202;
    *(uint8_t*)0x7fff001fed9b = t203;
    *(uint8_t*)0x7fff001fed9a = t204;
    *(uint8_t*)0x7fff001fed99 = t205;
    *(uint64_t*)0x7fff001fed98 = v3239;

    // 0x1816451a9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t206;
    *(uint8_t*)0x7fff001fedd6 = t207;
    *(uint8_t*)0x7fff001fedd5 = t208;
    *(uint8_t*)0x7fff001fedd4 = t209;
    *(uint8_t*)0x7fff001fedd3 = t210;
    *(uint8_t*)0x7fff001fedd2 = t211;
    *(uint8_t*)0x7fff001fedd1 = t212;
    *(uint64_t*)0x7fff001fedd0 = v3252;

    // 0x1816451b5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x1816451c1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t220;
    *(uint8_t*)0x7fff001fedce = t221;
    *(uint8_t*)0x7fff001fedcd = t222;
    *(uint8_t*)0x7fff001fedcc = t223;
    *(uint8_t*)0x7fff001fedcb = t224;
    *(uint8_t*)0x7fff001fedca = t225;
    *(uint8_t*)0x7fff001fedc9 = t226;
    *(uint64_t*)0x7fff001fedc8 = v3278;

    // 0x1816451cd: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3291;

    // 0x1816451dc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t227;
    *(uint8_t*)0x7fff001fedbe = t228;
    *(uint8_t*)0x7fff001fedbd = t229;
    *(uint8_t*)0x7fff001fedbc = t230;
    *(uint8_t*)0x7fff001fedbb = t231;
    *(uint8_t*)0x7fff001fedba = t232;
    *(uint8_t*)0x7fff001fedb9 = t233;
    *(uint64_t*)0x7fff001fedb8 = v3304;

    // 0x1816451fa: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x18031fc2f = 0x0;
    *(uint8_t*)0x18031fc2e = 0x0;
    *(uint8_t*)0x18031fc2d = 0x0;
    *(uint8_t*)0x18031fc2c = 0x0;
    *(uint8_t*)0x18031fc2b = 0x0;
    *(uint8_t*)0x18031fc2a = 0x0;
    *(uint8_t*)0x18031fc29 = 0x0;
    *(uint64_t*)0x18031fc28 = v3317;

    // 0x181645218: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2836;

    // 0x181645321: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3483;

    // 0x181645365: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t234;
    *(uint8_t*)0x7fff001fed56 = t235;
    *(uint8_t*)0x7fff001fed55 = t236;
    *(uint8_t*)0x7fff001fed54 = t237;
    *(uint8_t*)0x7fff001fed53 = t238;
    *(uint8_t*)0x7fff001fed52 = t239;
    *(uint8_t*)0x7fff001fed51 = t240;
    *(uint64_t*)0x7fff001fed50 = v3749;

    // 0x1816453ab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x98b642f33d6919cf;

    // 0x1816453bb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3854;

    // 0x18164544f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4025;

    // 0x18164546a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4063;

    // 0x18164547c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4089;

    // 0x1816454d6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xef;
    *(uint8_t*)0x7fff001fed6e = 0x1e;
    *(uint8_t*)0x7fff001fed6d = 0xbf;
    *(uint8_t*)0x7fff001fed6c = 0xf9;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0x3e;
    *(uint8_t*)0x7fff001fed69 = 0x15;
    *(uint64_t*)0x7fff001fed68 = v4197;

    // 0x1816454ee: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4221;

    // 0x181645521: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x4;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x6f;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0xc8;
    *(uint8_t*)0x7fff001fed92 = 0x1a;
    *(uint8_t*)0x7fff001fed91 = 0xc7;
    *(uint64_t*)0x7fff001fed90 = v4292;

    // 0x18164564f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4638;

    // 0x181645691: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4713;

    // 0x1816456ff: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x181645786: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5010;

    // 0x1816457d6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x32ed516661d5a9b5;

    // 0x181645805: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5160;

    // 0x18164584d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x26;
    *(uint8_t*)0x7fff001fee2e = 0x98;
    *(uint8_t*)0x7fff001fee2d = 0x3d;
    *(uint8_t*)0x7fff001fee2c = 0x49;
    *(uint8_t*)0x7fff001fee2b = 0x48;
    *(uint8_t*)0x7fff001fee2a = 0xa6;
    *(uint8_t*)0x7fff001fee29 = 0x4d;
    *(uint64_t*)0x7fff001fee28 = v5268;

    // 0x181645894: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t241;
    *(uint8_t*)0x7fff001fedb6 = t242;
    *(uint8_t*)0x7fff001fedb5 = t243;
    *(uint8_t*)0x7fff001fedb4 = t244;
    *(uint8_t*)0x7fff001fedb3 = t245;
    *(uint8_t*)0x7fff001fedb2 = t246;
    *(uint8_t*)0x7fff001fedb1 = t247;
    *(uint64_t*)0x7fff001fedb0 = v5359;

    // 0x1816458af: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t248;
    *(uint8_t*)0x7fff001fee16 = t249;
    *(uint8_t*)0x7fff001fee15 = t250;
    *(uint8_t*)0x7fff001fee14 = t251;
    *(uint8_t*)0x7fff001fee13 = t252;
    *(uint8_t*)0x7fff001fee12 = t253;
    *(uint8_t*)0x7fff001fee11 = t254;
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x1816458bf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x48;
    *(uint8_t*)0x7fff001fee1e = 0x4d;
    *(uint8_t*)0x7fff001fee1d = 0xf8;
    *(uint8_t*)0x7fff001fee1c = 0xab;
    *(uint8_t*)0x7fff001fee1b = 0x31;
    *(uint8_t*)0x7fff001fee1a = 0x94;
    *(uint8_t*)0x7fff001fee19 = 0x31;
    *(uint64_t*)0x7fff001fee18 = v5417;

    // 0x1816458dd: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t255;
    *(uint8_t*)0x7fff001fedae = t256;
    *(uint8_t*)0x7fff001fedad = t257;
    *(uint8_t*)0x7fff001fedac = t258;
    *(uint8_t*)0x7fff001fedab = t259;
    *(uint8_t*)0x7fff001fedaa = t260;
    *(uint8_t*)0x7fff001feda9 = t261;
    *(uint64_t*)0x7fff001feda8 = v5446;

    // 0x18164590b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5483;

    // 0x181645927: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5518;

    // 0x18164595d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t262;
    *(uint8_t*)0x7fff001fed9e = t263;
    *(uint8_t*)0x7fff001fed9d = t264;
    *(uint8_t*)0x7fff001fed9c = t265;
    *(uint8_t*)0x7fff001fed9b = t266;
    *(uint8_t*)0x7fff001fed9a = t267;
    *(uint8_t*)0x7fff001fed99 = t268;
    *(uint64_t*)0x7fff001fed98 = v5576;

    // 0x181645968: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5595;

    // 0x181645978: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v5612;

    // 0x181645986: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5641;

    // 0x1816459a1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5676;

    // 0x1816459bf: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5711;

    // 0x1816459c6: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5726;

    // 0x1816459de: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5766;

    // 0x1816459e6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5781;

    // 0x1816459fe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5814;

    // 0x181645a3c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x26;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x3d;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x48;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v5905;

    // 0x181645a40: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
    *(uint64_t*)0x7fff001fee78 = v5895;

    // 0x181645aaf: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t276;
    *(uint8_t*)0x7fff001feebe = t277;
    *(uint8_t*)0x7fff001feebd = t278;
    *(uint8_t*)0x7fff001feebc = t279;
    *(uint8_t*)0x7fff001feebb = t280;
    *(uint8_t*)0x7fff001feeba = t281;
    *(uint8_t*)0x7fff001feeb9 = t282;
    *(uint64_t*)0x7fff001feeb8 = v6050;

    // 0x181645b1a: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6188;

    // 0x181645b51: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t283;
    *(uint8_t*)0x7fff001feee6 = t284;
    *(uint8_t*)0x7fff001feee5 = t285;
    *(uint8_t*)0x7fff001feee4 = t286;
    *(uint8_t*)0x7fff001feee3 = t287;
    *(uint8_t*)0x7fff001feee2 = t288;
    *(uint8_t*)0x7fff001feee1 = t289;
    *(uint64_t*)0x7fff001feee0 = v6267;

    // 0x181645b93: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6366;

    // 0x181645bc3: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t290;
    *(uint8_t*)0x7fff001fef36 = t291;
    *(uint8_t*)0x7fff001fef35 = t292;
    *(uint8_t*)0x7fff001fef34 = t293;
    *(uint8_t*)0x7fff001fef33 = t294;
    *(uint8_t*)0x7fff001fef32 = t295;
    *(uint8_t*)0x7fff001fef31 = t296;
    *(uint64_t*)0x7fff001fef30 = v6441;

    // 0x181645bea: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0x9d;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v6480;

    // 0x1803e9a9f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e9aa4;

    // 0x1803e9aac: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e9ab1;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t297;
    *(uint8_t*)0x7fff001feff6 = t298;
    *(uint8_t*)0x7fff001feff5 = t299;
    *(uint8_t*)0x7fff001feff4 = t300;
    *(uint8_t*)0x7fff001feff3 = t301;
    *(uint8_t*)0x7fff001feff2 = t302;
    *(uint8_t*)0x7fff001feff1 = t303;
    *(uint64_t*)0x7fff001feff0 = v6693;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t304;
    *(uint8_t*)0x7fff001fefee = t305;
    *(uint8_t*)0x7fff001fefed = t306;
    *(uint8_t*)0x7fff001fefec = t307;
    *(uint8_t*)0x7fff001fefeb = t308;
    *(uint8_t*)0x7fff001fefea = t309;
    *(uint8_t*)0x7fff001fefe9 = t310;
    *(uint64_t*)0x7fff001fefe8 = v6651;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t311;
    *(uint8_t*)0x7fff001fefe6 = t312;
    *(uint8_t*)0x7fff001fefe5 = t313;
    *(uint8_t*)0x7fff001fefe4 = t314;
    *(uint8_t*)0x7fff001fefe3 = t315;
    *(uint8_t*)0x7fff001fefe2 = t316;
    *(uint8_t*)0x7fff001fefe1 = t317;
    *(uint64_t*)0x7fff001fefe0 = v6685;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6679;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t318;
```
