# Devirtualized pseudocode — chain driver_140446c5f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140446c5f` |
| seed | `0xb0adee1c34f77ce8` |
| insns_emulated | `4000` |
| expected_insns | `851` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 816 |
| raw mem_writes | 7167 |
| stmts after lifting | 7983 |
| constant-only writes before fold | 7293 |
| constant-only writes after fold  | 7293 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6727 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5b
   rdx = 0x7fff001ff048
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1820
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2840)
    t2 = (v2865 ^ v2403)
    t3 = concat(extract<63:8>(v2403), 0x1)
    t4 = (v3674 ^ v3672)
    t5 = (v3676 * v3672)
    t6 = (v3687 >> 0x3c)
    t7 = (v3696 >> 0x20)
    t8 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
    t9 = (v3705 ^ v3683)
   t10 = (v3730 * v3672)
   t11 = (v3743 ^ v3741)
   t12 = (v3745 * v3741)
   t13 = (v3756 >> 0x3c)
   t14 = (v3765 >> 0x20)
   t15 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t16 = (v3774 ^ v3752)
   t17 = (v3781 * v3741)
   t18 = (v3788 ^ v3737)
   t19 = (v3799 ^ v3792)
   t20 = (v3810 ^ v3808)
   t21 = (v3812 * v3808)
   t22 = (v3823 >> 0x3c)
   t23 = (v3832 >> 0x20)
   t24 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t25 = (v3841 ^ v3819)
   t26 = (v3848 * v3808)
   t27 = (v3855 ^ v3737)
   t28 = (v3866 ^ v3859)
   t29 = (v3868 | v3801)
   t30 = concat(extract<63:8>(v3801), ((v3935 == 1) ? 0x1 : 0x0))
   t31 = (v3941 ^ v3939)
   t32 = (v3943 * v3939)
   t33 = (v3954 >> 0x3c)
   t34 = (v3963 >> 0x20)
   t35 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
   t36 = (v3972 ^ v3950)
   t37 = (v3992 * v3939)
   t38 = concat(0x0, (0x1 & ((v3935 == 1) ? 0x1 : 0x0)))
   t39 = (v3999 ^ v3737)
   t40 = concat(0x0, ((v4032 == 1) ? 0x1 : 0x0))
   t41 = (v3087 ^ v4038)
   t42 = (v4040 * v4038)
   t43 = (v4051 >> 0x3c)
   t44 = (v4060 >> 0x20)
   t45 = (v4062 >> (zext<64>(extract<7:0>(v4053)) & 0x3f))
   t46 = zext<?>(v4077)
   t47 = zext<?>(v4080)
   t48 = (v4069 ^ v4047)
   t49 = (v4099 * v4038)
   t50 = (v4106 ^ v3737)
   t51 = (v4110 - v4117)
   t52 = (v4133 + v4125)
   t53 = (v4135 * v4081)
   t54 = (v4143 + v4117)
   t55 = (v4353 - v4147)
   t56 = (v4564 - v4147)
   t57 = (v4566 - v4376)
   t58 = (v4622 + v4574)
   t59 = (v4794 + v4147)
   t60 = (v4804 - v4796)
   t61 = (v5002 - v4147)
   t62 = (v5004 - v4376)
   t63 = (v5020 - v4827)
   t64 = (v5036 + v5028)
   t65 = (v4796 + v3018)
   t66 = (v5046 + v4827)
   t67 = (v5062 + v5054)
   t68 = (v5112 - v5104)
   t69 = (v5122 + v5114)
   t70 = (v5161 | v5152)
   t71 = (v5175 * v5124)
   t72 = (v5203 - v5177)
   t73 = (v5219 + v5211)
   t74 = (v5124 - v5177)
   t75 = (v5245 - v5241)
   t76 = (v5177 + v5231)
   t77 = (v5261 + v5241)
   t78 = (v5302 - v5300)
   t79 = (v5168 * v5304)
   t80 = (v5318 - v5300)
   t81 = (v5325 - v5312)
   t82 = (v5341 + v5333)
   t83 = (v5312 + v5300)
   t84 = (v5304 - v5312)
   t85 = (v5351 + v5361)
   t86 = (v5373 - v5361)
   t87 = (v5432 | v5152)
   t88 = (v5453 * v5446)
   t89 = (v5459 + v5455)
   t90 = (v5461 * v3315)
   t91 = (v5486 * v5488)
   t92 = (v5518 * v5488)
   t93 = (v5520 + v5231)
   t94 = (v5532 | v5152)
   t95 = (v5488 * v5498)
   t96 = (v5506 + v5566)
   t97 = (v5578 - v5566)
   t98 = (v5580 * v5539)
   t99 = (v5588 + v5570)
  t100 = (v5423 | v4081)
  t101 = (v5849 * v5851)
  t102 = (v5973 * v5851)
  t103 = (v6420 + v6442)
  t104 = (v6450 + v6435)
  t105 = (v6466 * v6468)
  t106 = -(v6476)
  t107 = (v6480 + v6470)
  t108 = (v6507 + v6442)
  t109 = (v6555 * v6563)
  t110 = (v6563 | v6569)
  t111 = (v6571 * v6488)
  t112 = (v6515 - v6578)
  t113 = (v6582 - v6476)
  t114 = (v6598 + v6590)
  t115 = (v6476 + v5871)
  t116 = (v6488 - v6578)
  t117 = (v6608 + v6578)
  t118 = (v6616 - v6634)
  t119 = (v6624 + v6634)
  t120 = (v6545 - v6565)
  t121 = (v6876 + v6868)
  t122 = (v6868 - v6886)
  t123 = (v6898 + v6890)
  t124 = (v6890 - v6908)
  t125 = (v6920 + v6912)
  t126 = (v6942 + v6565)
  t127 = (v6950 + v6886)
  t128 = (v6958 + v6908)
  t129 = (v6982 + v6974)
  t130 = (v6984 + v5076)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2792)
  t216 = extract<55:48>(v2792)
  t217 = extract<47:40>(v2792)
  t218 = extract<39:32>(v2792)
  t219 = extract<31:24>(v2792)
  t220 = extract<23:16>(v2792)
  t221 = extract<15:8>(v2792)
  t222 = extract<63:56>(v2873)
  t223 = extract<55:48>(v2873)
  t224 = extract<47:40>(v2873)
  t225 = extract<39:32>(v2873)
  t226 = extract<31:24>(v2873)
  t227 = extract<23:16>(v2873)
  t228 = extract<15:8>(v2873)
  t229 = extract<63:56>(v2923)
  t230 = extract<55:48>(v2923)
  t231 = extract<47:40>(v2923)
  t232 = extract<39:32>(v2923)
  t233 = extract<31:24>(v2923)
  t234 = extract<23:16>(v2923)
  t235 = extract<15:8>(v2923)
  t236 = extract<63:56>(v2942)
  t237 = extract<55:48>(v2942)
  t238 = extract<47:40>(v2942)
  t239 = extract<39:32>(v2942)
  t240 = extract<31:24>(v2942)
  t241 = extract<23:16>(v2942)
  t242 = extract<15:8>(v2942)
  t243 = extract<63:56>(v3031)
  t244 = extract<55:48>(v3031)
  t245 = extract<47:40>(v3031)
  t246 = extract<39:32>(v3031)
  t247 = extract<31:24>(v3031)
  t248 = extract<23:16>(v3031)
  t249 = extract<15:8>(v3031)
  t250 = extract<63:56>(v3044)
  t251 = extract<55:48>(v3044)
  t252 = extract<47:40>(v3044)
  t253 = extract<39:32>(v3044)
  t254 = extract<31:24>(v3044)
  t255 = extract<23:16>(v3044)
  t256 = extract<15:8>(v3044)
  t257 = extract<63:56>(v3089)
  t258 = extract<55:48>(v3089)
  t259 = extract<47:40>(v3089)
  t260 = extract<39:32>(v3089)
  t261 = extract<31:24>(v3089)
  t262 = extract<23:16>(v3089)
  t263 = extract<15:8>(v3089)
  t264 = (v4010 - v4017)
  t265 = (0x1 & ((v3935 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v4076)
  t267 = (extract<31:0>(v4036) & v4077)
  t268 = extract<63:56>(v4081)
  t269 = extract<55:48>(v4081)
  t270 = extract<47:40>(v4081)
  t271 = extract<39:32>(v4081)
  t272 = extract<31:24>(v4080)
  t273 = extract<23:16>(v4080)
  t274 = extract<15:8>(v4080)
  t275 = extract<63:56>(v5076)
  t276 = extract<55:48>(v5076)
  t277 = extract<47:40>(v5076)
  t278 = extract<39:32>(v5076)
  t279 = extract<31:24>(v5076)
  t280 = extract<23:16>(v5076)
  t281 = extract<15:8>(v5076)
  t282 = extract<63:56>(v5281)
  t283 = extract<55:48>(v5281)
  t284 = extract<47:40>(v5281)
  t285 = extract<39:32>(v5281)
  t286 = extract<31:24>(v5281)
  t287 = extract<23:16>(v5281)
  t288 = extract<15:8>(v5281)
  t289 = extract<63:56>(v5387)
  t290 = extract<55:48>(v5387)
  t291 = extract<47:40>(v5387)
  t292 = extract<39:32>(v5387)
  t293 = extract<31:24>(v5387)
  t294 = extract<23:16>(v5387)
  t295 = extract<15:8>(v5387)
  t296 = extract<63:56>(v5469)
  t297 = extract<55:48>(v5469)
  t298 = extract<47:40>(v5469)
  t299 = extract<39:32>(v5469)
  t300 = extract<31:24>(v5469)
  t301 = extract<23:16>(v5469)
  t302 = extract<15:8>(v5469)
  t303 = extract<63:56>(v5592)
  t304 = extract<55:48>(v5592)
  t305 = extract<47:40>(v5592)
  t306 = extract<39:32>(v5592)
  t307 = extract<31:24>(v5592)
  t308 = extract<23:16>(v5592)
  t309 = extract<15:8>(v5592)
  t310 = extract<63:56>(v5871)
  t311 = extract<55:48>(v5871)
  t312 = extract<47:40>(v5871)
  t313 = extract<39:32>(v5871)
  t314 = extract<31:24>(v5871)
  t315 = extract<23:16>(v5871)
  t316 = extract<15:8>(v5871)
  t317 = extract<63:56>(v6302)
  t318 = extract<55:48>(v6302)
  t319 = extract<47:40>(v6302)
  t320 = extract<39:32>(v6302)
  t321 = extract<31:24>(v6302)
  t322 = extract<23:16>(v6302)
  t323 = extract<15:8>(v6302)
  t324 = extract<63:56>(v6315)
  t325 = extract<55:48>(v6315)
  t326 = extract<47:40>(v6315)
  t327 = extract<39:32>(v6315)
  t328 = extract<31:24>(v6315)
  t329 = extract<23:16>(v6315)
  t330 = extract<15:8>(v6315)
  t331 = extract<63:56>(v6328)
  t332 = extract<55:48>(v6328)
  t333 = extract<47:40>(v6328)
  t334 = extract<39:32>(v6328)
  t335 = extract<31:24>(v6328)
  t336 = extract<23:16>(v6328)
  t337 = extract<15:8>(v6328)
  t338 = extract<63:56>(v6341)
  t339 = extract<55:48>(v6341)
  t340 = extract<47:40>(v6341)
  t341 = extract<39:32>(v6341)
  t342 = extract<31:24>(v6341)
  t343 = extract<23:16>(v6341)
  t344 = extract<15:8>(v6341)
  t345 = extract<63:56>(v6354)
  t346 = extract<55:48>(v6354)
  t347 = extract<47:40>(v6354)
  t348 = extract<39:32>(v6354)
  t349 = extract<31:24>(v6354)
  t350 = extract<23:16>(v6354)
  t351 = extract<15:8>(v6354)
  t352 = extract<63:56>(v6660)
  t353 = extract<55:48>(v6660)
  t354 = extract<47:40>(v6660)
  t355 = extract<39:32>(v6660)
  t356 = extract<31:24>(v6660)
  t357 = extract<23:16>(v6660)
  t358 = extract<15:8>(v6660)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14134d22b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dabb46: mov rbp, rsp
    rbp = v2770;

    // 0x141dabb50: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141dabb59: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141dabb8d: sub rcx, rax
    rcx = t1;

    // 0x141dabb90: imul rcx, r9
    rcx = v2842;

    // 0x141dabbae: xor rsi, qword ptr [r12 + 0x150]
    rsi = t2;

    // 0x141dabbd8: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141dabbe0: add rsi, rdx
    rsi = v2921;

    // 0x141dabbe7: add rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141dabc10: seta bl
    rbx = t3;

    // 0x141dabc36: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141dabc41: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141dabc4a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141dabc58: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141dabc60: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141dabc6f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dabc7b: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141dabc83: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x141dabcc7: imul rdx, rax
    rdx = v3148;

    // 0x141dabcf5: imul r14, r9
    r14 = v3198;

    // 0x141dabd29: imul rdx, r9
    rdx = v3272;

    // 0x141dabd41: mov rdi, r13
    rdi = v3057;

    // 0x141dabd44: mov r12, r13
    r12 = v3057;

    // 0x141dabd4e: mov rcx, r12
    rcx = v3326;

    // 0x141dabd55: mov rax, r12
    rax = v3326;

    // 0x141dabd5c: shr rax, cl
    rax = v3341;

    // 0x141dabd69: mov rdx, rdi
    rdx = v3315;

    // 0x141dabd73: mov rcx, rdx
    rcx = v3366;

    // 0x141dabd7a: mov rsi, rdx
    rsi = v3366;

    // 0x141dabdac: mov rdx, rdi
    rdx = v3315;

    // 0x141dabdb6: mov rcx, rdx
    rcx = v3445;

    // 0x141dabdbd: mov r12, rdx
    r12 = v3445;

    // 0x141dabde8: mov r12, rdi
    r12 = v3315;

    // 0x141dabdf9: mov rcx, r12
    rcx = v3523;

    // 0x141dabe00: mov r13, r12
    r13 = v3523;

    // 0x141dabe3a: mov rcx, rdi
    rcx = v3604;

    // 0x141dabe41: mov r13, rdi
    r13 = v3604;

    // 0x141dabe67: mov rdi, rdx
    rdi = v3668;

    // 0x141dabe74: mov rsi, r8
    rsi = v3087;

    // 0x141dabe77: xor rsi, rdx
    rsi = t4;

    // 0x141dabe7a: imul rsi, rdx
    rsi = t5;

    // 0x141dabe7e: mov rcx, rsi
    rcx = v3683;

    // 0x141dabe81: shr rcx, 0x3c
    rcx = t6;

    // 0x141dabe85: mov r12, rsi
    r12 = v3683;

    // 0x141dabe88: shr r12, 0x20
    r12 = t7;

    // 0x141dabe8c: shr r12, cl
    r12 = t8;

    // 0x141dabe95: xor r12, rsi
    r12 = t9;

    // 0x141dabe98: imul r12, rdx
    r12 = t10;

    // 0x141dabea6: mov rdx, r8
    rdx = v3087;

    // 0x141dabea9: xor rdx, rax
    rdx = t11;

    // 0x141dabeac: imul rdx, rax
    rdx = t12;

    // 0x141dabeb0: mov rcx, rdx
    rcx = v3752;

    // 0x141dabeb3: shr rcx, 0x3c
    rcx = t13;

    // 0x141dabeb7: mov rsi, rdx
    rsi = v3752;

    // 0x141dabeba: shr rsi, 0x20
    rsi = t14;

    // 0x141dabebe: shr rsi, cl
    rsi = t15;

    // 0x141dabec1: xor rsi, rdx
    rsi = t16;

    // 0x141dabec4: imul rsi, rax
    rsi = t17;

    // 0x141dabec8: xor rsi, r12
    rsi = t18;

    // 0x141dabed5: xor rdx, rsi
    rdx = t19;

    // 0x141dabee2: mov rsi, r8
    rsi = v3087;

    // 0x141dabee5: xor rsi, rax
    rsi = t20;

    // 0x141dabee8: imul rsi, rax
    rsi = t21;

    // 0x141dabeec: mov rcx, rsi
    rcx = v3819;

    // 0x141dabeef: shr rcx, 0x3c
    rcx = t22;

    // 0x141dabef3: mov r13, rsi
    r13 = v3819;

    // 0x141dabef6: shr r13, 0x20
    r13 = t23;

    // 0x141dabefa: shr r13, cl
    r13 = t24;

    // 0x141dabefd: xor r13, rsi
    r13 = t25;

    // 0x141dabf00: imul r13, rax
    r13 = t26;

    // 0x141dabf04: xor r13, r12
    r13 = t27;

    // 0x141dabf11: xor rcx, r13
    rcx = t28;

    // 0x141dabf23: mov r9, r10
    r9 = v2805;

    // 0x141dabf3c: sub rax, r15
    rax = v3916;

    // 0x141dabf3f: imul rax, rsi
    rax = v3918;

    // 0x141dabf43: or rcx, rdx
    rcx = t29;

    // 0x141dabf46: sete dl
    rdx = t30;

    // 0x141dabf53: mov r10, r8
    r10 = v3087;

    // 0x141dabf56: xor r10, rsi
    r10 = t31;

    // 0x141dabf59: imul r10, rsi
    r10 = t32;

    // 0x141dabf5d: mov rcx, r10
    rcx = v3950;

    // 0x141dabf60: shr rcx, 0x3c
    rcx = t33;

    // 0x141dabf64: mov r13, r10
    r13 = v3950;

    // 0x141dabf67: shr r13, 0x20
    r13 = t34;

    // 0x141dabf6b: shr r13, cl
    r13 = t35;

    // 0x141dabf7c: xor r13, r10
    r13 = t36;

    // 0x141dabf7f: imul r13, rsi
    r13 = t37;

    // 0x141dabf83: and dil, dl
    rdi = t38;

    // 0x141dabf86: xor r13, r12
    r13 = t39;

    // 0x141dabf98: sete dl
    rdx = t40;

    // 0x141dabf9b: mov r10, rdx
    r10 = v4034;

    // 0x141dabfa8: xor r8, rdx
    r8 = t41;

    // 0x141dabfab: imul r8, rdx
    r8 = t42;

    // 0x141dabfaf: mov rcx, r8
    rcx = v4047;

    // 0x141dabfb2: shr rcx, 0x3c
    rcx = t43;

    // 0x141dabfb6: mov rsi, r8
    rsi = v4047;

    // 0x141dabfb9: shr rsi, 0x20
    rsi = t44;

    // 0x141dabfbd: shr rsi, cl
    rsi = t45;

    // 0x141dabfc0: movzx ecx, dil
    rcx = t46;

    // 0x141dabfc4: and r10d, ecx
    r10 = t47;

    // 0x141dabfcb: xor rsi, r8
    rsi = t48;

    // 0x141dabfce: imul rsi, rdx
    rsi = t49;

    // 0x141dabfd2: xor rsi, r12
    rsi = t50;

    // 0x141dabfd5: add rax, r15
    rax = v3926;

    // 0x141dabfd8: sub rsi, rax
    rsi = t51;

    // 0x141dabfe5: add r14, rsi
    r14 = t52;

    // 0x141dabfe8: imul r14, r10
    r14 = t53;

    // 0x141dabfec: add r14, rax
    r14 = t54;

    // 0x141dabff9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3074;

    // 0x141dabffd: mov rsi, r13
    rsi = v4157;

    // 0x141dac000: xor rsi, rdx
    rsi = v4155;

    // 0x141dac007: mov rcx, rsi
    rcx = v4168;

    // 0x141dac00e: mov rax, rsi
    rax = v4168;

    // 0x141dac025: mov rdi, r13
    rdi = v4157;

    // 0x141dac028: xor rdi, rsi
    rdi = v4204;

    // 0x141dac02f: mov rcx, rdi
    rcx = v4215;

    // 0x141dac036: mov r11, rdi
    r11 = v4215;

    // 0x141dac058: mov rsi, r13
    rsi = v4157;

    // 0x141dac05b: xor rsi, rdx
    rsi = v4266;

    // 0x141dac062: mov rcx, rsi
    rcx = v4277;

    // 0x141dac069: mov rdi, rsi
    rdi = v4277;

    // 0x141dac097: mov r12, r9
    r12 = v3894;

    // 0x141dac0a9: sub r10, r14
    r10 = t55;

    // 0x141dac0b3: imul r10, rdx
    r10 = v4355;

    // 0x141dac0c7: mov rsi, r13
    rsi = v4157;

    // 0x141dac0ca: xor rsi, rdx
    rsi = v4389;

    // 0x141dac0d1: mov rcx, rsi
    rcx = v4400;

    // 0x141dac0d8: mov rdi, rsi
    rdi = v4400;

    // 0x141dac100: mov rdi, rdx
    rdi = v4471;

    // 0x141dac10d: mov rsi, r13
    rsi = v4157;

    // 0x141dac110: xor rsi, rdx
    rsi = v4475;

    // 0x141dac117: mov rcx, rsi
    rcx = v4486;

    // 0x141dac11e: mov r9, rsi
    r9 = v4486;

    // 0x141dac142: mov rax, r9
    rax = v4546;

    // 0x141dac145: sub rax, r14
    rax = t56;

    // 0x141dac148: sub rax, r10
    rax = t57;

    // 0x141dac155: mov rsi, r13
    rsi = v4157;

    // 0x141dac158: xor rsi, rdx
    rsi = v4582;

    // 0x141dac15f: mov rcx, rsi
    rcx = v4593;

    // 0x141dac166: mov r11, rsi
    r11 = v4593;

    // 0x141dac17a: add r9, rax
    r9 = t58;

    // 0x141dac18e: mov rdx, r13
    rdx = v4157;

    // 0x141dac191: xor rdx, rax
    rdx = v4643;

    // 0x141dac198: mov rcx, rdx
    rcx = v4654;

    // 0x141dac19f: mov rsi, rdx
    rsi = v4654;

    // 0x141dac1ca: mov rdx, r13
    rdx = v4157;

    // 0x141dac1cd: mov r15, r13
    r15 = v4157;

    // 0x141dac1d0: xor rdx, rax
    rdx = v4710;

    // 0x141dac1d7: mov rcx, rdx
    rcx = v4723;

    // 0x141dac1de: mov rsi, rdx
    rsi = v4723;

    // 0x141dac206: mov r13, qword ptr [rbp - 0x18]
    r13 = v2838;

    // 0x141dac20d: lea rax, [r10 + r9]
    rax = v4376;

    // 0x141dac211: add rax, r14
    rax = t59;

    // 0x141dac21e: sub rdx, rax
    rdx = t60;

    // 0x141dac229: imul rdx, rsi
    rdx = v4806;

    // 0x141dac23d: mov rdi, r15
    rdi = v4714;

    // 0x141dac240: mov rsi, r15
    rsi = v4714;

    // 0x141dac243: xor rdi, r8
    rdi = v4840;

    // 0x141dac24a: mov rcx, rdi
    rcx = v4853;

    // 0x141dac251: mov r15, rdi
    r15 = v4853;

    // 0x141dac286: xor rsi, r8
    rsi = v4926;

    // 0x141dac28d: mov rcx, rsi
    rcx = v4935;

    // 0x141dac294: mov r15, rsi
    r15 = v4935;

    // 0x141dac2b5: mov rcx, r15
    rcx = v4984;

    // 0x141dac2b8: sub rcx, r14
    rcx = t61;

    // 0x141dac2bb: sub rcx, r10
    rcx = t62;

    // 0x141dac2be: sub rcx, r9
    rcx = v5012;

    // 0x141dac2c1: sub rcx, rdx
    rcx = t63;

    // 0x141dac2ce: add rsi, rcx
    rsi = t64;

    // 0x141dac2d1: add rax, qword ptr [rbp - 0xa0]
    rax = t65;

    // 0x141dac2d8: add rax, rdx
    rax = t66;

    // 0x141dac2e5: add rcx, rax
    rcx = t67;

    // 0x141dac2ec: add rcx, rsi
    rcx = v5064;

    // 0x141dac307: mov rax, qword ptr [rbp - 0x20]
    rax = v3031;

    // 0x141dac30b: sub rax, r10
    rax = t68;

    // 0x141dac318: add r9, rax
    r9 = t69;

    // 0x141dac324: or rax, qword ptr [rbp - 0xc0]
    rax = v3106;

    // 0x141dac32b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4081;

    // 0x141dac32f: or rdx, qword ptr [rbp - 0x10]
    rdx = v5150;

    // 0x141dac333: mov r11, qword ptr [rbp - 0x70]
    r11 = v4363;

    // 0x141dac337: or rax, r11
    rax = v5159;

    // 0x141dac33a: or rax, rdx
    rax = t70;

    // 0x141dac33d: mov r14, rax
    r14 = v5168;

    // 0x141dac340: imul r14, r9
    r14 = t71;

    // 0x141dac351: mov rbx, r12
    rbx = v4342;

    // 0x141dac35b: sub rsi, r14
    rsi = t72;

    // 0x141dac368: add rdi, rsi
    rdi = t73;

    // 0x141dac378: mov r12, qword ptr [rbp - 0x40]
    r12 = v4814;

    // 0x141dac37c: imul rdi, r12
    rdi = v5221;

    // 0x141dac380: sub r9, r14
    r9 = t74;

    // 0x141dac383: sub r9, rdi
    r9 = t75;

    // 0x141dac386: add r14, r8
    r14 = t76;

    // 0x141dac389: add r14, rdi
    r14 = t77;

    // 0x141dac390: add r14, r9
    r14 = v5269;

    // 0x141dac397: mov r9, qword ptr [rbp - 0x28]
    r9 = v2873;

    // 0x141dac39b: mov r10, qword ptr [rbp - 0x58]
    r10 = v3044;

    // 0x141dac39f: sub r10, r9
    r10 = t78;

    // 0x141dac3a2: imul rax, r10
    rax = t79;

    // 0x141dac3b3: sub rsi, r9
    rsi = t80;

    // 0x141dac3b6: sub rsi, rax
    rsi = t81;

    // 0x141dac3c3: add rdi, rsi
    rdi = t82;

    // 0x141dac3c6: lea rsi, [rax + r9]
    rsi = t83;

    // 0x141dac3ca: sub r10, rax
    r10 = t84;

    // 0x141dac3cd: imul rdi, r12
    rdi = v5343;

    // 0x141dac3d1: add rsi, rdi
    rsi = t85;

    // 0x141dac3d4: mov rax, r10
    rax = v5353;

    // 0x141dac3d7: sub rax, rdi
    rax = t86;

    // 0x141dac3de: add rax, rsi
    rax = v5365;

    // 0x141dac3e5: mov rdi, r12
    rdi = v5239;

    // 0x141dac3eb: mov r12, r11
    r12 = v5159;

    // 0x141dac3ee: mov r10, qword ptr [rbp - 0x48]
    r10 = v3712;

    // 0x141dac3f2: mov rax, r10
    rax = v5417;

    // 0x141dac3f5: mov r14, qword ptr [rbp - 0x88]
    r14 = v3898;

    // 0x141dac3fc: or rax, r14
    rax = v5421;

    // 0x141dac3ff: mov rsi, rax
    rsi = v5423;

    // 0x141dac405: or rsi, rdx
    rsi = t87;

    // 0x141dac408: or rsi, r13
    rsi = v5439;

    // 0x141dac415: imul r9, rsi
    r9 = t88;

    // 0x141dac423: add rsi, r9
    rsi = t89;

    // 0x141dac426: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t90;

    // 0x141dac440: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x141dac444: imul r11, r15
    r11 = t91;

    // 0x141dac456: mov r9, r10
    r9 = v5494;

    // 0x141dac45d: add r9, r11
    r9 = v5490;

    // 0x141dac468: imul rsi, r15
    rsi = t92;

    // 0x141dac46c: add rsi, r8
    rsi = t93;

    // 0x141dac46f: or rdi, r13
    rdi = v5408;

    // 0x141dac472: or rdi, rdx
    rdi = t94;

    // 0x141dac475: imul r15, rbx
    r15 = t95;

    // 0x141dac479: add rsi, r10
    rsi = v5524;

    // 0x141dac47c: add r15, r10
    r15 = v5546;

    // 0x141dac47f: imul rsi, r14
    rsi = v5550;

    // 0x141dac483: add r9, rsi
    r9 = t96;

    // 0x141dac486: mov rdx, r15
    rdx = v5558;

    // 0x141dac489: sub rdx, rsi
    rdx = t97;

    // 0x141dac48c: imul rdx, rdi
    rdx = t98;

    // 0x141dac490: add rdx, r9
    rdx = t99;

    // 0x141dac4b3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3074;

    // 0x141dac4bb: or rax, qword ptr [rbp - 0x50]
    rax = t100;

    // 0x141dac4cd: mov rdi, rax
    rdi = v5638;

    // 0x141dac4d4: add rdi, r8
    rdi = v5627;

    // 0x141dac4ed: add r8, r10
    r8 = v5666;

    // 0x141dac505: add rsi, rax
    rsi = v5687;

    // 0x141dac508: add r9, rax
    r9 = v5681;

    // 0x141dac50b: mov rax, qword ptr [rbp - 0x10]
    rax = v4517;

    // 0x141dac50f: or rax, r12
    rax = v5415;

    // 0x141dac516: imul rsi, rax
    rsi = v5699;

    // 0x141dac51a: add rdi, rsi
    rdi = v5735;

    // 0x141dac527: mov rax, r13
    rax = v4966;

    // 0x141dac52a: or rax, qword ptr [rbp - 0x40]
    rax = v4814;

    // 0x141dac52e: imul r9, rax
    r9 = v5747;

    // 0x141dac540: or r11, r13
    r11 = v4966;

    // 0x141dac543: mov rax, qword ptr [rbp - 0x68]
    rax = v2923;

    // 0x141dac553: add rax, rdx
    rax = v5613;

    // 0x141dac55a: add r11, rdx
    r11 = v5613;

    // 0x141dac56b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3089;

    // 0x141dac572: imul rcx, r10
    rcx = t101;

    // 0x141dac576: mov r14, qword ptr [rbp - 0x48]
    r14 = v3712;

    // 0x141dac588: mov rdx, r14
    rdx = v5859;

    // 0x141dac58f: add rdx, rcx
    rdx = v5853;

    // 0x141dac5b0: mov rsi, r15
    rsi = v5625;

    // 0x141dac5c1: mov rax, rsi
    rax = v5922;

    // 0x141dac5c7: mov r13, rax
    r13 = v5933;

    // 0x141dac5de: mov rax, rcx
    rax = v5896;

    // 0x141dac5e4: mov rsi, rax
    rsi = v5956;

    // 0x141dac5e7: mov rdi, rdx
    rdi = v5957;

    // 0x141dac5f1: imul r15, r10
    r15 = t102;

    // 0x141dac5f5: add rsi, r13
    rsi = v5938;

    // 0x141dac625: mov rcx, rsi
    rcx = v5979;

    // 0x141dac632: mov r10, rsi
    r10 = v5979;

    // 0x141dac665: mov rax, rsi
    rax = v5979;

    // 0x141dac6a2: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x141dac6a9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5076;

    // 0x141dac6b1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5281;

    // 0x141dac6b9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5387;

    // 0x141dac6c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5469;

    // 0x141dac6c9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5592;

    // 0x141dac6d1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5820;

    // 0x141dac706: add r15, r14
    r15 = v5975;

    // 0x141dac709: add r9, r15
    r9 = t103;

    // 0x141dac70c: add r9, rax
    r9 = t104;

    // 0x141dac70f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3089;

    // 0x141dac720: imul rcx, rax
    rcx = t105;

    // 0x141dac724: mov rax, qword ptr [rbp - 0x88]
    rax = v3898;

    // 0x141dac72b: imul r9, rax
    r9 = v6458;

    // 0x141dac72f: sub r14, r9
    r14 = t106;

    // 0x141dac732: add r14, rcx
    r14 = t107;

    // 0x141dac73f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4342;

    // 0x141dac74d: add rdx, r15
    rdx = t108;

    // 0x141dac75a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3712;

    // 0x141dac76c: add rcx, rsi
    rcx = v6531;

    // 0x141dac76f: imul rcx, rax
    rcx = v6533;

    // 0x141dac783: mov rax, qword ptr [rbp - 0x50]
    rax = v4081;

    // 0x141dac787: imul r8, rax
    r8 = t109;

    // 0x141dac78b: mov r11, qword ptr [rbp - 0x30]
    r11 = v5717;

    // 0x141dac78f: or rax, r11
    rax = t110;

    // 0x141dac792: imul rax, r14
    rax = t111;

    // 0x141dac796: sub rdx, rax
    rdx = t112;

    // 0x141dac799: sub rdx, r9
    rdx = t113;

    // 0x141dac7a6: add rdi, rdx
    rdi = t114;

    // 0x141dac7a9: add r9, qword ptr [rbp - 0x38]
    r9 = t115;

    // 0x141dac7ad: sub r14, rax
    r14 = t116;

    // 0x141dac7b0: add r9, rax
    r9 = t117;

    // 0x141dac7b3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4814;

    // 0x141dac7b7: imul rdi, rbx
    rdi = v6600;

    // 0x141dac7bb: sub r14, rdi
    r14 = t118;

    // 0x141dac7be: add r9, rdi
    r9 = t119;

    // 0x141dac7c1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4966;

    // 0x141dac7cc: add r9, r14
    r9 = v6646;

    // 0x141dac7ed: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3061;

    // 0x141dac7fa: imul rdx, r11
    rdx = v6700;

    // 0x141dac7fe: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3018;

    // 0x141dac805: mov rax, qword ptr [rbp - 0xb0]
    rax = v4984;

    // 0x141dac812: mov rdi, rax
    rdi = v6724;

    // 0x141dac833: add rdi, rax
    rdi = v6746;

    // 0x141dac84a: imul rax, qword ptr [rbp - 0x70]
    rax = v6779;

    // 0x141dac84f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4546;

    // 0x141dac85c: mov rdi, rdx
    rdi = v6801;

    // 0x141dac881: add rdi, rdx
    rdi = v6835;

    // 0x141dac899: sub rsi, r8
    rsi = t120;

    // 0x141dac8a6: add rdx, rsi
    rdx = t121;

    // 0x141dac8a9: imul rdx, r11
    rdx = v6878;

    // 0x141dac8ad: sub rsi, rdx
    rsi = t122;

    // 0x141dac8ba: add rdi, rsi
    rdi = t123;

    // 0x141dac8bd: imul rdi, rbx
    rdi = v6900;

    // 0x141dac8c1: sub rsi, rdi
    rsi = t124;

    // 0x141dac8ce: add r9, rsi
    r9 = t125;

    // 0x141dac8d5: add rax, r10
    rax = v6690;

    // 0x141dac8db: add rax, r8
    rax = t126;

    // 0x141dac8de: add rax, rdx
    rax = t127;

    // 0x141dac8e1: add rax, rdi
    rax = t128;

    // 0x141dac8e4: add rax, r9
    rax = v6966;

    // 0x141dac8f1: add rcx, rax
    rcx = t129;

    // 0x141dac8f4: add rcx, qword ptr [rbp - 0x18]
    rcx = t130;

    // 0x141dac8f8: mov r12, r13
    r12 = v6300;

    // 0x141dac902: pop rbp
    rbp = v2057;

    // 0x1404647e4: mov rsp, r12
    rsp = v7000;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6328;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6341;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6354;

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
    r9 = v6367;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5779;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5839;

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
    rdx = v6660;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404647f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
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
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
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

    // 0x140446c76: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14134d23c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14134d24d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dabb45: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dabb55: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t215;
    *(uint8_t*)0x7fff001fedd6 = t216;
    *(uint8_t*)0x7fff001fedd5 = t217;
    *(uint8_t*)0x7fff001fedd4 = t218;
    *(uint8_t*)0x7fff001fedd3 = t219;
    *(uint8_t*)0x7fff001fedd2 = t220;
    *(uint8_t*)0x7fff001fedd1 = t221;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141dabb6b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c7f745f945b5f9b;

    // 0x141dabb7f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c7f745f945b5f9c;

    // 0x141dabbb6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t222;
    *(uint8_t*)0x7fff001fee0e = t223;
    *(uint8_t*)0x7fff001fee0d = t224;
    *(uint8_t*)0x7fff001fee0c = t225;
    *(uint8_t*)0x7fff001fee0b = t226;
    *(uint8_t*)0x7fff001fee0a = t227;
    *(uint8_t*)0x7fff001fee09 = t228;
    *(uint64_t*)0x7fff001fee08 = v2873;

    // 0x141dabbc7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x141dabbe3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t229;
    *(uint8_t*)0x7fff001fedce = t230;
    *(uint8_t*)0x7fff001fedcd = t231;
    *(uint8_t*)0x7fff001fedcc = t232;
    *(uint8_t*)0x7fff001fedcb = t233;
    *(uint8_t*)0x7fff001fedca = t234;
    *(uint8_t*)0x7fff001fedc9 = t235;
    *(uint64_t*)0x7fff001fedc8 = v2923;

    // 0x141dabbef: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t236;
    *(uint8_t*)0x7fff001fed66 = t237;
    *(uint8_t*)0x7fff001fed65 = t238;
    *(uint8_t*)0x7fff001fed64 = t239;
    *(uint8_t*)0x7fff001fed63 = t240;
    *(uint8_t*)0x7fff001fed62 = t241;
    *(uint8_t*)0x7fff001fed61 = t242;
    *(uint64_t*)0x7fff001fed60 = v2942;

    // 0x141dabc0d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x497f93658ef906b6;

    // 0x141dabc1f: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x84959ca3c48dffae;

    // 0x141dabc26: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141dabc33: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x84959ca3c48dffad;

    // 0x141dabc3a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x6b;
    *(uint8_t*)0x7fff001fed96 = 0xca;
    *(uint8_t*)0x7fff001fed95 = 0x96;
    *(uint8_t*)0x7fff001fed94 = 0x53;
    *(uint8_t*)0x7fff001fed93 = 0xb6;
    *(uint8_t*)0x7fff001fed92 = 0xed;
    *(uint8_t*)0x7fff001fed91 = 0xa7;
    *(uint64_t*)0x7fff001fed90 = v3018;

    // 0x141dabc46: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t243;
    *(uint8_t*)0x7fff001fee16 = t244;
    *(uint8_t*)0x7fff001fee15 = t245;
    *(uint8_t*)0x7fff001fee14 = t246;
    *(uint8_t*)0x7fff001fee13 = t247;
    *(uint8_t*)0x7fff001fee12 = t248;
    *(uint8_t*)0x7fff001fee11 = t249;
    *(uint64_t*)0x7fff001fee10 = v3031;

    // 0x141dabc4f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t250;
    *(uint8_t*)0x7fff001fedde = t251;
    *(uint8_t*)0x7fff001feddd = t252;
    *(uint8_t*)0x7fff001feddc = t253;
    *(uint8_t*)0x7fff001feddb = t254;
    *(uint8_t*)0x7fff001fedda = t255;
    *(uint8_t*)0x7fff001fedd9 = t256;
    *(uint64_t*)0x7fff001fedd8 = v3044;

    // 0x141dabc68: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3061;

    // 0x141dabc77: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3074;

    // 0x141dabc8b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t257;
    *(uint8_t*)0x7fff001feda6 = t258;
    *(uint8_t*)0x7fff001feda5 = t259;
    *(uint8_t*)0x7fff001feda4 = t260;
    *(uint8_t*)0x7fff001feda3 = t261;
    *(uint8_t*)0x7fff001feda2 = t262;
    *(uint8_t*)0x7fff001feda1 = t263;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x141dabc9f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3106;

    // 0x141dabca9: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x141dabcf1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x141dabd3a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141dabdeb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3315;

    // 0x141dabe61: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xace6a34f2c0ba4ad;

    // 0x141dabe91: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3712;

    // 0x141dabf1d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x2;

    // 0x141dabf2b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3898;

    // 0x141dabf78: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3294;

    // 0x141dabf95: cmp r13, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x141dabfc0: movzx ecx, dil
    *(bytes<0>*)<sym> = t265;
    *(bytes<0>*)<sym> = t266;

    // 0x141dabfc4: and r10d, ecx
    *(bytes<0>*)<sym> = t267;

    // 0x141dabfc7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v4081;

    // 0x141dac0af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4363;

    // 0x141dac0fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfd1614aefe67f230;

    // 0x141dac12d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4517;

    // 0x141dac13b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x3d;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0x1f;
    *(uint8_t*)0x7fff001fed6b = 0xd8;
    *(uint8_t*)0x7fff001fed6a = 0xc1;
    *(uint8_t*)0x7fff001fed69 = 0x2c;
    *(uint64_t*)0x7fff001fed68 = v4546;

    // 0x141dac225: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4814;

    // 0x141dac275: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd478d2e0a0f41a96;

    // 0x141dac2ae: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0x94;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0xd3;
    *(uint8_t*)0x7fff001fed81 = 0x97;
    *(uint64_t*)0x7fff001fed80 = v4984;

    // 0x141dac2ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t275;
    *(uint8_t*)0x7fff001fee1e = t276;
    *(uint8_t*)0x7fff001fee1d = t277;
    *(uint8_t*)0x7fff001fee1c = t278;
    *(uint8_t*)0x7fff001fee1b = t279;
    *(uint8_t*)0x7fff001fee1a = t280;
    *(uint8_t*)0x7fff001fee19 = t281;
    *(uint64_t*)0x7fff001fee18 = v5076;

    // 0x141dac354: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xe6;
    *(uint8_t*)0x7fff001fedb6 = 0x6b;
    *(uint8_t*)0x7fff001fedb5 = 0xe;
    *(uint8_t*)0x7fff001fedb4 = 0xfb;
    *(uint8_t*)0x7fff001fedb3 = 0xd6;
    *(uint8_t*)0x7fff001fedb2 = 0x1;
    *(uint8_t*)0x7fff001fedb1 = 0xc3;
    *(uint64_t*)0x7fff001fedb0 = v4342;

    // 0x141dac393: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t282;
    *(uint8_t*)0x7fff001fee16 = t283;
    *(uint8_t*)0x7fff001fee15 = t284;
    *(uint8_t*)0x7fff001fee14 = t285;
    *(uint8_t*)0x7fff001fee13 = t286;
    *(uint8_t*)0x7fff001fee12 = t287;
    *(uint8_t*)0x7fff001fee11 = t288;
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x141dac3e1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v5387;

    // 0x141dac42e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v5469;

    // 0x141dac493: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t303;
    *(uint8_t*)0x7fff001fedd6 = t304;
    *(uint8_t*)0x7fff001fedd5 = t305;
    *(uint8_t*)0x7fff001fedd4 = t306;
    *(uint8_t*)0x7fff001fedd3 = t307;
    *(uint8_t*)0x7fff001fedd2 = t308;
    *(uint8_t*)0x7fff001fedd1 = t309;
    *(uint64_t*)0x7fff001fedd0 = v5592;

    // 0x141dac512: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5717;

    // 0x141dac520: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4966;

    // 0x141dac556: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5820;

    // 0x141dac592: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t310;
    *(uint8_t*)0x7fff001fedfe = t311;
    *(uint8_t*)0x7fff001fedfd = t312;
    *(uint8_t*)0x7fff001fedfc = t313;
    *(uint8_t*)0x7fff001fedfb = t314;
    *(uint8_t*)0x7fff001fedfa = t315;
    *(uint8_t*)0x7fff001fedf9 = t316;
    *(uint64_t*)0x7fff001fedf8 = v5871;

    // 0x141dac642: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac648: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x2f725e9;

    // 0x141dac686: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac695: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dac69f: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x3d9277c;

    // 0x141dac6ad: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t317;
    *(uint8_t*)0x7fff001fee46 = t318;
    *(uint8_t*)0x7fff001fee45 = t319;
    *(uint8_t*)0x7fff001fee44 = t320;
    *(uint8_t*)0x7fff001fee43 = t321;
    *(uint8_t*)0x7fff001fee42 = t322;
    *(uint8_t*)0x7fff001fee41 = t323;
    *(uint64_t*)0x7fff001fee40 = v6302;

    // 0x141dac6b5: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v6315;

    // 0x141dac6bd: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
    *(uint64_t*)0x7fff001fee70 = v6328;

    // 0x141dac6c5: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t338;
    *(uint8_t*)0x7fff001fee8e = t339;
    *(uint8_t*)0x7fff001fee8d = t340;
    *(uint8_t*)0x7fff001fee8c = t341;
    *(uint8_t*)0x7fff001fee8b = t342;
    *(uint8_t*)0x7fff001fee8a = t343;
    *(uint8_t*)0x7fff001fee89 = t344;
    *(uint64_t*)0x7fff001fee88 = v6341;

    // 0x141dac6cd: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
    *(uint64_t*)0x7fff001fee90 = v6354;

    // 0x141dac6d5: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6367;

    // 0x141dac6dc: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5779;

    // 0x141dac6e3: mov qword ptr [r13 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v5839;

    // 0x141dac7cf: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
    *(uint64_t*)0x7fff001fefb0 = v6660;

    // 0x141dac836: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x78;
    *(uint8_t*)0x7fff001fefde = 0x21;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0xa0;
    *(uint8_t*)0x7fff001fefdb = 0x37;
    *(uint8_t*)0x7fff001fefda = 0x34;
    *(uint8_t*)0x7fff001fefd9 = 0x9b;
    *(uint64_t*)0x7fff001fefd8 = v6758;

    // 0x141dac884: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xc;
    *(uint64_t*)0x7fff001fefe0 = v6843;

    // 0x1404647e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1404647ec;

    // 0x1404647f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1404647f8;

    // 0x181e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
