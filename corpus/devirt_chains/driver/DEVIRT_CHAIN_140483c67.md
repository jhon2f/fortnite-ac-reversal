# Devirtualized pseudocode — chain driver_140483c67

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140483c67` |
| seed | `0x8b848820f467f062` |
| insns_emulated | `4000` |
| expected_insns | `594` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x55364e5323e6e08c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 560 |
| raw mem_writes | 7655 |
| stmts after lifting | 8215 |
| constant-only writes before fold | 7634 |
| constant-only writes after fold  | 7634 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 7100 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x55364e5323e6c66c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x55364e5323e6e08e
```

## CSE common sub-expressions

```
    t1 = -(v3449)
    t2 = (v3502 + v3483)
    t3 = (v4165 ^ v4163)
    t4 = (v4167 * v4163)
    t5 = (v4178 >> 0x3c)
    t6 = (v4187 >> 0x20)
    t7 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
    t8 = (v4196 ^ v4174)
    t9 = (v4212 ^ v4210)
   t10 = (v4214 * v4210)
   t11 = (v4225 >> 0x3c)
   t12 = (v4234 >> 0x20)
   t13 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t14 = (v4203 * v4163)
   t15 = (v4243 ^ v4221)
   t16 = (v4254 * v4210)
   t17 = (v4261 ^ v4250)
   t18 = (v4274 ^ v4272)
   t19 = (v4276 * v4272)
   t20 = (v4287 >> 0x3c)
   t21 = (v4296 >> 0x20)
   t22 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t23 = (v4312 ^ v4265)
   t24 = (v4305 ^ v4283)
   t25 = (v4321 * v4272)
   t26 = (v4328 ^ v4250)
   t27 = (v4339 ^ v4332)
   t28 = (v4341 | v4314)
   t29 = (v4357 ^ v4355)
   t30 = (v4359 * v4355)
   t31 = (v4370 >> 0x3c)
   t32 = (v4379 >> 0x20)
   t33 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t34 = (v4388 ^ v4366)
   t35 = (v4395 * v4355)
   t36 = (v4402 ^ v4250)
   t37 = (v4413 ^ v4406)
   t38 = (v4415 | v4348)
   t39 = concat(0x0, ((v4506 == 1) ? 0x1 : 0x0))
   t40 = (v4161 ^ v4628)
   t41 = (v4630 * v4628)
   t42 = (v4641 >> 0x3c)
   t43 = (v4650 >> 0x20)
   t44 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t45 = (v4659 ^ v4637)
   t46 = (v4666 * v4628)
   t47 = (v4673 ^ v4250)
   t48 = (v4713 + v4705)
   t49 = (v4523 - v4564)
   t50 = (v4901 + v4564)
   t51 = zext<?>(v4928)
   t52 = zext<?>(v4936)
   t53 = zext<?>(v4951)
   t54 = zext<?>(v4956)
   t55 = zext<?>(v4964)
   t56 = (v4988 >> 0x1e)
   t57 = zext<?>(v4999)
   t58 = zext<?>(v5002)
   t59 = zext<?>(v5010)
   t60 = zext<?>(v5013)
   t61 = concat(0x0, (((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v5065)
   t63 = zext<?>(v5081)
   t64 = zext<?>(v5090)
   t65 = (v5082 << 0x1e)
   t66 = (v5112 >> 0x3c)
   t67 = concat(0x0, extract<7:0>(v5114))
   t68 = concat(extract<63:8>(v5235), (((~(v5199) & ~(v5203)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5250)
   t70 = zext<?>(v5259)
   t71 = concat(extract<63:8>(v5260), ((v5273 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, ((((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0) & ((v5273 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, (((((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0) & ((v5273 == 1) ? 0x1 : 0x0)) | (((~(v5199) & ~(v5203)) == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, ((((((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0) & ((v5273 == 1) ? 0x1 : 0x0)) | (((~(v5199) & ~(v5203)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5114)))
   t75 = concat(0x0, (extract<7:0>(v5114) - ((((((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0) & ((v5273 == 1) ? 0x1 : 0x0)) | (((~(v5199) & ~(v5203)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5114))))
   t76 = (v5323 & v5105)
   t77 = zext<?>(v5333)
   t78 = (v5334 << 0x3c)
   t79 = (v5325 | v5336)
   t80 = (v5350 - v5343)
   t81 = (v5362 + v5343)
   t82 = (v5385 - v5343)
   t83 = (v5395 + v5343)
   t84 = (v5602 - v5600)
   t85 = (v5612 + v5604)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v3449)
  t171 = extract<55:48>(v3449)
  t172 = extract<47:40>(v3449)
  t173 = extract<39:32>(v3449)
  t174 = extract<31:24>(v3449)
  t175 = extract<23:16>(v3449)
  t176 = extract<15:8>(v3449)
  t177 = extract<63:56>(v3483)
  t178 = extract<55:48>(v3483)
  t179 = extract<47:40>(v3483)
  t180 = extract<39:32>(v3483)
  t181 = extract<31:24>(v3483)
  t182 = extract<23:16>(v3483)
  t183 = extract<15:8>(v3483)
  t184 = extract<63:56>(v3504)
  t185 = extract<55:48>(v3504)
  t186 = extract<47:40>(v3504)
  t187 = extract<39:32>(v3504)
  t188 = extract<31:24>(v3504)
  t189 = extract<23:16>(v3504)
  t190 = extract<15:8>(v3504)
  t191 = extract<63:56>(v4525)
  t192 = extract<55:48>(v4525)
  t193 = extract<47:40>(v4525)
  t194 = extract<39:32>(v4525)
  t195 = extract<31:24>(v4525)
  t196 = extract<23:16>(v4525)
  t197 = extract<15:8>(v4525)
  t198 = extract<63:56>(v4538)
  t199 = extract<55:48>(v4538)
  t200 = extract<47:40>(v4538)
  t201 = extract<39:32>(v4538)
  t202 = extract<31:24>(v4538)
  t203 = extract<23:16>(v4538)
  t204 = extract<15:8>(v4538)
  t205 = extract<63:56>(v4551)
  t206 = extract<55:48>(v4551)
  t207 = extract<47:40>(v4551)
  t208 = extract<39:32>(v4551)
  t209 = extract<31:24>(v4551)
  t210 = extract<23:16>(v4551)
  t211 = extract<15:8>(v4551)
  t212 = extract<63:56>(v4566)
  t213 = extract<55:48>(v4566)
  t214 = extract<47:40>(v4566)
  t215 = extract<39:32>(v4566)
  t216 = extract<31:24>(v4566)
  t217 = extract<23:16>(v4566)
  t218 = extract<15:8>(v4566)
  t219 = extract<63:56>(v4677)
  t220 = extract<55:48>(v4677)
  t221 = extract<47:40>(v4677)
  t222 = extract<39:32>(v4677)
  t223 = extract<31:24>(v4677)
  t224 = extract<23:16>(v4677)
  t225 = extract<15:8>(v4677)
  t226 = extract<63:56>(v4838)
  t227 = extract<55:48>(v4838)
  t228 = extract<47:40>(v4838)
  t229 = extract<39:32>(v4838)
  t230 = extract<31:24>(v4838)
  t231 = extract<23:16>(v4838)
  t232 = extract<15:8>(v4838)
  t233 = extract<63:56>(v4905)
  t234 = extract<55:48>(v4905)
  t235 = extract<47:40>(v4905)
  t236 = extract<39:32>(v4905)
  t237 = extract<31:24>(v4905)
  t238 = extract<23:16>(v4905)
  t239 = extract<15:8>(v4905)
  t240 = extract<31:0>(v4926)
  t241 = (v4951 & 0x3fffffff)
  t242 = (v4936 & 0x3fffffff)
  t243 = extract<31:0>(v4992)
  t244 = (v4999 & 0x3fffffff)
  t245 = -(v4964)
  t246 = (v5010 & 0x3fffffff)
  t247 = -(extract<31:0>(v5053))
  t248 = (0x3fffffff & v5081)
  t249 = (v5090 - v5065)
  t250 = extract<63:56>(v5222)
  t251 = extract<55:48>(v5222)
  t252 = extract<47:40>(v5222)
  t253 = extract<39:32>(v5222)
  t254 = extract<31:24>(v5222)
  t255 = extract<23:16>(v5222)
  t256 = extract<15:8>(v5222)
  t257 = extract<63:56>(v5235)
  t258 = extract<55:48>(v5235)
  t259 = extract<47:40>(v5235)
  t260 = extract<39:32>(v5235)
  t261 = extract<31:24>(v5235)
  t262 = extract<23:16>(v5235)
  t263 = extract<15:8>(v5235)
  t264 = (v5013 + extract<31:0>(v5053))
  t265 = -(v5250)
  t266 = (v5259 & 0x3fffffff)
  t267 = (extract<7:0>(v5114) - ((((((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0) & ((v5273 == 1) ? 0x1 : 0x0)) | (((~(v5199) & ~(v5203)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5114)))
  t268 = zext<?>(v5332)
  t269 = extract<63:56>(v5366)
  t270 = extract<55:48>(v5366)
  t271 = extract<47:40>(v5366)
  t272 = extract<39:32>(v5366)
  t273 = extract<31:24>(v5366)
  t274 = extract<23:16>(v5366)
  t275 = extract<15:8>(v5366)
  t276 = extract<63:56>(v5399)
  t277 = extract<55:48>(v5399)
  t278 = extract<47:40>(v5399)
  t279 = extract<39:32>(v5399)
  t280 = extract<31:24>(v5399)
  t281 = extract<23:16>(v5399)
  t282 = extract<15:8>(v5399)
  t283 = extract<63:56>(v5511)
  t284 = extract<55:48>(v5511)
  t285 = extract<47:40>(v5511)
  t286 = extract<39:32>(v5511)
  t287 = extract<31:24>(v5511)
  t288 = extract<23:16>(v5511)
  t289 = extract<15:8>(v5511)
  t290 = extract<63:56>(v5546)
  t291 = extract<55:48>(v5546)
  t292 = extract<47:40>(v5546)
  t293 = extract<39:32>(v5546)
  t294 = extract<31:24>(v5546)
  t295 = extract<23:16>(v5546)
  t296 = extract<15:8>(v5546)
  t297 = extract<63:56>(v5581)
  t298 = extract<55:48>(v5581)
  t299 = extract<47:40>(v5581)
  t300 = extract<39:32>(v5581)
  t301 = extract<31:24>(v5581)
  t302 = extract<23:16>(v5581)
  t303 = extract<15:8>(v5581)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14208a6c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e7fbcf: mov rbp, rsp
    rbp = v2770;

    // 0x140e7fbd9: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140e7fbe1: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140e7fbe9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140e7fc2b: mov rcx, r15
    rcx = v2792;

    // 0x140e7fc41: mov rbx, rax
    rbx = v2873;

    // 0x140e7fc4e: mov r8, rdi
    r8 = v2794;

    // 0x140e7fc51: mov r11, rdi
    r11 = v2794;

    // 0x140e7fc54: xor r8, rsi
    r8 = v2883;

    // 0x140e7fc5b: mov rcx, r8
    rcx = v2896;

    // 0x140e7fc62: mov r13, r8
    r13 = v2896;

    // 0x140e7fc79: xor rdi, r9
    rdi = v2932;

    // 0x140e7fc80: mov rcx, rdi
    rcx = v2941;

    // 0x140e7fc87: mov r8, rdi
    r8 = v2941;

    // 0x140e7fc95: mov r10, r11
    r10 = v2887;

    // 0x140e7fcac: xor r10, rsi
    r10 = v2994;

    // 0x140e7fcb3: mov rcx, r10
    rcx = v3003;

    // 0x140e7fcba: mov rdi, r10
    rdi = v3003;

    // 0x140e7fcd4: mov r8, r11
    r8 = v2887;

    // 0x140e7fd06: xor r8, rdi
    r8 = v3101;

    // 0x140e7fd0d: mov rcx, r8
    rcx = v3110;

    // 0x140e7fd14: mov r9, r8
    r9 = v3110;

    // 0x140e7fd35: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140e7fd4b: mov rbx, rcx
    rbx = v3184;

    // 0x140e7fd5f: mov rsi, rdi
    rsi = v3167;

    // 0x140e7fdc7: mov r10, r14
    r10 = v2840;

    // 0x140e7fdce: add rdi, rsi
    rdi = v3317;

    // 0x140e7fdd8: mov r8, r11
    r8 = v2887;

    // 0x140e7fddf: mov r15, r11
    r15 = v2887;

    // 0x140e7fdf8: mov rcx, r9
    rcx = v3388;

    // 0x140e7fe06: mov rsi, r14
    rsi = v3401;

    // 0x140e7fe18: add rsi, rdx
    rsi = v3414;

    // 0x140e7fe1b: mov r11, rsi
    r11 = v3429;

    // 0x140e7fe1e: add rsi, rcx
    rsi = v3394;

    // 0x140e7fe21: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x140e7fe25: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x140e7fe46: sub rdx, rcx
    rdx = t1;

    // 0x140e7fe4d: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x140e7fe51: add rcx, rdx
    rcx = t2;

    // 0x140e7fe96: mov rax, rdi
    rax = v3447;

    // 0x140e7fec8: mov r15, qword ptr [rbp - 0x50]
    r15 = v2887;

    // 0x140e7fecc: mov r8, r15
    r8 = v3706;

    // 0x140e7fee4: mov r14, rdx
    r14 = v3573;

    // 0x140e7ff96: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2796;

    // 0x140e7ffa4: mov r9, rsi
    r9 = v4031;

    // 0x140e7ffbb: mov rdx, r15
    rdx = v3706;

    // 0x140e7ffc8: xor rdx, rsi
    rdx = v4090;

    // 0x140e7ffcf: mov rcx, rdx
    rcx = v4099;

    // 0x140e7ffd6: mov rdi, rdx
    rdi = v4099;

    // 0x140e7ffea: mov r10, rdi
    r10 = v4139;

    // 0x140e7fff4: mov r15, rax
    r15 = v3631;

    // 0x140e7fff7: mov r11, qword ptr [rax + 0x50]
    r11 = v2054;

    // 0x140e80005: mov rsi, r11
    rsi = v4161;

    // 0x140e80008: xor rsi, rdx
    rsi = t3;

    // 0x140e8000b: imul rsi, rdx
    rsi = t4;

    // 0x140e8000f: mov rcx, rsi
    rcx = v4174;

    // 0x140e80012: shr rcx, 0x3c
    rcx = t5;

    // 0x140e80016: mov rax, rsi
    rax = v4174;

    // 0x140e80019: shr rax, 0x20
    rax = t6;

    // 0x140e8001d: shr rax, cl
    rax = t7;

    // 0x140e80020: xor rax, rsi
    rax = t8;

    // 0x140e8002d: mov r8, r11
    r8 = v4161;

    // 0x140e80030: xor r8, rdi
    r8 = t9;

    // 0x140e80033: imul r8, rdi
    r8 = t10;

    // 0x140e80037: mov rcx, r8
    rcx = v4221;

    // 0x140e8003a: shr rcx, 0x3c
    rcx = t11;

    // 0x140e8003e: mov rsi, r8
    rsi = v4221;

    // 0x140e80041: shr rsi, 0x20
    rsi = t12;

    // 0x140e80045: shr rsi, cl
    rsi = t13;

    // 0x140e80048: imul rax, rdx
    rax = t14;

    // 0x140e8004c: xor rsi, r8
    rsi = t15;

    // 0x140e8004f: imul rsi, rdi
    rsi = t16;

    // 0x140e80053: xor rsi, rax
    rsi = t17;

    // 0x140e80060: mov rdi, r11
    rdi = v4161;

    // 0x140e80063: xor rdi, rdx
    rdi = t18;

    // 0x140e80066: imul rdi, rdx
    rdi = t19;

    // 0x140e8006a: mov rcx, rdi
    rcx = v4283;

    // 0x140e8006d: shr rcx, 0x3c
    rcx = t20;

    // 0x140e80071: mov r8, rdi
    r8 = v4283;

    // 0x140e80074: shr r8, 0x20
    r8 = t21;

    // 0x140e80078: shr r8, cl
    r8 = t22;

    // 0x140e80085: xor rcx, rsi
    rcx = t23;

    // 0x140e80088: xor r8, rdi
    r8 = t24;

    // 0x140e8008b: imul r8, rdx
    r8 = t25;

    // 0x140e8008f: xor r8, rax
    r8 = t26;

    // 0x140e8009c: xor rdx, r8
    rdx = t27;

    // 0x140e8009f: or rdx, rcx
    rdx = t28;

    // 0x140e800ac: mov rdi, r11
    rdi = v4161;

    // 0x140e800af: xor rdi, rsi
    rdi = t29;

    // 0x140e800b2: imul rdi, rsi
    rdi = t30;

    // 0x140e800b6: mov rcx, rdi
    rcx = v4366;

    // 0x140e800b9: shr rcx, 0x3c
    rcx = t31;

    // 0x140e800bd: mov r8, rdi
    r8 = v4366;

    // 0x140e800c0: shr r8, 0x20
    r8 = t32;

    // 0x140e800c4: shr r8, cl
    r8 = t33;

    // 0x140e800c7: xor r8, rdi
    r8 = t34;

    // 0x140e800ca: imul r8, rsi
    r8 = t35;

    // 0x140e800ce: xor r8, rax
    r8 = t36;

    // 0x140e800db: xor rcx, r8
    rcx = t37;

    // 0x140e800de: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3325;

    // 0x140e800e9: add r14, r9
    r14 = v4065;

    // 0x140e80102: mov r9, rbx
    r9 = v4040;

    // 0x140e8010b: mov rbx, rsi
    rbx = v4422;

    // 0x140e80118: sub rdi, r8
    rdi = v4474;

    // 0x140e8011f: mov r14, r10
    r14 = v4465;

    // 0x140e80129: or rcx, rdx
    rcx = t38;

    // 0x140e8012c: mov rcx, r15
    rcx = v4159;

    // 0x140e8012f: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x140e80139: mov r13, qword ptr [r15 + 0x30]
    r13 = v2050;

    // 0x140e8013d: mov rdx, qword ptr [r15 + 0x88]
    rdx = v2058;

    // 0x140e80148: mov rdx, qword ptr [r15 + 0xe8]
    rdx = v2051;

    // 0x140e80156: mov rdx, qword ptr [r15 + 0x120]
    rdx = v2057;

    // 0x140e80164: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x140e8016b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140e8017d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3050;

    // 0x140e8018c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3534;

    // 0x140e80194: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3549;

    // 0x140e801a5: sete cl
    rcx = t39;

    // 0x140e801aa: mov rbx, rcx
    rbx = v4619;

    // 0x140e801b7: xor r11, rdx
    r11 = t40;

    // 0x140e801ba: imul r11, rdx
    r11 = t41;

    // 0x140e801be: mov rcx, r11
    rcx = v4637;

    // 0x140e801c1: shr rcx, 0x3c
    rcx = t42;

    // 0x140e801c5: mov r12, r11
    r12 = v4637;

    // 0x140e801c8: shr r12, 0x20
    r12 = t43;

    // 0x140e801cc: shr r12, cl
    r12 = t44;

    // 0x140e801cf: xor r12, r11
    r12 = t45;

    // 0x140e801d2: imul r12, rdx
    r12 = t46;

    // 0x140e801d6: xor r12, rax
    r12 = t47;

    // 0x140e801dd: mov rax, r12
    rax = v4677;

    // 0x140e801e0: sub rax, r8
    rax = v4695;

    // 0x140e801e3: sub rax, rdi
    rax = v4697;

    // 0x140e801f0: add rcx, rax
    rcx = t48;

    // 0x140e801f3: add r8, r10
    r8 = v4510;

    // 0x140e801f6: add r8, rdi
    r8 = v4723;

    // 0x140e801fd: add r8, rcx
    r8 = v4731;

    // 0x140e80200: mov rcx, r9
    rcx = v4461;

    // 0x140e8020b: mov rdx, rsi
    rdx = v4598;

    // 0x140e80220: add rdx, qword ptr [rbp - 0x20]
    rdx = v3483;

    // 0x140e80224: add rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140e8022c: add rcx, rdx
    rcx = v4793;

    // 0x140e8022f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3504;

    // 0x140e80233: sub rdi, rdx
    rdi = v4813;

    // 0x140e8023e: add rdi, rcx
    rdi = v4805;

    // 0x140e8024a: sub r13, r15
    r13 = t49;

    // 0x140e80253: or rax, rbx
    rax = v4876;

    // 0x140e8025a: imul r13, rax
    r13 = v4866;

    // 0x140e8025e: add r13, r15
    r13 = t50;

    // 0x140e80267: mov rdx, qword ptr [rbp - 8]
    rdx = v4525;

    // 0x140e8026b: or eax, edx
    rax = t51;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    r13 = t52;

    // 0x140e80271: mov ecx, r13d
    rcx = t52;

    // 0x140e8027d: mov eax, edx
    rax = t53;

    // 0x140e8027f: mov r9, rdx
    r9 = v4926;

    // 0x140e80282: and eax, r11d
    rax = t54;

    // 0x140e80285: and ecx, r11d
    rcx = t55;

    // 0x140e8028b: mov rdx, rsi
    rdx = v4598;

    // 0x140e80292: mov rdi, r9
    rdi = v4954;

    // 0x140e80295: mov rbx, r9
    rbx = v4954;

    // 0x140e80298: shr rdi, 0x1e
    rdi = t56;

    // 0x140e8029c: mov r10d, edi
    r10 = t57;

    // 0x140e8029f: and r10d, r11d
    r10 = t58;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    r9 = t59;

    // 0x140e802a6: or edi, edx
    rdi = t60;

    // 0x140e802b6: seta al
    rax = t61;

    // 0x140e802b9: add r9d, r15d
    r9 = t59;

    // 0x140e802bc: mov ecx, r9d
    rcx = t59;

    // 0x140e802bf: and ecx, r11d
    rcx = t62;

    // 0x140e802c5: sub r9d, eax
    r9 = t63;

    // 0x140e802c8: and r11d, r9d
    r11 = t64;

    // 0x140e802cb: shl r9, 0x1e
    r9 = t65;

    // 0x140e802cf: or r13, r9
    r13 = v5098;

    // 0x140e802d2: mov r9, rbx
    r9 = v4990;

    // 0x140e802d5: shr r9, 0x3c
    r9 = t66;

    // 0x140e802df: or bl, r9b
    rbx = t67;

    // 0x140e802f3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3331;

    // 0x140e802fa: mov r10, qword ptr [rbp - 0x78]
    r10 = v4428;

    // 0x140e8032a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140e80332: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4838;

    // 0x140e8033b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4905;

    // 0x140e80344: seta cl
    rcx = t68;

    // 0x140e80347: add edi, eax
    rdi = t69;

    // 0x140e80349: neg edi
    rdi = t70;

    // 0x140e80351: sete dil
    rdi = t71;

    // 0x140e80355: add sil, r9b
    rsi = t67;

    // 0x140e80358: add sil, r15b
    rsi = t67;

    // 0x140e8035b: and al, dil
    rax = t72;

    // 0x140e8035e: or al, cl
    rax = t73;

    // 0x140e80360: add al, bl
    rax = t74;

    // 0x140e80362: sub sil, al
    rsi = t75;

    // 0x140e8036f: and rax, r13
    rax = t76;

    // 0x140e80372: movzx ecx, sil
    rcx = t77;

    // 0x140e80376: shl rcx, 0x3c
    rcx = t78;

    // 0x140e8037a: or rax, rcx
    rax = t79;

    // 0x140e8037d: mov rcx, qword ptr [rbp - 8]
    rcx = v4525;

    // 0x140e80381: sub rcx, rax
    rcx = t80;

    // 0x140e80384: mov r14, qword ptr [rbp - 0x38]
    r14 = v4883;

    // 0x140e80388: imul rcx, r14
    rcx = v5352;

    // 0x140e8038c: add rcx, rax
    rcx = t81;

    // 0x140e80397: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4538;

    // 0x140e8039e: sub rcx, rax
    rcx = t82;

    // 0x140e803a1: imul rcx, r14
    rcx = v5387;

    // 0x140e803a5: add rcx, rax
    rcx = t83;

    // 0x140e803ba: mov r8, qword ptr [rbp - 0x58]
    r8 = v3184;

    // 0x140e803cc: add rsi, rax
    rsi = v5426;

    // 0x140e803cf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4465;

    // 0x140e803da: or rcx, r8
    rcx = v5420;

    // 0x140e803dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4626;

    // 0x140e803e1: or rcx, rbx
    rcx = v5449;

    // 0x140e803e4: mov r9, qword ptr [rbp - 0x50]
    r9 = v2887;

    // 0x140e803e8: mov rdi, r9
    rdi = v5458;

    // 0x140e803eb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4031;

    // 0x140e803f9: add rdi, r10
    rdi = v5462;

    // 0x140e80407: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4551;

    // 0x140e8040e: sub rdi, rcx
    rdi = v5497;

    // 0x140e80411: imul rdi, r14
    rdi = v5499;

    // 0x140e80415: add rdi, rcx
    rdi = v5507;

    // 0x140e80420: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140e80424: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4583;

    // 0x140e8042b: sub rcx, rdi
    rcx = v5530;

    // 0x140e8042e: imul rcx, r14
    rcx = v5534;

    // 0x140e80432: add rcx, rdi
    rcx = v5542;

    // 0x140e8043d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4566;

    // 0x140e80444: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4602;

    // 0x140e80448: sub rcx, rdi
    rcx = v5565;

    // 0x140e8044b: imul rcx, r14
    rcx = v5569;

    // 0x140e8044f: add rcx, rdi
    rcx = v5577;

    // 0x140e8045a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4139;

    // 0x140e80461: mov r9, qword ptr [rbp - 0x18]
    r9 = v4677;

    // 0x140e80465: sub r9, rdi
    r9 = t84;

    // 0x140e80472: add rcx, r9
    rcx = t85;

    // 0x140e8047c: mov r9, rdi
    r9 = v5622;

    // 0x140e80490: add rdi, rcx
    rdi = v5634;

    // 0x140e804a9: sub rax, rsi
    rax = v5422;

    // 0x140e804ac: add rax, r11
    rax = v5205;

    // 0x140e804b3: add rcx, qword ptr [rbp - 0x68]
    rcx = v3167;

    // 0x140e804b7: add rcx, rsi
    rcx = v5691;

    // 0x140e804ba: add rcx, rax
    rcx = v5699;

    // 0x140e804d4: pop rbp
    rbp = v2057;

    // 0x1403eee46: mov rsp, r12
    rsp = v5209;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5222;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5235;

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
    rsi = v5366;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5399;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5476;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5511;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5546;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5581;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403eee56: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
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

    // 0x140483c7e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14208a6d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14208a6e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e7fbce: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e7fbf1: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140e7fbff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe83c4e1b14ee4ba1;

    // 0x140e7fc13: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe83c4e1b14ee4ba2;

    // 0x140e7fcdb: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3050;

    // 0x140e7fd32: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbaad0a186b0ed352;

    // 0x140e7fd3d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3167;

    // 0x140e7fd4e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3184;

    // 0x140e7fda0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x21;
    *(uint8_t*)0x7fff001fedb6 = 0x67;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0x33;
    *(uint8_t*)0x7fff001fedb3 = 0x95;
    *(uint8_t*)0x7fff001fedb2 = 0x54;
    *(uint8_t*)0x7fff001fedb1 = 0x6;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140e7fdd1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x84;
    *(uint8_t*)0x7fff001fed66 = 0xa3;
    *(uint8_t*)0x7fff001fed65 = 0xef;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0x18;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v3331;

    // 0x140e7fddb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x140e7fe14: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3414;

    // 0x140e7fe2c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t170;
    *(uint8_t*)0x7fff001fedd6 = t171;
    *(uint8_t*)0x7fff001fedd5 = t172;
    *(uint8_t*)0x7fff001fedd4 = t173;
    *(uint8_t*)0x7fff001fedd3 = t174;
    *(uint8_t*)0x7fff001fedd2 = t175;
    *(uint8_t*)0x7fff001fedd1 = t176;
    *(uint64_t*)0x7fff001fedd0 = v3449;

    // 0x140e7fe34: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3462;

    // 0x140e7fe49: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t177;
    *(uint8_t*)0x7fff001fee16 = t178;
    *(uint8_t*)0x7fff001fee15 = t179;
    *(uint8_t*)0x7fff001fee14 = t180;
    *(uint8_t*)0x7fff001fee13 = t181;
    *(uint8_t*)0x7fff001fee12 = t182;
    *(uint8_t*)0x7fff001fee11 = t183;
    *(uint64_t*)0x7fff001fee10 = v3483;

    // 0x140e7fe54: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t184;
    *(uint8_t*)0x7fff001fedf6 = t185;
    *(uint8_t*)0x7fff001fedf5 = t186;
    *(uint8_t*)0x7fff001fedf4 = t187;
    *(uint8_t*)0x7fff001fedf3 = t188;
    *(uint8_t*)0x7fff001fedf2 = t189;
    *(uint8_t*)0x7fff001fedf1 = t190;
    *(uint64_t*)0x7fff001fedf0 = v3504;

    // 0x140e7fe58: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3325;

    // 0x140e7fe63: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3534;

    // 0x140e7fe6b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3549;

    // 0x140e7feaa: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7feee: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v3414;

    // 0x140e7fef6: cmp rdx, r11
    *(bytes<0>*)<sym> = v3573;

    // 0x140e7ff20: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x3e6c66c;

    // 0x140e7ff52: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff5e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff6a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x364e532;

    // 0x140e7ffa7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0x53;
    *(uint8_t*)0x7fff001fed73 = 0x23;
    *(uint8_t*)0x7fff001fed72 = 0xe6;
    *(uint8_t*)0x7fff001fed71 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v4031;

    // 0x140e7ffed: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xf8;
    *(uint8_t*)0x7fff001fed6d = 0x2f;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x13;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v4139;

    // 0x140e800ec: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x55;
    *(uint8_t*)0x7fff001fedbe = 0x36;
    *(uint8_t*)0x7fff001fedbd = 0x4e;
    *(uint8_t*)0x7fff001fedbc = 0x53;
    *(uint8_t*)0x7fff001fedbb = 0x23;
    *(uint8_t*)0x7fff001fedba = 0xe6;
    *(uint8_t*)0x7fff001fedb9 = 0xc6;
    *(uint64_t*)0x7fff001fedb8 = v4428;

    // 0x140e80122: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4465;

    // 0x140e80132: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x3e;
    *(uint8_t*)0x7fff001fed9d = 0x49;
    *(uint8_t*)0x7fff001fed9c = 0xf5;
    *(uint8_t*)0x7fff001fed9b = 0xd7;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x24;
    *(uint64_t*)0x7fff001fed98 = v4510;

    // 0x140e80144: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t191;
    *(uint8_t*)0x7fff001fee2e = t192;
    *(uint8_t*)0x7fff001fee2d = t193;
    *(uint8_t*)0x7fff001fee2c = t194;
    *(uint8_t*)0x7fff001fee2b = t195;
    *(uint8_t*)0x7fff001fee2a = t196;
    *(uint8_t*)0x7fff001fee29 = t197;
    *(uint64_t*)0x7fff001fee28 = v4525;

    // 0x140e8014f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t198;
    *(uint8_t*)0x7fff001feda6 = t199;
    *(uint8_t*)0x7fff001feda5 = t200;
    *(uint8_t*)0x7fff001feda4 = t201;
    *(uint8_t*)0x7fff001feda3 = t202;
    *(uint8_t*)0x7fff001feda2 = t203;
    *(uint8_t*)0x7fff001feda1 = t204;
    *(uint64_t*)0x7fff001feda0 = v4538;

    // 0x140e8015d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t205;
    *(uint8_t*)0x7fff001fed86 = t206;
    *(uint8_t*)0x7fff001fed85 = t207;
    *(uint8_t*)0x7fff001fed84 = t208;
    *(uint8_t*)0x7fff001fed83 = t209;
    *(uint8_t*)0x7fff001fed82 = t210;
    *(uint8_t*)0x7fff001fed81 = t211;
    *(uint64_t*)0x7fff001fed80 = v4551;

    // 0x140e80172: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t212;
    *(uint8_t*)0x7fff001fed7e = t213;
    *(uint8_t*)0x7fff001fed7d = t214;
    *(uint8_t*)0x7fff001fed7c = t215;
    *(uint8_t*)0x7fff001fed7b = t216;
    *(uint8_t*)0x7fff001fed7a = t217;
    *(uint8_t*)0x7fff001fed79 = t218;
    *(uint64_t*)0x7fff001fed78 = v4566;

    // 0x140e80185: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4583;

    // 0x140e8019c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4602;

    // 0x140e801d9: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t219;
    *(uint8_t*)0x7fff001fee1e = t220;
    *(uint8_t*)0x7fff001fee1d = t221;
    *(uint8_t*)0x7fff001fee1c = t222;
    *(uint8_t*)0x7fff001fee1b = t223;
    *(uint8_t*)0x7fff001fee1a = t224;
    *(uint8_t*)0x7fff001fee19 = t225;
    *(uint64_t*)0x7fff001fee18 = v4677;

    // 0x140e80236: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x140e80241: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t226;
    *(uint8_t*)0x7fff001fedf6 = t227;
    *(uint8_t*)0x7fff001fedf5 = t228;
    *(uint8_t*)0x7fff001fedf4 = t229;
    *(uint8_t*)0x7fff001fedf3 = t230;
    *(uint8_t*)0x7fff001fedf2 = t231;
    *(uint8_t*)0x7fff001fedf1 = t232;
    *(uint64_t*)0x7fff001fedf0 = v4838;

    // 0x140e80256: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4883;

    // 0x140e80261: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t233;
    *(uint8_t*)0x7fff001fee0e = t234;
    *(uint8_t*)0x7fff001fee0d = t235;
    *(uint8_t*)0x7fff001fee0c = t236;
    *(uint8_t*)0x7fff001fee0b = t237;
    *(uint8_t*)0x7fff001fee0a = t238;
    *(uint8_t*)0x7fff001fee09 = t239;
    *(uint64_t*)0x7fff001fee08 = v4905;

    // 0x140e8026b: or eax, edx
    *(bytes<0>*)<sym> = t240;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    *(bytes<0>*)<sym> = t240;

    // 0x140e8027d: mov eax, edx
    *(bytes<0>*)<sym> = t240;

    // 0x140e80282: and eax, r11d
    *(bytes<0>*)<sym> = t241;

    // 0x140e80285: and ecx, r11d
    *(bytes<0>*)<sym> = t242;

    // 0x140e8029c: mov r10d, edi
    *(bytes<0>*)<sym> = t243;

    // 0x140e8029f: and r10d, r11d
    *(bytes<0>*)<sym> = t244;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t243;

    // 0x140e802a6: or edi, edx
    *(bytes<0>*)<sym> = t243;

    // 0x140e802ab: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802b3: cmp r13d, ecx
    *(bytes<0>*)<sym> = t245;

    // 0x140e802bf: and ecx, r11d
    *(bytes<0>*)<sym> = t246;

    // 0x140e802c5: sub r9d, eax
    *(bytes<0>*)<sym> = t247;

    // 0x140e802c8: and r11d, r9d
    *(bytes<0>*)<sym> = t248;

    // 0x140e802e2: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802fe: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x55;
    *(uint8_t*)0x7fff001ff00e = 0x36;
    *(uint8_t*)0x7fff001ff00d = 0x4e;
    *(uint8_t*)0x7fff001ff00c = 0x53;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0xe6;
    *(uint8_t*)0x7fff001ff009 = 0xc6;
    *(uint64_t*)0x7fff001ff008 = v5153;

    // 0x140e80305: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e80315: cmp r11d, ecx
    *(bytes<0>*)<sym> = t249;

    // 0x140e8032e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0xe6;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0xce;
    *(uint64_t*)0x7fff001fee40 = v5207;

    // 0x140e80336: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
    *(uint64_t*)0x7fff001fee48 = v5222;

    // 0x140e8033f: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
    *(uint64_t*)0x7fff001fee70 = v5235;

    // 0x140e80347: add edi, eax
    *(bytes<0>*)<sym> = t264;

    // 0x140e80349: neg edi
    *(bytes<0>*)<sym> = t265;

    // 0x140e8034b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t266;

    // 0x140e80372: movzx ecx, sil
    *(bytes<0>*)<sym> = t267;
    *(bytes<0>*)<sym> = t268;

    // 0x140e8038f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
    *(uint64_t*)0x7fff001feec8 = v5366;

    // 0x140e803a8: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v5399;

    // 0x140e803fc: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x55;
    *(uint8_t*)0x7fff001fef36 = 0x36;
    *(uint8_t*)0x7fff001fef35 = 0x4e;
    *(uint8_t*)0x7fff001fef34 = 0x53;
    *(uint8_t*)0x7fff001fef33 = 0x23;
    *(uint8_t*)0x7fff001fef32 = 0xe6;
    *(uint8_t*)0x7fff001fef31 = 0xc6;
    *(uint64_t*)0x7fff001fef30 = v5476;

    // 0x140e80418: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
    *(uint64_t*)0x7fff001fef60 = v5511;

    // 0x140e80435: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v5546;

    // 0x140e80452: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
    *(uint64_t*)0x7fff001fefb0 = v5581;

    // 0x140e80493: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0x89;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0x27;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x26;
    *(uint64_t*)0x7fff001fefd8 = v5646;

    // 0x1403eee49: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403eee4e;

    // 0x1403eee56: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403eee5a;

    // 0x55364e5323e6e08c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = 0x2c;
```
