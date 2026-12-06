# Devirtualized pseudocode — chain driver_140440d81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140440d81` |
| seed | `0x3969ab410bc60332` |
| insns_emulated | `3600` |
| expected_insns | `951` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe019e6ad669d4932` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 6270 |
| stmts after lifting | 2076 |
| constant-only writes before fold | 1349 |
| constant-only writes after fold  | 1349 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 717 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xe019e6ad669d34fc
   rcx = 0x180
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe019e6ad669d4934
```

## CSE common sub-expressions

```
    t1 = (v3555 + v2057)
    t2 = (v5160 ^ v5158)
    t3 = (v5162 * v5158)
    t4 = (v5173 >> 0x3c)
    t5 = (v5184 >> 0x20)
    t6 = (v5186 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
    t7 = (v5193 ^ v5169)
    t8 = (v5210 * v5158)
    t9 = (v5223 ^ v5221)
   t10 = (v5225 * v5221)
   t11 = (v5236 >> 0x3c)
   t12 = (v5245 >> 0x20)
   t13 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t14 = (v5254 ^ v5232)
   t15 = (v5261 * v5221)
   t16 = (v5268 ^ v5217)
   t17 = (v5279 ^ v5272)
   t18 = (v5290 ^ v5288)
   t19 = (v5292 * v5288)
   t20 = (v5303 >> 0x3c)
   t21 = (v5312 >> 0x20)
   t22 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t23 = (v5321 ^ v5299)
   t24 = (v5328 * v5288)
   t25 = (v5335 ^ v5217)
   t26 = (v5346 ^ v5339)
   t27 = (v5348 | v5281)
   t28 = concat(extract<63:8>(v5281), ((v5412 == 1) ? 0x1 : 0x0))
   t29 = (v5418 ^ v5416)
   t30 = (v5420 * v5416)
   t31 = (v5431 >> 0x3c)
   t32 = (v5440 >> 0x20)
   t33 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t34 = concat(extract<63:8>(v5281), (((v5412 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v5449 ^ v5427)
   t36 = (v5463 * v5416)
   t37 = (v5470 ^ v5217)
   t38 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
   t39 = (v5156 ^ v5500)
   t40 = (v5502 * v5500)
   t41 = (v5513 >> 0x3c)
   t42 = (v5522 >> 0x20)
   t43 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t44 = zext<?>(v5539)
   t45 = zext<?>(v5542)
   t46 = (v5531 ^ v5509)
   t47 = (v5550 * v5500)
   t48 = (v5557 ^ v5217)
   t49 = (v5579 - v4699)
   t50 = (v5581 - v4932)
   t51 = (v5597 - v5403)
   t52 = (v5613 + v5605)
   t53 = (v5615 * v5543)
   t54 = (v5654 + v5662)
   t55 = (v5884 - v6082)
   t56 = (v6141 - v6082)
   t57 = (v6143 - v6137)
   t58 = (v6161 + v6159)
   t59 = (v6082 + v6137)
   t60 = (v6129 - v6137)
   t61 = (v6171 + v6189)
   t62 = (v6179 - v6189)
   t63 = (v6201 * v5543)
   t64 = (v6209 + v6193)
   t65 = (v5886 - v6225)
   t66 = (v6240 + v6232)
   t67 = concat(extract<63:8>(v6232), 0x0)
   t68 = concat(extract<63:8>(v6159), 0xc)
   t69 = concat(extract<63:8>(v6232), 0xc)
   t70 = (v6242 * v6291)
   t71 = (v6330 | v6187)
   t72 = concat(extract<63:8>(v6213), 0x1)
   t73 = (v6450 | v6332)
   t74 = (v6464 * v6457)
   t75 = (v6470 + v6466)
   t76 = (v6472 * v4187)
   t77 = (v6981 * v6983)
   t78 = (v6993 * v6989)
   t79 = (v6995 + v6985)
   t80 = (v7007 * v6983)
   t81 = (v6989 * v6979)
   t82 = (v7013 + v7009)
   t83 = (v7017 * v7025)
   t84 = (v7027 + v6999)
   t85 = (v7082 * v7025)
   t86 = (v7090 + v7098)
   t87 = (v7123 - v7121)
   t88 = (v7125 * v6291)
   t89 = (v7133 + v7121)
   t90 = (v6693 + v5561)
   t91 = (v7266 - v7230)
   t92 = (v7282 - v7208)
   t93 = (v7306 + v7298)
   t94 = (v7308 * v7366)
   t95 = (v7358 + v7368)
   t96 = (v7446 * v7366)
   t97 = (v7490 + v7454)
   t98 = (v7506 + v7498)
   t99 = (v7508 + v5666)
  t100 = extract<63:56>(v2048)
  t101 = extract<55:48>(v2048)
  t102 = extract<47:40>(v2048)
  t103 = extract<39:32>(v2048)
  t104 = extract<31:24>(v2048)
  t105 = extract<23:16>(v2048)
  t106 = extract<15:8>(v2048)
  t107 = extract<63:56>(v2050)
  t108 = extract<55:48>(v2050)
  t109 = extract<47:40>(v2050)
  t110 = extract<39:32>(v2050)
  t111 = extract<31:24>(v2050)
  t112 = extract<23:16>(v2050)
  t113 = extract<15:8>(v2050)
  t114 = extract<63:56>(v2054)
  t115 = extract<55:48>(v2054)
  t116 = extract<47:40>(v2054)
  t117 = extract<39:32>(v2054)
  t118 = extract<31:24>(v2054)
  t119 = extract<23:16>(v2054)
  t120 = extract<15:8>(v2054)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2051)
  t136 = extract<55:48>(v2051)
  t137 = extract<47:40>(v2051)
  t138 = extract<39:32>(v2051)
  t139 = extract<31:24>(v2051)
  t140 = extract<23:16>(v2051)
  t141 = extract<15:8>(v2051)
  t142 = extract<63:56>(v2053)
  t143 = extract<55:48>(v2053)
  t144 = extract<47:40>(v2053)
  t145 = extract<39:32>(v2053)
  t146 = extract<31:24>(v2053)
  t147 = extract<23:16>(v2053)
  t148 = extract<15:8>(v2053)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2403)
  t164 = extract<55:48>(v2403)
  t165 = extract<47:40>(v2403)
  t166 = extract<39:32>(v2403)
  t167 = extract<31:24>(v2403)
  t168 = extract<23:16>(v2403)
  t169 = extract<15:8>(v2403)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v3562)
  t185 = extract<55:48>(v3562)
  t186 = extract<47:40>(v3562)
  t187 = extract<39:32>(v3562)
  t188 = extract<31:24>(v3562)
  t189 = extract<23:16>(v3562)
  t190 = extract<15:8>(v3562)
  t191 = (v5474 - v5481)
  t192 = (((v5412 == 1) ? 0x1 : 0x0) & 0x1)
  t193 = zext<?>(v5538)
  t194 = (extract<31:0>(v5498) & v5539)
  t195 = extract<63:56>(v5561)
  t196 = extract<55:48>(v5561)
  t197 = extract<47:40>(v5561)
  t198 = extract<39:32>(v5561)
  t199 = extract<31:24>(v5561)
  t200 = extract<23:16>(v5561)
  t201 = extract<15:8>(v5561)
  t202 = extract<63:56>(v5666)
  t203 = extract<55:48>(v5666)
  t204 = extract<47:40>(v5666)
  t205 = extract<39:32>(v5666)
  t206 = extract<31:24>(v5666)
  t207 = extract<23:16>(v5666)
  t208 = extract<15:8>(v5666)
  t209 = extract<63:56>(v5888)
  t210 = extract<55:48>(v5888)
  t211 = extract<47:40>(v5888)
  t212 = extract<39:32>(v5888)
  t213 = extract<31:24>(v5888)
  t214 = extract<23:16>(v5888)
  t215 = extract<15:8>(v5888)
  t216 = extract<63:56>(v5914)
  t217 = extract<55:48>(v5914)
  t218 = extract<47:40>(v5914)
  t219 = extract<39:32>(v5914)
  t220 = extract<31:24>(v5914)
  t221 = extract<23:16>(v5914)
  t222 = extract<15:8>(v5914)
  t223 = extract<63:56>(v5543)
  t224 = extract<55:48>(v5543)
  t225 = extract<47:40>(v5543)
  t226 = extract<39:32>(v5543)
  t227 = extract<31:24>(v5542)
  t228 = extract<23:16>(v5542)
  t229 = extract<15:8>(v5542)
  t230 = extract<63:56>(v6291)
  t231 = extract<55:48>(v6291)
  t232 = extract<47:40>(v6291)
  t233 = extract<39:32>(v6291)
  t234 = extract<63:56>(v5674)
  t235 = extract<55:48>(v5674)
  t236 = extract<47:40>(v5674)
  t237 = extract<39:32>(v5674)
  t238 = extract<31:24>(v5674)
  t239 = extract<23:16>(v5674)
  t240 = extract<15:8>(v5674)
  t241 = extract<63:56>(v6213)
  t242 = extract<55:48>(v6213)
  t243 = extract<47:40>(v6213)
  t244 = extract<39:32>(v6213)
  t245 = extract<31:24>(v6213)
  t246 = extract<23:16>(v6213)
  t247 = extract<15:8>(v6213)
  t248 = extract<63:56>(v6313)
  t249 = extract<55:48>(v6313)
  t250 = extract<47:40>(v6313)
  t251 = extract<39:32>(v6313)
  t252 = extract<31:24>(v6313)
  t253 = extract<23:16>(v6313)
  t254 = extract<15:8>(v6313)
  t255 = extract<63:56>(v6511)
  t256 = extract<55:48>(v6511)
  t257 = extract<47:40>(v6511)
  t258 = extract<39:32>(v6511)
  t259 = extract<31:24>(v6511)
  t260 = extract<23:16>(v6511)
  t261 = extract<15:8>(v6511)
  t262 = extract<63:56>(v7031)
  t263 = extract<55:48>(v7031)
  t264 = extract<47:40>(v7031)
  t265 = extract<39:32>(v7031)
  t266 = extract<31:24>(v7031)
  t267 = extract<23:16>(v7031)
  t268 = extract<15:8>(v7031)
  t269 = extract<63:56>(v7102)
  t270 = extract<55:48>(v7102)
  t271 = extract<47:40>(v7102)
  t272 = extract<39:32>(v7102)
  t273 = extract<31:24>(v7102)
  t274 = extract<23:16>(v7102)
  t275 = extract<15:8>(v7102)
  t276 = extract<63:56>(v7137)
  t277 = extract<55:48>(v7137)
  t278 = extract<47:40>(v7137)
  t279 = extract<39:32>(v7137)
  t280 = extract<31:24>(v7137)
  t281 = extract<23:16>(v7137)
  t282 = extract<15:8>(v7137)
  t283 = extract<63:56>(v7372)
  t284 = extract<55:48>(v7372)
  t285 = extract<47:40>(v7372)
  t286 = extract<39:32>(v7372)
  t287 = extract<31:24>(v7372)
  t288 = extract<23:16>(v7372)
  t289 = extract<15:8>(v7372)
  t290 = extract<7:0>(v7582)
  t291 = (0x2 * extract<7:0>(v7582))
  t292 = (0x3 * extract<7:0>(v7582))
  t293 = (0x4 * extract<7:0>(v7582))
  t294 = (0x5 * extract<7:0>(v7582))
  t295 = (0x6 * extract<7:0>(v7582))
  t296 = (0x7 * extract<7:0>(v7582))
  t297 = (0x8 * extract<7:0>(v7582))
  t298 = (0x9 * extract<7:0>(v7582))
  t299 = (0xa * extract<7:0>(v7582))
  t300 = (0xb * extract<7:0>(v7582))
  t301 = (0xc * extract<7:0>(v7582))
  t302 = (0xd * extract<7:0>(v7582))
  t303 = (0xe * extract<7:0>(v7582))
  t304 = (0xf * extract<7:0>(v7582))
  t305 = (0x10 * extract<7:0>(v7582))
  t306 = (0x11 * extract<7:0>(v7582))
  t307 = (0x12 * extract<7:0>(v7582))
  t308 = (0x13 * extract<7:0>(v7582))
  t309 = (0x14 * extract<7:0>(v7582))
  t310 = (0x15 * extract<7:0>(v7582))
  t311 = (0x16 * extract<7:0>(v7582))
  t312 = (0x17 * extract<7:0>(v7582))
  t313 = (0x18 * extract<7:0>(v7582))
  t314 = (0x19 * extract<7:0>(v7582))
  t315 = (0x1a * extract<7:0>(v7582))
  t316 = (0x1b * extract<7:0>(v7582))
  t317 = (0x1c * extract<7:0>(v7582))
  t318 = (0x1d * extract<7:0>(v7582))
  t319 = (0x1e * extract<7:0>(v7582))
  t320 = (0x1f * extract<7:0>(v7582))
  t321 = (0x20 * extract<7:0>(v7582))
  t322 = (0x21 * extract<7:0>(v7582))
  t323 = (0x22 * extract<7:0>(v7582))
  t324 = (0x23 * extract<7:0>(v7582))
  t325 = (0x24 * extract<7:0>(v7582))
  t326 = (0x25 * extract<7:0>(v7582))
  t327 = (0x26 * extract<7:0>(v7582))
  t328 = (0x27 * extract<7:0>(v7582))
  t329 = (0x28 * extract<7:0>(v7582))
  t330 = (0x29 * extract<7:0>(v7582))
  t331 = (0x2a * extract<7:0>(v7582))
  t332 = (0x2b * extract<7:0>(v7582))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142be81c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8fb72: mov rbp, rsp
    rbp = v2809;

    // 0x140f8fb7c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f8fb8b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140f8fb93: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x140f8fbbf: mov rdi, rsi
    rdi = v2879;

    // 0x140f8fbed: imul rax, rdi
    rax = v2923;

    // 0x140f8fbff: mov rsi, rdx
    rsi = v2844;

    // 0x140f8fc17: mov rax, rsi
    rax = v2968;

    // 0x140f8fc1d: mov rdi, rax
    rdi = v2979;

    // 0x140f8fc32: mov rax, rcx
    rax = v2961;

    // 0x140f8fc38: add rax, rdi
    rax = v2984;

    // 0x140f8fc65: mov r8, rax
    r8 = v3007;

    // 0x140f8fc6c: mov rsi, rax
    rsi = v3007;

    // 0x140f8fcae: mov r9, rax
    r9 = v3007;

    // 0x140f8fcfc: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x140f8fd1e: mov rdi, rax
    rdi = v3364;

    // 0x140f8fd2b: mov rdx, rsi
    rdx = v3336;

    // 0x140f8fd35: mov rcx, rdx
    rcx = v3384;

    // 0x140f8fd3c: mov r9, rdx
    r9 = v3384;

    // 0x140f8fd58: mov r11, r9
    r11 = v3445;

    // 0x140f8fd65: mov rdx, rsi
    rdx = v3336;

    // 0x140f8fd6f: mov rcx, rdx
    rcx = v3462;

    // 0x140f8fd76: mov r8, rdx
    r8 = v3462;

    // 0x140f8fd8a: mov r9, rsi
    r9 = v3336;

    // 0x140f8fd94: mov rcx, r9
    rcx = v3502;

    // 0x140f8fd9b: mov r10, r9
    r10 = v3502;

    // 0x140f8fda2: shr r10, cl
    r10 = v3517;

    // 0x140f8fdc0: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x140f8fe05: mov r9, rsi
    r9 = v3336;

    // 0x140f8fe0f: mov rcx, r9
    rcx = v3652;

    // 0x140f8fe16: mov r10, r9
    r10 = v3652;

    // 0x140f8fe50: mov rcx, rsi
    rcx = v3733;

    // 0x140f8fe57: mov r10, rsi
    r10 = v3733;

    // 0x140f8fe99: mov r8, rsi
    r8 = v3819;

    // 0x140f8fe9c: xor r8, r10
    r8 = v3821;

    // 0x140f8fea3: mov rcx, r8
    rcx = v3832;

    // 0x140f8feaa: mov r9, r8
    r9 = v3832;

    // 0x140f8fec1: mov rbx, rsi
    rbx = v3819;

    // 0x140f8fec4: xor rbx, r11
    rbx = v3868;

    // 0x140f8fecb: mov rcx, rbx
    rcx = v3879;

    // 0x140f8fed2: mov r8, rbx
    r8 = v3879;

    // 0x140f8fef4: mov rbx, rsi
    rbx = v3819;

    // 0x140f8fef7: xor rbx, r11
    rbx = v3930;

    // 0x140f8fefe: mov rcx, rbx
    rcx = v3941;

    // 0x140f8ff05: mov r15, rbx
    r15 = v3941;

    // 0x140f8ff45: xor rsi, r11
    rsi = v4022;

    // 0x140f8ff4c: mov rcx, rsi
    rcx = v4031;

    // 0x140f8ff53: mov rbx, rsi
    rbx = v4031;

    // 0x140f8ffce: mov rsi, rax
    rsi = v4187;

    // 0x140f8ffd8: mov rcx, rsi
    rcx = v4200;

    // 0x140f8ffdf: mov rdi, rsi
    rdi = v4200;

    // 0x140f8fff6: mov r10, rax
    r10 = v4187;

    // 0x140f90000: mov rcx, r10
    rcx = v4247;

    // 0x140f90007: mov rsi, r10
    rsi = v4247;

    // 0x140f90029: mov r9, rax
    r9 = v4187;

    // 0x140f90033: mov rcx, r9
    rcx = v4309;

    // 0x140f9003a: mov r10, r9
    r10 = v4309;

    // 0x140f90075: mov r9, rax
    r9 = v4187;

    // 0x140f90086: mov rcx, r9
    rcx = v4403;

    // 0x140f9008d: mov r10, r9
    r10 = v4403;

    // 0x140f900c5: sub rdi, r14
    rdi = v4479;

    // 0x140f900c8: imul rdi, r9
    rdi = v4481;

    // 0x140f900dd: mov r9, rcx
    r9 = v4508;

    // 0x140f900f1: mov r8, rax
    r8 = v4187;

    // 0x140f900fb: mov rcx, r8
    rcx = v4539;

    // 0x140f90102: mov rax, r8
    rax = v4539;

    // 0x140f9011d: add rdi, r14
    rdi = v4489;

    // 0x140f90120: mov rcx, rax
    rcx = v4579;

    // 0x140f90159: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x140f9016b: mov r8, rax
    r8 = v4655;

    // 0x140f9016e: mov r10, rax
    r10 = v4655;

    // 0x140f90178: mov rcx, r8
    rcx = v4670;

    // 0x140f9017f: mov rdx, r8
    rdx = v4670;

    // 0x140f90189: add rbx, rdi
    rbx = v4597;

    // 0x140f9019d: mov rdi, rax
    rdi = v4655;

    // 0x140f901a7: mov rcx, rdi
    rcx = v4729;

    // 0x140f901ae: mov r8, rdi
    r8 = v4729;

    // 0x140f901cf: mov r11, rax
    r11 = v4778;

    // 0x140f901e3: mov rdi, r10
    rdi = v4661;

    // 0x140f901ed: mov rcx, rdi
    rcx = v4809;

    // 0x140f901f4: mov r8, rdi
    r8 = v4809;

    // 0x140f90245: imul r9, rax
    r9 = v4911;

    // 0x140f90249: mov rcx, r11
    rcx = v4785;

    // 0x140f9025d: mov r15, r10
    r15 = v4661;

    // 0x140f9026b: mov rcx, r10
    rcx = v4969;

    // 0x140f90272: mov r11, r10
    r11 = v4969;

    // 0x140f902ab: mov rsi, rax
    rsi = v5049;

    // 0x140f902bc: mov r8, r15
    r8 = v4949;

    // 0x140f902c6: mov rcx, r8
    rcx = v5080;

    // 0x140f902cd: mov rax, r8
    rax = v5080;

    // 0x140f902e8: mov rdi, rax
    rdi = v5120;

    // 0x140f902f1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140f90303: mov r11, rax
    r11 = v5156;

    // 0x140f90306: xor r11, r10
    r11 = t2;

    // 0x140f90309: imul r11, r10
    r11 = t3;

    // 0x140f9030d: mov rcx, r11
    rcx = v5169;

    // 0x140f90310: shr rcx, 0x3c
    rcx = t4;

    // 0x140f90314: mov r14, r12
    r14 = v2673;

    // 0x140f90317: mov r12, r11
    r12 = v5169;

    // 0x140f9031a: shr r12, 0x20
    r12 = t5;

    // 0x140f9031e: shr r12, cl
    r12 = t6;

    // 0x140f9032e: xor r12, r11
    r12 = t7;

    // 0x140f90331: imul r12, r10
    r12 = t8;

    // 0x140f9033f: mov r10, rax
    r10 = v5156;

    // 0x140f90342: xor r10, rdi
    r10 = t9;

    // 0x140f90345: imul r10, rdi
    r10 = t10;

    // 0x140f90349: mov rcx, r10
    rcx = v5232;

    // 0x140f9034c: shr rcx, 0x3c
    rcx = t11;

    // 0x140f90350: mov r15, r10
    r15 = v5232;

    // 0x140f90353: shr r15, 0x20
    r15 = t12;

    // 0x140f90357: shr r15, cl
    r15 = t13;

    // 0x140f9035a: xor r15, r10
    r15 = t14;

    // 0x140f9035d: imul r15, rdi
    r15 = t15;

    // 0x140f90361: xor r15, r12
    r15 = t16;

    // 0x140f9036e: xor r11, r15
    r11 = t17;

    // 0x140f9037b: mov r10, rax
    r10 = v5156;

    // 0x140f9037e: xor r10, rdi
    r10 = t18;

    // 0x140f90381: imul r10, rdi
    r10 = t19;

    // 0x140f90385: mov rcx, r10
    rcx = v5299;

    // 0x140f90388: shr rcx, 0x3c
    rcx = t20;

    // 0x140f9038c: mov r15, r10
    r15 = v5299;

    // 0x140f9038f: shr r15, 0x20
    r15 = t21;

    // 0x140f90393: shr r15, cl
    r15 = t22;

    // 0x140f90396: xor r15, r10
    r15 = t23;

    // 0x140f90399: imul r15, rdi
    r15 = t24;

    // 0x140f9039d: xor r15, r12
    r15 = t25;

    // 0x140f903aa: xor rcx, r15
    rcx = t26;

    // 0x140f903b4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2879;

    // 0x140f903bb: lea rdi, [r9 + r8]
    rdi = v4932;

    // 0x140f903d7: imul r10, rdx
    r10 = v5382;

    // 0x140f903db: or rcx, r11
    rcx = t27;

    // 0x140f903de: sete r11b
    r11 = t28;

    // 0x140f903ec: mov rdx, rax
    rdx = v5156;

    // 0x140f903ef: xor rdx, r15
    rdx = t29;

    // 0x140f903f2: imul rdx, r15
    rdx = t30;

    // 0x140f903f6: mov rcx, rdx
    rcx = v5427;

    // 0x140f903f9: shr rcx, 0x3c
    rcx = t31;

    // 0x140f903fd: mov r13, rdx
    r13 = v5427;

    // 0x140f90400: shr r13, 0x20
    r13 = t32;

    // 0x140f90404: shr r13, cl
    r13 = t33;

    // 0x140f90407: and r11b, sil
    r11 = t34;

    // 0x140f9040a: xor r13, rdx
    r13 = t35;

    // 0x140f9040d: imul r13, r15
    r13 = t36;

    // 0x140f90411: xor r13, r12
    r13 = t37;

    // 0x140f90424: sete r15b
    r15 = t38;

    // 0x140f90432: xor rax, rdx
    rax = t39;

    // 0x140f90435: imul rax, rdx
    rax = t40;

    // 0x140f90439: mov rcx, rax
    rcx = v5509;

    // 0x140f9043c: shr rcx, 0x3c
    rcx = t41;

    // 0x140f90440: mov rsi, rax
    rsi = v5509;

    // 0x140f90443: shr rsi, 0x20
    rsi = t42;

    // 0x140f90447: shr rsi, cl
    rsi = t43;

    // 0x140f9044a: movzx ecx, r11b
    rcx = t44;

    // 0x140f9044e: and r15d, ecx
    r15 = t45;

    // 0x140f90451: xor rsi, rax
    rsi = t46;

    // 0x140f90454: imul rsi, rdx
    rsi = t47;

    // 0x140f90458: xor rsi, r12
    rsi = t48;

    // 0x140f90462: mov rax, rsi
    rax = v5561;

    // 0x140f90465: sub rax, rbx
    rax = t49;

    // 0x140f90468: sub rax, r9
    rax = t50;

    // 0x140f9046b: sub rax, r8
    rax = v5589;

    // 0x140f9046e: sub rax, r10
    rax = t51;

    // 0x140f9047b: add rcx, rax
    rcx = t52;

    // 0x140f9047e: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x140f9049b: imul rcx, r15
    rcx = t53;

    // 0x140f9049f: add rax, rcx
    rax = t54;

    // 0x140f904a2: mov rbx, rax
    rbx = v5666;

    // 0x140f904ac: mov r8, qword ptr [r14 + 0x198]
    r8 = v2729;

    // 0x140f904f0: mov r10, rcx
    r10 = v5798;

    // 0x140f904f7: or r10, rdi
    r10 = v5755;

    // 0x140f90517: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140f9051b: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140f9051f: mov r9, qword ptr [r14 + 0x50]
    r9 = v2054;

    // 0x140f9052a: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x140f90538: mov r9, qword ptr [r14 + 0x170]
    r9 = v2049;

    // 0x140f9054d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2931;

    // 0x140f90551: mov r14, qword ptr [rbp - 0x18]
    r14 = v3420;

    // 0x140f90585: mov r10, r13
    r10 = v5983;

    // 0x140f9058c: or rdi, r10
    rdi = v5993;

    // 0x140f905b3: btr rdi, 0x3f
    rdi = v6009;

    // 0x140f905b8: or rdi, rdx
    rdi = v6080;

    // 0x140f905bb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4919;

    // 0x140f905bf: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4461;

    // 0x140f905c6: or rsi, r10
    rsi = v6089;

    // 0x140f905c9: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4508;

    // 0x140f905d0: or rsi, r12
    rsi = v6093;

    // 0x140f905d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5049;

    // 0x140f905d7: or rdx, rsi
    rdx = v6102;

    // 0x140f905da: mov r13, rsi
    r13 = v6102;

    // 0x140f905dd: mov r8, qword ptr [rbp - 0x100]
    r8 = v4132;

    // 0x140f905e4: or rdx, r8
    rdx = v6111;

    // 0x140f905e7: sub rax, rdi
    rax = t55;

    // 0x140f905ea: imul rdx, rax
    rdx = v6129;

    // 0x140f905ee: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3562;

    // 0x140f905f5: sub rsi, rdi
    rsi = t56;

    // 0x140f905f8: sub rsi, rdx
    rsi = t57;

    // 0x140f905fb: mov r9, rsi
    r9 = v6151;

    // 0x140f90608: add rsi, r9
    rsi = t58;

    // 0x140f9060b: add rdi, rdx
    rdi = t59;

    // 0x140f9060e: sub rax, rdx
    rax = t60;

    // 0x140f90611: mov r11, qword ptr [rbp - 0x80]
    r11 = v5390;

    // 0x140f90615: imul rsi, r11
    rsi = v6163;

    // 0x140f90619: add rdi, rsi
    rdi = t61;

    // 0x140f9061c: sub rax, rsi
    rax = t62;

    // 0x140f9061f: imul rax, r15
    rax = t63;

    // 0x140f90623: add rax, rdi
    rax = t64;

    // 0x140f90630: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2846;

    // 0x140f9063a: sub rcx, rdx
    rcx = t65;

    // 0x140f90647: add rsi, rcx
    rsi = t66;

    // 0x140f90657: mov cl, byte ptr [rbp - 0x48]
    rcx = t67;

    // 0x140f9065a: mov r9b, byte ptr [rbp - 1]
    r9 = t68;

    // 0x140f9065e: or cl, r9b
    rcx = t69;

    // 0x140f9066e: or rcx, r15
    rcx = v5543;

    // 0x140f90675: imul rsi, rcx
    rsi = t70;

    // 0x140f90679: add rdi, rsi
    rdi = v6309;

    // 0x140f9067c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5025;

    // 0x140f9068a: mov rcx, r15
    rcx = v5543;

    // 0x140f9068d: or rcx, r11
    rcx = t71;

    // 0x140f90697: mov r15, qword ptr [rbp - 0x78]
    r15 = v5182;

    // 0x140f906a6: setne al
    rax = t72;

    // 0x140f906a9: or al, byte ptr [rbp - 2]
    rax = t72;

    // 0x140f906be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3804;

    // 0x140f906d4: or rsi, rcx
    rsi = t73;

    // 0x140f906e1: imul rcx, rsi
    rcx = t74;

    // 0x140f906ef: add rax, rcx
    rax = t75;

    // 0x140f906fc: mov rcx, r14
    rcx = v6223;

    // 0x140f90713: imul rax, qword ptr [rbp - 0x98]
    rax = t76;

    // 0x140f90721: mov r11, qword ptr [rbp - 0x10]
    r11 = v5687;

    // 0x140f90725: mov rdx, r11
    rdx = v6530;

    // 0x140f90739: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4661;

    // 0x140f90744: mov rdi, r8
    rdi = v6120;

    // 0x140f9074b: add rcx, rdx
    rcx = v6534;

    // 0x140f90756: mov rax, qword ptr [rbp - 0x68]
    rax = v2844;

    // 0x140f90761: imul r13, rax
    r13 = v6599;

    // 0x140f9076d: sub r11, rax
    r11 = v6593;

    // 0x140f90770: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3420;

    // 0x140f90774: sub rcx, rax
    rcx = v6643;

    // 0x140f90777: mov r8, qword ptr [rbp - 0x90]
    r8 = v5623;

    // 0x140f9079d: sub r8, r15
    r8 = v6663;

    // 0x140f907ad: imul rsi, r10
    rsi = v6703;

    // 0x140f907b5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4579;

    // 0x140f907cf: mov rdx, r12
    rdx = v6100;

    // 0x140f907da: or rdx, r10
    rdx = v6091;

    // 0x140f907f5: add rax, rsi
    rax = v6784;

    // 0x140f907f8: imul rax, rdx
    rax = v6786;

    // 0x140f907fc: mov r14, rax
    r14 = v6794;

    // 0x140f90806: or r9b, al
    r9 = t68;

    // 0x140f90811: mov r12, qword ptr [rbp - 0x58]
    r12 = v5049;

    // 0x140f90815: mov r9, r11
    r9 = v6635;

    // 0x140f90820: mov rax, rcx
    rax = v6645;

    // 0x140f90823: sub rax, r9
    rax = v6855;

    // 0x140f90826: mov r9, qword ptr [rbp - 0x80]
    r9 = v5390;

    // 0x140f9082a: imul rax, r9
    rax = v6857;

    // 0x140f90850: mov r10, qword ptr [rbp - 0x60]
    r10 = v4919;

    // 0x140f90854: imul r13, r10
    r13 = v6898;

    // 0x140f90862: sub rsi, r11
    rsi = v6912;

    // 0x140f90872: mov rax, r9
    rax = v6865;

    // 0x140f90875: imul r14, r9
    r14 = v6942;

    // 0x140f9087c: or rax, r12
    rax = v6956;

    // 0x140f90883: or rax, r12
    rax = v6963;

    // 0x140f90895: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5888;

    // 0x140f9089c: imul rdx, r9
    rdx = t77;

    // 0x140f908a0: imul rax, r9
    rax = v6983;

    // 0x140f908ae: imul rcx, rax
    rcx = t78;

    // 0x140f908b2: add rcx, rdx
    rcx = t79;

    // 0x140f908bf: imul rdx, r9
    rdx = t80;

    // 0x140f908c3: imul rax, r12
    rax = t81;

    // 0x140f908c7: add rax, rdx
    rax = t82;

    // 0x140f908ca: mov r12, qword ptr [rbp - 0x88]
    r12 = v5543;

    // 0x140f908d1: imul rax, r12
    rax = t83;

    // 0x140f908d5: add rax, rcx
    rax = t84;

    // 0x140f908d8: mov r9, qword ptr [rbp - 0x78]
    r9 = v5182;

    // 0x140f908e0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6840;

    // 0x140f908e4: add rcx, qword ptr [rbp - 0x30]
    rcx = v6618;

    // 0x140f908e8: mov rax, qword ptr [rbp - 0x68]
    rax = v6599;

    // 0x140f908f3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6867;

    // 0x140f908fa: add rcx, rdx
    rcx = v7080;

    // 0x140f908fd: imul rax, r12
    rax = t85;

    // 0x140f90901: add rcx, rax
    rcx = t86;

    // 0x140f9090b: mov rax, qword ptr [rbp - 0x98]
    rax = v4187;

    // 0x140f90912: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5914;

    // 0x140f90919: sub rcx, rax
    rcx = t87;

    // 0x140f9091c: imul rcx, qword ptr [rbp - 0x48]
    rcx = t88;

    // 0x140f90921: add rcx, rax
    rcx = t89;

    // 0x140f9092b: mov r12, r9
    r12 = v7039;

    // 0x140f9092e: mov r9, qword ptr [rbp - 0x20]
    r9 = v6711;

    // 0x140f90932: add r15, r9
    r15 = v7158;

    // 0x140f90935: mov rax, qword ptr [rbp - 0x38]
    rax = v6493;

    // 0x140f9093f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6756;

    // 0x140f90943: sub rax, rdx
    rax = v7178;

    // 0x140f90946: mov rcx, rax
    rcx = v7188;

    // 0x140f90956: imul rax, r10
    rax = v7200;

    // 0x140f9095a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5120;

    // 0x140f90967: mov r10, r9
    r10 = v7158;

    // 0x140f9096a: sub rcx, rdx
    rcx = v7222;

    // 0x140f9096d: mov r9, rdx
    r9 = v7186;

    // 0x140f90973: mov rdx, rcx
    rdx = v7242;

    // 0x140f90988: add r8, qword ptr [rbp - 0xf8]
    r8 = t90;

    // 0x140f9098f: sub r8, r10
    r8 = t91;

    // 0x140f90992: sub r8, r9
    r8 = v7274;

    // 0x140f90995: sub r8, rax
    r8 = t92;

    // 0x140f90998: sub r8, rcx
    r8 = v7290;

    // 0x140f909a5: add rdx, r8
    rdx = t93;

    // 0x140f909b2: add rbx, r9
    rbx = v7324;

    // 0x140f909b8: add rbx, rcx
    rbx = v7340;

    // 0x140f909c8: mov r8, qword ptr [rbp - 0x88]
    r8 = v5543;

    // 0x140f909cf: imul rdx, r8
    rdx = t94;

    // 0x140f909d3: add rax, rdx
    rax = t95;

    // 0x140f909de: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5623;

    // 0x140f909e5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5901;

    // 0x140f90a1f: imul rax, r8
    rax = t96;

    // 0x140f90a23: add rdi, rdx
    rdi = v7393;

    // 0x140f90a2d: add rdi, r11
    rdi = v7474;

    // 0x140f90a33: add rdi, rax
    rdi = t97;

    // 0x140f90a40: add rax, rdi
    rax = t98;

    // 0x140f90a43: add rax, qword ptr [rbp - 0xb8]
    rax = t99;

    // 0x140f90a51: pop rbp
    rbp = v2057;

    // 0x140427f44: mov rsp, r12
    rsp = v7156;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6313;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6511;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7031;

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
    rax = v7102;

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
    rdx = v7137;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140427f54: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee77 = t107;
    *(uint8_t*)0x7fff001fee76 = t108;
    *(uint8_t*)0x7fff001fee75 = t109;
    *(uint8_t*)0x7fff001fee74 = t110;
    *(uint8_t*)0x7fff001fee73 = t111;
    *(uint8_t*)0x7fff001fee72 = t112;
    *(uint8_t*)0x7fff001fee71 = t113;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t114;
    *(uint8_t*)0x7fff001fee96 = t115;
    *(uint8_t*)0x7fff001fee95 = t116;
    *(uint8_t*)0x7fff001fee94 = t117;
    *(uint8_t*)0x7fff001fee93 = t118;
    *(uint8_t*)0x7fff001fee92 = t119;
    *(uint8_t*)0x7fff001fee91 = t120;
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
    *(uint8_t*)0x7fff001feecf = t121;
    *(uint8_t*)0x7fff001feece = t122;
    *(uint8_t*)0x7fff001feecd = t123;
    *(uint8_t*)0x7fff001feecc = t124;
    *(uint8_t*)0x7fff001feecb = t125;
    *(uint8_t*)0x7fff001feeca = t126;
    *(uint8_t*)0x7fff001feec9 = t127;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001fef2f = t135;
    *(uint8_t*)0x7fff001fef2e = t136;
    *(uint8_t*)0x7fff001fef2d = t137;
    *(uint8_t*)0x7fff001fef2c = t138;
    *(uint8_t*)0x7fff001fef2b = t139;
    *(uint8_t*)0x7fff001fef2a = t140;
    *(uint8_t*)0x7fff001fef29 = t141;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t142;
    *(uint8_t*)0x7fff001fef3e = t143;
    *(uint8_t*)0x7fff001fef3d = t144;
    *(uint8_t*)0x7fff001fef3c = t145;
    *(uint8_t*)0x7fff001fef3b = t146;
    *(uint8_t*)0x7fff001fef3a = t147;
    *(uint8_t*)0x7fff001fef39 = t148;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t149;
    *(uint8_t*)0x7fff001fef46 = t150;
    *(uint8_t*)0x7fff001fef45 = t151;
    *(uint8_t*)0x7fff001fef44 = t152;
    *(uint8_t*)0x7fff001fef43 = t153;
    *(uint8_t*)0x7fff001fef42 = t154;
    *(uint8_t*)0x7fff001fef41 = t155;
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
    *(uint8_t*)0x7fff001fef67 = t156;
    *(uint8_t*)0x7fff001fef66 = t157;
    *(uint8_t*)0x7fff001fef65 = t158;
    *(uint8_t*)0x7fff001fef64 = t159;
    *(uint8_t*)0x7fff001fef63 = t160;
    *(uint8_t*)0x7fff001fef62 = t161;
    *(uint8_t*)0x7fff001fef61 = t162;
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
    *(uint8_t*)0x7fff001fef97 = t163;
    *(uint8_t*)0x7fff001fef96 = t164;
    *(uint8_t*)0x7fff001fef95 = t165;
    *(uint8_t*)0x7fff001fef94 = t166;
    *(uint8_t*)0x7fff001fef93 = t167;
    *(uint8_t*)0x7fff001fef92 = t168;
    *(uint8_t*)0x7fff001fef91 = t169;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t170;
    *(uint8_t*)0x7fff001fef9e = t171;
    *(uint8_t*)0x7fff001fef9d = t172;
    *(uint8_t*)0x7fff001fef9c = t173;
    *(uint8_t*)0x7fff001fef9b = t174;
    *(uint8_t*)0x7fff001fef9a = t175;
    *(uint8_t*)0x7fff001fef99 = t176;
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
    *(uint8_t*)0x7fff001fefb7 = t177;
    *(uint8_t*)0x7fff001fefb6 = t178;
    *(uint8_t*)0x7fff001fefb5 = t179;
    *(uint8_t*)0x7fff001fefb4 = t180;
    *(uint8_t*)0x7fff001fefb3 = t181;
    *(uint8_t*)0x7fff001fefb2 = t182;
    *(uint8_t*)0x7fff001fefb1 = t183;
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

    // 0x140440d98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142be81d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142be81e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142be81f4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142be8206: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x1;
    *(uint8_t*)0x7fff001fefee = 0x70;
    *(uint8_t*)0x7fff001fefed = 0x8e;
    *(uint8_t*)0x7fff001fefec = 0xd9;
    *(uint8_t*)0x7fff001fefeb = 0x64;
    *(uint8_t*)0x7fff001fefea = 0xbd;
    *(uint8_t*)0x7fff001fefe9 = 0xbb;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142be821b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xc2;
    *(uint8_t*)0x7fff001feff6 = 0x6b;
    *(uint8_t*)0x7fff001feff5 = 0xf0;
    *(uint8_t*)0x7fff001feff4 = 0x79;
    *(uint8_t*)0x7fff001feff3 = 0x9e;
    *(uint8_t*)0x7fff001feff2 = 0xed;
    *(uint8_t*)0x7fff001feff1 = 0x6e;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140f8fb71: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f8fb84: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x140f8fba5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c046fbf438524b9;

    // 0x140f8fbb8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c046fbf438524ba;

    // 0x140f8fbc2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x140f8fbf1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2931;

    // 0x140f8fc02: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x140f8fc7b: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fc83: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fcc7: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fcd8: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fce4: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fd4d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3420;

    // 0x140f8fdc8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t184;
    *(uint8_t*)0x7fff001fed16 = t185;
    *(uint8_t*)0x7fff001fed15 = t186;
    *(uint8_t*)0x7fff001fed14 = t187;
    *(uint8_t*)0x7fff001fed13 = t188;
    *(uint8_t*)0x7fff001fed12 = t189;
    *(uint8_t*)0x7fff001fed11 = t190;
    *(uint64_t*)0x7fff001fed10 = v3562;

    // 0x140f8fdd2: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3581;

    // 0x140f8fdf8: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x140f8fe3c: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140f8fe79: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe50e11145ba55d2e;

    // 0x140f8fe80: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3804;

    // 0x140f8ff38: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140f8ff77: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xfc;
    *(uint8_t*)0x7fff001fed2e = 0xfd;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0x7f;
    *(uint64_t*)0x7fff001fed28 = v4087;

    // 0x140f8ff91: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4132;

    // 0x140f8ffa6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x842305bb58c3b0e1;

    // 0x140f8ffa9: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140f8ffb9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x842305bb58c3b0e2;

    // 0x140f90078: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v4187;

    // 0x140f900b4: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4461;

    // 0x140f900d7: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f900e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4508;

    // 0x140f90116: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x42;
    *(uint8_t*)0x7fff001fed1e = 0x6a;
    *(uint8_t*)0x7fff001fed1d = 0xcb;
    *(uint8_t*)0x7fff001fed1c = 0x6;
    *(uint8_t*)0x7fff001fed1b = 0xcb;
    *(uint8_t*)0x7fff001fed1a = 0x3c;
    *(uint8_t*)0x7fff001fed19 = 0x9a;
    *(uint64_t*)0x7fff001fed18 = v4579;

    // 0x140f90141: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x656fefdace245741;

    // 0x140f90144: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140f90152: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x656fefdace245742;

    // 0x140f901d2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x5b;
    *(uint8_t*)0x7fff001fed76 = 0x6;
    *(uint8_t*)0x7fff001fed75 = 0xbc;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0xf3;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0x64;
    *(uint64_t*)0x7fff001fed70 = v4778;

    // 0x140f90215: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x88;
    *(uint8_t*)0x7fff001fed6e = 0xd3;
    *(uint8_t*)0x7fff001fed6d = 0x4e;
    *(uint8_t*)0x7fff001fed6c = 0xa0;
    *(uint8_t*)0x7fff001fed6b = 0x36;
    *(uint8_t*)0x7fff001fed6a = 0xb8;
    *(uint8_t*)0x7fff001fed69 = 0xb2;
    *(uint64_t*)0x7fff001fed68 = v4858;

    // 0x140f90221: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xc;

    // 0x140f90227: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0xc2;
    *(uint8_t*)0x7fff001fed8e = 0x6b;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x79;
    *(uint8_t*)0x7fff001fed8b = 0x9e;
    *(uint8_t*)0x7fff001fed8a = 0xed;
    *(uint8_t*)0x7fff001fed89 = 0x6e;
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x140f90241: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4919;

    // 0x140f90260: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x140f90296: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xe5;
    *(uint8_t*)0x7fff001fed86 = 0xe9;
    *(uint8_t*)0x7fff001fed85 = 0x3b;
    *(uint8_t*)0x7fff001fed84 = 0xd6;
    *(uint8_t*)0x7fff001fed83 = 0x13;
    *(uint8_t*)0x7fff001fed82 = 0x5b;
    *(uint8_t*)0x7fff001fed81 = 0xc4;
    *(uint64_t*)0x7fff001fed80 = v5025;

    // 0x140f902ae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5049;

    // 0x140f902e1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x7;
    *(uint8_t*)0x7fff001fed26 = 0xeb;
    *(uint8_t*)0x7fff001fed25 = 0xf1;
    *(uint8_t*)0x7fff001fed24 = 0x60;
    *(uint8_t*)0x7fff001fed23 = 0xfa;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0x53;
    *(uint64_t*)0x7fff001fed20 = v5120;

    // 0x140f903d3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5390;

    // 0x140f90421: cmp r13, rcx
    *(bytes<0>*)<sym> = t191;

    // 0x140f9044a: movzx ecx, r11b
    *(bytes<0>*)<sym> = t192;
    *(bytes<0>*)<sym> = t193;

    // 0x140f9044e: and r15d, ecx
    *(bytes<0>*)<sym> = t194;

    // 0x140f9045b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t195;
    *(uint8_t*)0x7fff001fed3e = t196;
    *(uint8_t*)0x7fff001fed3d = t197;
    *(uint8_t*)0x7fff001fed3c = t198;
    *(uint8_t*)0x7fff001fed3b = t199;
    *(uint8_t*)0x7fff001fed3a = t200;
    *(uint8_t*)0x7fff001fed39 = t201;
    *(uint64_t*)0x7fff001fed38 = v5561;

    // 0x140f90481: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0x1e;
    *(uint8_t*)0x7fff001feda5 = 0xf;
    *(uint8_t*)0x7fff001feda4 = 0x44;
    *(uint8_t*)0x7fff001feda3 = 0x32;
    *(uint8_t*)0x7fff001feda2 = 0xa4;
    *(uint8_t*)0x7fff001feda1 = 0x8d;
    *(uint64_t*)0x7fff001feda0 = v5623;

    // 0x140f904a5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t202;
    *(uint8_t*)0x7fff001fed7e = t203;
    *(uint8_t*)0x7fff001fed7d = t204;
    *(uint8_t*)0x7fff001fed7c = t205;
    *(uint8_t*)0x7fff001fed7b = t206;
    *(uint8_t*)0x7fff001fed7a = t207;
    *(uint8_t*)0x7fff001fed79 = t208;
    *(uint64_t*)0x7fff001fed78 = v5666;

    // 0x140f904d8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5687;

    // 0x140f904e0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x140f904e7: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff8e001;

    // 0x140f90504: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9050d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffffc51;

    // 0x140f90513: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v5182;

    // 0x140f90523: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t209;
    *(uint8_t*)0x7fff001fed5e = t210;
    *(uint8_t*)0x7fff001fed5d = t211;
    *(uint8_t*)0x7fff001fed5c = t212;
    *(uint8_t*)0x7fff001fed5b = t213;
    *(uint8_t*)0x7fff001fed5a = t214;
    *(uint8_t*)0x7fff001fed59 = t215;
    *(uint64_t*)0x7fff001fed58 = v5888;

    // 0x140f90531: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v5901;

    // 0x140f9053f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t216;
    *(uint8_t*)0x7fff001fed4e = t217;
    *(uint8_t*)0x7fff001fed4d = t218;
    *(uint8_t*)0x7fff001fed4c = t219;
    *(uint8_t*)0x7fff001fed4b = t220;
    *(uint8_t*)0x7fff001fed4a = t221;
    *(uint8_t*)0x7fff001fed49 = t222;
    *(uint64_t*)0x7fff001fed48 = v5914;

    // 0x140f90555: mov qword ptr [r11 + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0xe0;
    *(uint8_t*)0x7fff001ff00e = 0x19;
    *(uint8_t*)0x7fff001ff00d = 0xe6;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v5931;

    // 0x140f90598: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f905a1: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f90667: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t223;
    *(uint8_t*)0x7fff001fedae = t224;
    *(uint8_t*)0x7fff001fedad = t225;
    *(uint8_t*)0x7fff001fedac = t226;
    *(uint8_t*)0x7fff001fedab = t227;
    *(uint8_t*)0x7fff001fedaa = t228;
    *(uint8_t*)0x7fff001feda9 = t229;
    *(uint64_t*)0x7fff001feda8 = v5543;

    // 0x140f90671: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t230;
    *(uint8_t*)0x7fff001fedee = t231;
    *(uint8_t*)0x7fff001feded = t232;
    *(uint8_t*)0x7fff001fedec = t233;
    *(uint8_t*)0x7fff001fedeb = t227;
    *(uint8_t*)0x7fff001fedea = t228;
    *(uint8_t*)0x7fff001fede9 = t229;
    *(uint64_t*)0x7fff001fede8 = v6291;

    // 0x140f9069b: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t234;
    *(uint8_t*)0x7fff001fee46 = t235;
    *(uint8_t*)0x7fff001fee45 = t236;
    *(uint8_t*)0x7fff001fee44 = t237;
    *(uint8_t*)0x7fff001fee43 = t238;
    *(uint8_t*)0x7fff001fee42 = t239;
    *(uint8_t*)0x7fff001fee41 = t240;
    *(uint64_t*)0x7fff001fee40 = v5674;

    // 0x140f9069e: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v6213;

    // 0x140f906a2: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
    *(uint64_t*)0x7fff001fee70 = v6313;

    // 0x140f906ae: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v4087;

    // 0x140f9070f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x7a;
    *(uint8_t*)0x7fff001fedfe = 0x12;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0xfb;
    *(uint8_t*)0x7fff001fedfb = 0x34;
    *(uint8_t*)0x7fff001fedfa = 0x89;
    *(uint8_t*)0x7fff001fedf9 = 0x88;
    *(uint64_t*)0x7fff001fedf8 = v6493;

    // 0x140f9072b: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t255;
    *(uint8_t*)0x7fff001fee8e = t256;
    *(uint8_t*)0x7fff001fee8d = t257;
    *(uint8_t*)0x7fff001fee8c = t258;
    *(uint8_t*)0x7fff001fee8b = t259;
    *(uint8_t*)0x7fff001fee8a = t260;
    *(uint8_t*)0x7fff001fee89 = t261;
    *(uint64_t*)0x7fff001fee88 = v6511;

    // 0x140f9074e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0xe8;
    *(uint8_t*)0x7fff001fede3 = 0xb1;
    *(uint8_t*)0x7fff001fede2 = 0xa9;
    *(uint8_t*)0x7fff001fede1 = 0x11;
    *(uint64_t*)0x7fff001fede0 = v6574;

    // 0x140f9075d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xfe;
    *(uint8_t*)0x7fff001fedcc = 0x17;
    *(uint8_t*)0x7fff001fedcb = 0x4e;
    *(uint8_t*)0x7fff001fedca = 0x56;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v6599;

    // 0x140f90765: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xfe;
    *(uint8_t*)0x7fff001fee04 = 0x17;
    *(uint8_t*)0x7fff001fee03 = 0x4e;
    *(uint8_t*)0x7fff001fee02 = 0x56;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v6618;

    // 0x140f907b1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xe;
    *(uint8_t*)0x7fff001fee16 = 0xf4;
    *(uint8_t*)0x7fff001fee15 = 0x66;
    *(uint8_t*)0x7fff001fee14 = 0x5f;
    *(uint8_t*)0x7fff001fee13 = 0xe4;
    *(uint8_t*)0x7fff001fee12 = 0xb9;
    *(uint8_t*)0x7fff001fee11 = 0xc9;
    *(uint64_t*)0x7fff001fee10 = v6711;

    // 0x140f907d6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6756;

    // 0x140f907ff: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x64;
    *(uint8_t*)0x7fff001fee0e = 0x88;
    *(uint8_t*)0x7fff001fee0d = 0x6;
    *(uint8_t*)0x7fff001fee0c = 0x7;
    *(uint8_t*)0x7fff001fee0b = 0xd5;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x2d;
    *(uint64_t*)0x7fff001fee08 = v6794;

    // 0x140f9081c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6840;

    // 0x140f9082e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xe0;
    *(uint8_t*)0x7fff001fee1e = 0x19;
    *(uint8_t*)0x7fff001fee1d = 0xe6;
    *(uint8_t*)0x7fff001fee1c = 0xad;
    *(uint8_t*)0x7fff001fee1b = 0x66;
    *(uint8_t*)0x7fff001fee1a = 0x9d;
    *(uint8_t*)0x7fff001fee19 = 0x34;
    *(uint64_t*)0x7fff001fee18 = v6867;

    // 0x140f908dc: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
    *(uint64_t*)0x7fff001fee90 = v7031;

    // 0x140f90904: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v7102;

    // 0x140f90924: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
    *(uint64_t*)0x7fff001fefb0 = v7137;

    // 0x140f909d6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t283;
    *(uint8_t*)0x7fff001fefde = t284;
    *(uint8_t*)0x7fff001fefdd = t285;
    *(uint8_t*)0x7fff001fefdc = t286;
    *(uint8_t*)0x7fff001fefdb = t287;
    *(uint8_t*)0x7fff001fefda = t288;
    *(uint8_t*)0x7fff001fefd9 = t289;
    *(uint64_t*)0x7fff001fefd8 = v7372;

    // 0x140f90a07: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x2d;
    *(uint64_t*)0x7fff001fefe0 = v7417;

    // 0x140427f47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x140427f4c;

    // 0x140427f54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x140427f58;

    // 0xe019e6ad669d34fc: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t290;
    *(uint8_t*)0xe019e6ad669d34fc = t290;

    // 0xe019e6ad669d34fe: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t291;
    *(uint8_t*)0xe019e6ad669d34fc = t291;

    // 0xe019e6ad669d3500: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t292;
    *(uint8_t*)0xe019e6ad669d34fc = t292;

    // 0xe019e6ad669d3502: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t293;
    *(uint8_t*)0xe019e6ad669d34fc = t293;

    // 0xe019e6ad669d3504: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t294;
    *(uint8_t*)0xe019e6ad669d34fc = t294;

    // 0xe019e6ad669d3506: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t295;
    *(uint8_t*)0xe019e6ad669d34fc = t295;

    // 0xe019e6ad669d3508: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t296;
    *(uint8_t*)0xe019e6ad669d34fc = t296;

    // 0xe019e6ad669d350a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t297;
    *(uint8_t*)0xe019e6ad669d34fc = t297;

    // 0xe019e6ad669d350c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t298;
    *(uint8_t*)0xe019e6ad669d34fc = t298;

    // 0xe019e6ad669d350e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t299;
    *(uint8_t*)0xe019e6ad669d34fc = t299;

    // 0xe019e6ad669d3510: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t300;
    *(uint8_t*)0xe019e6ad669d34fc = t300;

    // 0xe019e6ad669d3512: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t301;
    *(uint8_t*)0xe019e6ad669d34fc = t301;

    // 0xe019e6ad669d3514: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t302;
    *(uint8_t*)0xe019e6ad669d34fc = t302;

    // 0xe019e6ad669d3516: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t303;
    *(uint8_t*)0xe019e6ad669d34fc = t303;

    // 0xe019e6ad669d3518: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t304;
    *(uint8_t*)0xe019e6ad669d34fc = t304;

    // 0xe019e6ad669d351a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t305;
    *(uint8_t*)0xe019e6ad669d34fc = t305;

    // 0xe019e6ad669d351c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t306;
    *(uint8_t*)0xe019e6ad669d34fc = t306;

    // 0xe019e6ad669d351e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t307;
    *(uint8_t*)0xe019e6ad669d34fc = t307;

    // 0xe019e6ad669d3520: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t308;
    *(uint8_t*)0xe019e6ad669d34fc = t308;

    // 0xe019e6ad669d3522: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t309;
    *(uint8_t*)0xe019e6ad669d34fc = t309;

    // 0xe019e6ad669d3524: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t310;
    *(uint8_t*)0xe019e6ad669d34fc = t310;

    // 0xe019e6ad669d3526: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t311;
    *(uint8_t*)0xe019e6ad669d34fc = t311;

    // 0xe019e6ad669d3528: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t312;
    *(uint8_t*)0xe019e6ad669d34fc = t312;

    // 0xe019e6ad669d352a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t313;
    *(uint8_t*)0xe019e6ad669d34fc = t313;

    // 0xe019e6ad669d352c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t314;
    *(uint8_t*)0xe019e6ad669d34fc = t314;

    // 0xe019e6ad669d352e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t315;
    *(uint8_t*)0xe019e6ad669d34fc = t315;

    // 0xe019e6ad669d3530: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t316;
    *(uint8_t*)0xe019e6ad669d34fc = t316;

    // 0xe019e6ad669d3532: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t317;
    *(uint8_t*)0xe019e6ad669d34fc = t317;

    // 0xe019e6ad669d3534: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t318;
    *(uint8_t*)0xe019e6ad669d34fc = t318;

    // 0xe019e6ad669d3536: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t319;
    *(uint8_t*)0xe019e6ad669d34fc = t319;

    // 0xe019e6ad669d3538: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t320;
    *(uint8_t*)0xe019e6ad669d34fc = t320;

    // 0xe019e6ad669d353a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t321;
    *(uint8_t*)0xe019e6ad669d34fc = t321;

    // 0xe019e6ad669d353c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t322;
    *(uint8_t*)0xe019e6ad669d34fc = t322;

    // 0xe019e6ad669d353e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t323;
    *(uint8_t*)0xe019e6ad669d34fc = t323;

    // 0xe019e6ad669d3540: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t324;
    *(uint8_t*)0xe019e6ad669d34fc = t324;

    // 0xe019e6ad669d3542: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t325;
    *(uint8_t*)0xe019e6ad669d34fc = t325;

    // 0xe019e6ad669d3544: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t326;
    *(uint8_t*)0xe019e6ad669d34fc = t326;

    // 0xe019e6ad669d3546: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t327;
    *(uint8_t*)0xe019e6ad669d34fc = t327;

    // 0xe019e6ad669d3548: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t328;
    *(uint8_t*)0xe019e6ad669d34fc = t328;

    // 0xe019e6ad669d354a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t329;
    *(uint8_t*)0xe019e6ad669d34fc = t329;

    // 0xe019e6ad669d354c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t330;
    *(uint8_t*)0xe019e6ad669d34fc = t330;

    // 0xe019e6ad669d354e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t331;
    *(uint8_t*)0xe019e6ad669d34fc = t331;

    // 0xe019e6ad669d3550: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t332;
    *(uint8_t*)0xe019e6ad669d34fc = t332;
```
