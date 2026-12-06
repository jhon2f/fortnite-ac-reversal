# Devirtualized pseudocode — chain bdll_1803afd24

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803afd24` |
| seed | `0xf52037fad08de619` |
| insns_emulated | `3334` |
| expected_insns | `3196` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2901 |
| raw mem_writes | 2724 |
| stmts after lifting | 5625 |
| constant-only writes before fold | 4519 |
| constant-only writes after fold  | 4519 |
| byte-stores coalesced | 277 |
| stmts killed by DCE | 3172 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v15327 ^ v15323)
    t2 = (v15329 * v15323)
    t3 = (v15340 >> 0x3c)
    t4 = (v15349 >> 0x20)
    t5 = (v15351 >> (zext<64>(extract<7:0>(v15342)) & 0x3f))
    t6 = (v15358 ^ v15336)
    t7 = (v15375 * v15323)
    t8 = (v15388 ^ v15386)
    t9 = (v15390 * v15386)
   t10 = (v15401 >> 0x3c)
   t11 = (v15410 >> 0x20)
   t12 = (v15412 >> (zext<64>(extract<7:0>(v15403)) & 0x3f))
   t13 = (v15419 ^ v15397)
   t14 = (v15426 * v15386)
   t15 = (v15433 ^ v15382)
   t16 = (v15446 ^ v15444)
   t17 = (v15448 * v15444)
   t18 = (v15459 >> 0x3c)
   t19 = (v15468 >> 0x20)
   t20 = (v15470 >> (zext<64>(extract<7:0>(v15461)) & 0x3f))
   t21 = (v15484 ^ v15437)
   t22 = (v15477 ^ v15455)
   t23 = (v15493 * v15444)
   t24 = (v15500 ^ v15382)
   t25 = (v15511 ^ v15504)
   t26 = (v15513 | v15486)
   t27 = concat(0xd2d9c9, ((v15553 == 1) ? 0x1 : 0x0))
   t28 = (v15559 ^ v15557)
   t29 = (v15561 * v15557)
   t30 = (v15572 >> 0x3c)
   t31 = (v15581 >> 0x20)
   t32 = (v15583 >> (zext<64>(extract<7:0>(v15574)) & 0x3f))
   t33 = (v15590 ^ v15568)
   t34 = (v15604 * v15557)
   t35 = (v15611 ^ v15382)
   t36 = concat(0x0, ((v15637 == 1) ? 0x1 : 0x0))
   t37 = (v15645 ^ v15643)
   t38 = (v15647 * v15643)
   t39 = (v15658 >> 0x3c)
   t40 = (v15667 >> 0x20)
   t41 = (v15669 >> (zext<64>(extract<7:0>(v15660)) & 0x3f))
   t42 = (v15676 ^ v15654)
   t43 = (v15703 * v15643)
   t44 = (v15710 ^ v15382)
   t45 = (v15761 + v15753)
   t46 = (v16507 - v16448)
   t47 = (v16517 + v16448)
   t48 = (v16551 - v16544)
   t49 = (v16561 + v16553)
   t50 = (v16841 - v16833)
   t51 = (v16843 + v16851)
   t52 = (v17842 - v17761)
   t53 = (v17761 + v17863)
   t54 = (v18369 * v18363)
   t55 = (v18365 - v17878)
   t56 = (v18371 - v17878)
   t57 = (v18428 - v18420)
   t58 = (v18514 - v18516)
   t59 = extract<63:56>(v2059)
   t60 = extract<55:48>(v2059)
   t61 = extract<47:40>(v2059)
   t62 = extract<39:32>(v2059)
   t63 = extract<31:24>(v2059)
   t64 = extract<23:16>(v2059)
   t65 = extract<15:8>(v2059)
   t66 = extract<63:56>(v2050)
   t67 = extract<55:48>(v2050)
   t68 = extract<47:40>(v2050)
   t69 = extract<39:32>(v2050)
   t70 = extract<31:24>(v2050)
   t71 = extract<23:16>(v2050)
   t72 = extract<15:8>(v2050)
   t73 = extract<63:56>(v2056)
   t74 = extract<55:48>(v2056)
   t75 = extract<47:40>(v2056)
   t76 = extract<39:32>(v2056)
   t77 = extract<31:24>(v2056)
   t78 = extract<23:16>(v2056)
   t79 = extract<15:8>(v2056)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2049)
   t88 = extract<55:48>(v2049)
   t89 = extract<47:40>(v2049)
   t90 = extract<39:32>(v2049)
   t91 = extract<31:24>(v2049)
   t92 = extract<23:16>(v2049)
   t93 = extract<15:8>(v2049)
   t94 = extract<63:56>(v2055)
   t95 = extract<55:48>(v2055)
   t96 = extract<47:40>(v2055)
   t97 = extract<39:32>(v2055)
   t98 = extract<31:24>(v2055)
   t99 = extract<23:16>(v2055)
  t100 = extract<15:8>(v2055)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2247)
  t116 = extract<55:48>(v2247)
  t117 = extract<47:40>(v2247)
  t118 = extract<39:32>(v2247)
  t119 = extract<31:24>(v2247)
  t120 = extract<23:16>(v2247)
  t121 = extract<15:8>(v2247)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v3037)
  t144 = extract<55:48>(v3037)
  t145 = extract<47:40>(v3037)
  t146 = extract<39:32>(v3037)
  t147 = extract<31:24>(v3037)
  t148 = extract<23:16>(v3037)
  t149 = extract<15:8>(v3037)
  t150 = extract<63:56>(v3062)
  t151 = extract<55:48>(v3062)
  t152 = extract<47:40>(v3062)
  t153 = extract<39:32>(v3062)
  t154 = extract<31:24>(v3062)
  t155 = extract<23:16>(v3062)
  t156 = extract<15:8>(v3062)
  t157 = extract<63:56>(v3075)
  t158 = extract<55:48>(v3075)
  t159 = extract<47:40>(v3075)
  t160 = extract<39:32>(v3075)
  t161 = extract<31:24>(v3075)
  t162 = extract<23:16>(v3075)
  t163 = extract<15:8>(v3075)
  t164 = extract<63:56>(v3088)
  t165 = extract<55:48>(v3088)
  t166 = extract<47:40>(v3088)
  t167 = extract<39:32>(v3088)
  t168 = extract<31:24>(v3088)
  t169 = extract<23:16>(v3088)
  t170 = extract<15:8>(v3088)
  t171 = extract<63:56>(v3101)
  t172 = extract<55:48>(v3101)
  t173 = extract<47:40>(v3101)
  t174 = extract<39:32>(v3101)
  t175 = extract<31:24>(v3101)
  t176 = extract<23:16>(v3101)
  t177 = extract<15:8>(v3101)
  t178 = extract<63:56>(v3127)
  t179 = extract<55:48>(v3127)
  t180 = extract<47:40>(v3127)
  t181 = extract<39:32>(v3127)
  t182 = extract<31:24>(v3127)
  t183 = extract<23:16>(v3127)
  t184 = extract<15:8>(v3127)
  t185 = (v15615 - v15622)
  t186 = extract<63:56>(v16521)
  t187 = extract<55:48>(v16521)
  t188 = extract<47:40>(v16521)
  t189 = extract<39:32>(v16521)
  t190 = extract<31:24>(v16521)
  t191 = extract<23:16>(v16521)
  t192 = extract<15:8>(v16521)
  t193 = extract<63:56>(v17844)
  t194 = extract<55:48>(v17844)
  t195 = extract<47:40>(v17844)
  t196 = extract<39:32>(v17844)
  t197 = extract<31:24>(v17844)
  t198 = extract<23:16>(v17844)
  t199 = extract<15:8>(v17844)
  t200 = extract<63:56>(v17863)
  t201 = extract<55:48>(v17863)
  t202 = extract<47:40>(v17863)
  t203 = extract<39:32>(v17863)
  t204 = extract<31:24>(v17863)
  t205 = extract<23:16>(v17863)
  t206 = extract<15:8>(v17863)
  t207 = extract<63:56>(v18495)
  t208 = extract<55:48>(v18495)
  t209 = extract<47:40>(v18495)
  t210 = extract<39:32>(v18495)
  t211 = extract<31:24>(v18495)
  t212 = extract<23:16>(v18495)
  t213 = extract<15:8>(v18495)
  t214 = extract<63:56>(v18530)
  t215 = extract<55:48>(v18530)
  t216 = extract<47:40>(v18530)
  t217 = extract<39:32>(v18530)
  t218 = extract<31:24>(v18530)
  t219 = extract<23:16>(v18530)
  t220 = extract<15:8>(v18530)
  t221 = extract<63:56>(v19717)
  t222 = extract<55:48>(v19717)
  t223 = extract<47:40>(v19717)
  t224 = extract<39:32>(v19717)
  t225 = extract<31:24>(v19717)
  t226 = extract<23:16>(v19717)
  t227 = extract<15:8>(v19717)
  t228 = extract<63:56>(v19756)
  t229 = extract<55:48>(v19756)
  t230 = extract<47:40>(v19756)
  t231 = extract<39:32>(v19756)
  t232 = extract<31:24>(v19756)
  t233 = extract<23:16>(v19756)
  t234 = extract<15:8>(v19756)
  t235 = extract<63:56>(v19769)
  t236 = extract<55:48>(v19769)
  t237 = extract<47:40>(v19769)
  t238 = extract<39:32>(v19769)
  t239 = extract<31:24>(v19769)
  t240 = extract<23:16>(v19769)
  t241 = extract<15:8>(v19769)
  t242 = extract<63:56>(v20181)
  t243 = extract<55:48>(v20181)
  t244 = extract<47:40>(v20181)
  t245 = extract<39:32>(v20181)
  t246 = extract<31:24>(v20181)
  t247 = extract<23:16>(v20181)
  t248 = extract<15:8>(v20181)
  t249 = extract<63:56>(v20185)
  t250 = extract<55:48>(v20185)
  t251 = extract<47:40>(v20185)
  t252 = extract<39:32>(v20185)
  t253 = extract<31:24>(v20185)
  t254 = extract<23:16>(v20185)
  t255 = extract<15:8>(v20185)
  t256 = extract<63:56>(v20201)
  t257 = extract<55:48>(v20201)
  t258 = extract<47:40>(v20201)
  t259 = extract<39:32>(v20201)
  t260 = extract<31:24>(v20201)
  t261 = extract<23:16>(v20201)
  t262 = extract<15:8>(v20201)
  t263 = extract<63:56>(v20159)
  t264 = extract<55:48>(v20159)
  t265 = extract<47:40>(v20159)
  t266 = extract<39:32>(v20159)
  t267 = extract<31:24>(v20159)
  t268 = extract<23:16>(v20159)
  t269 = extract<15:8>(v20159)
  t270 = extract<63:56>(v20193)
  t271 = extract<55:48>(v20193)
  t272 = extract<47:40>(v20193)
  t273 = extract<39:32>(v20193)
  t274 = extract<31:24>(v20193)
  t275 = extract<23:16>(v20193)
  t276 = extract<15:8>(v20193)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800dc504: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18040ca41: mov rbp, rsp
    rbp = v2783;

    // 0x18040ca4b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18040ca56: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18040ca7d: mov rsi, rdx
    rsi = v2846;

    // 0x18040cabf: mov r8, rsi
    r8 = v2920;

    // 0x18040cac6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18040cae3: mov rdx, rsi
    rdx = v2939;

    // 0x18040cae9: sub rdx, rcx
    rdx = v2971;

    // 0x18040cb14: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18040cb24: add rcx, rdx
    rcx = v3007;

    // 0x18040cb27: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18040cb33: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18040cb42: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18040cb51: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18040cb60: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18040cb6f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18040cb8d: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18040cbaa: mov rsi, r12
    rsi = v3166;

    // 0x18040cbad: xor rsi, rdx
    rsi = v3168;

    // 0x18040cbb4: mov rcx, rsi
    rcx = v3179;

    // 0x18040cbbb: mov rax, rsi
    rax = v3179;

    // 0x18040cbcf: mov r8, r12
    r8 = v3166;

    // 0x18040cbd2: xor r8, rdi
    r8 = v3208;

    // 0x18040cbd9: mov rcx, r8
    rcx = v3219;

    // 0x18040cbe0: mov r9, r8
    r9 = v3219;

    // 0x18040cc12: mov rdx, r12
    rdx = v3166;

    // 0x18040cc15: xor rdx, rax
    rdx = v3286;

    // 0x18040cc1c: mov rcx, rdx
    rcx = v3297;

    // 0x18040cc23: mov rsi, rdx
    rsi = v3297;

    // 0x18040cc37: mov r10, r9
    r10 = v3266;

    // 0x18040cc6a: or rcx, rdi
    rcx = v3279;

    // 0x18040cc82: mov r8, r12
    r8 = v3166;

    // 0x18040cc85: xor r8, rdi
    r8 = v3412;

    // 0x18040cc8c: mov rcx, r8
    rcx = v3423;

    // 0x18040cc93: mov r9, r8
    r9 = v3423;

    // 0x18040cce9: mov r11, r12
    r11 = v3166;

    // 0x18040ccec: xor r11, r10
    r11 = v3520;

    // 0x18040ccf3: mov rcx, r11
    rcx = v3531;

    // 0x18040ccfa: mov r8, r11
    r8 = v3531;

    // 0x18040cd22: mov r10, r12
    r10 = v3166;

    // 0x18040cd25: xor r10, r9
    r10 = v3581;

    // 0x18040cd2c: mov rcx, r10
    rcx = v3592;

    // 0x18040cd33: mov rdx, r10
    rdx = v3592;

    // 0x18040cd3a: shr rdx, cl
    rdx = v3607;

    // 0x18040cd51: mov r10, r12
    r10 = v3166;

    // 0x18040cd54: xor r10, r9
    r10 = v3639;

    // 0x18040cd5b: mov rcx, r10
    rcx = v3650;

    // 0x18040cd62: mov r11, r10
    r11 = v3650;

    // 0x18040cda1: imul r9, r15
    r9 = v3728;

    // 0x18040cda7: or r8, rcx
    r8 = v3681;

    // 0x18040cdb7: mov r10, r12
    r10 = v3166;

    // 0x18040cdba: xor r10, r8
    r10 = v3756;

    // 0x18040cdc1: mov rcx, r10
    rcx = v3767;

    // 0x18040cdc8: mov r11, r10
    r11 = v3767;

    // 0x18040cdf3: imul rdi, rcx
    rdi = v3562;

    // 0x18040cdf7: mov r10, rcx
    r10 = v3828;

    // 0x18040ce1d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2846;

    // 0x18040ce25: sub rax, r8
    rax = v3885;

    // 0x18040ce28: add r8, r14
    r8 = v3851;

    // 0x18040ce2b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2920;

    // 0x18040ce33: add r8, rax
    r8 = v3907;

    // 0x18040ce4a: mov rcx, r9
    rcx = v3938;

    // 0x18040ce5d: mov r11, r10
    r11 = v3839;

    // 0x18040ce60: imul rdx, r10
    rdx = v3952;

    // 0x18040ce8f: imul rsi, r15
    rsi = v3995;

    // 0x18040cea9: mov r14, rdi
    r14 = v3893;

    // 0x18040ceb0: sub rdx, rax
    rdx = v4035;

    // 0x18040ceb3: add rax, rcx
    rax = v4001;

    // 0x18040ceba: mov rdi, rbx
    rdi = v3915;

    // 0x18040cebd: add rax, rdx
    rax = v4057;

    // 0x18040ced4: mov rbx, r9
    rbx = v3938;

    // 0x18040ced7: mov rcx, r9
    rcx = v3938;

    // 0x18040ceea: imul rsi, r11
    rsi = v4113;

    // 0x18040cf18: imul r9, r15
    r9 = v4154;

    // 0x18040cf2f: sub rsi, rdx
    rsi = v4198;

    // 0x18040cf32: add rdx, rcx
    rdx = v4166;

    // 0x18040cf39: add rdx, rsi
    rdx = v4218;

    // 0x18040cf4d: mov rcx, rbx
    rcx = v4099;

    // 0x18040cf60: imul rsi, r11
    rsi = v4270;

    // 0x18040cf8f: imul r9, r15
    r9 = v4311;

    // 0x18040cfa6: sub rsi, rdx
    rsi = v4349;

    // 0x18040cfa9: add rdx, rcx
    rdx = v4317;

    // 0x18040cfb0: add rdx, rsi
    rdx = v4369;

    // 0x18040cfc4: mov rcx, rbx
    rcx = v4099;

    // 0x18040cfd7: imul rsi, r11
    rsi = v4421;

    // 0x18040d006: imul r9, r15
    r9 = v4462;

    // 0x18040d01d: sub rsi, rdx
    rsi = v4500;

    // 0x18040d020: add rdx, rcx
    rdx = v4468;

    // 0x18040d027: add rdx, rsi
    rdx = v4520;

    // 0x18040d03b: mov rcx, rbx
    rcx = v4099;

    // 0x18040d04e: imul rsi, r11
    rsi = v4572;

    // 0x18040d07d: imul r9, r15
    r9 = v4613;

    // 0x18040d094: sub rsi, rdx
    rsi = v4651;

    // 0x18040d097: add rdx, rcx
    rdx = v4619;

    // 0x18040d09e: add rdx, rsi
    rdx = v4671;

    // 0x18040d0a5: mov rax, rbx
    rax = v4099;

    // 0x18040d0a8: sub rax, r12
    rax = v4702;

    // 0x18040d0ab: mov rcx, r15
    rcx = v3494;

    // 0x18040d0ae: imul rcx, rax
    rcx = v4704;

    // 0x18040d0b2: imul rax, r11
    rax = v4704;

    // 0x18040d0b6: mov rbx, r11
    rbx = v3960;

    // 0x18040d0bc: mov rsi, r10
    rsi = v4025;

    // 0x18040d0bf: sub rsi, r12
    rsi = v4732;

    // 0x18040d0c5: add rcx, r12
    rcx = v4714;

    // 0x18040d0cc: add rcx, rax
    rcx = v4750;

    // 0x18040d0d6: sub rsi, rax
    rsi = v4742;

    // 0x18040d0d9: mov r10, rsi
    r10 = v4781;

    // 0x18040d117: add rcx, rsi
    rcx = v4829;

    // 0x18040d12c: mov r10, rdi
    r10 = v4069;

    // 0x18040d134: mov r14, r12
    r14 = v3166;

    // 0x18040d143: mov r11, r12
    r11 = v3166;

    // 0x18040d17f: or rax, rcx
    rax = v4892;

    // 0x18040d184: mov r8, r12
    r8 = v3166;

    // 0x18040d1ba: or rax, rcx
    rax = v5051;

    // 0x18040d1c7: mov rsi, rcx
    rsi = v5067;

    // 0x18040d1ce: imul rsi, r15
    rsi = v5075;

    // 0x18040d1e6: imul rcx, rbx
    rcx = v5067;

    // 0x18040d1f0: mov r12, qword ptr [rbp - 0x70]
    r12 = v2846;

    // 0x18040d1f8: add rax, rcx
    rax = v5102;

    // 0x18040d202: sub r9, rcx
    r9 = v5133;

    // 0x18040d25d: or rax, rcx
    rax = v5264;

    // 0x18040d27d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4071;

    // 0x18040d29b: or rax, rcx
    rax = v5358;

    // 0x18040d2a8: mov rsi, rcx
    rsi = v5374;

    // 0x18040d2ab: imul rsi, r15
    rsi = v5382;

    // 0x18040d2bc: imul rcx, rbx
    rcx = v5374;

    // 0x18040d2ca: add rax, rcx
    rax = v5398;

    // 0x18040d2d4: sub r9, rcx
    r9 = v5418;

    // 0x18040d2d7: mov r12, rdi
    r12 = v5345;

    // 0x18040d2dd: mov r8, qword ptr [rbp - 0x148]
    r8 = v4957;

    // 0x18040d2f2: mov rsi, r8
    rsi = v5461;

    // 0x18040d2fa: mov r8, rcx
    r8 = v5481;

    // 0x18040d306: mov rbx, rax
    rbx = v5507;

    // 0x18040d30d: mov rax, rsi
    rax = v5483;

    // 0x18040d323: mov rdx, rax
    rdx = v5527;

    // 0x18040d35a: mov r15, rcx
    r15 = v5481;

    // 0x18040d492: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4230;

    // 0x18040d4b6: mov r8, qword ptr [rbp - 0x70]
    r8 = v2846;

    // 0x18040d4c5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3166;

    // 0x18040d4df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4901;

    // 0x18040d4e5: mov rsi, rdx
    rsi = v6180;

    // 0x18040d4ec: or rax, rsi
    rax = v6154;

    // 0x18040d514: or rax, rsi
    rax = v6244;

    // 0x18040d521: mov rdx, rcx
    rdx = v6260;

    // 0x18040d524: imul rdx, qword ptr [rbp - 0x78]
    rdx = v6268;

    // 0x18040d536: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v6260;

    // 0x18040d548: add rax, rcx
    rax = v6284;

    // 0x18040d552: sub rsi, rcx
    rsi = v6304;

    // 0x18040d555: mov rcx, r9
    rcx = v6148;

    // 0x18040d5ed: mov rsi, rdi
    rsi = v6081;

    // 0x18040d651: mov rax, qword ptr [rbp - 0xa0]
    rax = v3166;

    // 0x18040d6c0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6081;

    // 0x18040d6ce: mov rsi, rcx
    rsi = v6881;

    // 0x18040d6e5: mov r8, r11
    r8 = v6912;

    // 0x18040d74b: mov r9, rcx
    r9 = v7077;

    // 0x18040d74e: mov rax, rbx
    rax = v6877;

    // 0x18040d837: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6081;

    // 0x18040d88c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6912;

    // 0x18040d8a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4381;

    // 0x18040d8ba: mov r8, qword ptr [rbp - 0x28]
    r8 = v4532;

    // 0x18040d8d0: mov r9, qword ptr [rbp - 0x70]
    r9 = v2846;

    // 0x18040d8df: mov rax, qword ptr [rbp - 0xa0]
    rax = v3166;

    // 0x18040d8f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4901;

    // 0x18040d8fe: mov rsi, rdx
    rsi = v7668;

    // 0x18040d905: or rax, rsi
    rax = v7642;

    // 0x18040d92d: or rax, rsi
    rax = v7732;

    // 0x18040d93a: mov rdx, rcx
    rdx = v7748;

    // 0x18040d93d: imul rdx, qword ptr [rbp - 0x78]
    rdx = v7756;

    // 0x18040d94f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7748;

    // 0x18040d961: add rax, rcx
    rax = v7772;

    // 0x18040d96b: sub rsi, rcx
    rsi = v7792;

    // 0x18040d96e: mov rax, rsi
    rax = v7823;

    // 0x18040d988: mov rbx, rcx
    rbx = v7864;

    // 0x18040d995: mov r11, rcx
    r11 = v7886;

    // 0x18040d9b2: mov r13, rdi
    r13 = v7924;

    // 0x18040d9ea: mov rax, r9
    rax = v7850;

    // 0x18040db1e: mov r9, qword ptr [rbp - 0x70]
    r9 = v2846;

    // 0x18040db2d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3166;

    // 0x18040db43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4901;

    // 0x18040db50: or rax, rcx
    rax = v8500;

    // 0x18040db5b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5006;

    // 0x18040db70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4683;

    // 0x18040db8b: or rax, rcx
    rax = v8583;

    // 0x18040db98: mov rdx, rcx
    rdx = v8599;

    // 0x18040db9b: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8607;

    // 0x18040dbad: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v8599;

    // 0x18040dbbf: add rax, rcx
    rax = v8623;

    // 0x18040dbc9: sub rsi, rcx
    rsi = v8643;

    // 0x18040dbcc: mov r13, qword ptr [rbp - 0x160]
    r13 = v2818;

    // 0x18040dbe0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3007;

    // 0x18040dbf4: mov r10, rdi
    r10 = v8570;

    // 0x18040dc03: mov r11, rdi
    r11 = v8746;

    // 0x18040dc13: mov r9, rax
    r9 = v8769;

    // 0x18040dc1b: mov rdx, rax
    rdx = v8780;

    // 0x18040dc2e: mov rdi, rcx
    rdi = v8710;

    // 0x18040dc4c: mov r15, r9
    r15 = v8776;

    // 0x18040dcdd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2935;

    // 0x18040dd1f: mov r11, r8
    r11 = v9156;

    // 0x18040dd2e: mov r9, rsi
    r9 = v9179;

    // 0x18040ddf5: mov r14, qword ptr [rbp - 0x70]
    r14 = v2846;

    // 0x18040de13: mov r10, qword ptr [rbp - 0x58]
    r10 = v4901;

    // 0x18040de25: or rcx, rax
    rcx = v9505;

    // 0x18040de2e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5006;

    // 0x18040de4f: or rcx, rsi
    rcx = v9586;

    // 0x18040de59: mov rsi, r11
    rsi = v9600;

    // 0x18040de5f: mov r9, qword ptr [rbp - 0x78]
    r9 = v3494;

    // 0x18040de63: imul rsi, r9
    rsi = v9604;

    // 0x18040de6a: mov r8, rsi
    r8 = v9618;

    // 0x18040de79: mov rcx, r10
    rcx = v9645;

    // 0x18040de80: or rcx, rax
    rcx = v9505;

    // 0x18040de9a: or rcx, rax
    rcx = v9707;

    // 0x18040de9d: mov rax, r11
    rax = v9600;

    // 0x18040dea3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4722;

    // 0x18040deaa: imul rax, rdi
    rax = v9723;

    // 0x18040dec2: add r8, rcx
    r8 = v9626;

    // 0x18040decc: sub rax, rcx
    rax = v9759;

    // 0x18040df11: add rcx, rsi
    rcx = v9843;

    // 0x18040df1b: mov r8, rdx
    r8 = v9071;

    // 0x18040df1e: mov rsi, r11
    rsi = v9600;

    // 0x18040df31: mov rcx, rsi
    rcx = v9878;

    // 0x18040df34: mov rdx, rsi
    rdx = v9878;

    // 0x18040df4e: imul rsi, rdi
    rsi = v9920;

    // 0x18040df7d: imul rdi, r9
    rdi = v9961;

    // 0x18040df98: sub rsi, rcx
    rsi = v9999;

    // 0x18040df9e: add r10, rcx
    r10 = v10019;

    // 0x18040dfa6: add r10, rsi
    r10 = v10027;

    // 0x18040dfb0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4957;

    // 0x18040dfb7: mov r8, qword ptr [rbp - 0x60]
    r8 = v6081;

    // 0x18040dfbf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5457;

    // 0x18040dfca: mov r14, qword ptr [rbp - 0x68]
    r14 = v8733;

    // 0x18040dfce: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7573;

    // 0x18040e029: mov r11, qword ptr [rbp - 0x138]
    r11 = v7559;

    // 0x18040e033: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6431;

    // 0x18040e040: mov r12, qword ptr [rbp - 0x80]
    r12 = v8710;

    // 0x18040e076: mov r9, rdx
    r9 = v10233;

    // 0x18040e0b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7864;

    // 0x18040e0c3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5529;

    // 0x18040e0d3: mov rdx, r15
    rdx = v8858;

    // 0x18040e0d8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9786;

    // 0x18040e102: mov rdi, qword ptr [rbp - 0x178]
    rdi = v10168;

    // 0x18040e115: mov r15, qword ptr [rbp - 0x50]
    r15 = v10265;

    // 0x18040e123: mov r15, qword ptr [rbp - 0x88]
    r15 = v10324;

    // 0x18040e16c: mov rax, qword ptr [rbp - 0x100]
    rax = v6881;

    // 0x18040e195: mov rax, qword ptr [rbp - 0x18]
    rax = v7886;

    // 0x18040e1a1: mov rax, r13
    rax = v10607;

    // 0x18040e1b1: mov rcx, rax
    rcx = v10882;

    // 0x18040e1cf: mov rdx, rdi
    rdx = v10625;

    // 0x18040e1d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v10542;

    // 0x18040e1f4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10643;

    // 0x18040e212: mov rax, qword ptr [rbp - 0xb0]
    rax = v6633;

    // 0x18040e222: mov r10, rdx
    r10 = v10956;

    // 0x18040e253: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10675;

    // 0x18040e2b9: mov r9, qword ptr [rbp - 0x48]
    r9 = v10705;

    // 0x18040e2d2: mov r13, r9
    r13 = v11301;

    // 0x18040e2df: mov rdi, qword ptr [rbp - 0x210]
    rdi = v10835;

    // 0x18040e2f8: mov r9, qword ptr [rbp - 0x208]
    r9 = v11009;

    // 0x18040e336: mov r15, qword ptr [rbp - 0x218]
    r15 = v8780;

    // 0x18040e34e: mov r8, qword ptr [rbp - 0x18]
    r8 = v10856;

    // 0x18040e38a: mov r13, qword ptr [rbp - 0x48]
    r13 = v11487;

    // 0x18040e39c: mov rcx, r8
    rcx = v11529;

    // 0x18040e3d9: mov r15, rcx
    r15 = v11769;

    // 0x18040e3dc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10751;

    // 0x18040e43b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10500;

    // 0x18040e469: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8733;

    // 0x18040e46d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6081;

    // 0x18040e474: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5481;

    // 0x18040e47d: mov r14, qword ptr [rbp - 0x220]
    r14 = v7850;

    // 0x18040e497: mov r8, qword ptr [rbp - 0x158]
    r8 = v7573;

    // 0x18040e4b7: mov r11, qword ptr [rbp - 0x148]
    r11 = v4957;

    // 0x18040e4d7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7559;

    // 0x18040e4fe: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7085;

    // 0x18040e505: mov r11, r14
    r11 = v12074;

    // 0x18040e52c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9113;

    // 0x18040e576: mov rdx, r15
    rdx = v12023;

    // 0x18040e5a6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12190;

    // 0x18040e5e9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7924;

    // 0x18040e5f3: mov rax, qword ptr [rbp - 0x100]
    rax = v6881;

    // 0x18040e5fa: mov r9, qword ptr [rbp - 0x90]
    r9 = v8802;

    // 0x18040e610: mov r10, rdx
    r10 = v12727;

    // 0x18040e63c: mov rax, qword ptr [rbp - 0xf0]
    rax = v9179;

    // 0x18040e69e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12551;

    // 0x18040e6fb: mov r8, qword ptr [rbp - 0x150]
    r8 = v12581;

    // 0x18040e70c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6881;

    // 0x18040e719: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8802;

    // 0x18040e780: mov rdi, qword ptr [rbp - 0x128]
    rdi = v12611;

    // 0x18040e792: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12727;

    // 0x18040e7ba: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v12972;

    // 0x18040e81b: mov rcx, rbx
    rcx = v13394;

    // 0x18040e897: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12655;

    // 0x18040e8f1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12441;

    // 0x18040e914: mov rsi, rdx
    rsi = v13909;

    // 0x18040e91d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12471;

    // 0x18040e921: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11962;

    // 0x18040e94c: mov r13, qword ptr [rbp - 0x160]
    r13 = v2818;

    // 0x18040e970: mov rsi, qword ptr [rbp - 0x228]
    rsi = v9878;

    // 0x18040e97e: mov rdi, rsi
    rdi = v14045;

    // 0x18040e98e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4722;

    // 0x18040e995: imul rsi, r14
    rsi = v14057;

    // 0x18040e9a6: mov r10, qword ptr [rbp - 0x78]
    r10 = v3494;

    // 0x18040e9aa: imul rcx, r10
    rcx = v14043;

    // 0x18040e9c1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2846;

    // 0x18040e9c9: sub rdx, rdi
    rdx = v14119;

    // 0x18040e9d3: add r8, rdi
    r8 = v14141;

    // 0x18040e9e5: mov r12, qword ptr [rbp - 0x158]
    r12 = v7573;

    // 0x18040e9ec: mov rdi, r12
    rdi = v14163;

    // 0x18040e9ef: xor rdi, rsi
    rdi = v14161;

    // 0x18040e9f6: mov rcx, rdi
    rcx = v14174;

    // 0x18040e9fd: mov rax, rdi
    rax = v14174;

    // 0x18040ea07: add r8, rdx
    r8 = v14149;

    // 0x18040ea1f: mov rsi, r12
    rsi = v14163;

    // 0x18040ea22: xor rsi, rdx
    rsi = v14233;

    // 0x18040ea29: mov rcx, rsi
    rcx = v14244;

    // 0x18040ea30: mov rdi, rsi
    rdi = v14244;

    // 0x18040ea5b: mov r8, r12
    r8 = v14163;

    // 0x18040ea5e: xor r8, rdi
    r8 = v14301;

    // 0x18040ea65: mov rcx, r8
    rcx = v14312;

    // 0x18040ea6c: mov rsi, r8
    rsi = v14312;

    // 0x18040ea8a: mov r8, r12
    r8 = v14163;

    // 0x18040ea8d: xor r8, rdi
    r8 = v14359;

    // 0x18040ea94: mov rcx, r8
    rcx = v14370;

    // 0x18040ea9b: mov r9, r8
    r9 = v14370;

    // 0x18040eb14: mov r9, r12
    r9 = v14163;

    // 0x18040eb17: xor r9, rdi
    r9 = v14526;

    // 0x18040eb1e: mov rcx, r9
    rcx = v14537;

    // 0x18040eb25: mov r8, r9
    r8 = v14537;

    // 0x18040eb57: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3166;

    // 0x18040eb5e: mov rdi, r9
    rdi = v14605;

    // 0x18040eb61: xor rdi, rax
    rdi = v14603;

    // 0x18040eb68: mov rcx, rdi
    rcx = v14616;

    // 0x18040eb6f: mov r8, rdi
    r8 = v14616;

    // 0x18040eb92: sub r8, rdx
    r8 = v14674;

    // 0x18040eba6: add rax, rdx
    rax = v14681;

    // 0x18040ebb3: mov rsi, r9
    rsi = v14605;

    // 0x18040ebb6: xor rsi, rdx
    rsi = v14715;

    // 0x18040ebbd: mov rcx, rsi
    rcx = v14726;

    // 0x18040ebc4: mov rdi, rsi
    rdi = v14726;

    // 0x18040ebf9: sub rdx, rax
    rdx = v14804;

    // 0x18040ec00: sub rdi, rax
    rdi = v14766;

    // 0x18040ec03: sub rdi, rdx
    rdi = v14818;

    // 0x18040ec10: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v3114;

    // 0x18040ec17: mov r10, r11
    r10 = v14836;

    // 0x18040ec1a: xor r10, r9
    r10 = v14834;

    // 0x18040ec21: mov rcx, r10
    rcx = v14847;

    // 0x18040ec28: mov rsi, r10
    rsi = v14847;

    // 0x18040ec50: mov r9, r11
    r9 = v14836;

    // 0x18040ec53: xor r9, rdi
    r9 = v14897;

    // 0x18040ec5a: mov rcx, r9
    rcx = v14908;

    // 0x18040ec61: mov r10, r9
    r10 = v14908;

    // 0x18040ec72: mov rcx, r14
    rcx = v14065;

    // 0x18040eca2: mov r10, r11
    r10 = v14836;

    // 0x18040eca5: mov r14, r11
    r14 = v14836;

    // 0x18040eca8: xor r10, r9
    r10 = v14998;

    // 0x18040ecaf: mov rcx, r10
    rcx = v15011;

    // 0x18040ecb6: mov r11, r10
    r11 = v15011;

    // 0x18040ece8: mov r10, r14
    r10 = v15002;

    // 0x18040eceb: mov r12, r14
    r12 = v15002;

    // 0x18040ecee: xor r10, r9
    r10 = v15084;

    // 0x18040ecf5: mov rcx, r10
    rcx = v15097;

    // 0x18040ecfc: mov r11, r10
    r11 = v15097;

    // 0x18040ed06: mov rcx, qword ptr [rbp - 0x280]
    rcx = v4762;

    // 0x18040ed0d: mov r14, qword ptr [rbp - 0x278]
    r14 = v4841;

    // 0x18040ed14: mov r15, qword ptr [rbp - 0x270]
    r15 = v4860;

    // 0x18040ed42: mov r10, rcx
    r10 = v15182;

    // 0x18040ed53: mov r9, r12
    r9 = v15088;

    // 0x18040ed56: xor r9, rdi
    r9 = v15202;

    // 0x18040ed5d: mov rcx, r9
    rcx = v15213;

    // 0x18040ed64: mov r11, r9
    r11 = v15213;

    // 0x18040ed7f: mov rcx, r11
    rcx = v15253;

    // 0x18040ed82: sub rcx, rax
    rcx = v15271;

    // 0x18040ed85: sub rcx, rdx
    rcx = v15273;

    // 0x18040ed88: sub rcx, r8
    rcx = v15281;

    // 0x18040eda4: add r9, r11
    r9 = v15307;

    // 0x18040edb1: mov r12, qword ptr [rbp - 0x320]
    r12 = v3127;

    // 0x18040edb8: mov rbx, r12
    rbx = v15325;

    // 0x18040edbb: xor rbx, r10
    rbx = t1;

    // 0x18040edbe: imul rbx, r10
    rbx = t2;

    // 0x18040edc2: mov rcx, rbx
    rcx = v15336;

    // 0x18040edc5: shr rcx, 0x3c
    rcx = t3;

    // 0x18040edc9: mov rdi, rbx
    rdi = v15336;

    // 0x18040edcc: shr rdi, 0x20
    rdi = t4;

    // 0x18040edd0: shr rdi, cl
    rdi = t5;

    // 0x18040eddd: sub rsi, r9
    rsi = v15365;

    // 0x18040ede0: xor rdi, rbx
    rdi = t6;

    // 0x18040ede3: imul rdi, r10
    rdi = t7;

    // 0x18040edf1: mov rbx, r12
    rbx = v15325;

    // 0x18040edf4: xor rbx, r10
    rbx = t8;

    // 0x18040edf7: imul rbx, r10
    rbx = t9;

    // 0x18040edfb: mov rcx, rbx
    rcx = v15397;

    // 0x18040edfe: shr rcx, 0x3c
    rcx = t10;

    // 0x18040ee02: mov r9, rbx
    r9 = v15397;

    // 0x18040ee05: shr r9, 0x20
    r9 = t11;

    // 0x18040ee09: shr r9, cl
    r9 = t12;

    // 0x18040ee0c: xor r9, rbx
    r9 = t13;

    // 0x18040ee0f: imul r9, r10
    r9 = t14;

    // 0x18040ee13: xor r9, rdi
    r9 = t15;

    // 0x18040ee20: mov rbx, r12
    rbx = v15325;

    // 0x18040ee23: xor rbx, r10
    rbx = t16;

    // 0x18040ee26: imul rbx, r10
    rbx = t17;

    // 0x18040ee2a: mov rcx, rbx
    rcx = v15455;

    // 0x18040ee2d: shr rcx, 0x3c
    rcx = t18;

    // 0x18040ee31: mov r14, rbx
    r14 = v15455;

    // 0x18040ee34: shr r14, 0x20
    r14 = t19;

    // 0x18040ee38: shr r14, cl
    r14 = t20;

    // 0x18040ee45: xor rcx, r9
    rcx = t21;

    // 0x18040ee48: xor r14, rbx
    r14 = t22;

    // 0x18040ee4b: imul r14, r10
    r14 = t23;

    // 0x18040ee4f: xor r14, rdi
    r14 = t24;

    // 0x18040ee5c: xor r9, r14
    r9 = t25;

    // 0x18040ee62: mov r13, qword ptr [rbp - 0x30]
    r13 = v2920;

    // 0x18040ee75: or r9, rcx
    r9 = t26;

    // 0x18040ee78: sete bl
    rbx = t27;

    // 0x18040ee85: mov r10, r12
    r10 = v15325;

    // 0x18040ee88: xor r10, r9
    r10 = t28;

    // 0x18040ee8b: imul r10, r9
    r10 = t29;

    // 0x18040ee8f: mov rcx, r10
    rcx = v15568;

    // 0x18040ee92: shr rcx, 0x3c
    rcx = t30;

    // 0x18040ee96: mov r14, r10
    r14 = v15568;

    // 0x18040ee99: shr r14, 0x20
    r14 = t31;

    // 0x18040ee9d: shr r14, cl
    r14 = t32;

    // 0x18040eea3: xor r14, r10
    r14 = t33;

    // 0x18040eea6: imul r14, r9
    r14 = t34;

    // 0x18040eeaa: xor r14, rdi
    r14 = t35;

    // 0x18040eebd: sete r9b
    r9 = t36;

    // 0x18040eec1: mov r13, r9
    r13 = v15639;

    // 0x18040eece: mov r14, r12
    r14 = v15325;

    // 0x18040eed1: xor r14, r9
    r14 = t37;

    // 0x18040eed4: imul r14, r9
    r14 = t38;

    // 0x18040eed8: mov rcx, r14
    rcx = v15654;

    // 0x18040eedb: shr rcx, 0x3c
    rcx = t39;

    // 0x18040eedf: mov r10, r14
    r10 = v15654;

    // 0x18040eee2: shr r10, 0x20
    r10 = t40;

    // 0x18040eee6: shr r10, cl
    r10 = t41;

    // 0x18040eef3: xor r10, r14
    r10 = t42;

    // 0x18040eef6: imul r10, r9
    r10 = t43;

    // 0x18040eefa: xor r10, rdi
    r10 = t44;

    // 0x18040eefd: sub r10, rax
    r10 = v15714;

    // 0x18040ef00: sub r10, rdx
    r10 = v15721;

    // 0x18040ef03: sub r10, r8
    r10 = v15729;

    // 0x18040ef06: sub r10, r11
    r10 = v15737;

    // 0x18040ef09: sub r10, rsi
    r10 = v15745;

    // 0x18040ef16: add rcx, r10
    rcx = t45;

    // 0x18040ef19: add rax, qword ptr [rbp - 0x200]
    rax = v2805;

    // 0x18040ef20: add rax, r15
    rax = v15771;

    // 0x18040ef23: add rax, r11
    rax = v15779;

    // 0x18040ef26: add rax, rsi
    rax = v15787;

    // 0x18040ef3a: add rdx, rcx
    rdx = v15805;

    // 0x18040ef44: mov r12, qword ptr [rbp - 0x60]
    r12 = v6081;

    // 0x18040efd3: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v5202;

    // 0x18040efda: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v5245;

    // 0x18040f04a: mov r11, qword ptr [rbp - 0x300]
    r11 = v5147;

    // 0x18040f051: mov rbx, qword ptr [rbp - 0x2f8]
    rbx = v5174;

    // 0x18040f08e: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v5848;

    // 0x18040f095: mov r10, qword ptr [rbp - 0x290]
    r10 = v6133;

    // 0x18040f0a8: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v5430;

    // 0x18040f0af: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v5613;

    // 0x18040f0e3: or rax, rsi
    rax = v16441;

    // 0x18040f0e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15531;

    // 0x18040f0ea: or rdx, qword ptr [rbp - 0x98]
    rdx = v14786;

    // 0x18040f0f1: or rdx, qword ptr [rbp - 0x70]
    rdx = v15182;

    // 0x18040f0f5: or rdx, qword ptr [rbp - 0x30]
    rdx = v15685;

    // 0x18040f0f9: or rdx, qword ptr [rbp - 0xa8]
    rdx = v14950;

    // 0x18040f100: mov rcx, rdx
    rcx = v16478;

    // 0x18040f103: mov r13, rdx
    r13 = v16478;

    // 0x18040f106: mov r15, qword ptr [rbp - 0x78]
    r15 = v3494;

    // 0x18040f10a: or rcx, r15
    rcx = v16489;

    // 0x18040f10d: mov r14, qword ptr [rbp - 0x18]
    r14 = v14645;

    // 0x18040f111: or rcx, r14
    rcx = v16491;

    // 0x18040f114: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3037;

    // 0x18040f11b: sub rdx, rax
    rdx = t46;

    // 0x18040f11e: imul rdx, rcx
    rdx = v16509;

    // 0x18040f122: add rdx, rax
    rdx = t47;

    // 0x18040f136: mov r12, qword ptr [rbp - 0x160]
    r12 = v2818;

    // 0x18040f140: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3062;

    // 0x18040f147: sub rcx, rdx
    rcx = t48;

    // 0x18040f154: add rax, rcx
    rax = t49;

    // 0x18040f161: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3166;

    // 0x18040f168: mov r9, r11
    r9 = v16573;

    // 0x18040f16b: xor r9, rdi
    r9 = v16571;

    // 0x18040f172: mov rcx, r9
    rcx = v16584;

    // 0x18040f179: mov r8, r9
    r8 = v16584;

    // 0x18040f18d: xor r11, r10
    r11 = v16613;

    // 0x18040f194: mov rcx, r11
    rcx = v16622;

    // 0x18040f19b: mov rsi, r11
    rsi = v16622;

    // 0x18040f1b6: mov rcx, r14
    rcx = v16498;

    // 0x18040f1b9: mov r10, r14
    r10 = v16498;

    // 0x18040f1d0: sub rdi, rcx
    rdi = v16697;

    // 0x18040f1e0: sub rax, rcx
    rax = v16563;

    // 0x18040f1e3: add rcx, rdx
    rcx = v16544;

    // 0x18040f1ea: sub rax, r8
    rax = v16723;

    // 0x18040f1ed: add rcx, r8
    rcx = v16731;

    // 0x18040f208: add rdx, rax
    rdx = v16761;

    // 0x18040f236: mov r9, qword ptr [rbp - 0x168]
    r9 = v2935;

    // 0x18040f240: mov r14, qword ptr [rbp - 0x338]
    r14 = v3075;

    // 0x18040f247: sub r14, rax
    r14 = t50;

    // 0x18040f254: add r14, rcx
    r14 = t51;

    // 0x18040f257: mov rcx, r10
    rcx = v16682;

    // 0x18040f26f: mov r8, r9
    r8 = v16831;

    // 0x18040f272: mov r12, r9
    r12 = v16831;

    // 0x18040f279: mov r11, rdi
    r11 = v16823;

    // 0x18040f29e: mov r11, r12
    r11 = v16889;

    // 0x18040f2de: add r9, rdx
    r9 = v17058;

    // 0x18040f2f1: sub rsi, rcx
    rsi = v17077;

    // 0x18040f2f7: sub r14, rcx
    r14 = v16853;

    // 0x18040f2fa: add rcx, rax
    rcx = v16833;

    // 0x18040f301: sub r14, r9
    r14 = v17101;

    // 0x18040f304: add rcx, r9
    rcx = v17109;

    // 0x18040f318: add rax, r14
    rax = v17139;

    // 0x18040f322: mov r9, qword ptr [rbp - 0x68]
    r9 = v8733;

    // 0x18040f33d: mov rcx, qword ptr [rbp - 0x230]
    rcx = v8746;

    // 0x18040f378: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8710;

    // 0x18040f44a: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v7125;

    // 0x18040f451: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v7615;

    // 0x18040f489: or r14, r9
    r14 = v17754;

    // 0x18040f491: mov rdx, qword ptr [rbp - 0x238]
    rdx = v9156;

    // 0x18040f4a2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9113;

    // 0x18040f4b1: mov r11, rcx
    r11 = v17802;

    // 0x18040f4bb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3494;

    // 0x18040f4bf: or rcx, qword ptr [rbp - 0x18]
    rcx = v17822;

    // 0x18040f4c7: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3088;

    // 0x18040f4ce: sub r9, r14
    r9 = t52;

    // 0x18040f4d5: imul r9, rcx
    r9 = v17844;

    // 0x18040f4dd: add r14, r9
    r14 = t53;

    // 0x18040f515: mov r13, qword ptr [rbp - 0x10]
    r13 = v17277;

    // 0x18040f52e: mov r10, qword ptr [rbp - 0x318]
    r10 = v6316;

    // 0x18040f535: mov r11, qword ptr [rbp - 0x310]
    r11 = v6450;

    // 0x18040f59f: mov rcx, qword ptr [rbp - 0x288]
    rcx = v8215;

    // 0x18040f5a6: mov rdi, qword ptr [rbp - 0x268]
    rdi = v8479;

    // 0x18040f5b7: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v7804;

    // 0x18040f5be: mov r9, qword ptr [rbp - 0x2a8]
    r9 = v7963;

    // 0x18040f5cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v17802;

    // 0x18040f610: or rax, r11
    rax = v18349;

    // 0x18040f621: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3088;

    // 0x18040f628: imul rdx, rcx
    rdx = t54;

    // 0x18040f62c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15685;

    // 0x18040f630: or rcx, qword ptr [rbp - 0x28]
    rcx = v15531;

    // 0x18040f634: sub rax, r14
    rax = t55;

    // 0x18040f63f: sub rdx, r14
    rdx = t56;

    // 0x18040f642: add r14, rax
    r14 = v17878;

    // 0x18040f645: sub rdx, rax
    rdx = v18396;

    // 0x18040f648: add rax, qword ptr [rbp - 0x68]
    rax = v17863;

    // 0x18040f64c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v17844;

    // 0x18040f650: sub rsi, rax
    rsi = t57;

    // 0x18040f65b: add r14, rdx
    r14 = v18404;

    // 0x18040f65e: sub rsi, rdx
    rsi = v18430;

    // 0x18040f661: mov rdx, rcx
    rdx = v18377;

    // 0x18040f668: mov rax, rcx
    rax = v18377;

    // 0x18040f66b: or rax, qword ptr [rbp - 0x70]
    rax = v15182;

    // 0x18040f677: add rsi, r14
    rsi = v18442;

    // 0x18040f67e: mov rax, qword ptr [rbp - 0x190]
    rax = v3153;

    // 0x18040f685: mov rcx, qword ptr [rbp - 0x350]
    rcx = v3101;

    // 0x18040f68c: sub rax, rcx
    rax = t58;

    // 0x18040f693: add rax, rcx
    rax = v18516;

    // 0x18040f69d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3114;

    // 0x18040f6a4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3166;

    // 0x18040f6ab: sub rdx, rsi
    rdx = v18549;

    // 0x18040f6ae: mov rax, qword ptr [rbp - 0x340]
    rax = v3472;

    // 0x18040f6b5: or rax, qword ptr [rbp - 0x348]
    rax = v3392;

    // 0x18040f6bc: mov rax, qword ptr [rbp - 0x250]
    rax = v9268;

    // 0x18040f6c3: mov rcx, qword ptr [rbp - 0x240]
    rcx = v9486;

    // 0x18040f6df: or rax, qword ptr [rbp - 0x90]
    rax = v16487;

    // 0x18040f6ea: add rax, rsi
    rax = v18551;

    // 0x18040f6f4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5457;

    // 0x18040f707: mov r10, qword ptr [rbp - 0x148]
    r10 = v4957;

    // 0x18040f713: mov r9, qword ptr [rbp - 0x170]
    r9 = v5481;

    // 0x18040f71d: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5497;

    // 0x18040f75b: mov rbx, rdx
    rbx = v18739;

    // 0x18040f765: mov rsi, r10
    rsi = v18644;

    // 0x18040f76d: mov rcx, r9
    rcx = v18657;

    // 0x18040f77c: mov rax, qword ptr [rbp - 0x140]
    rax = v5463;

    // 0x18040f7a1: mov r15, rsi
    r15 = v18761;

    // 0x18040f802: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v8655;

    // 0x18040f809: mov r12, qword ptr [rbp - 0x298]
    r12 = v8868;

    // 0x18040f854: mov rax, qword ptr [rbp - 0x258]
    rax = v9767;

    // 0x18040f85b: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9855;

    // 0x18040f862: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10581;

    // 0x18040f8ac: or r11, rdx
    r11 = v19250;

    // 0x18040f8b4: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5497;

    // 0x18040f8d0: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3140;

    // 0x18040f8da: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17824;

    // 0x18040f8de: imul rsi, rdx
    rsi = v19321;

    // 0x18040f8f6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v18657;

    // 0x18040f900: mov rsi, qword ptr [rbp - 0x138]
    rsi = v12489;

    // 0x18040f907: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14435;

    // 0x18040f919: mov r14, qword ptr [rbp - 0x28]
    r14 = v18843;

    // 0x18040f96b: mov r8, r14
    r8 = v19402;

    // 0x18040f97a: mov r14, r8
    r14 = v19525;

    // 0x18040f984: mov rbx, qword ptr [rbp - 0x148]
    rbx = v18761;

    // 0x18040f9ab: mov r14, qword ptr [rbp - 0x260]
    r14 = v10039;

    // 0x18040f9cf: mov r9, qword ptr [rbp - 0xb8]
    r9 = v14452;

    // 0x18040f9d6: mov r10, qword ptr [rbp - 0x108]
    r10 = v14495;

    // 0x18040f9f2: mov r14, qword ptr [rbp - 0x58]
    r14 = v14203;

    // 0x18040fa01: mov r12, qword ptr [rbp - 0x328]
    r12 = v2673;

    // 0x18040fa08: mov r9, qword ptr [rbp - 0xf0]
    r9 = v15817;

    // 0x18040fa13: mov rcx, qword ptr [rbp - 0x188]
    rcx = v16521;

    // 0x18040fa1f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16784;

    // 0x18040fa28: mov rcx, qword ptr [rbp - 0x160]
    rcx = v17151;

    // 0x18040fa37: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18495;

    // 0x18040fa43: mov rcx, qword ptr [rbp - 0x190]
    rcx = v18530;

    // 0x18040fa57: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v18605;

    // 0x18040fa7a: or rax, r8
    rax = v19813;

    // 0x18040fa8b: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3140;

    // 0x18040fa96: sub rax, r11
    rax = v19836;

    // 0x18040fa99: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14786;

    // 0x18040faa4: sub rsi, r11
    rsi = v19842;

    // 0x18040faa7: add r11, rax
    r11 = v19856;

    // 0x18040faaa: sub rsi, rax
    rsi = v19860;

    // 0x18040faad: add rax, qword ptr [rbp - 0x78]
    rax = v19331;

    // 0x18040fab4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14950;

    // 0x18040fabf: add r11, rsi
    r11 = v19902;

    // 0x18040fac2: sub rdx, rsi
    rdx = v19892;

    // 0x18040faca: add rdx, r11
    rdx = v19906;

    // 0x18040faea: mov rsi, rcx
    rsi = v19900;

    // 0x18040faed: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15253;

    // 0x18040faf4: sub rdx, rax
    rdx = v19961;

    // 0x18040fb04: add rax, qword ptr [rbp - 0x200]
    rax = v2805;

    // 0x18040fb18: mov r8, qword ptr [rbp - 0x70]
    r8 = v15182;

    // 0x18040fb20: add rdx, rcx
    rdx = v19991;

    // 0x18040fb2b: mov rcx, rsi
    rcx = v19959;

    // 0x18040fb2e: or rcx, rdi
    rcx = v19854;

    // 0x18040fb5e: add rcx, rdx
    rcx = v20053;

    // 0x18040fb65: sub rdx, rcx
    rdx = v20049;

    // 0x18040fb68: mov rsi, rdx
    rsi = v20067;

    // 0x18040fb75: add rdx, rsi
    rdx = v20077;

    // 0x18040fb7d: add rax, qword ptr [rbp - 0x168]
    rax = v2935;

    // 0x18040fb84: add rax, rcx
    rax = v20091;

    // 0x18040fb87: add rax, rdx
    rax = v20099;

    // 0x18040fba1: pop rbp
    rbp = v2057;

    // 0x1803ee434: mov rsp, r12
    rsp = v19702;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19717;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19730;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19743;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19756;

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
    rsi = v19769;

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
    rax = v19790;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v19926;

    // 0x180198963: mov rdi, rcx
    rdi = v20173;

    // 0x180198970: mov r8, rcx
    r8 = v20173;

    // 0x180198977: mov r14, r8
    r14 = v20311;

    // 0x18019897e: mov rcx, r8
    rcx = v20311;

    // 0x180198988: mov rsi, rdx
    rsi = v20175;

    // 0x180198992: xor r14, rdi
    r14 = 0x913ce946f7ef323c;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v20412;

    // 0x18000fb7c: mov r9, rcx
    r9 = v20376;

    // 0x18000fb89: mov rdx, r8
    rdx = v20429;

    // 0x18000fb90: mov r10, rdx
    r10 = v20508;

    // 0x18000fb97: mov rcx, rdx
    rcx = v20508;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v20563;

    // 0x18000fc04: mov rax, r10
    rax = v20600;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t59;
    *(uint8_t*)0x7fff001fee4e = t60;
    *(uint8_t*)0x7fff001fee4d = t61;
    *(uint8_t*)0x7fff001fee4c = t62;
    *(uint8_t*)0x7fff001fee4b = t63;
    *(uint8_t*)0x7fff001fee4a = t64;
    *(uint8_t*)0x7fff001fee49 = t65;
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
    *(uint8_t*)0x7fff001fee7f = t66;
    *(uint8_t*)0x7fff001fee7e = t67;
    *(uint8_t*)0x7fff001fee7d = t68;
    *(uint8_t*)0x7fff001fee7c = t69;
    *(uint8_t*)0x7fff001fee7b = t70;
    *(uint8_t*)0x7fff001fee7a = t71;
    *(uint8_t*)0x7fff001fee79 = t72;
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
    *(uint8_t*)0x7fff001fee27 = t73;
    *(uint8_t*)0x7fff001fee26 = t74;
    *(uint8_t*)0x7fff001fee25 = t75;
    *(uint8_t*)0x7fff001fee24 = t76;
    *(uint8_t*)0x7fff001fee23 = t77;
    *(uint8_t*)0x7fff001fee22 = t78;
    *(uint8_t*)0x7fff001fee21 = t79;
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
    *(uint8_t*)0x7fff001feebf = t80;
    *(uint8_t*)0x7fff001feebe = t81;
    *(uint8_t*)0x7fff001feebd = t82;
    *(uint8_t*)0x7fff001feebc = t83;
    *(uint8_t*)0x7fff001feebb = t84;
    *(uint8_t*)0x7fff001feeba = t85;
    *(uint8_t*)0x7fff001feeb9 = t86;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t87;
    *(uint8_t*)0x7fff001feec6 = t88;
    *(uint8_t*)0x7fff001feec5 = t89;
    *(uint8_t*)0x7fff001feec4 = t90;
    *(uint8_t*)0x7fff001feec3 = t91;
    *(uint8_t*)0x7fff001feec2 = t92;
    *(uint8_t*)0x7fff001feec1 = t93;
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
    *(uint8_t*)0x7fff001feee7 = t94;
    *(uint8_t*)0x7fff001feee6 = t95;
    *(uint8_t*)0x7fff001feee5 = t96;
    *(uint8_t*)0x7fff001feee4 = t97;
    *(uint8_t*)0x7fff001feee3 = t98;
    *(uint8_t*)0x7fff001feee2 = t99;
    *(uint8_t*)0x7fff001feee1 = t100;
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
    *(uint8_t*)0x7fff001feeff = t101;
    *(uint8_t*)0x7fff001feefe = t102;
    *(uint8_t*)0x7fff001feefd = t103;
    *(uint8_t*)0x7fff001feefc = t104;
    *(uint8_t*)0x7fff001feefb = t105;
    *(uint8_t*)0x7fff001feefa = t106;
    *(uint8_t*)0x7fff001feef9 = t107;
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
    *(uint8_t*)0x7fff001fef0f = t108;
    *(uint8_t*)0x7fff001fef0e = t109;
    *(uint8_t*)0x7fff001fef0d = t110;
    *(uint8_t*)0x7fff001fef0c = t111;
    *(uint8_t*)0x7fff001fef0b = t112;
    *(uint8_t*)0x7fff001fef0a = t113;
    *(uint8_t*)0x7fff001fef09 = t114;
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
    *(uint8_t*)0x7fff001fef37 = t115;
    *(uint8_t*)0x7fff001fef36 = t116;
    *(uint8_t*)0x7fff001fef35 = t117;
    *(uint8_t*)0x7fff001fef34 = t118;
    *(uint8_t*)0x7fff001fef33 = t119;
    *(uint8_t*)0x7fff001fef32 = t120;
    *(uint8_t*)0x7fff001fef31 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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
    *(uint8_t*)0x7fff001fef7f = t129;
    *(uint8_t*)0x7fff001fef7e = t130;
    *(uint8_t*)0x7fff001fef7d = t131;
    *(uint8_t*)0x7fff001fef7c = t132;
    *(uint8_t*)0x7fff001fef7b = t133;
    *(uint8_t*)0x7fff001fef7a = t134;
    *(uint8_t*)0x7fff001fef79 = t135;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t136;
    *(uint8_t*)0x7fff001fefbe = t137;
    *(uint8_t*)0x7fff001fefbd = t138;
    *(uint8_t*)0x7fff001fefbc = t139;
    *(uint8_t*)0x7fff001fefbb = t140;
    *(uint8_t*)0x7fff001fefba = t141;
    *(uint8_t*)0x7fff001fefb9 = t142;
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

    // 0x1803afd3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800dc515: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800dc523: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800dc538: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18040ca40: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18040ca4f: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0xb;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0x8;
    *(uint8_t*)0x7fff001fec34 = 0x55;
    *(uint8_t*)0x7fff001fec33 = 0xdf;
    *(uint8_t*)0x7fff001fec32 = 0x92;
    *(uint8_t*)0x7fff001fec31 = 0x98;
    *(uint64_t*)0x7fff001fec30 = v2805;

    // 0x18040ca77: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf0d693e61dbb429e;

    // 0x18040ca80: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x18040ca91: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2863;

    // 0x18040cab8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xbfad0d8ec35ba666;

    // 0x18040cac2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2920;

    // 0x18040cad5: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xfd;
    *(uint8_t*)0x7fff001fec5b = 0x80;
    *(uint8_t*)0x7fff001fec5a = 0x20;
    *(uint8_t*)0x7fff001fec59 = 0x36;
    *(uint64_t*)0x7fff001fec58 = v2939;

    // 0x18040cadc: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v2935;

    // 0x18040cb09: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x18040cb0d: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x7f;
    *(uint8_t*)0x7fff001feb0c = 0xff;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x1f;
    *(uint8_t*)0x7fff001feb09 = 0xee;
    *(uint64_t*)0x7fff001feb08 = v2673;

    // 0x18040cb19: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t143;
    *(uint8_t*)0x7fff001fecae = t144;
    *(uint8_t*)0x7fff001fecad = t145;
    *(uint8_t*)0x7fff001fecac = t146;
    *(uint8_t*)0x7fff001fecab = t147;
    *(uint8_t*)0x7fff001fecaa = t148;
    *(uint8_t*)0x7fff001feca9 = t149;
    *(uint64_t*)0x7fff001feca8 = v3037;

    // 0x18040cb2c: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = t150;
    *(uint8_t*)0x7fff001feb06 = t151;
    *(uint8_t*)0x7fff001feb05 = t152;
    *(uint8_t*)0x7fff001feb04 = t153;
    *(uint8_t*)0x7fff001feb03 = t154;
    *(uint8_t*)0x7fff001feb02 = t155;
    *(uint8_t*)0x7fff001feb01 = t156;
    *(uint64_t*)0x7fff001feb00 = v3062;

    // 0x18040cb3b: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t157;
    *(uint8_t*)0x7fff001feafe = t158;
    *(uint8_t*)0x7fff001feafd = t159;
    *(uint8_t*)0x7fff001feafc = t160;
    *(uint8_t*)0x7fff001feafb = t161;
    *(uint8_t*)0x7fff001feafa = t162;
    *(uint8_t*)0x7fff001feaf9 = t163;
    *(uint64_t*)0x7fff001feaf8 = v3075;

    // 0x18040cb4a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t164;
    *(uint8_t*)0x7fff001fec46 = t165;
    *(uint8_t*)0x7fff001fec45 = t166;
    *(uint8_t*)0x7fff001fec44 = t167;
    *(uint8_t*)0x7fff001fec43 = t168;
    *(uint8_t*)0x7fff001fec42 = t169;
    *(uint8_t*)0x7fff001fec41 = t170;
    *(uint64_t*)0x7fff001fec40 = v3088;

    // 0x18040cb59: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t171;
    *(uint8_t*)0x7fff001feae6 = t172;
    *(uint8_t*)0x7fff001feae5 = t173;
    *(uint8_t*)0x7fff001feae4 = t174;
    *(uint8_t*)0x7fff001feae3 = t175;
    *(uint8_t*)0x7fff001feae2 = t176;
    *(uint8_t*)0x7fff001feae1 = t177;
    *(uint64_t*)0x7fff001feae0 = v3101;

    // 0x18040cb68: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3114;

    // 0x18040cb77: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t178;
    *(uint8_t*)0x7fff001feb16 = t179;
    *(uint8_t*)0x7fff001feb15 = t180;
    *(uint8_t*)0x7fff001feb14 = t181;
    *(uint8_t*)0x7fff001feb13 = t182;
    *(uint8_t*)0x7fff001feb12 = t183;
    *(uint8_t*)0x7fff001feb11 = t184;
    *(uint64_t*)0x7fff001feb10 = v3127;

    // 0x18040cb86: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3140;

    // 0x18040cb95: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3153;

    // 0x18040cc3a: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x96;
    *(uint8_t*)0x7fff001feb2e = 0x94;
    *(uint8_t*)0x7fff001feb2d = 0x6a;
    *(uint8_t*)0x7fff001feb2c = 0x1c;
    *(uint8_t*)0x7fff001feb2b = 0xa3;
    *(uint8_t*)0x7fff001feb2a = 0x8e;
    *(uint8_t*)0x7fff001feb29 = 0xd;
    *(uint64_t*)0x7fff001feb28 = v3266;

    // 0x18040cc6d: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3392;

    // 0x18040ccb4: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3472;

    // 0x18040cd83: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x45;
    *(uint8_t*)0x7fff001feb46 = 0x4;
    *(uint8_t*)0x7fff001feb45 = 0x23;
    *(uint8_t*)0x7fff001feb44 = 0xbc;
    *(uint8_t*)0x7fff001feb43 = 0x43;
    *(uint8_t*)0x7fff001feb42 = 0xe4;
    *(uint8_t*)0x7fff001feb41 = 0x8f;
    *(uint64_t*)0x7fff001feb40 = v3628;

    // 0x18040cde6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040cec0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4071;

    // 0x18040cf3c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4230;

    // 0x18040cfb3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4381;

    // 0x18040d02a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4532;

    // 0x18040d0a1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4683;

    // 0x18040d0cf: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xed;
    *(uint64_t*)0x7fff001febb0 = v4762;

    // 0x18040d11a: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x81;
    *(uint8_t*)0x7fff001febbe = 0x1c;
    *(uint8_t*)0x7fff001febbd = 0xef;
    *(uint8_t*)0x7fff001febbc = 0x4b;
    *(uint8_t*)0x7fff001febbb = 0x27;
    *(uint8_t*)0x7fff001febba = 0xbd;
    *(uint8_t*)0x7fff001febb9 = 0x94;
    *(uint64_t*)0x7fff001febb8 = v4841;

    // 0x18040d125: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4860;

    // 0x18040d155: cmp eax, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040d15d: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4901;

    // 0x18040d172: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v4957;

    // 0x18040d187: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v3166;

    // 0x18040d192: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d1ca: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3494;

    // 0x18040d1df: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4722;

    // 0x18040d1fb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xed;
    *(uint64_t*)0x7fff001feb30 = v5147;

    // 0x18040d209: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5174;

    // 0x18040d210: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x18040d21f: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x37;
    *(uint8_t*)0x7fff001feb52 = 0x9;
    *(uint8_t*)0x7fff001feb51 = 0x30;
    *(uint64_t*)0x7fff001feb50 = v5202;

    // 0x18040d23b: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v5245;

    // 0x18040d24f: cmp eax, edi
    *(bytes<0>*)<sym> = 0xc;

    // 0x18040d263: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d265: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5006;

    // 0x18040d2cd: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x7f;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x1f;
    *(uint8_t*)0x7fff001feb49 = 0xed;
    *(uint64_t*)0x7fff001feb48 = v5430;

    // 0x18040d2e7: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5463;

    // 0x18040d309: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5507;

    // 0x18040d313: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5529;

    // 0x18040d346: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5613;

    // 0x18040d35d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v5481;

    // 0x18040d375: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v5457;

    // 0x18040d37f: mov dword ptr [rbp - 0x1b8], ebx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x18040d3a9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3af: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3cb: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3d2: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3e6: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x2;
    *(uint8_t*)0x7fff001feb81 = 0x17;
    *(uint64_t*)0x7fff001feb80 = v5848;

    // 0x18040d414: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5497;

    // 0x18040d42e: mov dword ptr [rbp - 0x1bc], r10d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x18040d43c: mov dword ptr [rbp - 0x1b4], r15d
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x18040d446: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d44e: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d479: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d47f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x203d;

    // 0x18040d4be: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v6133;

    // 0x18040d4d9: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d4f1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d54b: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xed;
    *(uint64_t*)0x7fff001feb18 = v6316;

    // 0x18040d5a0: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v6431;

    // 0x18040d5ac: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v6450;

    // 0x18040d5f0: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6081;

    // 0x18040d5f6: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x18040d626: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6633;

    // 0x18040d62d: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d65f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6715;

    // 0x18040d66e: cmp dword ptr [rbp - 0x108], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d68a: mov dword ptr [rbp - 0x1cc], r8d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x18040d691: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d69a: mov dword ptr [rbp - 0x1c8], r14d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x18040d6d1: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6881;

    // 0x18040d6e2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d6e8: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6912;

    // 0x18040d6f2: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d70a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d731: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x18040d767: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x3;
    *(uint8_t*)0x7fff001feb61 = 0xcf;
    *(uint64_t*)0x7fff001feb60 = v7125;

    // 0x18040d776: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7085;

    // 0x18040d78a: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x18040d7b7: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x30aa9;

    // 0x18040d7c0: cmp edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d804: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d813: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d823: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x18040d831: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18040d853: cmp dword ptr [rbp - 8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d87f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d88a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d8d8: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v7615;

    // 0x18040d8f2: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d90a: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d964: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x7f;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x1f;
    *(uint8_t*)0x7fff001feb71 = 0xed;
    *(uint64_t*)0x7fff001feb70 = v7804;

    // 0x18040d98b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7864;

    // 0x18040d998: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7886;

    // 0x18040d9a2: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18040d9b5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7924;

    // 0x18040d9c4: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7963;

    // 0x18040d9e0: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v7559;

    // 0x18040d9ed: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7850;

    // 0x18040d9fc: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7573;

    // 0x18040da2d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da3a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da59: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da60: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da70: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x6;
    *(uint8_t*)0x7fff001feba9 = 0xa0;
    *(uint64_t*)0x7fff001feba8 = v8215;

    // 0x18040daad: mov dword ptr [rbp - 0x1a8], r11d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x18040dac3: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040daca: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040daf5: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dafc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x2e17d;

    // 0x18040db26: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8479;

    // 0x18040db40: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18040db55: cmp edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dbc2: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xed;
    *(uint64_t*)0x7fff001feb78 = v8655;

    // 0x18040dbfb: mov dword ptr [rbp - 0x1c0], edx
    *(uint8_t*)0x7fff001fec73 = 0x4d;
    *(uint8_t*)0x7fff001fec72 = 0x88;
    *(uint8_t*)0x7fff001fec71 = 0x1;
    *(uint8_t*)0x7fff001fec70 = 0x18;
    *(uint32_t*)0x7fff001fec70 = 0x4d880118;

    // 0x18040dc06: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x4d;
    *(uint8_t*)0x7fff001fec02 = 0x88;
    *(uint8_t*)0x7fff001fec01 = 0x1;
    *(uint64_t*)0x7fff001fec00 = v8746;

    // 0x18040dc1e: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x9;
    *(uint64_t*)0x7fff001fec18 = v8780;

    // 0x18040dc31: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8710;

    // 0x18040dc38: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x13;
    *(uint8_t*)0x7fff001fec94 = 0x62;
    *(uint32_t*)0x7fff001fec94 = 0x1362;

    // 0x18040dc41: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8802;

    // 0x18040dc56: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8868;

    // 0x18040dc77: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x18040dca0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dca6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dcc1: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe00;

    // 0x18040dcc7: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x118;

    // 0x18040dd0f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v8733;

    // 0x18040dd16: mov dword ptr [rbp - 0x1c4], ebx
    *(uint8_t*)0x7fff001fec6f = 0x66;
    *(uint8_t*)0x7fff001fec6e = 0xf4;
    *(uint8_t*)0x7fff001fec6d = 0xfe;
    *(uint8_t*)0x7fff001fec6c = 0x98;
    *(uint32_t*)0x7fff001fec6c = 0x66f4fe98;

    // 0x18040dd22: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x66;
    *(uint8_t*)0x7fff001febfa = 0xf4;
    *(uint8_t*)0x7fff001febf9 = 0xfe;
    *(uint64_t*)0x7fff001febf8 = v9156;

    // 0x18040dd31: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v9179;

    // 0x18040dd44: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v9113;

    // 0x18040dd4f: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x33;
    *(uint8_t*)0x7fff001fec8c = 0x7a;
    *(uint32_t*)0x7fff001fec8c = 0x337a;

    // 0x18040dd67: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x44;
    *(uint8_t*)0x7fff001febe2 = 0x79;
    *(uint8_t*)0x7fff001febe1 = 0x4e;
    *(uint64_t*)0x7fff001febe0 = v9268;

    // 0x18040dda2: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dda9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040ddc7: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffffbaf0;

    // 0x18040ddce: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x123ef;

    // 0x18040ddfd: mov qword ptr [rbp - 0x240], r10
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9486;

    // 0x18040de10: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18040de28: cmp esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040de6f: cmp eax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040de85: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dec5: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xed;
    *(uint64_t*)0x7fff001febd8 = v9767;

    // 0x18040decf: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9786;

    // 0x18040df14: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x4c;
    *(uint8_t*)0x7fff001febee = 0xa3;
    *(uint8_t*)0x7fff001febed = 0xba;
    *(uint8_t*)0x7fff001febec = 0x3d;
    *(uint8_t*)0x7fff001febeb = 0x6a;
    *(uint8_t*)0x7fff001febea = 0x65;
    *(uint8_t*)0x7fff001febe9 = 0xfe;
    *(uint64_t*)0x7fff001febe8 = v9855;

    // 0x18040df37: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xfd;
    *(uint8_t*)0x7fff001fec0b = 0x80;
    *(uint8_t*)0x7fff001fec0a = 0x20;
    *(uint8_t*)0x7fff001fec09 = 0x36;
    *(uint64_t*)0x7fff001fec08 = v9878;

    // 0x18040dfa9: mov qword ptr [rbp - 0x260], r10
    *(uint8_t*)0x7fff001febd7 = 0xe3;
    *(uint8_t*)0x7fff001febd6 = 0xe;
    *(uint8_t*)0x7fff001febd5 = 0x24;
    *(uint8_t*)0x7fff001febd4 = 0x29;
    *(uint8_t*)0x7fff001febd3 = 0xda;
    *(uint8_t*)0x7fff001febd2 = 0x17;
    *(uint8_t*)0x7fff001febd1 = 0xbb;
    *(uint64_t*)0x7fff001febd0 = v10039;

    // 0x18040e009: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10168;

    // 0x18040e04f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10265;

    // 0x18040e063: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10324;

    // 0x18040e0b4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10500;

    // 0x18040e0bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10521;

    // 0x18040e0cd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10542;

    // 0x18040e0e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10581;

    // 0x18040e11c: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10643;

    // 0x18040e12d: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10675;

    // 0x18040e13a: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10705;

    // 0x18040e140: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x1;
    *(uint8_t*)0x7fff001fed24 = 0x18;
    *(uint32_t*)0x7fff001fed24 = 0x118;

    // 0x18040e149: mov dword ptr [rbp - 0x198], r14d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x18040e153: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v10751;

    // 0x18040e15d: mov dword ptr [rbp - 0x178], r8d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x1;
    *(uint32_t*)0x7fff001fecb8 = 0x118;

    // 0x18040e166: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x4;
    *(uint8_t*)0x7fff001fed21 = 0x8;
    *(uint8_t*)0x7fff001fed20 = 0x55;
    *(uint32_t*)0x7fff001fed20 = 0x40855;

    // 0x18040e17e: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e18e: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10835;

    // 0x18040e19b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10856;

    // 0x18040e1a4: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1af: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1bc: cmp dword ptr [rbp - 0x128], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1cc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1f8: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1fd: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11009;

    // 0x18040e206: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e20c: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18040e25a: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e260: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18040e268: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e286: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x18040e2c3: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e2cf: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e322: cmp dword ptr [rbp - 0x130], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e332: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11487;

    // 0x18040e3e9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x118;

    // 0x18040e430: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e446: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11962;

    // 0x18040e459: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x230;

    // 0x18040e45f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x4073d;

    // 0x18040e494: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18040e4b1: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18040e4d3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12190;

    // 0x18040e564: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x66;
    *(uint8_t*)0x7fff001fed02 = 0xf6;
    *(uint8_t*)0x7fff001fed01 = 0xd2;
    *(uint64_t*)0x7fff001fed00 = v12441;

    // 0x18040e57c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12471;

    // 0x18040e583: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x4a;
    *(uint8_t*)0x7fff001fecfa = 0x8c;
    *(uint8_t*)0x7fff001fecf9 = 0x6;
    *(uint64_t*)0x7fff001fecf8 = v12489;

    // 0x18040e5ac: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v12551;

    // 0x18040e5b6: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12581;

    // 0x18040e5bd: and dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18040e5c6: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12611;

    // 0x18040e5cf: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint8_t*)0x7fff001fedf8 = 0x98;
    *(uint32_t*)0x7fff001fedf8 = 0xfe98;

    // 0x18040e5d2: and dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18040e5d7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12655;

    // 0x18040e5de: mov dword ptr [rbp - 0x3c], r9d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0xfe;
    *(uint8_t*)0x7fff001fedf4 = 0x98;
    *(uint32_t*)0x7fff001fedf4 = 0xfe98;

    // 0x18040e5e5: mov dword ptr [rbp - 8], r11d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x3;
    *(uint8_t*)0x7fff001fee29 = 0x2a;
    *(uint32_t*)0x7fff001fee28 = 0x32aef;

    // 0x18040e613: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12727;

    // 0x18040e61a: cmp dword ptr [rbp - 0x1a0], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e636: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18040e645: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v12802;

    // 0x18040e64e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e655: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e661: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e66a: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18040e672: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6a2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6a7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12972;

    // 0x18040e6b0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6b6: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18040e6ec: cmp dword ptr [rbp - 0x1b8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6f6: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18040e702: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e709: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18040e745: mov dword ptr [rbp - 0x114], r13d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18040e765: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18040e76e: cmp dword ptr [rbp - 0x1ac], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e778: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18040e787: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e78c: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18040e7a2: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x18040e7ad: mov dword ptr [rbp - 0x118], r10d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18040e7ea: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e7f1: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18040e89f: cmp r13d, edx
    *(bytes<0>*)<sym> = 0xfe98;

    // 0x18040e8ae: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e912: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x5820;

    // 0x18040e91b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x22c57;

    // 0x18040ea0a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0xc5;
    *(uint8_t*)0x7fff001feddd = 0x48;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0xb9;
    *(uint8_t*)0x7fff001fedda = 0xb;
    *(uint8_t*)0x7fff001fedd9 = 0x3b;
    *(uint64_t*)0x7fff001fedd8 = v14203;

    // 0x18040eacd: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14435;

    // 0x18040eadb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x76;
    *(uint8_t*)0x7fff001fed7a = 0xbe;
    *(uint8_t*)0x7fff001fed79 = 0x8e;
    *(uint64_t*)0x7fff001fed78 = v14452;

    // 0x18040eafa: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14495;

    // 0x18040eb46: cmp r8, rax
    *(bytes<0>*)<sym> = 0x89249d96bfaa1347;

    // 0x18040eb7c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14645;

    // 0x18040ebdc: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xef;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0xa5;
    *(uint8_t*)0x7fff001fed34 = 0xd8;
    *(uint8_t*)0x7fff001fed33 = 0x35;
    *(uint8_t*)0x7fff001fed32 = 0xfa;
    *(uint8_t*)0x7fff001fed31 = 0xc5;
    *(uint64_t*)0x7fff001fed30 = v14766;

    // 0x18040ebe8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14786;

    // 0x18040ec77: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14950;

    // 0x18040ec91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde060236c0d0e2b6;

    // 0x18040ecd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3eda71b8a6f89f1f;

    // 0x18040ed1b: mov qword ptr [r15 + rcx], r14
    *(uint64_t*)0x7fff001fed58 = v15128;

    // 0x18040ed33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7fc684c18e901eb;

    // 0x18040ed45: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15182;

    // 0x18040ed78: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x93;
    *(uint8_t*)0x7fff001fed3e = 0x65;
    *(uint8_t*)0x7fff001fed3d = 0x40;
    *(uint8_t*)0x7fff001fed3c = 0x3b;
    *(uint8_t*)0x7fff001fed3b = 0x38;
    *(uint8_t*)0x7fff001fed3a = 0xb;
    *(uint8_t*)0x7fff001fed39 = 0xd3;
    *(uint64_t*)0x7fff001fed38 = v15253;

    // 0x18040ee6d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v15531;

    // 0x18040eeba: cmp r14, rcx
    *(bytes<0>*)<sym> = t185;

    // 0x18040eeef: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v15685;

    // 0x18040ef3d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0x55;
    *(uint8_t*)0x7fff001fed45 = 0x16;
    *(uint8_t*)0x7fff001fed44 = 0xbd;
    *(uint8_t*)0x7fff001fed43 = 0x20;
    *(uint8_t*)0x7fff001fed42 = 0x57;
    *(uint8_t*)0x7fff001fed41 = 0xed;
    *(uint64_t*)0x7fff001fed40 = v15817;

    // 0x18040efb3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efc7: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efd1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efe8: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x330a7d4c;

    // 0x18040effa: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f02a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f044: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f073: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f07e: cmp r15d, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f08b: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f125: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t186;
    *(uint8_t*)0x7fff001fecae = t187;
    *(uint8_t*)0x7fff001fecad = t188;
    *(uint8_t*)0x7fff001fecac = t189;
    *(uint8_t*)0x7fff001fecab = t190;
    *(uint8_t*)0x7fff001fecaa = t191;
    *(uint8_t*)0x7fff001feca9 = t192;
    *(uint64_t*)0x7fff001feca8 = v16521;

    // 0x18040f201: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16487;

    // 0x18040f20b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x1e;
    *(uint8_t*)0x7fff001fedd6 = 0x8f;
    *(uint8_t*)0x7fff001fedd5 = 0xc7;
    *(uint8_t*)0x7fff001fedd4 = 0xa7;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0x69;
    *(uint8_t*)0x7fff001fedd1 = 0x83;
    *(uint64_t*)0x7fff001fedd0 = v16784;

    // 0x18040f288: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x18040f2b2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18040f2bc: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x30;

    // 0x18040f31b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x80;
    *(uint8_t*)0x7fff001fecd2 = 0x31;
    *(uint8_t*)0x7fff001fecd1 = 0xdd;
    *(uint64_t*)0x7fff001fecd0 = v17151;

    // 0x18040f386: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfa77fee8;

    // 0x18040f393: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v17320;

    // 0x18040f3a0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f3a9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v17369;

    // 0x18040f3b1: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17277;

    // 0x18040f3bc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfd880118;

    // 0x18040f3ce: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfeeffe00;

    // 0x18040f3fc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xfffffff7;

    // 0x18040f405: test r15d, r15d
    *(bytes<0>*)<sym> = 0x9;

    // 0x18040f414: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f41d: cmp dword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f42d: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0xa;

    // 0x18040f43a: test ebx, ebx
    *(bytes<0>*)<sym> = 0xa;

    // 0x18040f448: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18040f4b4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17802;

    // 0x18040f4c3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v17824;

    // 0x18040f4d1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t193;
    *(uint8_t*)0x7fff001fedb6 = t194;
    *(uint8_t*)0x7fff001fedb5 = t195;
    *(uint8_t*)0x7fff001fedb4 = t196;
    *(uint8_t*)0x7fff001fedb3 = t197;
    *(uint8_t*)0x7fff001fedb2 = t198;
    *(uint8_t*)0x7fff001fedb1 = t199;
    *(uint64_t*)0x7fff001fedb0 = v17844;

    // 0x18040f4d9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t200;
    *(uint8_t*)0x7fff001fedce = t201;
    *(uint8_t*)0x7fff001fedcd = t202;
    *(uint8_t*)0x7fff001fedcc = t203;
    *(uint8_t*)0x7fff001fedcb = t204;
    *(uint8_t*)0x7fff001fedca = t205;
    *(uint8_t*)0x7fff001fedc9 = t206;
    *(uint64_t*)0x7fff001fedc8 = v17863;

    // 0x18040f50b: cmp dword ptr [rbp - 4], ecx
    *(bytes<0>*)<sym> = 0xf90b0168;

    // 0x18040f528: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f54a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfb1523ef;

    // 0x18040f55d: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x3d7baf0;

    // 0x18040f584: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xfffffff4;

    // 0x18040f59c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f5e8: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18040f5f3: cmp r8d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x11;

    // 0x18040f664: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18377;

    // 0x18040f66f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18473;

    // 0x18040f67a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t207;
    *(uint8_t*)0x7fff001fedb6 = t208;
    *(uint8_t*)0x7fff001fedb5 = t209;
    *(uint8_t*)0x7fff001fedb4 = t210;
    *(uint8_t*)0x7fff001fedb3 = t211;
    *(uint8_t*)0x7fff001fedb2 = t212;
    *(uint8_t*)0x7fff001fedb1 = t213;
    *(uint64_t*)0x7fff001fedb0 = v18495;

    // 0x18040f696: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t214;
    *(uint8_t*)0x7fff001feca6 = t215;
    *(uint8_t*)0x7fff001feca5 = t216;
    *(uint8_t*)0x7fff001feca4 = t217;
    *(uint8_t*)0x7fff001feca3 = t218;
    *(uint8_t*)0x7fff001feca2 = t219;
    *(uint8_t*)0x7fff001feca1 = t220;
    *(uint64_t*)0x7fff001feca0 = v18530;

    // 0x18040f6d1: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0xc9;
    *(uint8_t*)0x7fff001fee2e = 0x61;
    *(uint8_t*)0x7fff001fee2d = 0x4e;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint32_t*)0x7fff001fee2c = 0xc9614eff;

    // 0x18040f6ed: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18605;

    // 0x18040f72b: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18040f75e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18739;

    // 0x18040f770: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18657;

    // 0x18040f777: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f789: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f793: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18824;

    // 0x18040f79d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18843;

    // 0x18040f7a4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18761;

    // 0x18040f7b3: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18040f7bd: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7cc: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7fc: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f831: test r13d, r13d
    *(bytes<0>*)<sym> = 0x1;

    // 0x18040f83d: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f84a: cmp ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f869: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0xa3;
    *(uint8_t*)0x7fff001fed5d = 0xba;
    *(uint8_t*)0x7fff001fed5c = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v19124;

    // 0x18040f86f: cmp dword ptr [rbp - 0x140], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f881: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f8e2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xf5;
    *(uint8_t*)0x7fff001fedba = 0xed;
    *(uint8_t*)0x7fff001fedb9 = 0xe8;
    *(uint64_t*)0x7fff001fedb8 = v19331;

    // 0x18040f8fd: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f912: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x7c;
    *(uint8_t*)0x7fff001fee19 = 0x6;
    *(uint32_t*)0x7fff001fee18 = 0x5e7c0625;

    // 0x18040f926: cmp r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x1f0203d;

    // 0x18040f93f: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f95e: mov dword ptr [rbp - 0x140], ebx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x12;

    // 0x18040f973: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f99a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f9c8: cmp dword ptr [rbp - 0x140], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f9f6: mov dword ptr [r10 + r14], r9d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x24;

    // 0x18040f9fe: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x12;

    // 0x18040fa0f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0x55;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0xbd;
    *(uint8_t*)0x7fff001fee43 = 0x20;
    *(uint8_t*)0x7fff001fee42 = 0x57;
    *(uint8_t*)0x7fff001fee41 = 0xed;
    *(uint64_t*)0x7fff001fee40 = v19704;

    // 0x18040fa1a: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
    *(uint64_t*)0x7fff001fee78 = v19717;

    // 0x18040fa23: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x1e;
    *(uint8_t*)0x7fff001feebe = 0x8f;
    *(uint8_t*)0x7fff001feebd = 0xc7;
    *(uint8_t*)0x7fff001feebc = 0xa7;
    *(uint8_t*)0x7fff001feebb = 0x1;
    *(uint8_t*)0x7fff001feeba = 0x69;
    *(uint8_t*)0x7fff001feeb9 = 0x83;
    *(uint64_t*)0x7fff001feeb8 = v19730;

    // 0x18040fa2f: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xdd;
    *(uint64_t*)0x7fff001feec0 = v19743;

    // 0x18040fa3b: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t228;
    *(uint8_t*)0x7fff001fef0e = t229;
    *(uint8_t*)0x7fff001fef0d = t230;
    *(uint8_t*)0x7fff001fef0c = t231;
    *(uint8_t*)0x7fff001fef0b = t232;
    *(uint8_t*)0x7fff001fef0a = t233;
    *(uint8_t*)0x7fff001fef09 = t234;
    *(uint64_t*)0x7fff001fef08 = v19756;

    // 0x18040fa4a: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
    *(uint64_t*)0x7fff001fef60 = v19769;

    // 0x18040fa5e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19790;

    // 0x18040facd: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v19926;

    // 0x18040fb23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v20005;

    // 0x1803ee437: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee43c;

    // 0x1803ee444: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee449;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t242;
    *(uint8_t*)0x7fff001feff6 = t243;
    *(uint8_t*)0x7fff001feff5 = t244;
    *(uint8_t*)0x7fff001feff4 = t245;
    *(uint8_t*)0x7fff001feff3 = t246;
    *(uint8_t*)0x7fff001feff2 = t247;
    *(uint8_t*)0x7fff001feff1 = t248;
    *(uint64_t*)0x7fff001feff0 = v20181;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t249;
    *(uint8_t*)0x7fff001fefee = t250;
    *(uint8_t*)0x7fff001fefed = t251;
    *(uint8_t*)0x7fff001fefec = t252;
    *(uint8_t*)0x7fff001fefeb = t253;
    *(uint8_t*)0x7fff001fefea = t254;
    *(uint8_t*)0x7fff001fefe9 = t255;
    *(uint64_t*)0x7fff001fefe8 = v20185;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t256;
    *(uint8_t*)0x7fff001fefe6 = t257;
    *(uint8_t*)0x7fff001fefe5 = t258;
    *(uint8_t*)0x7fff001fefe4 = t259;
    *(uint8_t*)0x7fff001fefe3 = t260;
    *(uint8_t*)0x7fff001fefe2 = t261;
    *(uint8_t*)0x7fff001fefe1 = t262;
    *(uint64_t*)0x7fff001fefe0 = v20201;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t263;
    *(uint8_t*)0x7fff001fefde = t264;
    *(uint8_t*)0x7fff001fefdd = t265;
    *(uint8_t*)0x7fff001fefdc = t266;
    *(uint8_t*)0x7fff001fefdb = t267;
    *(uint8_t*)0x7fff001fefda = t268;
    *(uint8_t*)0x7fff001fefd9 = t269;
    *(uint64_t*)0x7fff001fefd8 = v20159;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t270;
    *(uint8_t*)0x7fff001fefd6 = t271;
    *(uint8_t*)0x7fff001fefd5 = t272;
    *(uint8_t*)0x7fff001fefd4 = t273;
    *(uint8_t*)0x7fff001fefd3 = t274;
    *(uint8_t*)0x7fff001fefd2 = t275;
    *(uint8_t*)0x7fff001fefd1 = t276;
    *(uint64_t*)0x7fff001fefd0 = v20193;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint8_t*)0x7fff001fefa3 = 0x80;
    *(uint8_t*)0x7fff001fefa2 = 0x31;
    *(uint8_t*)0x7fff001fefa1 = 0xdd;
    *(uint64_t*)0x7fff001fefa0 = v20340;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x1e;
    *(uint8_t*)0x7fff001fef9e = 0x8f;
    *(uint8_t*)0x7fff001fef9d = 0xc7;
    *(uint8_t*)0x7fff001fef9c = 0xa7;
    *(uint8_t*)0x7fff001fef9b = 0x1;
    *(uint8_t*)0x7fff001fef9a = 0x69;
    *(uint8_t*)0x7fff001fef99 = 0x83;
    *(uint64_t*)0x7fff001fef98 = v20305;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v20394;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
