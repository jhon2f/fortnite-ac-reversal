# Devirtualized pseudocode — chain driver_1403da763

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da763` |
| seed | `0x2c474da19ba0a1a1` |
| insns_emulated | `1717` |
| expected_insns | `1656` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403cc9fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1499 |
| raw mem_writes | 1956 |
| stmts after lifting | 3455 |
| constant-only writes before fold | 2380 |
| constant-only writes after fold  | 2380 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1289 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4671 ^ v4667)
    t2 = (v4673 * v4667)
    t3 = (v4684 >> 0x3c)
    t4 = (v4693 >> 0x20)
    t5 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
    t6 = (v4702 ^ v4680)
    t7 = (v4719 * v4667)
    t8 = (v4732 ^ v4730)
    t9 = (v4734 * v4730)
   t10 = (v4745 >> 0x3c)
   t11 = (v4754 >> 0x20)
   t12 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
   t13 = (v4763 ^ v4741)
   t14 = (v4770 * v4730)
   t15 = (v4777 ^ v4726)
   t16 = (v4790 ^ v4788)
   t17 = (v4792 * v4788)
   t18 = (v4803 >> 0x3c)
   t19 = (v4812 >> 0x20)
   t20 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t21 = (v4828 ^ v4781)
   t22 = (v4821 ^ v4799)
   t23 = (v4837 * v4788)
   t24 = (v4844 ^ v4726)
   t25 = (v4855 ^ v4848)
   t26 = (v4857 | v4830)
   t27 = concat(extract<63:8>(v4938), ((v4943 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4938), 0x0)
   t29 = (v4956 ^ v4954)
   t30 = (v4958 * v4954)
   t31 = (v4969 >> 0x3c)
   t32 = (v4978 >> 0x20)
   t33 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t34 = (v4987 ^ v4965)
   t35 = (v4994 * v4954)
   t36 = (v5001 ^ v4726)
   t37 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t38 = (v5048 ^ v5046)
   t39 = (v5050 * v5046)
   t40 = (v5061 >> 0x3c)
   t41 = (v5070 >> 0x20)
   t42 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t43 = (v5079 ^ v5057)
   t44 = (v5086 * v5046)
   t45 = (v5093 ^ v4726)
   t46 = (v5133 + v5125)
   t47 = (v5145 ^ v5143)
   t48 = (v5147 * v5143)
   t49 = (v5158 >> 0x3c)
   t50 = (v5167 >> 0x20)
   t51 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t52 = (v5176 ^ v5154)
   t53 = (v5218 * v5143)
   t54 = (v5231 ^ v5229)
   t55 = (v5233 * v5229)
   t56 = (v5244 >> 0x3c)
   t57 = (v5253 >> 0x20)
   t58 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
   t59 = (v5262 ^ v5240)
   t60 = (v5269 * v5229)
   t61 = (v5225 ^ v5276)
   t62 = (v5287 ^ v5280)
   t63 = (v5296 ^ v5298)
   t64 = (v5300 * v5298)
   t65 = (v5311 >> 0x3c)
   t66 = (v5320 >> 0x20)
   t67 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t68 = (v5329 ^ v5307)
   t69 = (v5336 * v5298)
   t70 = (v5343 ^ v5276)
   t71 = (v5354 ^ v5347)
   t72 = (v5356 | v5289)
   t73 = concat(extract<63:8>(v5289), ((v5396 == 1) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v5289), 0x0)
   t75 = (v5411 ^ v5407)
   t76 = (v5413 * v5407)
   t77 = (v5424 >> 0x3c)
   t78 = (v5433 >> 0x20)
   t79 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t80 = (v5442 ^ v5420)
   t81 = (v5449 * v5407)
   t82 = (v5456 ^ v5276)
   t83 = concat(0x0, ((v5475 == 1) ? 0x1 : 0x0))
   t84 = (v4669 ^ v5490)
   t85 = (v5492 * v5490)
   t86 = (v5503 >> 0x3c)
   t87 = (v5512 >> 0x20)
   t88 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t89 = (v5521 ^ v5499)
   t90 = (v5528 * v5490)
   t91 = (v5535 ^ v5276)
   t92 = (v5578 + v5570)
   t93 = (v5668 - v5666)
   t94 = (v5897 + v5666)
   t95 = (v6411 + v5097)
   t96 = (v6413 + v6421)
   t97 = (v6482 - v6484)
   t98 = (v6494 + v6484)
   t99 = zext<?>(v6999)
  t100 = zext<?>(v7210)
  t101 = zext<?>(v7271)
  t102 = zext<?>(v7602)
  t103 = zext<?>(v7693)
  t104 = (v10393 - v10630)
  t105 = (v10632 - v10623)
  t106 = (v10648 + v10640)
  t107 = (v10695 - v10682)
  t108 = (v10711 + v10703)
  t109 = (v10650 - v10682)
  t110 = (v10729 + v10682)
  t111 = (v10765 + v10757)
  t112 = (v10816 - v10809)
  t113 = (v10826 + v10818)
  t114 = (v10838 + v10880)
  t115 = (v11214 - v11207)
  t116 = (v11224 + v11216)
  t117 = (v11240 + v11234)
  t118 = extract<63:56>(v2048)
  t119 = extract<55:48>(v2048)
  t120 = extract<47:40>(v2048)
  t121 = extract<39:32>(v2048)
  t122 = extract<31:24>(v2048)
  t123 = extract<23:16>(v2048)
  t124 = extract<15:8>(v2048)
  t125 = extract<63:56>(v2050)
  t126 = extract<55:48>(v2050)
  t127 = extract<47:40>(v2050)
  t128 = extract<39:32>(v2050)
  t129 = extract<31:24>(v2050)
  t130 = extract<23:16>(v2050)
  t131 = extract<15:8>(v2050)
  t132 = extract<63:56>(v2054)
  t133 = extract<55:48>(v2054)
  t134 = extract<47:40>(v2054)
  t135 = extract<39:32>(v2054)
  t136 = extract<31:24>(v2054)
  t137 = extract<23:16>(v2054)
  t138 = extract<15:8>(v2054)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2051)
  t154 = extract<55:48>(v2051)
  t155 = extract<47:40>(v2051)
  t156 = extract<39:32>(v2051)
  t157 = extract<31:24>(v2051)
  t158 = extract<23:16>(v2051)
  t159 = extract<15:8>(v2051)
  t160 = extract<63:56>(v2053)
  t161 = extract<55:48>(v2053)
  t162 = extract<47:40>(v2053)
  t163 = extract<39:32>(v2053)
  t164 = extract<31:24>(v2053)
  t165 = extract<23:16>(v2053)
  t166 = extract<15:8>(v2053)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2057)
  t175 = extract<55:48>(v2057)
  t176 = extract<47:40>(v2057)
  t177 = extract<39:32>(v2057)
  t178 = extract<31:24>(v2057)
  t179 = extract<23:16>(v2057)
  t180 = extract<15:8>(v2057)
  t181 = extract<63:56>(v2403)
  t182 = extract<55:48>(v2403)
  t183 = extract<47:40>(v2403)
  t184 = extract<39:32>(v2403)
  t185 = extract<31:24>(v2403)
  t186 = extract<23:16>(v2403)
  t187 = extract<15:8>(v2403)
  t188 = extract<63:56>(v2059)
  t189 = extract<55:48>(v2059)
  t190 = extract<47:40>(v2059)
  t191 = extract<39:32>(v2059)
  t192 = extract<31:24>(v2059)
  t193 = extract<23:16>(v2059)
  t194 = extract<15:8>(v2059)
  t195 = extract<63:56>(v2049)
  t196 = extract<55:48>(v2049)
  t197 = extract<47:40>(v2049)
  t198 = extract<39:32>(v2049)
  t199 = extract<31:24>(v2049)
  t200 = extract<23:16>(v2049)
  t201 = extract<15:8>(v2049)
  t202 = extract<63:56>(v3990)
  t203 = extract<55:48>(v3990)
  t204 = extract<47:40>(v3990)
  t205 = extract<39:32>(v3990)
  t206 = extract<31:24>(v3990)
  t207 = extract<23:16>(v3990)
  t208 = extract<15:8>(v3990)
  t209 = extract<63:56>(v4016)
  t210 = extract<55:48>(v4016)
  t211 = extract<47:40>(v4016)
  t212 = extract<39:32>(v4016)
  t213 = extract<31:24>(v4016)
  t214 = extract<23:16>(v4016)
  t215 = extract<15:8>(v4016)
  t216 = extract<63:56>(v4029)
  t217 = extract<55:48>(v4029)
  t218 = extract<47:40>(v4029)
  t219 = extract<39:32>(v4029)
  t220 = extract<31:24>(v4029)
  t221 = extract<23:16>(v4029)
  t222 = extract<15:8>(v4029)
  t223 = extract<63:56>(v4042)
  t224 = extract<55:48>(v4042)
  t225 = extract<47:40>(v4042)
  t226 = extract<39:32>(v4042)
  t227 = extract<31:24>(v4042)
  t228 = extract<23:16>(v4042)
  t229 = extract<15:8>(v4042)
  t230 = extract<63:56>(v4055)
  t231 = extract<55:48>(v4055)
  t232 = extract<47:40>(v4055)
  t233 = extract<39:32>(v4055)
  t234 = extract<31:24>(v4055)
  t235 = extract<23:16>(v4055)
  t236 = extract<15:8>(v4055)
  t237 = extract<63:56>(v4068)
  t238 = extract<55:48>(v4068)
  t239 = extract<47:40>(v4068)
  t240 = extract<39:32>(v4068)
  t241 = extract<31:24>(v4068)
  t242 = extract<23:16>(v4068)
  t243 = extract<15:8>(v4068)
  t244 = extract<63:56>(v4081)
  t245 = extract<55:48>(v4081)
  t246 = extract<47:40>(v4081)
  t247 = extract<39:32>(v4081)
  t248 = extract<31:24>(v4081)
  t249 = extract<23:16>(v4081)
  t250 = extract<15:8>(v4081)
  t251 = extract<63:56>(v4094)
  t252 = extract<55:48>(v4094)
  t253 = extract<47:40>(v4094)
  t254 = extract<39:32>(v4094)
  t255 = extract<31:24>(v4094)
  t256 = extract<23:16>(v4094)
  t257 = extract<15:8>(v4094)
  t258 = (v5005 - v5012)
  t259 = extract<63:56>(v5097)
  t260 = extract<55:48>(v5097)
  t261 = extract<47:40>(v5097)
  t262 = extract<39:32>(v5097)
  t263 = extract<31:24>(v5097)
  t264 = extract<23:16>(v5097)
  t265 = extract<15:8>(v5097)
  t266 = (v5460 - v5467)
  t267 = extract<63:56>(v5901)
  t268 = extract<55:48>(v5901)
  t269 = extract<47:40>(v5901)
  t270 = extract<39:32>(v5901)
  t271 = extract<31:24>(v5901)
  t272 = extract<23:16>(v5901)
  t273 = extract<15:8>(v5901)
  t274 = extract<63:56>(v6498)
  t275 = extract<55:48>(v6498)
  t276 = extract<47:40>(v6498)
  t277 = extract<39:32>(v6498)
  t278 = extract<31:24>(v6498)
  t279 = extract<23:16>(v6498)
  t280 = extract<15:8>(v6498)
  t281 = extract<63:56>(v6658)
  t282 = extract<55:48>(v6658)
  t283 = extract<47:40>(v6658)
  t284 = extract<39:32>(v6658)
  t285 = extract<31:24>(v6658)
  t286 = extract<23:16>(v6658)
  t287 = extract<15:8>(v6658)
  t288 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6661, v6662, v6663, v6664, v6665, v6666, v6667, v6668)
  t289 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t290 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t291 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t292 = concat(v5910, v5911, v5912, v5913, v5914, v5915, v5916, v5917, v5840, v5841, v5842, v5843, v5844, v5845, v5846, v5847)
  t293 = extract<63:56>(v6909)
  t294 = extract<55:48>(v6909)
  t295 = extract<47:40>(v6909)
  t296 = extract<39:32>(v6909)
  t297 = extract<31:24>(v6909)
  t298 = extract<23:16>(v6909)
  t299 = extract<15:8>(v6909)
  t300 = extract<63:56>(v10395)
  t301 = extract<55:48>(v10395)
  t302 = extract<47:40>(v10395)
  t303 = extract<39:32>(v10395)
  t304 = extract<31:24>(v10395)
  t305 = extract<23:16>(v10395)
  t306 = extract<15:8>(v10395)
  t307 = extract<63:56>(v10421)
  t308 = extract<55:48>(v10421)
  t309 = extract<47:40>(v10421)
  t310 = extract<39:32>(v10421)
  t311 = extract<31:24>(v10421)
  t312 = extract<23:16>(v10421)
  t313 = extract<15:8>(v10421)
  t314 = extract<63:56>(v10447)
  t315 = extract<55:48>(v10447)
  t316 = extract<47:40>(v10447)
  t317 = extract<39:32>(v10447)
  t318 = extract<31:24>(v10447)
  t319 = extract<23:16>(v10447)
  t320 = extract<15:8>(v10447)
  t321 = extract<63:56>(v10799)
  t322 = extract<55:48>(v10799)
  t323 = extract<47:40>(v10799)
  t324 = extract<39:32>(v10799)
  t325 = extract<31:24>(v10799)
  t326 = extract<23:16>(v10799)
  t327 = extract<15:8>(v10799)
  t328 = extract<63:56>(v10884)
  t329 = extract<55:48>(v10884)
  t330 = extract<47:40>(v10884)
  t331 = extract<39:32>(v10884)
  t332 = extract<31:24>(v10884)
  t333 = extract<23:16>(v10884)
  t334 = extract<15:8>(v10884)
  t335 = extract<63:56>(v11248)
  t336 = extract<55:48>(v11248)
  t337 = extract<47:40>(v11248)
  t338 = extract<39:32>(v11248)
  t339 = extract<31:24>(v11248)
  t340 = extract<23:16>(v11248)
  t341 = extract<15:8>(v11248)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140224175: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c348c3: mov rbp, rsp
    rbp = v2770;

    // 0x140c348cd: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c348d5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c3490f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140c34952: mov r11, rsi
    r11 = v2899;

    // 0x140c34963: mov rdx, rsi
    rdx = v2916;

    // 0x140c34969: sub rdx, rdi
    rdx = v2926;

    // 0x140c34980: add rax, rdi
    rax = v2956;

    // 0x140c34983: add rax, r8
    rax = v2964;

    // 0x140c349c4: add rdx, r8
    rdx = v3024;

    // 0x140c349d4: mov rdi, rsi
    rdi = v2916;

    // 0x140c349ee: add r9, r8
    r9 = v3079;

    // 0x140c34a02: mov rdi, rsi
    rdi = v2916;

    // 0x140c34a1c: add r9, r8
    r9 = v3139;

    // 0x140c34a30: mov rdi, rsi
    rdi = v2916;

    // 0x140c34a4a: add r9, r8
    r9 = v3199;

    // 0x140c34a5e: mov rdi, rsi
    rdi = v2916;

    // 0x140c34a78: add r9, r8
    r9 = v3259;

    // 0x140c34a8c: mov rdi, rsi
    rdi = v2916;

    // 0x140c34aa6: add r9, r8
    r9 = v3319;

    // 0x140c34aba: mov rdi, rsi
    rdi = v2916;

    // 0x140c34ad4: add r9, r8
    r9 = v3379;

    // 0x140c34ae8: mov r8, rsi
    r8 = v2916;

    // 0x140c34b24: mov rbx, r9
    rbx = v3470;

    // 0x140c34b37: sub r8, rdi
    r8 = v3483;

    // 0x140c34b4a: add r11, rdi
    r11 = v3509;

    // 0x140c34b55: add r11, r9
    r11 = v3517;

    // 0x140c34b90: sub rsi, rdi
    rsi = v3599;

    // 0x140c34ba3: add r9, rdi
    r9 = v3625;

    // 0x140c34baa: add r9, r8
    r9 = v3633;

    // 0x140c34bb4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c34bc6: mov r9, rcx
    r9 = v3664;

    // 0x140c34bc9: mov r13, rcx
    r13 = v3664;

    // 0x140c34bcc: xor r9, r8
    r9 = v3666;

    // 0x140c34bd3: mov rcx, r9
    rcx = v3679;

    // 0x140c34bda: mov rsi, r9
    rsi = v3679;

    // 0x140c34bee: mov r11, r13
    r11 = v3670;

    // 0x140c34bf1: xor r11, rbx
    r11 = v3708;

    // 0x140c34bf8: mov rcx, r11
    rcx = v3719;

    // 0x140c34bff: mov rdi, r11
    rdi = v3719;

    // 0x140c34c31: mov r8, r13
    r8 = v3670;

    // 0x140c34c34: xor r8, rsi
    r8 = v3787;

    // 0x140c34c3b: mov rcx, r8
    rcx = v3798;

    // 0x140c34c42: mov r11, r8
    r11 = v3798;

    // 0x140c34c6d: mov r11, r13
    r11 = v3670;

    // 0x140c34c70: xor r11, r8
    r11 = v3854;

    // 0x140c34c77: mov rcx, r11
    rcx = v3865;

    // 0x140c34c7e: mov rbx, r11
    rbx = v3865;

    // 0x140c34cb1: mov r8, r13
    r8 = v3670;

    // 0x140c34cb4: xor r8, rsi
    r8 = v3937;

    // 0x140c34cbb: mov rcx, r8
    rcx = v3948;

    // 0x140c34cc2: mov r11, r8
    r11 = v3948;

    // 0x140c34ccc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c34cd7: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c34cec: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c34cf8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c34d07: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c34d16: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c34d25: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140c34d34: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140c34d40: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c34d82: mov rsi, r13
    rsi = v3670;

    // 0x140c34d85: xor rsi, rax
    rsi = v4157;

    // 0x140c34d8c: mov rcx, rsi
    rcx = v4168;

    // 0x140c34d93: mov rdx, rsi
    rdx = v4168;

    // 0x140c34db5: mov rdi, r13
    rdi = v3670;

    // 0x140c34db8: xor rdi, rsi
    rdi = v4219;

    // 0x140c34dbf: mov rcx, rdi
    rcx = v4230;

    // 0x140c34dc6: mov rax, rdi
    rax = v4230;

    // 0x140c34de4: mov rdi, r13
    rdi = v3670;

    // 0x140c34de7: xor rdi, rsi
    rdi = v4277;

    // 0x140c34dee: mov rcx, rdi
    rcx = v4288;

    // 0x140c34df5: mov r9, rdi
    r9 = v4288;

    // 0x140c34dfc: shr r9, cl
    r9 = v4303;

    // 0x140c34e0c: mov r8, rcx
    r8 = v4319;

    // 0x140c34e4b: sub rcx, r14
    rcx = v4397;

    // 0x140c34e59: mov rbx, rcx
    rbx = v4415;

    // 0x140c34e60: mov rcx, r8
    rcx = v4326;

    // 0x140c34e7a: mov rdi, r13
    rdi = v3670;

    // 0x140c34e7d: xor rdi, rsi
    rdi = v4443;

    // 0x140c34e84: mov rcx, rdi
    rcx = v4465;

    // 0x140c34e8b: mov r11, rdi
    r11 = v4465;

    // 0x140c34ebb: mov r8, rcx
    r8 = v4546;

    // 0x140c34ec8: mov rdi, r13
    rdi = v3670;

    // 0x140c34ecb: xor rdi, rsi
    rdi = v4550;

    // 0x140c34ed2: mov rcx, rdi
    rcx = v4561;

    // 0x140c34ed9: mov rdx, rdi
    rdx = v4561;

    // 0x140c34eea: mov r9, r8
    r9 = v4592;

    // 0x140c34efe: mov rax, qword ptr [rbp - 0xa0]
    rax = v3977;

    // 0x140c34f05: add rax, r14
    rax = v4630;

    // 0x140c34f0f: add r14, rbx
    r14 = v4419;

    // 0x140c34f12: sub rdx, r14
    rdx = v4623;

    // 0x140c34f1f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4081;

    // 0x140c34f23: mov rdi, r8
    rdi = v4669;

    // 0x140c34f26: xor rdi, rsi
    rdi = t1;

    // 0x140c34f29: imul rdi, rsi
    rdi = t2;

    // 0x140c34f2d: mov rcx, rdi
    rcx = v4680;

    // 0x140c34f30: shr rcx, 0x3c
    rcx = t3;

    // 0x140c34f34: mov rax, rdi
    rax = v4680;

    // 0x140c34f37: shr rax, 0x20
    rax = t4;

    // 0x140c34f3b: shr rax, cl
    rax = t5;

    // 0x140c34f4b: xor rax, rdi
    rax = t6;

    // 0x140c34f4e: imul rax, rsi
    rax = t7;

    // 0x140c34f5c: mov rdi, r8
    rdi = v4669;

    // 0x140c34f5f: xor rdi, rsi
    rdi = t8;

    // 0x140c34f62: imul rdi, rsi
    rdi = t9;

    // 0x140c34f66: mov rcx, rdi
    rcx = v4741;

    // 0x140c34f69: shr rcx, 0x3c
    rcx = t10;

    // 0x140c34f6d: mov rdx, rdi
    rdx = v4741;

    // 0x140c34f70: shr rdx, 0x20
    rdx = t11;

    // 0x140c34f74: shr rdx, cl
    rdx = t12;

    // 0x140c34f77: xor rdx, rdi
    rdx = t13;

    // 0x140c34f7a: imul rdx, rsi
    rdx = t14;

    // 0x140c34f7e: xor rdx, rax
    rdx = t15;

    // 0x140c34f8b: mov rdi, r8
    rdi = v4669;

    // 0x140c34f8e: xor rdi, rsi
    rdi = t16;

    // 0x140c34f91: imul rdi, rsi
    rdi = t17;

    // 0x140c34f95: mov rcx, rdi
    rcx = v4799;

    // 0x140c34f98: shr rcx, 0x3c
    rcx = t18;

    // 0x140c34f9c: mov r10, rdi
    r10 = v4799;

    // 0x140c34f9f: shr r10, 0x20
    r10 = t19;

    // 0x140c34fa3: shr r10, cl
    r10 = t20;

    // 0x140c34fb0: xor rcx, rdx
    rcx = t21;

    // 0x140c34fb3: xor r10, rdi
    r10 = t22;

    // 0x140c34fb6: imul r10, rsi
    r10 = t23;

    // 0x140c34fba: xor r10, rax
    r10 = t24;

    // 0x140c34fc7: xor rdx, r10
    rdx = t25;

    // 0x140c34fe1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2899;

    // 0x140c34fe8: add r14, r13
    r14 = v4864;

    // 0x140c34ff5: sub r10, r14
    r10 = v4911;

    // 0x140c35003: or rdx, rcx
    rdx = t26;

    // 0x140c35006: sete dl
    rdx = t27;

    // 0x140c35009: and dl, sil
    rdx = t28;

    // 0x140c35016: mov rdi, r8
    rdi = v4669;

    // 0x140c35019: xor rdi, rsi
    rdi = t29;

    // 0x140c3501c: imul rdi, rsi
    rdi = t30;

    // 0x140c35020: mov rcx, rdi
    rcx = v4965;

    // 0x140c35023: shr rcx, 0x3c
    rcx = t31;

    // 0x140c35027: mov r11, rdi
    r11 = v4965;

    // 0x140c3502a: shr r11, 0x20
    r11 = t32;

    // 0x140c3502e: shr r11, cl
    r11 = t33;

    // 0x140c35031: xor r11, rdi
    r11 = t34;

    // 0x140c35034: imul r11, rsi
    r11 = t35;

    // 0x140c35038: xor r11, rax
    r11 = t36;

    // 0x140c3504e: sete r9b
    r9 = t37;

    // 0x140c35069: mov rsi, r8
    rsi = v4669;

    // 0x140c3506c: xor rsi, rdx
    rsi = t38;

    // 0x140c3506f: imul rsi, rdx
    rsi = t39;

    // 0x140c35073: mov rcx, rsi
    rcx = v5057;

    // 0x140c35076: shr rcx, 0x3c
    rcx = t40;

    // 0x140c3507a: mov rdi, rsi
    rdi = v5057;

    // 0x140c3507d: shr rdi, 0x20
    rdi = t41;

    // 0x140c35081: shr rdi, cl
    rdi = t42;

    // 0x140c35084: xor rdi, rsi
    rdi = t43;

    // 0x140c35087: imul rdi, rdx
    rdi = t44;

    // 0x140c3508b: xor rdi, rax
    rdi = t45;

    // 0x140c35095: mov rax, rdi
    rax = v5097;

    // 0x140c35098: sub rax, r14
    rax = v5115;

    // 0x140c3509b: sub rax, r10
    rax = v5117;

    // 0x140c350a8: add r11, rax
    r11 = t46;

    // 0x140c350b5: mov rdx, r8
    rdx = v4669;

    // 0x140c350b8: xor rdx, rax
    rdx = t47;

    // 0x140c350bb: imul rdx, rax
    rdx = t48;

    // 0x140c350bf: mov rcx, rdx
    rcx = v5154;

    // 0x140c350c2: shr rcx, 0x3c
    rcx = t49;

    // 0x140c350c6: mov rdi, rdx
    rdi = v5154;

    // 0x140c350c9: shr rdi, 0x20
    rdi = t50;

    // 0x140c350cd: shr rdi, cl
    rdi = t51;

    // 0x140c350df: add rcx, r14
    rcx = v4903;

    // 0x140c350ec: sub r9, rcx
    r9 = v5208;

    // 0x140c350ef: xor rdi, rdx
    rdi = t52;

    // 0x140c350f2: imul rdi, rax
    rdi = t53;

    // 0x140c35100: mov rax, r8
    rax = v4669;

    // 0x140c35103: xor rax, rsi
    rax = t54;

    // 0x140c35106: imul rax, rsi
    rax = t55;

    // 0x140c3510a: mov rcx, rax
    rcx = v5240;

    // 0x140c3510d: shr rcx, 0x3c
    rcx = t56;

    // 0x140c35111: mov rdx, rax
    rdx = v5240;

    // 0x140c35114: shr rdx, 0x20
    rdx = t57;

    // 0x140c35118: shr rdx, cl
    rdx = t58;

    // 0x140c3511b: xor rdx, rax
    rdx = t59;

    // 0x140c3511e: imul rdx, rsi
    rdx = t60;

    // 0x140c35122: xor rdi, rdx
    rdi = t61;

    // 0x140c3512f: xor rax, rdi
    rax = t62;

    // 0x140c35132: mov rsi, r8
    rsi = v4669;

    // 0x140c3513f: xor rsi, rbx
    rsi = t63;

    // 0x140c35142: imul rsi, rbx
    rsi = t64;

    // 0x140c35146: mov rcx, rsi
    rcx = v5307;

    // 0x140c35149: shr rcx, 0x3c
    rcx = t65;

    // 0x140c3514d: mov rdi, rsi
    rdi = v5307;

    // 0x140c35150: shr rdi, 0x20
    rdi = t66;

    // 0x140c35154: shr rdi, cl
    rdi = t67;

    // 0x140c35157: xor rdi, rsi
    rdi = t68;

    // 0x140c3515a: imul rdi, rbx
    rdi = t69;

    // 0x140c3515e: xor rdi, rdx
    rdi = t70;

    // 0x140c3516b: xor rcx, rdi
    rcx = t71;

    // 0x140c3516e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3472;

    // 0x140c35183: or rcx, rax
    rcx = t72;

    // 0x140c35186: sete al
    rax = t73;

    // 0x140c35189: and al, dil
    rax = t74;

    // 0x140c35196: mov rbx, r12
    rbx = v2673;

    // 0x140c35199: mov r12, r8
    r12 = v4669;

    // 0x140c3519c: xor r12, rsi
    r12 = t75;

    // 0x140c3519f: imul r12, rsi
    r12 = t76;

    // 0x140c351a3: mov rcx, r12
    rcx = v5420;

    // 0x140c351a6: shr rcx, 0x3c
    rcx = t77;

    // 0x140c351aa: mov rdi, r12
    rdi = v5420;

    // 0x140c351ad: shr rdi, 0x20
    rdi = t78;

    // 0x140c351b1: shr rdi, cl
    rdi = t79;

    // 0x140c351b4: xor rdi, r12
    rdi = t80;

    // 0x140c351b7: imul rdi, rsi
    rdi = t81;

    // 0x140c351bb: xor rdi, rdx
    rdi = t82;

    // 0x140c351d1: sete r15b
    r15 = t83;

    // 0x140c351e5: xor r8, rax
    r8 = t84;

    // 0x140c351e8: imul r8, rax
    r8 = t85;

    // 0x140c351ec: mov rcx, r8
    rcx = v5499;

    // 0x140c351ef: shr rcx, 0x3c
    rcx = t86;

    // 0x140c351f3: mov rdi, r8
    rdi = v5499;

    // 0x140c351f6: shr rdi, 0x20
    rdi = t87;

    // 0x140c351fa: shr rdi, cl
    rdi = t88;

    // 0x140c351fd: xor rdi, r8
    rdi = t89;

    // 0x140c35200: imul rdi, rax
    rdi = t90;

    // 0x140c35204: xor rdi, rdx
    rdi = t91;

    // 0x140c35207: sub rdi, r14
    rdi = v5539;

    // 0x140c3520a: sub rdi, r10
    rdi = v5546;

    // 0x140c3520d: sub rdi, r11
    rdi = v5554;

    // 0x140c35210: sub rdi, r9
    rdi = v5562;

    // 0x140c3521d: add rax, rdi
    rax = t92;

    // 0x140c35220: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4415;

    // 0x140c35224: add rcx, qword ptr [rbp - 0x98]
    rcx = v4632;

    // 0x140c3522b: add rcx, r13
    rcx = v5590;

    // 0x140c3522e: add rcx, qword ptr [rbp - 0xa8]
    rcx = v5598;

    // 0x140c35235: add rcx, r9
    rcx = v5606;

    // 0x140c35249: add rcx, rax
    rcx = v5628;

    // 0x140c3524c: mov r9, rcx
    r9 = v5636;

    // 0x140c35253: mov rax, qword ptr [rbp - 0xb8]
    rax = v4528;

    // 0x140c35261: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4029;

    // 0x140c35268: mov r11, qword ptr [rbp - 0x20]
    r11 = v3990;

    // 0x140c3526c: sub r11, rdi
    r11 = t93;

    // 0x140c3528d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3087;

    // 0x140c352a3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3147;

    // 0x140c352b9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3207;

    // 0x140c352cf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3267;

    // 0x140c352e5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3327;

    // 0x140c352f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v3387;

    // 0x140c3530d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3540;

    // 0x140c35326: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3645;

    // 0x140c35340: mov r10, qword ptr [rbp - 0x88]
    r10 = v5028;

    // 0x140c35347: or r10, qword ptr [rbp - 0x80]
    r10 = v4921;

    // 0x140c3534b: mov rcx, r10
    rcx = v5852;

    // 0x140c3534e: or rcx, qword ptr [rbp - 0x10]
    rcx = v5374;

    // 0x140c35355: or rdx, r15
    rdx = v5868;

    // 0x140c35358: or rdx, rcx
    rdx = v5870;

    // 0x140c3535f: mov rsi, r11
    rsi = v5670;

    // 0x140c35362: imul rsi, rdx
    rsi = v5895;

    // 0x140c35366: add rsi, rdi
    rsi = t94;

    // 0x140c3536d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4379;

    // 0x140c35374: mov r13, rsi
    r13 = v5920;

    // 0x140c35377: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4592;

    // 0x140c3537e: or r13, rdi
    r13 = v5924;

    // 0x140c35381: mov r8, r13
    r8 = v5926;

    // 0x140c35384: or r8, r15
    r8 = v5483;

    // 0x140c35387: or r8, rcx
    r8 = v5861;

    // 0x140c3538a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4003;

    // 0x140c35391: sub rcx, rax
    rcx = v5949;

    // 0x140c3539c: add rcx, rax
    rcx = v5770;

    // 0x140c353a3: mov rax, rsi
    rax = v5920;

    // 0x140c353a6: mov r11, rsi
    r11 = v5920;

    // 0x140c353c1: add r12, rax
    r12 = v6003;

    // 0x140c353cf: sub rax, r12
    rax = v5999;

    // 0x140c353dc: lea rdi, [rax + rcx]
    rdi = v6034;

    // 0x140c353e7: mov rcx, rax
    rcx = v6026;

    // 0x140c353f2: mov r14, qword ptr [rbp - 0x108]
    r14 = v4016;

    // 0x140c353f9: mov r9, qword ptr [rbp - 0x38]
    r9 = v5793;

    // 0x140c353fd: sub r14, r9
    r14 = v6063;

    // 0x140c35400: or r10, r13
    r10 = v5926;

    // 0x140c35416: add rdi, r9
    rdi = v6065;

    // 0x140c35419: mov r9, rbx
    r9 = v5409;

    // 0x140c35420: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4029;

    // 0x140c35427: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5753;

    // 0x140c3542b: sub rdx, rsi
    rdx = v6132;

    // 0x140c35432: add rdx, rsi
    rdx = v6134;

    // 0x140c3543f: or rax, r15
    rax = v6167;

    // 0x140c35442: mov r8, r15
    r8 = v5483;

    // 0x140c3544f: imul rdi, rax
    rdi = v6183;

    // 0x140c35460: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3670;

    // 0x140c35472: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4042;

    // 0x140c35479: mov r14, qword ptr [rbp - 0x48]
    r14 = v5776;

    // 0x140c3547d: sub rdx, r14
    rdx = v6216;

    // 0x140c35480: mov rax, rdx
    rax = v6220;

    // 0x140c35487: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5810;

    // 0x140c3548b: mov rdi, rbx
    rdi = v6234;

    // 0x140c3548e: sub rdi, r14
    rdi = v6236;

    // 0x140c35491: add r14, rax
    r14 = v6230;

    // 0x140c35494: sub rdi, rax
    rdi = v6238;

    // 0x140c35497: sub rdx, rax
    rdx = v6220;

    // 0x140c3549a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5374;

    // 0x140c354a2: add r14, rdi
    r14 = v6272;

    // 0x140c354a5: sub rdx, rdi
    rdx = v6262;

    // 0x140c354ac: add rdx, r14
    rdx = v6276;

    // 0x140c354b6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4055;

    // 0x140c354bd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5719;

    // 0x140c354c1: sub rdx, rdi
    rdx = v6315;

    // 0x140c354c8: mov rax, rsi
    rax = v6199;

    // 0x140c354cb: sub rax, rdi
    rax = v6331;

    // 0x140c354ce: add rdi, r13
    rdi = v6327;

    // 0x140c354d1: sub rax, r13
    rax = v6333;

    // 0x140c354d4: sub rdx, r13
    rdx = v6319;

    // 0x140c354d7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4921;

    // 0x140c354df: add rdi, rax
    rdi = v6367;

    // 0x140c354e2: sub rdx, rax
    rdx = v6357;

    // 0x140c354e5: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3977;

    // 0x140c354ec: sub r14, rbx
    r14 = v6387;

    // 0x140c3550a: add rax, qword ptr [rbp - 0xd8]
    rax = t95;

    // 0x140c35511: sub r14, r13
    r14 = v6389;

    // 0x140c35514: add rax, r14
    rax = t96;

    // 0x140c35517: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5028;

    // 0x140c35522: or rbx, r15
    rbx = v6270;

    // 0x140c35525: or rbx, r8
    rbx = v6181;

    // 0x140c35528: mov r15, r8
    r15 = v6181;

    // 0x140c3552f: add rdx, rdi
    rdx = v6371;

    // 0x140c35539: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4094;

    // 0x140c3553d: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4068;

    // 0x140c35544: sub rdx, rdi
    rdx = t97;

    // 0x140c35547: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6486;

    // 0x140c3554c: add rdx, rdi
    rdx = t98;

    // 0x140c35553: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5702;

    // 0x140c35557: sub rdi, rdx
    rdi = v6484;

    // 0x140c3555f: add rdi, rdx
    rdi = v6517;

    // 0x140c35569: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4081;

    // 0x140c3556d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5736;

    // 0x140c35571: sub rbx, rdx
    rbx = v6550;

    // 0x140c35582: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2794;

    // 0x140c3558c: sub rsi, rdx
    rsi = v6570;

    // 0x140c3558f: sub rsi, r10
    rsi = v6577;

    // 0x140c355a3: sub rbx, r10
    rbx = v6554;

    // 0x140c355a6: mov r10, qword ptr [rbp - 0x10]
    r10 = v5374;

    // 0x140c355ae: add rsi, rdi
    rsi = v6615;

    // 0x140c355b1: sub rbx, rdi
    rbx = v6605;

    // 0x140c355b8: add rbx, rsi
    rbx = v6619;

    // 0x140c355c2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6498;

    // 0x140c355cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5810;

    // 0x140c355d1: add rsi, r13
    rsi = v6407;

    // 0x140c355d4: add rsi, rax
    rsi = v6439;

    // 0x140c355d7: sub r14, rax
    r14 = v6421;

    // 0x140c355eb: add rax, rsi
    rax = v6681;

    // 0x140c35620: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2838;

    // 0x140c35638: mov r8, qword ptr [rbp - 0x60]
    r8 = v6048;

    // 0x140c3563c: sub rcx, r8
    rcx = v6046;

    // 0x140c35649: add rax, rcx
    rax = v6801;

    // 0x140c3565e: sub rcx, rax
    rcx = v6793;

    // 0x140c35661: add rcx, rsi
    rcx = v6815;

    // 0x140c35668: add r11, rdi
    r11 = v6762;

    // 0x140c3566b: add r11, r12
    r11 = v6841;

    // 0x140c3566e: add r11, r8
    r11 = v6849;

    // 0x140c35671: add r11, rax
    r11 = v6857;

    // 0x140c35674: add r11, rcx
    r11 = v6865;

    // 0x140c35688: mov r12, r9
    r12 = v6119;

    // 0x140c35692: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6741;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6772;

    // 0x14038d65a: mov rsp, r12
    rsp = v6899;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;

    // 0x14038d691: mov r12, rsp
    r12 = v7716;

    // 0x141eac744: mov rbp, rsp
    rbp = v7808;

    // 0x141eac756: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7769;

    // 0x141eac7a9: mov rdx, rcx
    rdx = v7896;

    // 0x141eac7ac: imul rdx, rdi
    rdx = v7904;

    // 0x141eac830: mov r8, r9
    r8 = v8045;

    // 0x141eac845: sub rcx, rsi
    rcx = v8070;

    // 0x141eac84f: add r10, rsi
    r10 = v8090;

    // 0x141eac852: add r10, rcx
    r10 = v8098;

    // 0x141eac859: mov rsi, r9
    rsi = v8068;

    // 0x141eac86a: mov rax, rsi
    rax = v8127;

    // 0x141eac870: mov rcx, rax
    rcx = v8138;

    // 0x141eac8a2: add rax, rcx
    rax = v8143;

    // 0x141eac8b4: add rcx, rax
    rcx = v8223;

    // 0x141eac8b7: add rsi, rsi
    rsi = v8216;

    // 0x141eac8ba: mov r8, rcx
    r8 = v8225;

    // 0x141eac8bd: sub rcx, rsi
    rcx = v8225;

    // 0x141eac8c3: mov r10, rax
    r10 = v8198;

    // 0x141eac8e6: mov rdx, r8
    rdx = v8276;

    // 0x141eac914: mov r15, r10
    r15 = v8376;

    // 0x141eac917: mov rsi, r9
    rsi = v8068;

    // 0x141eac928: mov rax, rsi
    rax = v8387;

    // 0x141eac92e: mov rcx, rax
    rcx = v8398;

    // 0x141eac967: add rax, rcx
    rax = v8403;

    // 0x141eac976: lea rcx, [rax + r8]
    rcx = v8485;

    // 0x141eac97d: add r8, r8
    r8 = v8489;

    // 0x141eac980: mov rsi, rcx
    rsi = v8487;

    // 0x141eac983: sub rcx, r8
    rcx = v8487;

    // 0x141eac989: mov r13, r12
    r13 = v7725;

    // 0x141eac98c: mov r9, rax
    r9 = v8469;

    // 0x141eac9a0: mov r8, rax
    r8 = v8469;

    // 0x141eac9d7: mov r12, r9
    r12 = v8641;

    // 0x141eac9e8: mov r8, rax
    r8 = v8650;

    // 0x141eac9eb: xor r8, rsi
    r8 = v8652;

    // 0x141eac9f2: mov rcx, r8
    rcx = v8663;

    // 0x141eac9f9: mov rdx, r8
    rdx = v8663;

    // 0x141eaca0d: mov r10, rax
    r10 = v8650;

    // 0x141eaca10: xor r10, r9
    r10 = v8692;

    // 0x141eaca17: mov rcx, r10
    rcx = v8703;

    // 0x141eaca1e: mov r11, r10
    r11 = v8703;

    // 0x141eaca50: mov r9, rax
    r9 = v8650;

    // 0x141eaca53: xor r9, rsi
    r9 = v8771;

    // 0x141eaca5a: mov rcx, r9
    rcx = v8782;

    // 0x141eaca61: mov r10, r9
    r10 = v8782;

    // 0x141eaca8c: mov r10, rax
    r10 = v8650;

    // 0x141eaca8f: xor r10, rsi
    r10 = v8838;

    // 0x141eaca96: mov rcx, r10
    rcx = v8849;

    // 0x141eaca9d: mov r11, r10
    r11 = v8849;

    // 0x141eacad3: add r12, r15
    r12 = v8383;

    // 0x141eacaf0: xor rax, r9
    rax = v8974;

    // 0x141eacaf7: mov rcx, rax
    rcx = v8983;

    // 0x141eacafe: mov r10, rax
    r10 = v8983;

    // 0x141eacb37: mov r10, rdx
    r10 = v9056;

    // 0x141eacb3a: xor r10, r9
    r10 = v9058;

    // 0x141eacb41: mov rcx, r10
    rcx = v9069;

    // 0x141eacb48: mov rsi, r10
    rsi = v9069;

    // 0x141eacb67: mov r9, rdx
    r9 = v9056;

    // 0x141eacb6a: xor r9, r8
    r9 = v9113;

    // 0x141eacb71: mov rcx, r9
    rcx = v9124;

    // 0x141eacb78: mov r10, r9
    r10 = v9124;

    // 0x141eacb99: mov r11, rcx
    r11 = v9173;

    // 0x141eacbad: mov r9, rdx
    r9 = v9056;

    // 0x141eacbb0: xor r9, r8
    r9 = v9193;

    // 0x141eacbb7: mov rcx, r9
    rcx = v9204;

    // 0x141eacbbe: mov r10, r9
    r10 = v9204;

    // 0x141eacbf2: mov r15, r14
    r15 = v7832;

    // 0x141eacc08: sub r9, rax
    r9 = v9306;

    // 0x141eacc0b: imul r9, rcx
    r9 = v9308;

    // 0x141eacc0f: mov rcx, r11
    rcx = v9180;

    // 0x141eacc23: mov r11, rdx
    r11 = v9056;

    // 0x141eacc26: xor r11, r10
    r11 = v9331;

    // 0x141eacc2d: mov rcx, r11
    rcx = v9342;

    // 0x141eacc34: mov r14, r11
    r14 = v9342;

    // 0x141eacc66: mov r10, r8
    r10 = v9423;

    // 0x141eacc73: xor rdx, r8
    rdx = v9427;

    // 0x141eacc7a: mov rcx, rdx
    rcx = v9436;

    // 0x141eacc81: mov r11, rdx
    r11 = v9436;

    // 0x141eacca0: add r9, rax
    r9 = v9316;

    // 0x141eaccb7: add rax, r9
    rax = v9503;

    // 0x141eaccba: mov r10, rax
    r10 = v9533;

    // 0x141eaccce: mov r8, rax
    r8 = v9543;

    // 0x141eaccd1: xor r8, rdi
    r8 = v9545;

    // 0x141eaccd8: mov rcx, r8
    rcx = v9556;

    // 0x141eaccdf: mov rsi, r8
    rsi = v9556;

    // 0x141eaccf3: mov r11, rax
    r11 = v9543;

    // 0x141eaccf6: xor r11, r9
    r11 = v9585;

    // 0x141eaccfd: mov rcx, r11
    rcx = v9596;

    // 0x141eacd04: mov rdx, r11
    rdx = v9596;

    // 0x141eacd0b: shr rdx, cl
    rdx = v9611;

    // 0x141eacd36: mov r8, rax
    r8 = v9543;

    // 0x141eacd39: xor r8, rsi
    r8 = v9663;

    // 0x141eacd40: mov rcx, r8
    rcx = v9674;

    // 0x141eacd47: mov r9, r8
    r9 = v9674;

    // 0x141eacd8b: mov r11, r8
    r11 = v9773;

    // 0x141eacd9f: mov r8, rax
    r8 = v9543;

    // 0x141eacda2: xor r8, rsi
    r8 = v9788;

    // 0x141eacda9: mov rcx, r8
    rcx = v9799;

    // 0x141eacdb0: mov r9, r8
    r9 = v9799;

    // 0x141eacdda: mov r9, rsi
    r9 = v9870;

    // 0x141eacde7: xor rax, r8
    rax = v9874;

    // 0x141eacdee: mov rcx, rax
    rcx = v9883;

    // 0x141eacdf5: mov rsi, rax
    rsi = v9883;

    // 0x141eace06: mov rdi, r9
    rdi = v9914;

    // 0x141eace1a: mov r14, r10
    r14 = v9541;

    // 0x141eace21: sub rsi, r11
    rsi = v9952;

    // 0x141eace36: mov r8, r9
    r8 = v9992;

    // 0x141eace39: xor r8, rax
    r8 = v9994;

    // 0x141eace40: mov rcx, r8
    rcx = v10005;

    // 0x141eace47: mov rdx, r8
    rdx = v10005;

    // 0x141eace6f: mov r8, r9
    r8 = v9992;

    // 0x141eace72: xor r8, rsi
    r8 = v10055;

    // 0x141eace79: mov rcx, r8
    rcx = v10066;

    // 0x141eace80: mov rax, r8
    rax = v10066;

    // 0x141eace9e: mov r8, r9
    r8 = v9992;

    // 0x141eacea1: xor r8, rsi
    r8 = v10113;

    // 0x141eacea8: mov rcx, r8
    rcx = v10124;

    // 0x141eaceaf: mov rbx, r8
    rbx = v10124;

    // 0x141eaceea: mov rsi, r9
    rsi = v9992;

    // 0x141eaceed: xor rsi, rax
    rsi = v10196;

    // 0x141eacef4: mov rcx, rsi
    rcx = v10207;

    // 0x141eacefb: mov rbx, rsi
    rbx = v10207;

    // 0x141eacf20: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8045;

    // 0x141eacf2d: add rax, r14
    rax = v9960;

    // 0x141eacf5d: xor r9, r11
    r9 = v10331;

    // 0x141eacf64: mov rcx, r9
    rcx = v10340;

    // 0x141eacf6b: mov r12, r9
    r12 = v10340;

    // 0x141eacf79: mov r8, qword ptr [r13]
    r8 = v7748;

    // 0x141eacf84: mov rcx, qword ptr [r13 + 8]
    rcx = v5901;

    // 0x141eacf88: mov rbx, qword ptr [r13 + 0x30]
    rbx = v2050;

    // 0x141eacf9b: mov rbx, qword ptr [r13 + 0x100]
    rbx = v2055;

    // 0x141eacfb1: mov rbx, qword ptr [r13 + 0x170]
    rbx = v6658;

    // 0x141eacfd4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8106;

    // 0x141eacfd8: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8939;

    // 0x141eacff1: mov rdx, r12
    rdx = v10508;

    // 0x141eacff8: sub rdx, qword ptr [rbp - 0x58]
    rdx = v10517;

    // 0x141eacffc: sub rdx, r10
    rdx = v10525;

    // 0x141eacfff: sub rdx, rsi
    rdx = v10533;

    // 0x141ead012: add rax, rsi
    rax = v10559;

    // 0x141ead02a: add rdx, rdi
    rdx = v10577;

    // 0x141ead03b: mov r8, qword ptr [rbp - 0x28]
    r8 = v9286;

    // 0x141ead042: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10408;

    // 0x141ead046: sub rcx, rsi
    rcx = t104;

    // 0x141ead049: sub rcx, rax
    rcx = t105;

    // 0x141ead056: add r9, rcx
    r9 = t106;

    // 0x141ead059: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9467;

    // 0x141ead05d: or rdx, qword ptr [rbp - 0x98]
    rdx = v9288;

    // 0x141ead064: mov rcx, rdx
    rcx = v10660;

    // 0x141ead067: mov r13, rdx
    r13 = v10660;

    // 0x141ead06e: imul rcx, r9
    rcx = v10650;

    // 0x141ead082: sub rdx, rcx
    rdx = t107;

    // 0x141ead08f: add rdi, rdx
    rdi = t108;

    // 0x141ead092: sub r9, rcx
    r9 = t109;

    // 0x141ead098: add rax, rcx
    rax = t110;

    // 0x141ead0a0: sub r9, rdi
    r9 = v10721;

    // 0x141ead0a3: add rax, rdi
    rax = v10737;

    // 0x141ead0b0: add rdi, rax
    rdi = t111;

    // 0x141ead0b3: mov rdx, r14
    rdx = v10490;

    // 0x141ead0b6: or rdx, qword ptr [rbp - 0x40]
    rdx = v10298;

    // 0x141ead0ba: mov rax, rdx
    rax = v10777;

    // 0x141ead0bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v9914;

    // 0x141ead0c1: or rax, r14
    rax = v10786;

    // 0x141ead0c8: add rdi, r9
    rdi = v10767;

    // 0x141ead0d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10395;

    // 0x141ead0dc: sub rsi, rcx
    rsi = t112;

    // 0x141ead0e9: add r11, rsi
    r11 = t113;

    // 0x141ead104: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7927;

    // 0x141ead10b: or rbx, r8
    rbx = v10857;

    // 0x141ead10e: or rbx, r14
    rbx = v10859;

    // 0x141ead111: or rbx, rdx
    rbx = v10866;

    // 0x141ead114: imul r11, rbx
    r11 = v10828;

    // 0x141ead118: add r10, r11
    r10 = t114;

    // 0x141ead11b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8068;

    // 0x141ead122: mov r15, qword ptr [rbp - 0xc0]
    r15 = v8383;

    // 0x141ead12c: mov r11, r14
    r11 = v10896;

    // 0x141ead12f: imul r11, r13
    r11 = v10904;

    // 0x141ead136: mov r13, r15
    r13 = v10910;

    // 0x141ead139: mov r15, qword ptr [rbp - 0xc8]
    r15 = v8916;

    // 0x141ead146: mov r9, qword ptr [rbp - 0x48]
    r9 = v9760;

    // 0x141ead14e: add r13, r15
    r13 = v10940;

    // 0x141ead151: sub r14, r15
    r14 = v10930;

    // 0x141ead158: add r14, r13
    r14 = v10944;

    // 0x141ead15b: mov rax, qword ptr [rbp - 0xa8]
    rax = v9405;

    // 0x141ead169: mov r13, qword ptr [rbp - 0x70]
    r13 = v10421;

    // 0x141ead16d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10460;

    // 0x141ead171: sub r13, rsi
    r13 = v10981;

    // 0x141ead182: mov rax, qword ptr [rbp - 0x78]
    rax = v8521;

    // 0x141ead186: mov r15, qword ptr [rbp - 0x18]
    r15 = v10600;

    // 0x141ead19c: mov r10, rax
    r10 = v11009;

    // 0x141ead1a7: or rdx, r9
    rdx = v10938;

    // 0x141ead1ad: mov r11, qword ptr [rbp - 0x30]
    r11 = v9914;

    // 0x141ead1b1: or rax, r11
    rax = v11084;

    // 0x141ead1b4: or rax, rdx
    rax = v11075;

    // 0x141ead1bb: add rax, rsi
    rax = v10983;

    // 0x141ead1cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9286;

    // 0x141ead1d6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10434;

    // 0x141ead1ea: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8015;

    // 0x141ead1f1: or rdi, r8
    rdi = v11154;

    // 0x141ead1f4: mov r8, qword ptr [rbp - 0x10]
    r8 = v10490;

    // 0x141ead1f8: or rdi, r8
    rdi = v11156;

    // 0x141ead1fb: imul rdi, rdx
    rdi = v11146;

    // 0x141ead223: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10447;

    // 0x141ead22a: sub rdx, rax
    rdx = t115;

    // 0x141ead237: add rcx, rdx
    rcx = t116;

    // 0x141ead23a: imul rcx, rbx
    rcx = v11226;

    // 0x141ead24b: add rdx, rcx
    rdx = t117;

    // 0x141ead277: mov rsi, r8
    rsi = v11163;

    // 0x141ead27a: add rcx, rax
    rcx = v11279;

    // 0x141ead28e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10660;

    // 0x141ead292: imul rax, rcx
    rax = v11312;

    // 0x141ead2a7: imul r8, rcx
    r8 = v11322;

    // 0x141ead2bc: sub r8, rcx
    r8 = v11330;

    // 0x141ead2d0: sub r8, rdx
    r8 = v11348;

    // 0x141ead2e5: sub r8, rdi
    r8 = v11370;

    // 0x141ead2e8: mov r9, r8
    r9 = v11392;

    // 0x141ead300: add rax, rcx
    rax = v11416;

    // 0x141ead303: add rax, rdx
    rax = v11424;

    // 0x141ead306: add rax, rdi
    rax = v11432;

    // 0x141ead309: add rax, r8
    rax = v11440;

    // 0x141ead31c: mov r12, r10
    r12 = v11057;

    // 0x141ead326: pop rbp
    rbp = v6909;

    // 0x1403cc9ea: mov rsp, r12
    rsp = v11474;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10799;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10884;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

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
    rax = v10964;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11104;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11186;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11248;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cc9fa: ret
    rsp = 0x7fff001ff1e0;

    // 0x1403da76b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403da770;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t118;
    *(uint8_t*)0x7fff001fee4e = t119;
    *(uint8_t*)0x7fff001fee4d = t120;
    *(uint8_t*)0x7fff001fee4c = t121;
    *(uint8_t*)0x7fff001fee4b = t122;
    *(uint8_t*)0x7fff001fee4a = t123;
    *(uint8_t*)0x7fff001fee49 = t124;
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
    *(uint8_t*)0x7fff001fee77 = t125;
    *(uint8_t*)0x7fff001fee76 = t126;
    *(uint8_t*)0x7fff001fee75 = t127;
    *(uint8_t*)0x7fff001fee74 = t128;
    *(uint8_t*)0x7fff001fee73 = t129;
    *(uint8_t*)0x7fff001fee72 = t130;
    *(uint8_t*)0x7fff001fee71 = t131;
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
    *(uint8_t*)0x7fff001fee97 = t132;
    *(uint8_t*)0x7fff001fee96 = t133;
    *(uint8_t*)0x7fff001fee95 = t134;
    *(uint8_t*)0x7fff001fee94 = t135;
    *(uint8_t*)0x7fff001fee93 = t136;
    *(uint8_t*)0x7fff001fee92 = t137;
    *(uint8_t*)0x7fff001fee91 = t138;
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
    *(uint8_t*)0x7fff001feecf = t139;
    *(uint8_t*)0x7fff001feece = t140;
    *(uint8_t*)0x7fff001feecd = t141;
    *(uint8_t*)0x7fff001feecc = t142;
    *(uint8_t*)0x7fff001feecb = t143;
    *(uint8_t*)0x7fff001feeca = t144;
    *(uint8_t*)0x7fff001feec9 = t145;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t153;
    *(uint8_t*)0x7fff001fef2e = t154;
    *(uint8_t*)0x7fff001fef2d = t155;
    *(uint8_t*)0x7fff001fef2c = t156;
    *(uint8_t*)0x7fff001fef2b = t157;
    *(uint8_t*)0x7fff001fef2a = t158;
    *(uint8_t*)0x7fff001fef29 = t159;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t160;
    *(uint8_t*)0x7fff001fef3e = t161;
    *(uint8_t*)0x7fff001fef3d = t162;
    *(uint8_t*)0x7fff001fef3c = t163;
    *(uint8_t*)0x7fff001fef3b = t164;
    *(uint8_t*)0x7fff001fef3a = t165;
    *(uint8_t*)0x7fff001fef39 = t166;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t167;
    *(uint8_t*)0x7fff001fef46 = t168;
    *(uint8_t*)0x7fff001fef45 = t169;
    *(uint8_t*)0x7fff001fef44 = t170;
    *(uint8_t*)0x7fff001fef43 = t171;
    *(uint8_t*)0x7fff001fef42 = t172;
    *(uint8_t*)0x7fff001fef41 = t173;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t181;
    *(uint8_t*)0x7fff001fef96 = t182;
    *(uint8_t*)0x7fff001fef95 = t183;
    *(uint8_t*)0x7fff001fef94 = t184;
    *(uint8_t*)0x7fff001fef93 = t185;
    *(uint8_t*)0x7fff001fef92 = t186;
    *(uint8_t*)0x7fff001fef91 = t187;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t188;
    *(uint8_t*)0x7fff001fef9e = t189;
    *(uint8_t*)0x7fff001fef9d = t190;
    *(uint8_t*)0x7fff001fef9c = t191;
    *(uint8_t*)0x7fff001fef9b = t192;
    *(uint8_t*)0x7fff001fef9a = t193;
    *(uint8_t*)0x7fff001fef99 = t194;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t195;
    *(uint8_t*)0x7fff001fefb6 = t196;
    *(uint8_t*)0x7fff001fefb5 = t197;
    *(uint8_t*)0x7fff001fefb4 = t198;
    *(uint8_t*)0x7fff001fefb3 = t199;
    *(uint8_t*)0x7fff001fefb2 = t200;
    *(uint8_t*)0x7fff001fefb1 = t201;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403da77a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140224186: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140224197: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c348c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t174;
    *(uint8_t*)0x7fff001fee36 = t175;
    *(uint8_t*)0x7fff001fee35 = t176;
    *(uint8_t*)0x7fff001fee34 = t177;
    *(uint8_t*)0x7fff001fee33 = t178;
    *(uint8_t*)0x7fff001fee32 = t179;
    *(uint8_t*)0x7fff001fee31 = t180;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c348f4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd0e7527bc406da3d;

    // 0x140c34908: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd0e7527bc406da3e;

    // 0x140c34917: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2838;

    // 0x140c3494b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa7a7a287f2ffb21a;

    // 0x140c34955: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x140c349f1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3087;

    // 0x140c34a1f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3147;

    // 0x140c34a4d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3207;

    // 0x140c34a7b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3267;

    // 0x140c34aa9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3327;

    // 0x140c34ad7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3387;

    // 0x140c34b09: cmp r15, r8
    *(bytes<0>*)<sym> = 0x6d6a17ea5861174d;

    // 0x140c34b1d: cmp r15, r8
    *(bytes<0>*)<sym> = 0x6d6a17ea5861174e;

    // 0x140c34b51: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3472;

    // 0x140c34b58: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xdf;
    *(uint8_t*)0x7fff001fed36 = 0x49;
    *(uint8_t*)0x7fff001fed35 = 0x97;
    *(uint8_t*)0x7fff001fed34 = 0xca;
    *(uint8_t*)0x7fff001fed33 = 0x3b;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v3540;

    // 0x140c34bad: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x2f;
    *(uint8_t*)0x7fff001fed3e = 0x1c;
    *(uint8_t*)0x7fff001fed3d = 0xa7;
    *(uint8_t*)0x7fff001fed3c = 0xae;
    *(uint8_t*)0x7fff001fed3b = 0xc3;
    *(uint8_t*)0x7fff001fed3a = 0xb7;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v3645;

    // 0x140c34cd0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x56;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0xf4;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0x12;
    *(uint8_t*)0x7fff001fed91 = 0xe;
    *(uint64_t*)0x7fff001fed90 = v3977;

    // 0x140c34cdc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t202;
    *(uint8_t*)0x7fff001fee16 = t203;
    *(uint8_t*)0x7fff001fee15 = t204;
    *(uint8_t*)0x7fff001fee14 = t205;
    *(uint8_t*)0x7fff001fee13 = t206;
    *(uint8_t*)0x7fff001fee12 = t207;
    *(uint8_t*)0x7fff001fee11 = t208;
    *(uint64_t*)0x7fff001fee10 = v3990;

    // 0x140c34ce5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4003;

    // 0x140c34cf1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t209;
    *(uint8_t*)0x7fff001fed2e = t210;
    *(uint8_t*)0x7fff001fed2d = t211;
    *(uint8_t*)0x7fff001fed2c = t212;
    *(uint8_t*)0x7fff001fed2b = t213;
    *(uint8_t*)0x7fff001fed2a = t214;
    *(uint8_t*)0x7fff001fed29 = t215;
    *(uint64_t*)0x7fff001fed28 = v4016;

    // 0x140c34d00: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t216;
    *(uint8_t*)0x7fff001feda6 = t217;
    *(uint8_t*)0x7fff001feda5 = t218;
    *(uint8_t*)0x7fff001feda4 = t219;
    *(uint8_t*)0x7fff001feda3 = t220;
    *(uint8_t*)0x7fff001feda2 = t221;
    *(uint8_t*)0x7fff001feda1 = t222;
    *(uint64_t*)0x7fff001feda0 = v4029;

    // 0x140c34d0f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t223;
    *(uint8_t*)0x7fff001fed26 = t224;
    *(uint8_t*)0x7fff001fed25 = t225;
    *(uint8_t*)0x7fff001fed24 = t226;
    *(uint8_t*)0x7fff001fed23 = t227;
    *(uint8_t*)0x7fff001fed22 = t228;
    *(uint8_t*)0x7fff001fed21 = t229;
    *(uint64_t*)0x7fff001fed20 = v4042;

    // 0x140c34d1e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t230;
    *(uint8_t*)0x7fff001fed1e = t231;
    *(uint8_t*)0x7fff001fed1d = t232;
    *(uint8_t*)0x7fff001fed1c = t233;
    *(uint8_t*)0x7fff001fed1b = t234;
    *(uint8_t*)0x7fff001fed1a = t235;
    *(uint8_t*)0x7fff001fed19 = t236;
    *(uint64_t*)0x7fff001fed18 = v4055;

    // 0x140c34d2d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t237;
    *(uint8_t*)0x7fff001fed16 = t238;
    *(uint8_t*)0x7fff001fed15 = t239;
    *(uint8_t*)0x7fff001fed14 = t240;
    *(uint8_t*)0x7fff001fed13 = t241;
    *(uint8_t*)0x7fff001fed12 = t242;
    *(uint8_t*)0x7fff001fed11 = t243;
    *(uint64_t*)0x7fff001fed10 = v4068;

    // 0x140c34d3c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t244;
    *(uint8_t*)0x7fff001fedbe = t245;
    *(uint8_t*)0x7fff001fedbd = t246;
    *(uint8_t*)0x7fff001fedbc = t247;
    *(uint8_t*)0x7fff001fedbb = t248;
    *(uint8_t*)0x7fff001fedba = t249;
    *(uint8_t*)0x7fff001fedb9 = t250;
    *(uint64_t*)0x7fff001fedb8 = v4081;

    // 0x140c34d48: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v4094;

    // 0x140c34d56: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff190 = v3038;

    // 0x140c34d71: cmp r11, rax
    *(bytes<0>*)<sym> = 0x17f45ad5e845ca01;

    // 0x140c34e0f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x23;
    *(uint8_t*)0x7fff001fed76 = 0x5;
    *(uint8_t*)0x7fff001fed75 = 0xa4;
    *(uint8_t*)0x7fff001fed74 = 0xdb;
    *(uint8_t*)0x7fff001fed73 = 0x59;
    *(uint8_t*)0x7fff001fed72 = 0xf7;
    *(uint8_t*)0x7fff001fed71 = 0x95;
    *(uint64_t*)0x7fff001fed70 = v4319;

    // 0x140c34e2d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x37;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0xc7;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0x39;
    *(uint64_t*)0x7fff001fed68 = v4359;

    // 0x140c34e3a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4379;

    // 0x140c34e5c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4415;

    // 0x140c34e73: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3670;

    // 0x140c34eb1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xdd;
    *(uint8_t*)0x7fff001fed7e = 0x64;
    *(uint8_t*)0x7fff001fed7d = 0x1;
    *(uint8_t*)0x7fff001fed7c = 0x55;
    *(uint8_t*)0x7fff001fed7b = 0x69;
    *(uint8_t*)0x7fff001fed7a = 0x59;
    *(uint8_t*)0x7fff001fed79 = 0x84;
    *(uint64_t*)0x7fff001fed78 = v4528;

    // 0x140c34eed: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4592;

    // 0x140c34f08: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x30;
    *(uint8_t*)0x7fff001fed9e = 0x56;
    *(uint8_t*)0x7fff001fed9d = 0x8d;
    *(uint8_t*)0x7fff001fed9c = 0xf4;
    *(uint8_t*)0x7fff001fed9b = 0x26;
    *(uint8_t*)0x7fff001fed9a = 0x12;
    *(uint8_t*)0x7fff001fed99 = 0xe;
    *(uint64_t*)0x7fff001fed98 = v4632;

    // 0x140c34fd4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x140c34fda: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x2a;
    *(uint8_t*)0x7fff001fed66 = 0x8;
    *(uint8_t*)0x7fff001fed65 = 0x3a;
    *(uint8_t*)0x7fff001fed64 = 0xb6;
    *(uint8_t*)0x7fff001fed63 = 0xed;
    *(uint8_t*)0x7fff001fed62 = 0xe1;
    *(uint8_t*)0x7fff001fed61 = 0xe9;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x140c34ffb: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4921;

    // 0x140c35045: cmp r11, rcx
    *(bytes<0>*)<sym> = t258;

    // 0x140c35058: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5028;

    // 0x140c3508e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t259;
    *(uint8_t*)0x7fff001fed5e = t260;
    *(uint8_t*)0x7fff001fed5d = t261;
    *(uint8_t*)0x7fff001fed5c = t262;
    *(uint8_t*)0x7fff001fed5b = t263;
    *(uint8_t*)0x7fff001fed5a = t264;
    *(uint8_t*)0x7fff001fed59 = t265;
    *(uint64_t*)0x7fff001fed58 = v5097;

    // 0x140c350d8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5187;

    // 0x140c3517b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5374;

    // 0x140c351c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x140c3524f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x63;
    *(uint8_t*)0x7fff001fedce = 0x2d;
    *(uint8_t*)0x7fff001fedcd = 0x2;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x8;
    *(uint8_t*)0x7fff001fedca = 0xd;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v5636;

    // 0x140c35295: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5702;

    // 0x140c352ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5719;

    // 0x140c352c1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5736;

    // 0x140c352d7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5753;

    // 0x140c352ff: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5776;

    // 0x140c35318: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5793;

    // 0x140c35331: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5810;

    // 0x140c3533d: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = 0x63;
    *(uint8_t*)0x7fff001fee46 = 0x2d;
    *(uint8_t*)0x7fff001fee45 = 0x2;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0x8;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0x98;
    *(uint64_t*)0x7fff001fee40 = v5644;

    // 0x140c3535b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5877;

    // 0x140c35369: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
    *(uint64_t*)0x7fff001fee48 = v5901;

    // 0x140c35398: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5942;

    // 0x140c3539f: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v5974;

    // 0x140c353ee: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6048;

    // 0x140c3541c: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6111;

    // 0x140c35435: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6148;

    // 0x140c3546b: mov qword ptr [rbx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6201;

    // 0x140c354af: mov qword ptr [r9 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v6296;

    // 0x140c35532: mov qword ptr [r9 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v6463;

    // 0x140c3554f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t274;
    *(uint8_t*)0x7fff001fedc6 = t275;
    *(uint8_t*)0x7fff001fedc5 = t276;
    *(uint8_t*)0x7fff001fedc4 = t277;
    *(uint8_t*)0x7fff001fedc3 = t278;
    *(uint8_t*)0x7fff001fedc2 = t279;
    *(uint8_t*)0x7fff001fedc1 = t280;
    *(uint64_t*)0x7fff001fedc0 = v6498;

    // 0x140c35562: mov qword ptr [r9 + 0x150], rdi
    *(uint64_t*)0x7fff001fef90 = v6531;

    // 0x140c355bb: mov qword ptr [r9 + 0x158], rbx
    *(uint64_t*)0x7fff001fef98 = v6639;

    // 0x140c355c6: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
    *(uint64_t*)0x7fff001fefb0 = v6658;

    // 0x140c355ee: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6711;

    // 0x140c3560f: mov qword ptr [r9 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6741;

    // 0x140c35631: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6772;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6913;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t288;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v2644;
    *(uint8_t*)0x7fff001ff196 = v2645;
    *(uint8_t*)0x7fff001ff195 = v2646;
    *(uint8_t*)0x7fff001ff194 = v2647;
    *(uint8_t*)0x7fff001ff193 = v2648;
    *(uint8_t*)0x7fff001ff192 = v2649;
    *(uint8_t*)0x7fff001ff191 = v2650;
    *(uint8_t*)0x7fff001ff18f = v6661;
    *(uint8_t*)0x7fff001ff18e = v6662;
    *(uint8_t*)0x7fff001ff18d = v6663;
    *(uint8_t*)0x7fff001ff18c = v6664;
    *(uint8_t*)0x7fff001ff18b = v6665;
    *(uint8_t*)0x7fff001ff18a = v6666;
    *(uint8_t*)0x7fff001ff189 = v6667;
    *(uint128_t*)0x7fff001ff188 = v6999;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t289;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v2494;
    *(uint8_t*)0x7fff001ff126 = v2495;
    *(uint8_t*)0x7fff001ff125 = v2496;
    *(uint8_t*)0x7fff001ff124 = v2497;
    *(uint8_t*)0x7fff001ff123 = v2498;
    *(uint8_t*)0x7fff001ff122 = v2499;
    *(uint8_t*)0x7fff001ff121 = v2500;
    *(uint8_t*)0x7fff001ff120 = v2501;
    *(uint8_t*)0x7fff001ff11f = v2483;
    *(uint8_t*)0x7fff001ff11e = v2484;
    *(uint8_t*)0x7fff001ff11d = v2485;
    *(uint8_t*)0x7fff001ff11c = v2486;
    *(uint8_t*)0x7fff001ff11b = v2487;
    *(uint8_t*)0x7fff001ff11a = v2488;
    *(uint8_t*)0x7fff001ff119 = v2489;
    *(uint128_t*)0x7fff001ff118 = v7210;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t290;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = v2450;
    *(uint8_t*)0x7fff001ff106 = v2451;
    *(uint8_t*)0x7fff001ff105 = v2452;
    *(uint8_t*)0x7fff001ff104 = v2453;
    *(uint8_t*)0x7fff001ff103 = v2454;
    *(uint8_t*)0x7fff001ff102 = v2455;
    *(uint8_t*)0x7fff001ff101 = v2456;
    *(uint8_t*)0x7fff001ff100 = v2457;
    *(uint8_t*)0x7fff001ff0ff = v2431;
    *(uint8_t*)0x7fff001ff0fe = v2432;
    *(uint8_t*)0x7fff001ff0fd = v2433;
    *(uint8_t*)0x7fff001ff0fc = v2434;
    *(uint8_t*)0x7fff001ff0fb = v2435;
    *(uint8_t*)0x7fff001ff0fa = v2436;
    *(uint8_t*)0x7fff001ff0f9 = v2437;
    *(uint128_t*)0x7fff001ff0f8 = v7271;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x1;
    *(uint8_t*)0x7fff001ff0db = 0x40;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x3d;
    *(uint128_t*)0x7fff001ff0d8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x7f;
    *(uint8_t*)0x7fff001ff0c4 = 0xff;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x1f;
    *(uint8_t*)0x7fff001ff0c1 = 0xf0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x2;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t291;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2143;
    *(uint8_t*)0x7fff001ff056 = v2144;
    *(uint8_t*)0x7fff001ff055 = v2145;
    *(uint8_t*)0x7fff001ff054 = v2146;
    *(uint8_t*)0x7fff001ff053 = v2147;
    *(uint8_t*)0x7fff001ff052 = v2148;
    *(uint8_t*)0x7fff001ff051 = v2149;
    *(uint8_t*)0x7fff001ff050 = v2150;
    *(uint8_t*)0x7fff001ff04f = v2124;
    *(uint8_t*)0x7fff001ff04e = v2125;
    *(uint8_t*)0x7fff001ff04d = v2126;
    *(uint8_t*)0x7fff001ff04c = v2127;
    *(uint8_t*)0x7fff001ff04b = v2128;
    *(uint8_t*)0x7fff001ff04a = v2129;
    *(uint8_t*)0x7fff001ff049 = v2130;
    *(uint128_t*)0x7fff001ff048 = v7602;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t292;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v5910;
    *(uint8_t*)0x7fff001ff026 = v5911;
    *(uint8_t*)0x7fff001ff025 = v5912;
    *(uint8_t*)0x7fff001ff024 = v5913;
    *(uint8_t*)0x7fff001ff023 = v5914;
    *(uint8_t*)0x7fff001ff022 = v5915;
    *(uint8_t*)0x7fff001ff021 = v5916;
    *(uint8_t*)0x7fff001ff01f = v5840;
    *(uint8_t*)0x7fff001ff01e = v5841;
    *(uint8_t*)0x7fff001ff01d = v5842;
    *(uint8_t*)0x7fff001ff01c = v5843;
    *(uint8_t*)0x7fff001ff01b = v5844;
    *(uint8_t*)0x7fff001ff01a = v5845;
    *(uint8_t*)0x7fff001ff019 = v5846;
    *(uint128_t*)0x7fff001ff018 = v7693;

    // 0x1401f5af3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff018 = v7748;

    // 0x1401f5b04: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1bf = 0x81;
    *(uint8_t*)0x7fff001ff1be = 0xa6;
    *(uint8_t*)0x7fff001ff1bd = 0x40;
    *(uint8_t*)0x7fff001ff1bc = 0x1b;
    *(uint8_t*)0x7fff001ff1bb = 0x4c;
    *(uint8_t*)0x7fff001ff1ba = 0x59;
    *(uint8_t*)0x7fff001ff1b9 = 0x48;
    *(uint64_t*)0x7fff001ff1b8 = v7769;

    // 0x141eac743: push rbp
    *(uint8_t*)0x7fff001ff007 = t293;
    *(uint8_t*)0x7fff001ff006 = t294;
    *(uint8_t*)0x7fff001ff005 = t295;
    *(uint8_t*)0x7fff001ff004 = t296;
    *(uint8_t*)0x7fff001ff003 = t297;
    *(uint8_t*)0x7fff001ff002 = t298;
    *(uint8_t*)0x7fff001ff001 = t299;
    *(uint64_t*)0x7fff001ff000 = v6909;

    // 0x141eac775: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1521e6a2623e83db;

    // 0x141eac778: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feffe = 0x0;

    // 0x141eac788: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1521e6a2623e83dc;

    // 0x141eac7bd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xebe706ed53f03525;

    // 0x141eac7c4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7927;

    // 0x141eac7d7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xebe706ed53f03526;

    // 0x141eac80e: cmp r14, r8
    *(bytes<0>*)<sym> = 0xbdfd28298e1a605b;

    // 0x141eac815: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8015;

    // 0x141eac829: cmp r14, r8
    *(bytes<0>*)<sym> = 0xbdfd28298e1a605c;

    // 0x141eac833: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001feff0 = v8045;

    // 0x141eac855: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fefe8 = v8106;

    // 0x141eac8ef: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac8f8: cmp rdx, 0x2589e8db
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac943: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8068;

    // 0x141eac9b7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac9bf: cmp rsi, r8
    *(bytes<0>*)<sym> = v8550;

    // 0x141eacabe: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fef47 = 0x51;
    *(uint8_t*)0x7fff001fef46 = 0x5a;
    *(uint8_t*)0x7fff001fef45 = 0x8;
    *(uint8_t*)0x7fff001fef44 = 0xd0;
    *(uint8_t*)0x7fff001fef43 = 0x96;
    *(uint8_t*)0x7fff001fef42 = 0x27;
    *(uint8_t*)0x7fff001fef41 = 0xa3;
    *(uint64_t*)0x7fff001fef40 = v8383;

    // 0x141eacac8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fef3f = 0xbe;
    *(uint8_t*)0x7fff001fef3e = 0x9b;
    *(uint8_t*)0x7fff001fef3d = 0x3f;
    *(uint8_t*)0x7fff001fef3c = 0x72;
    *(uint8_t*)0x7fff001fef3b = 0xf2;
    *(uint8_t*)0x7fff001fef3a = 0xe1;
    *(uint8_t*)0x7fff001fef39 = 0xfc;
    *(uint64_t*)0x7fff001fef38 = v8916;

    // 0x141eacad6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fef67 = 0x51;
    *(uint8_t*)0x7fff001fef66 = 0x5a;
    *(uint8_t*)0x7fff001fef65 = 0x8;
    *(uint8_t*)0x7fff001fef64 = 0xd0;
    *(uint8_t*)0x7fff001fef63 = 0x96;
    *(uint8_t*)0x7fff001fef62 = 0x27;
    *(uint8_t*)0x7fff001fef61 = 0xa3;
    *(uint64_t*)0x7fff001fef60 = v8939;

    // 0x141eacb1e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x23f2512f920e60cb;

    // 0x141eacb9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fef4f = 0x72;
    *(uint8_t*)0x7fff001fef4e = 0x62;
    *(uint8_t*)0x7fff001fef4d = 0xcd;
    *(uint8_t*)0x7fff001fef4c = 0xeb;
    *(uint8_t*)0x7fff001fef4b = 0xb5;
    *(uint8_t*)0x7fff001fef4a = 0x91;
    *(uint8_t*)0x7fff001fef49 = 0x10;
    *(uint64_t*)0x7fff001fef48 = v9173;

    // 0x141eacbdf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fef57 = 0x6c;
    *(uint8_t*)0x7fff001fef56 = 0x98;
    *(uint8_t*)0x7fff001fef55 = 0xe6;
    *(uint8_t*)0x7fff001fef54 = 0xe7;
    *(uint8_t*)0x7fff001fef53 = 0x11;
    *(uint8_t*)0x7fff001fef52 = 0x49;
    *(uint8_t*)0x7fff001fef51 = 0x4;
    *(uint64_t*)0x7fff001fef50 = v9253;

    // 0x141eacbec: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fefff = 0xc6;

    // 0x141eacbf7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9288;

    // 0x141eacc5b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fef5f = 0xec;
    *(uint8_t*)0x7fff001fef5e = 0x1e;
    *(uint8_t*)0x7fff001fef5d = 0x9f;
    *(uint8_t*)0x7fff001fef5c = 0xf0;
    *(uint8_t*)0x7fff001fef5b = 0xd3;
    *(uint8_t*)0x7fff001fef5a = 0x36;
    *(uint8_t*)0x7fff001fef59 = 0xa4;
    *(uint64_t*)0x7fff001fef58 = v9405;

    // 0x141eacc92: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fefe0 = v9467;

    // 0x141eacd68: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x40;
    *(uint8_t*)0x7fff001fefdc = 0x1b;
    *(uint8_t*)0x7fff001fefdb = 0x4c;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v9286;

    // 0x141eacd83: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9760;

    // 0x141eacdd3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x244533e5a01880b6;

    // 0x141eace09: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9914;

    // 0x141eace1d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fefb7 = 0x21;
    *(uint8_t*)0x7fff001fefb6 = 0xf;
    *(uint8_t*)0x7fff001fefb5 = 0x8f;
    *(uint8_t*)0x7fff001fefb4 = 0xc6;
    *(uint8_t*)0x7fff001fefb3 = 0xf2;
    *(uint8_t*)0x7fff001fefb2 = 0x3b;
    *(uint8_t*)0x7fff001fefb1 = 0x5;
    *(uint64_t*)0x7fff001fefb0 = v9541;

    // 0x141eace24: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9777;

    // 0x141eacf41: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10298;

    // 0x141eacf75: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v8521;

    // 0x141eacf7d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fef7f = 0xfc;
    *(uint8_t*)0x7fff001fef7e = 0x6b;
    *(uint8_t*)0x7fff001fef7d = 0xc3;
    *(uint8_t*)0x7fff001fef7c = 0x8a;
    *(uint8_t*)0x7fff001fef7b = 0xa3;
    *(uint8_t*)0x7fff001fef7a = 0x39;
    *(uint8_t*)0x7fff001fef79 = 0x5d;
    *(uint64_t*)0x7fff001fef78 = v10380;

    // 0x141eacf8c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fefa7 = t300;
    *(uint8_t*)0x7fff001fefa6 = t301;
    *(uint8_t*)0x7fff001fefa5 = t302;
    *(uint8_t*)0x7fff001fefa4 = t303;
    *(uint8_t*)0x7fff001fefa3 = t304;
    *(uint8_t*)0x7fff001fefa2 = t305;
    *(uint8_t*)0x7fff001fefa1 = t306;
    *(uint64_t*)0x7fff001fefa0 = v10395;

    // 0x141eacf97: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x40;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x3d;
    *(uint64_t*)0x7fff001fefc8 = v10408;

    // 0x141eacfa2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v10421;

    // 0x141eacfad: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10434;

    // 0x141eacfb8: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fef77 = t314;
    *(uint8_t*)0x7fff001fef76 = t315;
    *(uint8_t*)0x7fff001fef75 = t316;
    *(uint8_t*)0x7fff001fef74 = t317;
    *(uint8_t*)0x7fff001fef73 = t318;
    *(uint8_t*)0x7fff001fef72 = t319;
    *(uint8_t*)0x7fff001fef71 = t320;
    *(uint64_t*)0x7fff001fef70 = v10447;

    // 0x141eacfc6: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10460;

    // 0x141eacfdf: mov qword ptr [r13 + rbx], r15
    *(uint8_t*)0x7fff001fef1f = 0x51;
    *(uint8_t*)0x7fff001fef1e = 0x5a;
    *(uint8_t*)0x7fff001fef1d = 0x8;
    *(uint8_t*)0x7fff001fef1c = 0xd0;
    *(uint8_t*)0x7fff001fef1b = 0x96;
    *(uint8_t*)0x7fff001fef1a = 0x27;
    *(uint8_t*)0x7fff001fef19 = 0xa3;
    *(uint64_t*)0x7fff001fef18 = v10477;

    // 0x141ead026: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10490;

    // 0x141ead02d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fefef = 0x4d;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0xdd;
    *(uint8_t*)0x7fff001fefec = 0x68;
    *(uint8_t*)0x7fff001fefeb = 0x8d;
    *(uint8_t*)0x7fff001fefea = 0xdb;
    *(uint8_t*)0x7fff001fefe9 = 0xa6;
    *(uint64_t*)0x7fff001fefe8 = v10600;

    // 0x141ead06a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v10660;

    // 0x141ead18a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001ff01f = 0x4d;
    *(uint8_t*)0x7fff001ff01e = 0x56;
    *(uint8_t*)0x7fff001ff01d = 0xdd;
    *(uint8_t*)0x7fff001ff01c = 0x68;
    *(uint8_t*)0x7fff001ff01b = 0x8d;
    *(uint8_t*)0x7fff001ff01a = 0xdb;
    *(uint8_t*)0x7fff001ff019 = 0xa6;
    *(uint64_t*)0x7fff001ff018 = v11011;

    // 0x141ead18d: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001ff027 = t321;
    *(uint8_t*)0x7fff001ff026 = t322;
    *(uint8_t*)0x7fff001ff025 = t323;
    *(uint8_t*)0x7fff001ff024 = t324;
    *(uint8_t*)0x7fff001ff023 = t325;
    *(uint8_t*)0x7fff001ff022 = t326;
    *(uint8_t*)0x7fff001ff021 = t327;
    *(uint64_t*)0x7fff001ff020 = v10799;

    // 0x141ead191: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001ff04f = t328;
    *(uint8_t*)0x7fff001ff04e = t329;
    *(uint8_t*)0x7fff001ff04d = t330;
    *(uint8_t*)0x7fff001ff04c = t331;
    *(uint8_t*)0x7fff001ff04b = t332;
    *(uint8_t*)0x7fff001ff04a = t333;
    *(uint8_t*)0x7fff001ff049 = t334;
    *(uint64_t*)0x7fff001ff048 = v10884;

    // 0x141ead195: mov qword ptr [rax + 0xf0], r14
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v10964;

    // 0x141ead1be: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v11104;

    // 0x141ead20f: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v11186;

    // 0x141ead24e: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001ff18f = t335;
    *(uint8_t*)0x7fff001ff18e = t336;
    *(uint8_t*)0x7fff001ff18d = t337;
    *(uint8_t*)0x7fff001ff18c = t338;
    *(uint8_t*)0x7fff001ff18b = t339;
    *(uint8_t*)0x7fff001ff18a = t340;
    *(uint8_t*)0x7fff001ff189 = t341;
    *(uint64_t*)0x7fff001ff188 = v11248;

    // 0x141ead27d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001ff1b7 = 0x13;
    *(uint8_t*)0x7fff001ff1b6 = 0x7;
    *(uint8_t*)0x7fff001ff1b5 = 0x5c;
    *(uint8_t*)0x7fff001ff1b4 = 0x62;
    *(uint8_t*)0x7fff001ff1b3 = 0xa6;
    *(uint8_t*)0x7fff001ff1b2 = 0x79;
    *(uint8_t*)0x7fff001ff1b1 = 0x53;
    *(uint64_t*)0x7fff001ff1b0 = v11293;

    // 0x1403cc9ed: call 0x14038d18e
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x1;
    *(uint8_t*)0x7fff001ff013 = 0x40;
    *(uint8_t*)0x7fff001ff012 = 0x3c;
    *(uint8_t*)0x7fff001ff011 = 0xc9;
    *(uint64_t*)0x7fff001ff010 = 0x1403cc9f2;
```
