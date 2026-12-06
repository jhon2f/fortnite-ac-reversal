# Devirtualized pseudocode — chain driver_14048c937

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c937` |
| seed | `0xd82cf72eaa8fdaba` |
| insns_emulated | `4000` |
| expected_insns | `896` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d257` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 7168 |
| stmts after lifting | 8013 |
| constant-only writes before fold | 7279 |
| constant-only writes after fold  | 7279 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6672 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d259
```

## CSE common sub-expressions

```
    t1 = (v4055 ^ v4053)
    t2 = (v4059 * v4053)
    t3 = (v4070 >> 0x3c)
    t4 = (v4079 >> 0x20)
    t5 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
    t6 = (v4097 ^ v4095)
    t7 = (v4099 * v4095)
    t8 = (v4110 >> 0x3c)
    t9 = (v4119 >> 0x20)
   t10 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t11 = (v4088 ^ v4066)
   t12 = (v4135 * v4053)
   t13 = (v4128 ^ v4106)
   t14 = (v4146 * v4095)
   t15 = (v4153 ^ v4142)
   t16 = (v4164 + v4157)
   t17 = (v4176 ^ v4174)
   t18 = (v4178 * v4174)
   t19 = (v4189 >> 0x3c)
   t20 = (v4198 >> 0x20)
   t21 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t22 = (v4207 ^ v4185)
   t23 = (v4214 * v4174)
   t24 = (v4221 ^ v4142)
   t25 = (v4232 ^ v4225)
   t26 = (v4243 ^ v4241)
   t27 = (v4256 * v4241)
   t28 = (v4267 >> 0x3c)
   t29 = (v4276 >> 0x20)
   t30 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t31 = (v4285 ^ v4263)
   t32 = (v4292 * v4241)
   t33 = (v4299 ^ v4142)
   t34 = (v4310 ^ v4303)
   t35 = (v4312 | v4234)
   t36 = concat(0x0, ((v4331 == 1) ? 0x1 : 0x0))
   t37 = (v4337 ^ v4335)
   t38 = (v4339 * v4335)
   t39 = (v4350 >> 0x3c)
   t40 = (v4359 >> 0x20)
   t41 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t42 = (v4368 ^ v4346)
   t43 = (v4375 * v4335)
   t44 = (v4382 ^ v4142)
   t45 = concat(0x0, ((v4408 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4452)
   t47 = (v4453 * v4166)
   t48 = (v4561 - v4460)
   t49 = (v4563 + 0x69f65)
   t50 = (v4571 + v4592)
   t51 = (v4928 - v4920)
   t52 = (v4938 + v4930)
   t53 = (v4952 ^ v4950)
   t54 = (v4956 * v4950)
   t55 = (v4967 >> 0x3c)
   t56 = (v4976 >> 0x20)
   t57 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
   t58 = (v4994 ^ v4992)
   t59 = (v4998 * v4992)
   t60 = (v5009 >> 0x3c)
   t61 = (v5018 >> 0x20)
   t62 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t63 = (v4985 ^ v4963)
   t64 = (v5034 * v4950)
   t65 = (v5027 ^ v5005)
   t66 = (v5045 * v4992)
   t67 = (v5052 ^ v5041)
   t68 = (v5063 ^ v5056)
   t69 = (v5074 ^ v5072)
   t70 = (v5076 * v5072)
   t71 = (v5087 >> 0x3c)
   t72 = (v5096 >> 0x20)
   t73 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t74 = (v5105 ^ v5083)
   t75 = (v5112 * v5072)
   t76 = (v5119 ^ v5041)
   t77 = (v5130 ^ v5123)
   t78 = (v5177 - v5169)
   t79 = (v5132 | v5065)
   t80 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
   t81 = (v5224 ^ v5222)
   t82 = (v5239 * v5222)
   t83 = (v5250 >> 0x3c)
   t84 = (v5259 >> 0x20)
   t85 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t86 = (v5268 ^ v5246)
   t87 = (v5275 * v5222)
   t88 = (v5282 ^ v5041)
   t89 = concat(0x0, ((v5308 == 1) ? 0x1 : 0x0))
   t90 = (v5404 ^ v5402)
   t91 = (v5406 * v5402)
   t92 = (v5417 >> 0x3c)
   t93 = (v5426 >> 0x20)
   t94 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t95 = (v5435 ^ v5413)
   t96 = (v5462 * v5402)
   t97 = (v5469 ^ v5041)
   t98 = (v5491 - v5169)
   t99 = (v5573 + v5523)
  t100 = (v5608 - v5600)
  t101 = (v5985 - v5169)
  t102 = (v6019 + v6011)
  t103 = (v6029 + v6031)
  t104 = (v4592 + v6033)
  t105 = (v6084 + v6076)
  t106 = (v6119 - v6117)
  t107 = (v6117 + v6166)
  t108 = -(v6170)
  t109 = -(v6192)
  t110 = (v6218 - v6170)
  t111 = (v6249 + v6241)
  t112 = (v5323 - v6368)
  t113 = (v6404 - v6368)
  t114 = (v6411 - v6398)
  t115 = (v6427 + v6419)
  t116 = (v6398 + v6368)
  t117 = (v6370 - v6398)
  t118 = (v6609 & v6607)
  t119 = (v6597 & v6607)
  t120 = (v6586 >> 0x25)
  t121 = zext<?>(v6641)
  t122 = zext<?>(v6657)
  t123 = zext<?>(v6681)
  t124 = (v6682 << 0x25)
  t125 = (v6711 - v6697)
  t126 = (v6728 + v6697)
  t127 = (v6927 + v5473)
  t128 = (v6929 + v6963)
  t129 = (v7062 - v4460)
  t130 = (v7064 - v7072)
  t131 = (v7084 + v7082)
  t132 = (v7094 + v7072)
  t133 = (v7104 + v7096)
  t134 = (v7307 + v6098)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2403)
  t199 = extract<55:48>(v2403)
  t200 = extract<47:40>(v2403)
  t201 = extract<39:32>(v2403)
  t202 = extract<31:24>(v2403)
  t203 = extract<23:16>(v2403)
  t204 = extract<15:8>(v2403)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v4057)
  t220 = extract<55:48>(v4057)
  t221 = extract<47:40>(v4057)
  t222 = extract<39:32>(v4057)
  t223 = extract<31:24>(v4057)
  t224 = extract<23:16>(v4057)
  t225 = extract<15:8>(v4057)
  t226 = (v4386 - v4393)
  t227 = (extract<31:0>(v4410) & extract<31:0>(v4333))
  t228 = extract<63:56>(v4460)
  t229 = extract<55:48>(v4460)
  t230 = extract<47:40>(v4460)
  t231 = extract<39:32>(v4460)
  t232 = extract<31:24>(v4460)
  t233 = extract<23:16>(v4460)
  t234 = extract<15:8>(v4460)
  t235 = extract<63:56>(v4996)
  t236 = extract<55:48>(v4996)
  t237 = extract<47:40>(v4996)
  t238 = extract<39:32>(v4996)
  t239 = extract<31:24>(v4996)
  t240 = extract<23:16>(v4996)
  t241 = extract<15:8>(v4996)
  t242 = (v5286 - v5293)
  t243 = extract<63:56>(v5325)
  t244 = extract<55:48>(v5325)
  t245 = extract<47:40>(v5325)
  t246 = extract<39:32>(v5325)
  t247 = extract<31:24>(v5325)
  t248 = extract<23:16>(v5325)
  t249 = extract<15:8>(v5325)
  t250 = extract<63:56>(v5338)
  t251 = extract<55:48>(v5338)
  t252 = extract<47:40>(v5338)
  t253 = extract<39:32>(v5338)
  t254 = extract<31:24>(v5338)
  t255 = extract<23:16>(v5338)
  t256 = extract<15:8>(v5338)
  t257 = extract<63:56>(v5351)
  t258 = extract<55:48>(v5351)
  t259 = extract<47:40>(v5351)
  t260 = extract<39:32>(v5351)
  t261 = extract<31:24>(v5351)
  t262 = extract<23:16>(v5351)
  t263 = extract<15:8>(v5351)
  t264 = extract<63:56>(v5364)
  t265 = extract<55:48>(v5364)
  t266 = extract<47:40>(v5364)
  t267 = extract<39:32>(v5364)
  t268 = extract<31:24>(v5364)
  t269 = extract<23:16>(v5364)
  t270 = extract<15:8>(v5364)
  t271 = extract<63:56>(v5473)
  t272 = extract<55:48>(v5473)
  t273 = extract<47:40>(v5473)
  t274 = extract<39:32>(v5473)
  t275 = extract<31:24>(v5473)
  t276 = extract<23:16>(v5473)
  t277 = extract<15:8>(v5473)
  t278 = extract<63:56>(v5169)
  t279 = extract<55:48>(v5169)
  t280 = extract<47:40>(v5169)
  t281 = extract<39:32>(v5169)
  t282 = extract<31:24>(v5169)
  t283 = extract<23:16>(v5169)
  t284 = extract<15:8>(v5169)
  t285 = extract<63:56>(v6033)
  t286 = extract<55:48>(v6033)
  t287 = extract<47:40>(v6033)
  t288 = extract<39:32>(v6033)
  t289 = extract<31:24>(v6033)
  t290 = extract<23:16>(v6033)
  t291 = extract<15:8>(v6033)
  t292 = extract<63:56>(v6098)
  t293 = extract<55:48>(v6098)
  t294 = extract<47:40>(v6098)
  t295 = extract<39:32>(v6098)
  t296 = extract<31:24>(v6098)
  t297 = extract<23:16>(v6098)
  t298 = extract<15:8>(v6098)
  t299 = extract<63:56>(v6309)
  t300 = extract<55:48>(v6309)
  t301 = extract<47:40>(v6309)
  t302 = extract<39:32>(v6309)
  t303 = extract<31:24>(v6309)
  t304 = extract<23:16>(v6309)
  t305 = extract<15:8>(v6309)
  t306 = extract<63:56>(v6473)
  t307 = extract<55:48>(v6473)
  t308 = extract<47:40>(v6473)
  t309 = extract<39:32>(v6473)
  t310 = extract<31:24>(v6473)
  t311 = extract<23:16>(v6473)
  t312 = extract<15:8>(v6473)
  t313 = extract<31:0>(v6632)
  t314 = (v6618 - v6611)
  t315 = (extract<31:0>(v6632) + zext<?>(v6651))
  t316 = (v6657 - (v6641 + zext<?>(v6675)))
  t317 = extract<63:56>(v6732)
  t318 = extract<55:48>(v6732)
  t319 = extract<47:40>(v6732)
  t320 = extract<39:32>(v6732)
  t321 = extract<31:24>(v6732)
  t322 = extract<23:16>(v6732)
  t323 = extract<15:8>(v6732)
  t324 = extract<63:56>(v6899)
  t325 = extract<55:48>(v6899)
  t326 = extract<47:40>(v6899)
  t327 = extract<39:32>(v6899)
  t328 = extract<31:24>(v6899)
  t329 = extract<23:16>(v6899)
  t330 = extract<15:8>(v6899)
  t331 = extract<63:56>(v7120)
  t332 = extract<55:48>(v7120)
  t333 = extract<47:40>(v7120)
  t334 = extract<39:32>(v7120)
  t335 = extract<31:24>(v7120)
  t336 = extract<23:16>(v7120)
  t337 = extract<15:8>(v7120)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137d052: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141debb2d: mov rbp, rsp
    rbp = v2770;

    // 0x141debb37: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141debb46: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141debb4e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141debb6a: mov rax, r8
    rax = v2818;

    // 0x141debbab: mov r9, rdi
    r9 = v2890;

    // 0x141debbc1: mov r11, rdi
    r11 = v2911;

    // 0x141debbdb: mov rax, rdi
    rax = v2932;

    // 0x141debbde: or rax, r9
    rax = v2945;

    // 0x141debbe1: imul rax, rcx
    rax = v2851;

    // 0x141debbfc: mov rcx, rdx
    rcx = v2805;

    // 0x141debc27: mov rcx, rsi
    rcx = v2792;

    // 0x141debc30: sub rax, rdx
    rax = v3056;

    // 0x141debc40: add rdx, r8
    rdx = v2818;

    // 0x141debc4f: mov rbx, r9
    rbx = v2892;

    // 0x141debca2: imul rsi, rdx
    rsi = v3208;

    // 0x141debce4: add r8, rdi
    r8 = v3283;

    // 0x141debceb: sub rax, rdi
    rax = v3291;

    // 0x141debcfb: mov rsi, rcx
    rsi = v3332;

    // 0x141debcfe: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141debd0f: mov rcx, rdx
    rcx = v3342;

    // 0x141debd19: mov r12, rdx
    r12 = v3342;

    // 0x141debd31: mov rax, r10
    rax = v3397;

    // 0x141debd3f: mov rdi, r14
    rdi = v3410;

    // 0x141debd46: add rdi, r9
    rdi = v3393;

    // 0x141debd49: mov r11, rdi
    r11 = v3423;

    // 0x141debd4c: add rdi, rax
    rdi = v3403;

    // 0x141debd90: mov r8, rdi
    r8 = v3433;

    // 0x141debdd8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3342;

    // 0x141debdea: mov rax, rdx
    rax = v3657;

    // 0x141debded: mov r12, rdx
    r12 = v3657;

    // 0x141debe00: mov r10, rcx
    r10 = v3465;

    // 0x141debe71: mov rdx, rax
    rdx = v3918;

    // 0x141debe7e: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x141debe92: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x141debe9c: mov rsi, rdx
    rsi = v3925;

    // 0x141debebe: sub rdx, rcx
    rdx = v3988;

    // 0x141debed3: add rdi, rsi
    rdi = v3958;

    // 0x141debed6: add rdi, rcx
    rdi = v4022;

    // 0x141debedd: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x141debee1: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141debeef: mov rsi, rcx
    rsi = v4051;

    // 0x141debef2: mov r10, rcx
    r10 = v4051;

    // 0x141debef5: xor rsi, rax
    rsi = t1;

    // 0x141debef8: imul rsi, rax
    rsi = t2;

    // 0x141debefc: mov rcx, rsi
    rcx = v4066;

    // 0x141debeff: shr rcx, 0x3c
    rcx = t3;

    // 0x141debf03: mov rdi, rsi
    rdi = v4066;

    // 0x141debf06: shr rdi, 0x20
    rdi = t4;

    // 0x141debf0a: shr rdi, cl
    rdi = t5;

    // 0x141debf17: mov r8, r10
    r8 = v4057;

    // 0x141debf1a: xor r8, rdx
    r8 = t6;

    // 0x141debf1d: imul r8, rdx
    r8 = t7;

    // 0x141debf21: mov rcx, r8
    rcx = v4106;

    // 0x141debf24: shr rcx, 0x3c
    rcx = t8;

    // 0x141debf28: mov r9, r8
    r9 = v4106;

    // 0x141debf2b: shr r9, 0x20
    r9 = t9;

    // 0x141debf2f: shr r9, cl
    r9 = t10;

    // 0x141debf32: xor rdi, rsi
    rdi = t11;

    // 0x141debf35: imul rdi, rax
    rdi = t12;

    // 0x141debf39: xor r9, r8
    r9 = t13;

    // 0x141debf3c: imul r9, rdx
    r9 = t14;

    // 0x141debf40: xor r9, rdi
    r9 = t15;

    // 0x141debf4d: add rsi, r9
    rsi = t16;

    // 0x141debf5a: mov rdx, r10
    rdx = v4057;

    // 0x141debf5d: xor rdx, rax
    rdx = t17;

    // 0x141debf60: imul rdx, rax
    rdx = t18;

    // 0x141debf64: mov rcx, rdx
    rcx = v4185;

    // 0x141debf67: shr rcx, 0x3c
    rcx = t19;

    // 0x141debf6b: mov r8, rdx
    r8 = v4185;

    // 0x141debf6e: shr r8, 0x20
    r8 = t20;

    // 0x141debf72: shr r8, cl
    r8 = t21;

    // 0x141debf75: xor r8, rdx
    r8 = t22;

    // 0x141debf78: imul r8, rax
    r8 = t23;

    // 0x141debf7c: xor r8, rdi
    r8 = t24;

    // 0x141debf89: xor rax, r8
    rax = t25;

    // 0x141debf96: mov r8, r10
    r8 = v4057;

    // 0x141debfa0: xor r8, rdx
    r8 = t26;

    // 0x141debfa3: imul r8, rdx
    r8 = t27;

    // 0x141debfa7: mov rcx, r8
    rcx = v4263;

    // 0x141debfaa: shr rcx, 0x3c
    rcx = t28;

    // 0x141debfae: mov r9, r8
    r9 = v4263;

    // 0x141debfb1: shr r9, 0x20
    r9 = t29;

    // 0x141debfb5: shr r9, cl
    r9 = t30;

    // 0x141debfb8: xor r9, r8
    r9 = t31;

    // 0x141debfbb: imul r9, rdx
    r9 = t32;

    // 0x141debfbf: xor r9, rdi
    r9 = t33;

    // 0x141debfcc: xor rcx, r9
    rcx = t34;

    // 0x141debfd1: or rcx, rax
    rcx = t35;

    // 0x141debfd4: sete bl
    rbx = t36;

    // 0x141debfe1: mov rdx, r10
    rdx = v4057;

    // 0x141debfe4: xor rdx, rax
    rdx = t37;

    // 0x141debfe7: imul rdx, rax
    rdx = t38;

    // 0x141debfeb: mov rcx, rdx
    rcx = v4346;

    // 0x141debfee: shr rcx, 0x3c
    rcx = t39;

    // 0x141debff2: mov r8, rdx
    r8 = v4346;

    // 0x141debff5: shr r8, 0x20
    r8 = t40;

    // 0x141debff9: shr r8, cl
    r8 = t41;

    // 0x141debffc: xor r8, rdx
    r8 = t42;

    // 0x141debfff: imul r8, rax
    r8 = t43;

    // 0x141dec003: xor r8, rdi
    r8 = t44;

    // 0x141dec016: sete r9b
    r9 = t45;

    // 0x141dec024: mov rdi, r12
    rdi = v3685;

    // 0x141dec027: xor rdi, rdx
    rdi = v4412;

    // 0x141dec02e: mov rcx, rdi
    rcx = v4423;

    // 0x141dec035: mov rax, rdi
    rax = v4423;

    // 0x141dec03f: and r9d, ebx
    r9 = t46;

    // 0x141dec042: imul r9, rsi
    r9 = t47;

    // 0x141dec057: mov rdi, r12
    rdi = v3685;

    // 0x141dec05a: xor rdi, rdx
    rdi = v4475;

    // 0x141dec061: mov rcx, rdi
    rcx = v4486;

    // 0x141dec068: mov rsi, rdi
    rsi = v4486;

    // 0x141dec085: mov r10, qword ptr [rbp - 0x30]
    r10 = v3176;

    // 0x141dec09a: sub r14, r9
    r14 = t48;

    // 0x141dec09d: mov r8, r9
    r8 = v4460;

    // 0x141dec0a7: add r14, 0x69f65
    r14 = t49;

    // 0x141dec0ae: imul r14, rdx
    r14 = v4584;

    // 0x141dec0d8: mov rdx, r12
    rdx = v3685;

    // 0x141dec0db: xor rdx, rax
    rdx = v4632;

    // 0x141dec0e2: mov rcx, rdx
    rcx = v4643;

    // 0x141dec0e9: mov r9, rdx
    r9 = v4643;

    // 0x141dec126: mov rdi, r12
    rdi = v3685;

    // 0x141dec129: xor rdi, rdx
    rdi = v4728;

    // 0x141dec130: mov rcx, rdi
    rcx = v4739;

    // 0x141dec137: mov r9, rdi
    r9 = v4739;

    // 0x141dec148: mov rdx, r10
    rdx = v4541;

    // 0x141dec176: mov rbx, rcx
    rbx = v4831;

    // 0x141dec187: mov rdx, r12
    rdx = v3685;

    // 0x141dec18a: xor rdx, rax
    rdx = v4851;

    // 0x141dec191: mov rcx, rdx
    rcx = v4862;

    // 0x141dec198: mov rdi, rdx
    rdi = v4862;

    // 0x141dec1b3: add r8, r14
    r8 = t50;

    // 0x141dec1b6: mov rax, rdi
    rax = v4902;

    // 0x141dec1b9: sub rax, r8
    rax = t51;

    // 0x141dec1c6: add r12, rax
    r12 = t52;

    // 0x141dec1c9: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141dec1da: mov rsi, rax
    rsi = v4948;

    // 0x141dec1dd: mov r10, rax
    r10 = v4948;

    // 0x141dec1e0: xor rsi, rdx
    rsi = t53;

    // 0x141dec1e3: imul rsi, rdx
    rsi = t54;

    // 0x141dec1e7: mov rcx, rsi
    rcx = v4963;

    // 0x141dec1ea: shr rcx, 0x3c
    rcx = t55;

    // 0x141dec1ee: mov rax, rsi
    rax = v4963;

    // 0x141dec1f1: shr rax, 0x20
    rax = t56;

    // 0x141dec1f5: shr rax, cl
    rax = t57;

    // 0x141dec202: mov r9, r10
    r9 = v4954;

    // 0x141dec205: mov r15, r10
    r15 = v4954;

    // 0x141dec208: xor r9, rdi
    r9 = t58;

    // 0x141dec20b: imul r9, rdi
    r9 = t59;

    // 0x141dec20f: mov rcx, r9
    rcx = v5005;

    // 0x141dec212: shr rcx, 0x3c
    rcx = t60;

    // 0x141dec216: mov r10, r9
    r10 = v5005;

    // 0x141dec219: shr r10, 0x20
    r10 = t61;

    // 0x141dec21d: shr r10, cl
    r10 = t62;

    // 0x141dec220: xor rax, rsi
    rax = t63;

    // 0x141dec223: imul rax, rdx
    rax = t64;

    // 0x141dec227: xor r10, r9
    r10 = t65;

    // 0x141dec22a: imul r10, rdi
    r10 = t66;

    // 0x141dec22e: xor r10, rax
    r10 = t67;

    // 0x141dec23b: xor rdx, r10
    rdx = t68;

    // 0x141dec248: mov rdi, r15
    rdi = v4996;

    // 0x141dec24b: xor rdi, rsi
    rdi = t69;

    // 0x141dec24e: imul rdi, rsi
    rdi = t70;

    // 0x141dec252: mov rcx, rdi
    rcx = v5083;

    // 0x141dec255: shr rcx, 0x3c
    rcx = t71;

    // 0x141dec259: mov r9, rdi
    r9 = v5083;

    // 0x141dec25c: shr r9, 0x20
    r9 = t72;

    // 0x141dec260: shr r9, cl
    r9 = t73;

    // 0x141dec263: xor r9, rdi
    r9 = t74;

    // 0x141dec266: imul r9, rsi
    r9 = t75;

    // 0x141dec26a: xor r9, rax
    r9 = t76;

    // 0x141dec277: xor rcx, r9
    rcx = t77;

    // 0x141dec27a: mov r9, r12
    r9 = v4940;

    // 0x141dec28b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2913;

    // 0x141dec292: mov r12, r8
    r12 = v4920;

    // 0x141dec295: add r12, r9
    r12 = v5167;

    // 0x141dec2a2: sub r9, r12
    r9 = t78;

    // 0x141dec2b1: mov rbx, r9
    rbx = v5200;

    // 0x141dec2b4: or rcx, rdx
    rcx = t79;

    // 0x141dec2b7: sete sil
    rsi = t80;

    // 0x141dec2c8: mov rdi, r15
    rdi = v4996;

    // 0x141dec2cb: mov r11, r15
    r11 = v4996;

    // 0x141dec2d5: xor rdi, rdx
    rdi = t81;

    // 0x141dec2d8: imul rdi, rdx
    rdi = t82;

    // 0x141dec2dc: mov rcx, rdi
    rcx = v5246;

    // 0x141dec2df: shr rcx, 0x3c
    rcx = t83;

    // 0x141dec2e3: mov r9, rdi
    r9 = v5246;

    // 0x141dec2e6: shr r9, 0x20
    r9 = t84;

    // 0x141dec2ea: shr r9, cl
    r9 = t85;

    // 0x141dec2ed: xor r9, rdi
    r9 = t86;

    // 0x141dec2f0: imul r9, rdx
    r9 = t87;

    // 0x141dec2f4: xor r9, rax
    r9 = t88;

    // 0x141dec306: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x141dec30e: mov r15, qword ptr [r13 + 0x30]
    r15 = v2050;

    // 0x141dec312: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x141dec320: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141dec32e: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141dec33c: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141dec354: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2966;

    // 0x141dec360: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3082;

    // 0x141dec364: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3101;

    // 0x141dec36c: sete dil
    rdi = t89;

    // 0x141dec37a: mov r9, r11
    r9 = v5226;

    // 0x141dec37d: xor r9, rdx
    r9 = t90;

    // 0x141dec380: imul r9, rdx
    r9 = t91;

    // 0x141dec384: mov rcx, r9
    rcx = v5413;

    // 0x141dec387: shr rcx, 0x3c
    rcx = t92;

    // 0x141dec38b: mov r8, r9
    r8 = v5413;

    // 0x141dec38e: shr r8, 0x20
    r8 = t93;

    // 0x141dec392: shr r8, cl
    r8 = t94;

    // 0x141dec3a2: xor r8, r9
    r8 = t95;

    // 0x141dec3a5: imul r8, rdx
    r8 = t96;

    // 0x141dec3a9: xor r8, rax
    r8 = t97;

    // 0x141dec3b0: mov rsi, r8
    rsi = v5473;

    // 0x141dec3ba: sub rsi, r12
    rsi = t98;

    // 0x141dec3c4: sub rsi, rbx
    rsi = v5504;

    // 0x141dec3d1: mov r8, r10
    r8 = v5398;

    // 0x141dec3d4: mov r9, r10
    r9 = v5398;

    // 0x141dec3d7: xor r9, r11
    r9 = v5531;

    // 0x141dec3de: mov rcx, r9
    rcx = v5544;

    // 0x141dec3e5: mov rdx, r9
    rdx = v5544;

    // 0x141dec3f9: add r10, rsi
    r10 = t99;

    // 0x141dec40b: add rcx, r12
    rcx = v5169;

    // 0x141dec418: sub rbx, rcx
    rbx = t100;

    // 0x141dec42c: mov r11, r8
    r11 = v5533;

    // 0x141dec42f: xor r11, r9
    r11 = v5629;

    // 0x141dec436: mov rcx, r11
    rcx = v5640;

    // 0x141dec43d: mov rsi, r11
    rsi = v5640;

    // 0x141dec45b: mov rax, r8
    rax = v5533;

    // 0x141dec45e: xor rax, r9
    rax = v5687;

    // 0x141dec465: mov rcx, rax
    rcx = v5698;

    // 0x141dec46c: mov r11, rax
    r11 = v5698;

    // 0x141dec49a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x141dec49e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2892;

    // 0x141dec4c0: mov r11, r8
    r11 = v5533;

    // 0x141dec4ca: xor r11, rdx
    r11 = v5800;

    // 0x141dec4d1: mov rcx, r11
    rcx = v5822;

    // 0x141dec4d8: mov r9, r11
    r9 = v5822;

    // 0x141dec4e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3303;

    // 0x141dec4e6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3441;

    // 0x141dec4ea: mov r12, qword ptr [rbp - 0x40]
    r12 = v4030;

    // 0x141dec527: mov rdx, r8
    rdx = v5533;

    // 0x141dec52a: xor rdx, rax
    rdx = v5916;

    // 0x141dec531: mov rcx, rdx
    rcx = v5927;

    // 0x141dec538: mov r8, rdx
    r8 = v5927;

    // 0x141dec550: mov rax, r8
    rax = v5967;

    // 0x141dec553: sub rax, qword ptr [rbp - 0x98]
    rax = t101;

    // 0x141dec55a: sub rax, qword ptr [rbp - 0xa0]
    rax = v5987;

    // 0x141dec561: sub rax, r10
    rax = v5995;

    // 0x141dec564: sub rax, rbx
    rax = v6003;

    // 0x141dec571: add rcx, rax
    rcx = t102;

    // 0x141dec574: mov rax, qword ptr [rbp - 0x88]
    rax = v4460;

    // 0x141dec57b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5310;

    // 0x141dec57f: add rax, rdx
    rax = t103;

    // 0x141dec586: add r14, rax
    r14 = t104;

    // 0x141dec589: add r14, qword ptr [rbp - 0xc0]
    r14 = v6052;

    // 0x141dec590: add r14, qword ptr [rbp - 0xa8]
    r14 = v6060;

    // 0x141dec597: add r14, rbx
    r14 = v6068;

    // 0x141dec5a4: add rbx, r14
    rbx = t105;

    // 0x141dec5ab: add rbx, rcx
    rbx = v6086;

    // 0x141dec5b2: mov rax, qword ptr [rbp - 0x100]
    rax = v4057;

    // 0x141dec5b9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5351;

    // 0x141dec5c0: sub rsi, rax
    rsi = t106;

    // 0x141dec5c3: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x141dec5d0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5381;

    // 0x141dec5d7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4831;

    // 0x141dec5db: or rcx, qword ptr [rbp - 0x80]
    rcx = v4543;

    // 0x141dec5df: imul rcx, rsi
    rcx = v6121;

    // 0x141dec5e3: add rax, rcx
    rax = t107;

    // 0x141dec5e6: sub rdx, rax
    rdx = t108;

    // 0x141dec5e9: mov r13, qword ptr [rbp - 0x68]
    r13 = v5187;

    // 0x141dec5f1: add rcx, rdx
    rcx = v6166;

    // 0x141dec5f4: neg rcx
    rcx = t109;

    // 0x141dec5f7: mov rsi, rcx
    rsi = v6200;

    // 0x141dec5fa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5444;

    // 0x141dec612: sub rdi, rax
    rdi = t110;

    // 0x141dec615: sub rdi, rdx
    rdi = v6225;

    // 0x141dec618: sub rdi, rsi
    rdi = v6233;

    // 0x141dec625: add r8, rdi
    r8 = t111;

    // 0x141dec628: add rdx, rax
    rdx = v6170;

    // 0x141dec62b: sub rcx, rsi
    rcx = v6200;

    // 0x141dec62e: add rdx, rsi
    rdx = v6259;

    // 0x141dec631: mov r9, qword ptr [rbp - 0x18]
    r9 = v5774;

    // 0x141dec639: sub rcx, r8
    rcx = v6267;

    // 0x141dec63c: add rdx, r8
    rdx = v6275;

    // 0x141dec643: add rdx, rcx
    rdx = v6297;

    // 0x141dec646: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141dec660: or r8, qword ptr [rbp - 0x60]
    r8 = v2932;

    // 0x141dec664: mov rax, qword ptr [rbp - 0xd0]
    rax = v5325;

    // 0x141dec66b: sub r15, rax
    r15 = t112;

    // 0x141dec66e: mov rsi, r8
    rsi = v6361;

    // 0x141dec671: or rsi, r10
    rsi = v6378;

    // 0x141dec678: imul rsi, r15
    rsi = v6370;

    // 0x141dec689: sub rdi, rax
    rdi = t113;

    // 0x141dec68c: sub rdi, rsi
    rdi = t114;

    // 0x141dec699: add r14, rdi
    r14 = t115;

    // 0x141dec69c: lea rdi, [rsi + rax]
    rdi = t116;

    // 0x141dec6a0: sub r15, rsi
    r15 = t117;

    // 0x141dec6a3: mov rsi, r9
    rsi = v6283;

    // 0x141dec6aa: add rdi, r14
    rdi = v6437;

    // 0x141dec6ad: sub r15, r14
    r15 = v6439;

    // 0x141dec6b4: add r15, rdi
    r15 = v6453;

    // 0x141dec6bc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4812;

    // 0x141dec6c3: or rcx, qword ptr [rbp - 0x120]
    rcx = v6492;

    // 0x141dec6ca: mov rax, qword ptr [rbp - 0x108]
    rax = v4619;

    // 0x141dec6d4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4706;

    // 0x141dec6de: mov r9, r10
    r9 = v6210;

    // 0x141dec6e1: or r10, rsi
    r10 = v6447;

    // 0x141dec6e4: mov rsi, r10
    rsi = v6521;

    // 0x141dec6e7: or rsi, r13
    rsi = v6186;

    // 0x141dec6ea: or rcx, rsi
    rcx = v6512;

    // 0x141dec6ed: or rcx, r11
    rcx = v6537;

    // 0x141dec6fa: imul rdi, rcx
    rdi = v6551;

    // 0x141dec70b: imul r14, qword ptr [rbp - 0x128]
    r14 = v2792;

    // 0x141dec71b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5381;

    // 0x141dec71f: mov rdi, rbx
    rdi = v6582;

    // 0x141dec722: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4996;

    // 0x141dec729: or rdi, r13
    rdi = v6586;

    // 0x141dec72c: lea r14, [rbx + r13]
    r14 = v6586;

    // 0x141dec730: mov r15, r14
    r15 = v6595;

    // 0x141dec740: mov rcx, r13
    rcx = v6586;

    // 0x141dec743: and rcx, rdi
    rcx = t118;

    // 0x141dec746: and r15, rdi
    r15 = t119;

    // 0x141dec74d: shr r13, 0x25
    r13 = t120;

    // 0x141dec753: or eax, r13d
    rax = t121;

    // 0x141dec759: adc ebx, r13d
    rbx = t122;

    // 0x141dec762: sbb ebx, eax
    rbx = t123;

    // 0x141dec764: shl rbx, 0x25
    rbx = t124;

    // 0x141dec768: or rbx, r14
    rbx = v6690;

    // 0x141dec76b: or r10, r8
    r10 = v6361;

    // 0x141dec76e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5338;

    // 0x141dec775: sub rax, rbx
    rax = t125;

    // 0x141dec778: or r10, r11
    r10 = v6704;

    // 0x141dec77b: imul r10, rax
    r10 = v6713;

    // 0x141dec77f: add r10, rbx
    r10 = t126;

    // 0x141dec794: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3925;

    // 0x141dec79f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3342;

    // 0x141dec7a3: sub rcx, rdi
    rcx = v6753;

    // 0x141dec7a6: mov r8, qword ptr [rbp - 0x80]
    r8 = v4543;

    // 0x141dec7aa: imul rcx, r8
    rcx = v6761;

    // 0x141dec7ae: sub rax, rdi
    rax = v6755;

    // 0x141dec7b4: mov r10, qword ptr [rbp - 0x30]
    r10 = v4831;

    // 0x141dec7bc: add rax, rcx
    rax = v6771;

    // 0x141dec7bf: add rdi, rax
    rdi = v6797;

    // 0x141dec7c2: or rsi, r11
    rsi = v5909;

    // 0x141dec7cc: add rax, rdi
    rax = v6805;

    // 0x141dec7d7: mov rax, qword ptr [rbp - 0x50]
    rax = v6341;

    // 0x141dec7e4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5364;

    // 0x141dec7eb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5533;

    // 0x141dec7f2: sub rcx, rdx
    rcx = v6869;

    // 0x141dec7fb: imul rax, rcx
    rax = v6873;

    // 0x141dec7ff: add rax, rdx
    rax = v6895;

    // 0x141dec822: add rax, qword ptr [rbp - 0x48]
    rax = t127;

    // 0x141dec837: mov rdi, r10
    rdi = v6791;

    // 0x141dec83a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5310;

    // 0x141dec841: sub rsi, rdx
    rsi = v6955;

    // 0x141dec844: add rax, rsi
    rax = t128;

    // 0x141dec84b: mov r10, r9
    r10 = v6519;

    // 0x141dec852: sub rsi, rax
    rsi = v6979;

    // 0x141dec855: mov r9, rsi
    r9 = v6993;

    // 0x141dec865: add rdx, rcx
    rdx = v6920;

    // 0x141dec868: add rdx, rax
    rdx = v7013;

    // 0x141dec87c: add rax, rsi
    rax = v7031;

    // 0x141dec887: mov rax, qword ptr [rbp - 0x110]
    rax = v4902;

    // 0x141dec88e: sub rax, qword ptr [rbp - 0x88]
    rax = t129;

    // 0x141dec895: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x141dec89c: sub rax, r9
    rax = t130;

    // 0x141dec89f: mov rcx, rax
    rcx = v7074;

    // 0x141dec8ac: add rax, rcx
    rax = t131;

    // 0x141dec8af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6033;

    // 0x141dec8b3: add rdx, r9
    rdx = t132;

    // 0x141dec8c0: add rcx, rdx
    rcx = t133;

    // 0x141dec8c3: mov rsi, rdi
    rsi = v6951;

    // 0x141dec8ca: add rcx, rax
    rcx = v7106;

    // 0x141dec8df: mov rdi, r8
    rdi = v6769;

    // 0x141dec8e2: imul rcx, r8
    rcx = v7139;

    // 0x141dec8f0: imul rdi, rax
    rdi = v7147;

    // 0x141dec905: sub rdi, rdx
    rdi = v7149;

    // 0x141dec91a: sub rdi, rsi
    rdi = v7167;

    // 0x141dec92e: sub rdi, rax
    rdi = v7189;

    // 0x141dec931: mov r10, rdi
    r10 = v7211;

    // 0x141dec946: sub r10, rdi
    r10 = v7219;

    // 0x141dec95d: add rcx, rdx
    rcx = v7257;

    // 0x141dec960: add rcx, rsi
    rcx = v7265;

    // 0x141dec963: add rcx, rax
    rcx = v7273;

    // 0x141dec966: add rcx, rdi
    rcx = v7281;

    // 0x141dec969: add rcx, r8
    rcx = v7289;

    // 0x141dec979: add rax, qword ptr [rbp - 0x58]
    rax = t134;

    // 0x141dec984: pop rbp
    rbp = v2057;

    // 0x1403f7482: mov rsp, r12
    rsp = v6317;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6309;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6473;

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
    r9 = v6732;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6832;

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
    rdx = v6899;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f7492: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee77 = t142;
    *(uint8_t*)0x7fff001fee76 = t143;
    *(uint8_t*)0x7fff001fee75 = t144;
    *(uint8_t*)0x7fff001fee74 = t145;
    *(uint8_t*)0x7fff001fee73 = t146;
    *(uint8_t*)0x7fff001fee72 = t147;
    *(uint8_t*)0x7fff001fee71 = t148;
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
    *(uint8_t*)0x7fff001fee97 = t149;
    *(uint8_t*)0x7fff001fee96 = t150;
    *(uint8_t*)0x7fff001fee95 = t151;
    *(uint8_t*)0x7fff001fee94 = t152;
    *(uint8_t*)0x7fff001fee93 = t153;
    *(uint8_t*)0x7fff001fee92 = t154;
    *(uint8_t*)0x7fff001fee91 = t155;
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
    *(uint8_t*)0x7fff001feecf = t156;
    *(uint8_t*)0x7fff001feece = t157;
    *(uint8_t*)0x7fff001feecd = t158;
    *(uint8_t*)0x7fff001feecc = t159;
    *(uint8_t*)0x7fff001feecb = t160;
    *(uint8_t*)0x7fff001feeca = t161;
    *(uint8_t*)0x7fff001feec9 = t162;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t177;
    *(uint8_t*)0x7fff001fef3e = t178;
    *(uint8_t*)0x7fff001fef3d = t179;
    *(uint8_t*)0x7fff001fef3c = t180;
    *(uint8_t*)0x7fff001fef3b = t181;
    *(uint8_t*)0x7fff001fef3a = t182;
    *(uint8_t*)0x7fff001fef39 = t183;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t184;
    *(uint8_t*)0x7fff001fef46 = t185;
    *(uint8_t*)0x7fff001fef45 = t186;
    *(uint8_t*)0x7fff001fef44 = t187;
    *(uint8_t*)0x7fff001fef43 = t188;
    *(uint8_t*)0x7fff001fef42 = t189;
    *(uint8_t*)0x7fff001fef41 = t190;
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
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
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
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t205;
    *(uint8_t*)0x7fff001fef9e = t206;
    *(uint8_t*)0x7fff001fef9d = t207;
    *(uint8_t*)0x7fff001fef9c = t208;
    *(uint8_t*)0x7fff001fef9b = t209;
    *(uint8_t*)0x7fff001fef9a = t210;
    *(uint8_t*)0x7fff001fef99 = t211;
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
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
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

    // 0x14048c94e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137d063: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137d074: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141debb2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141debb3f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141debb70: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141debb91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbecd79d53fa088d5;

    // 0x141debb94: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141debba4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbecd79d53fa088d6;

    // 0x141debbba: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe1d9389aad9aec78;

    // 0x141debbd0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe1d9389aad9aec77;

    // 0x141debbd7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2932;

    // 0x141debbeb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x141debc16: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x141debc43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3082;

    // 0x141debc4b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x141debc52: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x141debc62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2a86f5b659089d31;

    // 0x141debc68: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3146;

    // 0x141debc7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2a86f5b659089d32;

    // 0x141debc81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3176;

    // 0x141debcb0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x77;
    *(uint8_t*)0x7fff001fedfe = 0xc0;
    *(uint8_t*)0x7fff001fedfd = 0x6e;
    *(uint8_t*)0x7fff001fedfc = 0xea;
    *(uint8_t*)0x7fff001fedfb = 0xc2;
    *(uint8_t*)0x7fff001fedfa = 0x1;
    *(uint8_t*)0x7fff001fedf9 = 0x1c;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141debce7: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3303;

    // 0x141debd06: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3342;

    // 0x141debd15: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141debd53: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3441;

    // 0x141debda9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debdaf: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x141debe09: cmp r9, r11
    *(bytes<0>*)<sym> = v3393;

    // 0x141debe0f: cmp rcx, r11
    *(bytes<0>*)<sym> = v3465;

    // 0x141debe2f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe3d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe4b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x141debe9f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xba;
    *(uint64_t*)0x7fff001fed18 = v3925;

    // 0x141debed9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4030;

    // 0x141debf99: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t219;
    *(uint8_t*)0x7fff001fed36 = t220;
    *(uint8_t*)0x7fff001fed35 = t221;
    *(uint8_t*)0x7fff001fed34 = t222;
    *(uint8_t*)0x7fff001fed33 = t223;
    *(uint8_t*)0x7fff001fed32 = t224;
    *(uint8_t*)0x7fff001fed31 = t225;
    *(uint64_t*)0x7fff001fed30 = v4057;

    // 0x141dec013: cmp r8, rax
    *(bytes<0>*)<sym> = t226;

    // 0x141dec03f: and r9d, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x141dec07f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xdc;

    // 0x141dec08c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4543;

    // 0x141dec0a0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t228;
    *(uint8_t*)0x7fff001fedae = t229;
    *(uint8_t*)0x7fff001fedad = t230;
    *(uint8_t*)0x7fff001fedac = t231;
    *(uint8_t*)0x7fff001fedab = t232;
    *(uint8_t*)0x7fff001fedaa = t233;
    *(uint8_t*)0x7fff001feda9 = t234;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x141dec0c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4619;

    // 0x141dec10f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4706;

    // 0x141dec15c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfc30d6cad005860;

    // 0x141dec162: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4812;

    // 0x141dec179: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4831;

    // 0x141dec1ac: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x90;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0x58;
    *(uint64_t*)0x7fff001fed20 = v4902;

    // 0x141dec281: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5141;

    // 0x141dec2a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5187;

    // 0x141dec2ce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t235;
    *(uint8_t*)0x7fff001fed5e = t236;
    *(uint8_t*)0x7fff001fed5d = t237;
    *(uint8_t*)0x7fff001fed5c = t238;
    *(uint8_t*)0x7fff001fed5b = t239;
    *(uint8_t*)0x7fff001fed5a = t240;
    *(uint8_t*)0x7fff001fed59 = t241;
    *(uint64_t*)0x7fff001fed58 = v4996;

    // 0x141dec303: cmp r9, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x141dec30a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa1;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0x20;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0xfb;
    *(uint8_t*)0x7fff001fee22 = 0x77;
    *(uint8_t*)0x7fff001fee21 = 0xb7;
    *(uint64_t*)0x7fff001fee20 = v5310;

    // 0x141dec319: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t243;
    *(uint8_t*)0x7fff001fed66 = t244;
    *(uint8_t*)0x7fff001fed65 = t245;
    *(uint8_t*)0x7fff001fed64 = t246;
    *(uint8_t*)0x7fff001fed63 = t247;
    *(uint8_t*)0x7fff001fed62 = t248;
    *(uint8_t*)0x7fff001fed61 = t249;
    *(uint64_t*)0x7fff001fed60 = v5325;

    // 0x141dec327: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t250;
    *(uint8_t*)0x7fff001fed56 = t251;
    *(uint8_t*)0x7fff001fed55 = t252;
    *(uint8_t*)0x7fff001fed54 = t253;
    *(uint8_t*)0x7fff001fed53 = t254;
    *(uint8_t*)0x7fff001fed52 = t255;
    *(uint8_t*)0x7fff001fed51 = t256;
    *(uint64_t*)0x7fff001fed50 = v5338;

    // 0x141dec335: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t257;
    *(uint8_t*)0x7fff001fed7e = t258;
    *(uint8_t*)0x7fff001fed7d = t259;
    *(uint8_t*)0x7fff001fed7c = t260;
    *(uint8_t*)0x7fff001fed7b = t261;
    *(uint8_t*)0x7fff001fed7a = t262;
    *(uint8_t*)0x7fff001fed79 = t263;
    *(uint64_t*)0x7fff001fed78 = v5351;

    // 0x141dec343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t264;
    *(uint8_t*)0x7fff001fed4e = t265;
    *(uint8_t*)0x7fff001fed4d = t266;
    *(uint8_t*)0x7fff001fed4c = t267;
    *(uint8_t*)0x7fff001fed4b = t268;
    *(uint8_t*)0x7fff001fed4a = t269;
    *(uint8_t*)0x7fff001fed49 = t270;
    *(uint64_t*)0x7fff001fed48 = v5364;

    // 0x141dec35c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5381;

    // 0x141dec39b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5444;

    // 0x141dec3ac: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v5473;

    // 0x141dec3b3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t278;
    *(uint8_t*)0x7fff001fed9e = t279;
    *(uint8_t*)0x7fff001fed9d = t280;
    *(uint8_t*)0x7fff001fed9c = t281;
    *(uint8_t*)0x7fff001fed9b = t282;
    *(uint8_t*)0x7fff001fed9a = t283;
    *(uint8_t*)0x7fff001fed99 = t284;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x141dec3bd: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5204;

    // 0x141dec404: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5587;

    // 0x141dec4a8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5774;

    // 0x141dec4c3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5533;

    // 0x141dec4ee: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5855;

    // 0x141dec50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfbf65c958e74974;

    // 0x141dec54c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x81;
    *(uint8_t*)0x7fff001fedf5 = 0x9d;
    *(uint8_t*)0x7fff001fedf4 = 0x2d;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0x5b;
    *(uint8_t*)0x7fff001fedf1 = 0xfc;
    *(uint64_t*)0x7fff001fedf0 = v5967;

    // 0x141dec582: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t285;
    *(uint8_t*)0x7fff001fee0e = t286;
    *(uint8_t*)0x7fff001fee0d = t287;
    *(uint8_t*)0x7fff001fee0c = t288;
    *(uint8_t*)0x7fff001fee0b = t289;
    *(uint8_t*)0x7fff001fee0a = t290;
    *(uint8_t*)0x7fff001fee09 = t291;
    *(uint64_t*)0x7fff001fee08 = v6033;

    // 0x141dec5ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v6098;

    // 0x141dec64a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t292;
    *(uint8_t*)0x7fff001fee46 = t293;
    *(uint8_t*)0x7fff001fee45 = t294;
    *(uint8_t*)0x7fff001fee44 = t295;
    *(uint8_t*)0x7fff001fee43 = t296;
    *(uint8_t*)0x7fff001fee42 = t297;
    *(uint8_t*)0x7fff001fee41 = t298;
    *(uint64_t*)0x7fff001fee40 = v6098;

    // 0x141dec64e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v6309;

    // 0x141dec658: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6341;

    // 0x141dec674: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6380;

    // 0x141dec6b7: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v6473;

    // 0x141dec713: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6567;

    // 0x141dec753: or eax, r13d
    *(bytes<0>*)<sym> = t313;

    // 0x141dec756: cmp r15, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x141dec759: adc ebx, r13d
    *(bytes<0>*)<sym> = t315;

    // 0x141dec75f: cmp r15, r14
    *(bytes<0>*)<sym> = v6618;

    // 0x141dec762: sbb ebx, eax
    *(bytes<0>*)<sym> = t316;

    // 0x141dec782: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v6732;

    // 0x141dec7cf: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6832;

    // 0x141dec802: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
    *(uint64_t*)0x7fff001fefb0 = v6899;

    // 0x141dec87f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x35;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0x87;
    *(uint8_t*)0x7fff001fefdb = 0xa8;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v7043;

    // 0x141dec8cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t331;
    *(uint8_t*)0x7fff001fefe6 = t332;
    *(uint8_t*)0x7fff001fefe5 = t333;
    *(uint8_t*)0x7fff001fefe4 = t334;
    *(uint8_t*)0x7fff001fefe3 = t335;
    *(uint8_t*)0x7fff001fefe2 = t336;
    *(uint8_t*)0x7fff001fefe1 = t337;
    *(uint64_t*)0x7fff001fefe0 = v7120;

    // 0x1403f7485: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1403f748a;

    // 0x1403f7492: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1403f7496;

    // 0xb473ee7ac7c8d257: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x59;
```
