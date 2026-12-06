# Devirtualized pseudocode — chain bdll_1803ec1db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec1db` |
| seed | `0x3438e966b714b4e` |
| insns_emulated | `4000` |
| expected_insns | `4592` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180eb5054` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3541 |
| raw mem_writes | 3045 |
| stmts after lifting | 6586 |
| constant-only writes before fold | 5051 |
| constant-only writes after fold  | 5051 |
| byte-stores coalesced | 314 |
| stmts killed by DCE | 3815 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x8c46b3a47c89d1b2
   rsp = 0x7fff001fec00
   rip = 0x180eb5058
```

## CSE common sub-expressions

```
    t1 = -(v3346)
    t2 = (v11881 + v11879)
    t3 = (v11879 * v11871)
    t4 = -(v11883)
    t5 = (v11881 + v11899)
    t6 = (v11899 + v11883)
    t7 = (v11885 - v11903)
    t8 = (v11911 + v11933)
    t9 = (v11921 - v11933)
   t10 = (v11913 + v11933)
   t11 = -(v11961)
   t12 = (v11983 + v12011)
   t13 = concat(extract<63:8>(v12015), 0x1)
   t14 = -(v12659)
   t15 = (v12675 * v12659)
   t16 = (v12659 + v12671)
   t17 = -(v12683)
   t18 = (v12683 + v12712)
   t19 = (v12729 - v12712)
   t20 = (v12712 + v12671)
   t21 = (v12761 - v12753)
   t22 = (v12795 + v12777)
   t23 = (v12928 * v12864)
   t24 = (v13063 * v13055)
   t25 = (v13065 - v13071)
   t26 = -(v13087)
   t27 = (v13067 - v13087)
   t28 = (v13087 + v13107)
   t29 = (v13111 - v13107)
   t30 = (v13119 - v13107)
   t31 = (v13073 - v13151)
   t32 = (v13127 + v13169)
   t33 = (v13185 - v13183)
   t34 = (v13159 - v13183)
   t35 = (v13175 + v13205)
   t36 = (v13195 - v13205)
   t37 = (v13187 - v13205)
   t38 = (v13255 + v13239)
   t39 = (v13447 - v13449)
   t40 = (v13494 + v13449)
   t41 = -(v15825)
   t42 = (v15825 + v15837)
   t43 = (v15825 * v15841)
   t44 = -(v15843)
   t45 = (v15837 + v15872)
   t46 = (v15845 - v15876)
   t47 = (v15892 - v15872)
   t48 = (v15872 + v15843)
   t49 = (v15932 + v15940)
   t50 = -(v15973)
   t51 = (v15989 - v15985)
   t52 = (v15985 + v15973)
   t53 = (v15985 + v16069)
   t54 = (v15975 - v16075)
   t55 = (v15997 - v16069)
   t56 = (v15963 * v15973)
   t57 = (v16115 - v16075)
   t58 = (v16127 - v16111)
   t59 = (v16069 + v16073)
   t60 = (v16155 + v16111)
   t61 = (v16163 + v16143)
   t62 = concat(extract<63:8>(v16075), 0x3c)
   t63 = zext<?>(v16314)
   t64 = zext<?>(v16374)
   t65 = (v19546 - v19526)
   t66 = (v19780 - v19524)
   t67 = (v19784 + v19773)
   t68 = (v19792 - v19802)
   t69 = (v19817 + v19809)
   t70 = (v22640 * v22642)
   t71 = (v22703 * v22642)
   t72 = (v22731 * v22642)
   t73 = (v22733 + v22695)
   t74 = (v22656 * v22642)
   t75 = (v22870 * v22872)
   t76 = (v22926 * v22904)
   t77 = extract<63:56>(v2059)
   t78 = extract<55:48>(v2059)
   t79 = extract<47:40>(v2059)
   t80 = extract<39:32>(v2059)
   t81 = extract<31:24>(v2059)
   t82 = extract<23:16>(v2059)
   t83 = extract<15:8>(v2059)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2056)
   t92 = extract<55:48>(v2056)
   t93 = extract<47:40>(v2056)
   t94 = extract<39:32>(v2056)
   t95 = extract<31:24>(v2056)
   t96 = extract<23:16>(v2056)
   t97 = extract<15:8>(v2056)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2049)
  t106 = extract<55:48>(v2049)
  t107 = extract<47:40>(v2049)
  t108 = extract<39:32>(v2049)
  t109 = extract<31:24>(v2049)
  t110 = extract<23:16>(v2049)
  t111 = extract<15:8>(v2049)
  t112 = extract<63:56>(v2055)
  t113 = extract<55:48>(v2055)
  t114 = extract<47:40>(v2055)
  t115 = extract<39:32>(v2055)
  t116 = extract<31:24>(v2055)
  t117 = extract<23:16>(v2055)
  t118 = extract<15:8>(v2055)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2247)
  t134 = extract<55:48>(v2247)
  t135 = extract<47:40>(v2247)
  t136 = extract<39:32>(v2247)
  t137 = extract<31:24>(v2247)
  t138 = extract<23:16>(v2247)
  t139 = extract<15:8>(v2247)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v3346)
  t162 = extract<55:48>(v3346)
  t163 = extract<47:40>(v3346)
  t164 = extract<39:32>(v3346)
  t165 = extract<31:24>(v3346)
  t166 = extract<23:16>(v3346)
  t167 = extract<15:8>(v3346)
  t168 = extract<63:56>(v3359)
  t169 = extract<55:48>(v3359)
  t170 = extract<47:40>(v3359)
  t171 = extract<39:32>(v3359)
  t172 = extract<31:24>(v3359)
  t173 = extract<23:16>(v3359)
  t174 = extract<15:8>(v3359)
  t175 = extract<63:56>(v3385)
  t176 = extract<55:48>(v3385)
  t177 = extract<47:40>(v3385)
  t178 = extract<39:32>(v3385)
  t179 = extract<31:24>(v3385)
  t180 = extract<23:16>(v3385)
  t181 = extract<15:8>(v3385)
  t182 = extract<63:56>(v3398)
  t183 = extract<55:48>(v3398)
  t184 = extract<47:40>(v3398)
  t185 = extract<39:32>(v3398)
  t186 = extract<31:24>(v3398)
  t187 = extract<23:16>(v3398)
  t188 = extract<15:8>(v3398)
  t189 = extract<63:56>(v3424)
  t190 = extract<55:48>(v3424)
  t191 = extract<47:40>(v3424)
  t192 = extract<39:32>(v3424)
  t193 = extract<31:24>(v3424)
  t194 = extract<23:16>(v3424)
  t195 = extract<15:8>(v3424)
  t196 = extract<63:56>(v3437)
  t197 = extract<55:48>(v3437)
  t198 = extract<47:40>(v3437)
  t199 = extract<39:32>(v3437)
  t200 = extract<31:24>(v3437)
  t201 = extract<23:16>(v3437)
  t202 = extract<15:8>(v3437)
  t203 = extract<63:56>(v3450)
  t204 = extract<55:48>(v3450)
  t205 = extract<47:40>(v3450)
  t206 = extract<39:32>(v3450)
  t207 = extract<31:24>(v3450)
  t208 = extract<23:16>(v3450)
  t209 = extract<15:8>(v3450)
  t210 = extract<63:56>(v3463)
  t211 = extract<55:48>(v3463)
  t212 = extract<47:40>(v3463)
  t213 = extract<39:32>(v3463)
  t214 = extract<31:24>(v3463)
  t215 = extract<23:16>(v3463)
  t216 = extract<15:8>(v3463)
  t217 = extract<63:56>(v10610)
  t218 = extract<55:48>(v10610)
  t219 = extract<47:40>(v10610)
  t220 = extract<39:32>(v10610)
  t221 = extract<31:24>(v10610)
  t222 = extract<23:16>(v10610)
  t223 = extract<15:8>(v10610)
  t224 = extract<63:56>(v12015)
  t225 = extract<55:48>(v12015)
  t226 = extract<47:40>(v12015)
  t227 = extract<39:32>(v12015)
  t228 = extract<31:24>(v12015)
  t229 = extract<23:16>(v12015)
  t230 = extract<15:8>(v12015)
  t231 = extract<63:56>(v12799)
  t232 = extract<55:48>(v12799)
  t233 = extract<47:40>(v12799)
  t234 = extract<39:32>(v12799)
  t235 = extract<31:24>(v12799)
  t236 = extract<23:16>(v12799)
  t237 = extract<15:8>(v12799)
  t238 = extract<63:56>(v13036)
  t239 = extract<55:48>(v13036)
  t240 = extract<47:40>(v13036)
  t241 = extract<39:32>(v13036)
  t242 = extract<31:24>(v13036)
  t243 = extract<23:16>(v13036)
  t244 = extract<15:8>(v13036)
  t245 = extract<63:56>(v13259)
  t246 = extract<55:48>(v13259)
  t247 = extract<47:40>(v13259)
  t248 = extract<39:32>(v13259)
  t249 = extract<31:24>(v13259)
  t250 = extract<23:16>(v13259)
  t251 = extract<15:8>(v13259)
  t252 = extract<63:56>(v13498)
  t253 = extract<55:48>(v13498)
  t254 = extract<47:40>(v13498)
  t255 = extract<39:32>(v13498)
  t256 = extract<31:24>(v13498)
  t257 = extract<23:16>(v13498)
  t258 = extract<15:8>(v13498)
  t259 = extract<63:56>(v15557)
  t260 = extract<55:48>(v15557)
  t261 = extract<47:40>(v15557)
  t262 = extract<39:32>(v15557)
  t263 = extract<31:24>(v15557)
  t264 = extract<23:16>(v15557)
  t265 = extract<15:8>(v15557)
  t266 = extract<63:56>(v15570)
  t267 = extract<55:48>(v15570)
  t268 = extract<47:40>(v15570)
  t269 = extract<39:32>(v15570)
  t270 = extract<31:24>(v15570)
  t271 = extract<23:16>(v15570)
  t272 = extract<15:8>(v15570)
  t273 = extract<63:56>(v15583)
  t274 = extract<55:48>(v15583)
  t275 = extract<47:40>(v15583)
  t276 = extract<39:32>(v15583)
  t277 = extract<31:24>(v15583)
  t278 = extract<23:16>(v15583)
  t279 = extract<15:8>(v15583)
  t280 = extract<63:56>(v15596)
  t281 = extract<55:48>(v15596)
  t282 = extract<47:40>(v15596)
  t283 = extract<39:32>(v15596)
  t284 = extract<31:24>(v15596)
  t285 = extract<23:16>(v15596)
  t286 = extract<15:8>(v15596)
  t287 = extract<63:56>(v15622)
  t288 = extract<55:48>(v15622)
  t289 = extract<47:40>(v15622)
  t290 = extract<39:32>(v15622)
  t291 = extract<31:24>(v15622)
  t292 = extract<23:16>(v15622)
  t293 = extract<15:8>(v15622)
  t294 = extract<63:56>(v15944)
  t295 = extract<55:48>(v15944)
  t296 = extract<47:40>(v15944)
  t297 = extract<39:32>(v15944)
  t298 = extract<31:24>(v15944)
  t299 = extract<23:16>(v15944)
  t300 = extract<15:8>(v15944)
  t301 = extract<63:56>(v16171)
  t302 = extract<55:48>(v16171)
  t303 = extract<47:40>(v16171)
  t304 = extract<39:32>(v16171)
  t305 = extract<31:24>(v16171)
  t306 = extract<23:16>(v16171)
  t307 = extract<15:8>(v16171)
  t308 = extract<31:0>(v16312)
  t309 = extract<63:56>(v17540)
  t310 = extract<55:48>(v17540)
  t311 = extract<47:40>(v17540)
  t312 = extract<39:32>(v17540)
  t313 = extract<31:24>(v17540)
  t314 = extract<23:16>(v17540)
  t315 = extract<15:8>(v17540)
  t316 = extract<63:56>(v18671)
  t317 = extract<55:48>(v18671)
  t318 = extract<47:40>(v18671)
  t319 = extract<39:32>(v18671)
  t320 = extract<31:24>(v18671)
  t321 = extract<23:16>(v18671)
  t322 = extract<15:8>(v18671)
  t323 = extract<63:56>(v18684)
  t324 = extract<55:48>(v18684)
  t325 = extract<47:40>(v18684)
  t326 = extract<39:32>(v18684)
  t327 = extract<31:24>(v18684)
  t328 = extract<23:16>(v18684)
  t329 = extract<15:8>(v18684)
  t330 = extract<63:56>(v18697)
  t331 = extract<55:48>(v18697)
  t332 = extract<47:40>(v18697)
  t333 = extract<39:32>(v18697)
  t334 = extract<31:24>(v18697)
  t335 = extract<23:16>(v18697)
  t336 = extract<15:8>(v18697)
  t337 = extract<63:56>(v18710)
  t338 = extract<55:48>(v18710)
  t339 = extract<47:40>(v18710)
  t340 = extract<39:32>(v18710)
  t341 = extract<31:24>(v18710)
  t342 = extract<23:16>(v18710)
  t343 = extract<15:8>(v18710)
  t344 = extract<63:56>(v18736)
  t345 = extract<55:48>(v18736)
  t346 = extract<47:40>(v18736)
  t347 = extract<39:32>(v18736)
  t348 = extract<31:24>(v18736)
  t349 = extract<23:16>(v18736)
  t350 = extract<15:8>(v18736)
  t351 = extract<63:56>(v18749)
  t352 = extract<55:48>(v18749)
  t353 = extract<47:40>(v18749)
  t354 = extract<39:32>(v18749)
  t355 = extract<31:24>(v18749)
  t356 = extract<23:16>(v18749)
  t357 = extract<15:8>(v18749)
  t358 = extract<63:56>(v18762)
  t359 = extract<55:48>(v18762)
  t360 = extract<47:40>(v18762)
  t361 = extract<39:32>(v18762)
  t362 = extract<31:24>(v18762)
  t363 = extract<23:16>(v18762)
  t364 = extract<15:8>(v18762)
  t365 = extract<63:56>(v18788)
  t366 = extract<55:48>(v18788)
  t367 = extract<47:40>(v18788)
  t368 = extract<39:32>(v18788)
  t369 = extract<31:24>(v18788)
  t370 = extract<23:16>(v18788)
  t371 = extract<15:8>(v18788)
  t372 = extract<63:56>(v22849)
  t373 = extract<55:48>(v22849)
  t374 = extract<47:40>(v22849)
  t375 = extract<39:32>(v22849)
  t376 = extract<31:24>(v22849)
  t377 = extract<23:16>(v22849)
  t378 = extract<15:8>(v22849)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181508944: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f44ba9: mov rbp, rsp
    rbp = v2770;

    // 0x180f44bb3: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180f44bbf: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f44bce: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180f44c18: imul rcx, r8
    rcx = v2879;

    // 0x180f44c53: mov r11, rax
    r11 = v2956;

    // 0x180f44c56: mov r13, rax
    r13 = v2956;

    // 0x180f44c59: xor r11, rdi
    r11 = v2958;

    // 0x180f44c6b: mov rax, r11
    rax = v2971;

    // 0x180f44c81: mov rbx, r11
    rbx = v2971;

    // 0x180f44c97: mov r15, r13
    r15 = v2962;

    // 0x180f44c9a: xor r15, r14
    r15 = v3031;

    // 0x180f44ca1: mov rax, r15
    rax = v3042;

    // 0x180f44cb1: mov rsi, r15
    rsi = v3042;

    // 0x180f44cc7: mov rdi, rsi
    rdi = v3093;

    // 0x180f44cf5: mov r11, r13
    r11 = v2962;

    // 0x180f44cf8: xor r11, r14
    r11 = v3134;

    // 0x180f44cff: mov rax, r11
    rax = v3156;

    // 0x180f44d0c: mov rbx, r11
    rbx = v3156;

    // 0x180f44d15: shr rbx, cl
    rbx = v3177;

    // 0x180f44d22: mov r15, rdi
    r15 = v3104;

    // 0x180f44d4e: mov r11, r13
    r11 = v2962;

    // 0x180f44d51: xor r11, rdi
    r11 = v3252;

    // 0x180f44d58: mov rax, r11
    rax = v3263;

    // 0x180f44d61: mov rbx, r11
    rbx = v3263;

    // 0x180f44d89: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f44d94: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f44da0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f44dac: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f44db8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f44dc4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f44de2: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180f44df1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180f44e00: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f44e0f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180f44e50: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x180f44e61: mov r11, rax
    r11 = v3519;

    // 0x180f44e77: imul r9, rdi
    r9 = v3005;

    // 0x180f44e8f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x180f44e99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2929;

    // 0x180f44e9d: mov rdx, rsi
    rdx = v3599;

    // 0x180f44ec0: imul r8, rdi
    r8 = v3613;

    // 0x180f44ed4: mov rcx, rsi
    rcx = v3599;

    // 0x180f44eeb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f44ef2: imul rax, rcx
    rax = v3580;

    // 0x180f44efa: imul r9, rcx
    r9 = v3643;

    // 0x180f44f47: mov r10, rax
    r10 = v3791;

    // 0x180f44f53: mov r15, rdi
    r15 = v3703;

    // 0x180f44f73: mov r11, rax
    r11 = v3872;

    // 0x180f45013: mov r14, r9
    r14 = v4126;

    // 0x180f45016: xor r14, r11
    r14 = v4133;

    // 0x180f4501d: mov rax, r14
    rax = v4144;

    // 0x180f45028: mov r10, r14
    r10 = v4144;

    // 0x180f45041: mov r15, r9
    r15 = v4126;

    // 0x180f45044: xor r15, r14
    r15 = v4186;

    // 0x180f4504b: mov rax, r15
    rax = v4197;

    // 0x180f4505e: mov r12, r15
    r12 = v4197;

    // 0x180f4507e: mov r13, r9
    r13 = v4126;

    // 0x180f45081: xor r13, r14
    r13 = v4263;

    // 0x180f45088: mov rax, r13
    rax = v4274;

    // 0x180f4509d: mov r15, r13
    r15 = v4274;

    // 0x180f450b6: xor r9, r12
    r9 = v4323;

    // 0x180f450bd: mov rax, r9
    rax = v4332;

    // 0x180f450cc: mov r14, r9
    r14 = v4332;

    // 0x180f450f5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3703;

    // 0x180f4513a: or rax, r11
    rax = v4291;

    // 0x180f45147: mov r10, qword ptr [rbp - 0x10]
    r10 = v3519;

    // 0x180f45167: or rsi, rcx
    rsi = v4550;

    // 0x180f45178: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3672;

    // 0x180f4517c: imul rcx, rsi
    rcx = v4595;

    // 0x180f4518d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2818;

    // 0x180f45197: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2929;

    // 0x180f4519b: mov r8, rdx
    r8 = v4620;

    // 0x180f451be: imul r9, rsi
    r9 = v4634;

    // 0x180f451d2: mov rcx, rdx
    rcx = v4620;

    // 0x180f451e5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f451ec: imul rax, rcx
    rax = v4601;

    // 0x180f451fa: imul r8, rcx
    r8 = v4664;

    // 0x180f45206: mov r8, rax
    r8 = v4709;

    // 0x180f45231: mov r15, rax
    r15 = v4777;

    // 0x180f45252: mov rdx, rax
    rdx = v4819;

    // 0x180f4530e: mov r12, rdx
    r12 = v5092;

    // 0x180f45311: xor r12, r8
    r12 = v5099;

    // 0x180f45318: mov rax, r12
    rax = v5110;

    // 0x180f45325: mov r15, r12
    r15 = v5110;

    // 0x180f4533e: mov r13, rdx
    r13 = v5092;

    // 0x180f45341: xor r13, r12
    r13 = v5152;

    // 0x180f45348: mov rax, r13
    rax = v5163;

    // 0x180f45355: mov r8, r13
    r8 = v5163;

    // 0x180f45375: mov rbx, rdx
    rbx = v5092;

    // 0x180f45378: xor rbx, r13
    rbx = v5218;

    // 0x180f4537f: mov rax, rbx
    rax = v5229;

    // 0x180f45395: mov r8, rbx
    r8 = v5229;

    // 0x180f453c0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4715;

    // 0x180f453cf: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4709;

    // 0x180f453f4: or rax, r12
    rax = v5246;

    // 0x180f4540d: xor rdx, rbx
    rdx = v5405;

    // 0x180f45414: mov rax, rdx
    rax = v5414;

    // 0x180f4541d: mov r14, rdx
    r14 = v5414;

    // 0x180f4544b: mov r9, qword ptr [rbp - 0x10]
    r9 = v3519;

    // 0x180f45476: or rsi, rcx
    rsi = v4588;

    // 0x180f4547c: imul r10, rsi
    r10 = v4693;

    // 0x180f4548d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2818;

    // 0x180f45497: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2929;

    // 0x180f4549b: mov rdx, rdi
    rdx = v5581;

    // 0x180f454ae: imul r8, rsi
    r8 = v5595;

    // 0x180f454d2: mov rcx, rdi
    rcx = v5581;

    // 0x180f454e5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2846;

    // 0x180f454ec: imul rax, rdx
    rax = v5562;

    // 0x180f454fa: imul rsi, rdx
    rsi = v5625;

    // 0x180f45502: mov rsi, rax
    rsi = v5670;

    // 0x180f45520: mov rbx, rsi
    rbx = v5678;

    // 0x180f45535: mov r14, rcx
    r14 = v5739;

    // 0x180f45546: mov rsi, rax
    rsi = v5748;

    // 0x180f45573: mov r15, rax
    r15 = v5835;

    // 0x180f45581: mov r9, r8
    r9 = v5676;

    // 0x180f4560a: mov rsi, r11
    rsi = v6077;

    // 0x180f4560d: xor rsi, r14
    rsi = v6084;

    // 0x180f45614: mov rax, rsi
    rax = v6095;

    // 0x180f4561f: mov r8, rsi
    r8 = v6095;

    // 0x180f45635: mov r12, r11
    r12 = v6077;

    // 0x180f45638: xor r12, r15
    r12 = v6130;

    // 0x180f4563f: mov rax, r12
    rax = v6141;

    // 0x180f4564e: mov r14, r12
    r14 = v6141;

    // 0x180f4566e: mov r12, r11
    r12 = v6077;

    // 0x180f45671: xor r12, rsi
    r12 = v6203;

    // 0x180f45678: mov rax, r12
    rax = v6214;

    // 0x180f4568d: mov r8, r12
    r8 = v6214;

    // 0x180f456c4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5678;

    // 0x180f456ed: or r8, qword ptr [rbp - 0xa0]
    r8 = v3558;

    // 0x180f456f6: or rax, r15
    rax = v6231;

    // 0x180f4570f: xor r11, rsi
    r11 = v6406;

    // 0x180f45716: mov rax, r11
    rax = v6415;

    // 0x180f4571e: mov rbx, r11
    rbx = v6415;

    // 0x180f4574c: mov r11, qword ptr [rbp - 0x98]
    r11 = v4570;

    // 0x180f45753: or r11, qword ptr [rbp - 0x1b8]
    r11 = v6492;

    // 0x180f45764: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3519;

    // 0x180f45784: or r11, rsi
    r11 = v6508;

    // 0x180f45787: imul r13, r11
    r13 = v5654;

    // 0x180f45798: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2818;

    // 0x180f457a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v2929;

    // 0x180f457a6: mov rdx, r9
    rdx = v6585;

    // 0x180f457c9: imul rsi, r11
    rsi = v6599;

    // 0x180f457e4: mov rsi, r9
    rsi = v6585;

    // 0x180f457fb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2846;

    // 0x180f45802: imul rax, rdi
    rax = v6566;

    // 0x180f45810: imul rdx, rdi
    rdx = v6629;

    // 0x180f4582e: mov r8, rsi
    r8 = v6704;

    // 0x180f4584b: mov r13, rsi
    r13 = v6774;

    // 0x180f45858: mov rcx, rax
    rcx = v6710;

    // 0x180f458f8: mov rsi, rdx
    rsi = v7062;

    // 0x180f458fb: xor rsi, rdi
    rsi = v7069;

    // 0x180f45902: mov rax, rsi
    rax = v7080;

    // 0x180f4590f: mov r15, rsi
    r15 = v7080;

    // 0x180f45925: mov rbx, rdx
    rbx = v7062;

    // 0x180f45928: xor rbx, r8
    rbx = v7115;

    // 0x180f4592f: mov rax, rbx
    rax = v7126;

    // 0x180f4593f: mov rsi, rbx
    rsi = v7126;

    // 0x180f4595f: mov rbx, rdx
    rbx = v7062;

    // 0x180f45962: xor rbx, rdi
    rbx = v7188;

    // 0x180f45969: mov rax, rbx
    rax = v7199;

    // 0x180f4597f: mov rsi, rbx
    rsi = v7199;

    // 0x180f459ab: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6704;

    // 0x180f459b7: mov r9, qword ptr [rbp - 0x180]
    r9 = v6710;

    // 0x180f459da: or rax, r8
    rax = v7216;

    // 0x180f459f2: xor rdx, rsi
    rdx = v7368;

    // 0x180f459f9: mov rax, rdx
    rax = v7377;

    // 0x180f45a02: mov r8, rdx
    r8 = v7377;

    // 0x180f45a3b: or rax, r11
    rax = v6555;

    // 0x180f45a65: mov rcx, rax
    rcx = v7515;

    // 0x180f45a68: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6677;

    // 0x180f45a70: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7539;

    // 0x180f45aa2: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3753;

    // 0x180f45adc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5678;

    // 0x180f45af7: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5739;

    // 0x180f45c00: mov rdi, rdx
    rdi = v8107;

    // 0x180f45c03: mov r10, rdx
    r10 = v8107;

    // 0x180f45c06: xor rdi, rsi
    rdi = v8114;

    // 0x180f45c0d: mov rax, rdi
    rax = v8127;

    // 0x180f45c1a: mov rdx, rdi
    rdx = v8127;

    // 0x180f45c30: mov r9, r10
    r9 = v8118;

    // 0x180f45c33: xor r9, r8
    r9 = v8162;

    // 0x180f45c3a: mov rax, r9
    rax = v8173;

    // 0x180f45c4a: mov rdi, r9
    rdi = v8173;

    // 0x180f45c85: mov rsi, r10
    rsi = v8118;

    // 0x180f45c88: xor rsi, rdx
    rsi = v8256;

    // 0x180f45c8f: mov rax, rsi
    rax = v8278;

    // 0x180f45c98: mov r8, rsi
    r8 = v8278;

    // 0x180f45cca: mov r8, r10
    r8 = v8118;

    // 0x180f45ccd: xor r8, rsi
    r8 = v8348;

    // 0x180f45cd4: mov rax, r8
    rax = v8359;

    // 0x180f45cdd: mov r9, r8
    r9 = v8359;

    // 0x180f45d21: mov r10, qword ptr [rbp - 0xe0]
    r10 = v7515;

    // 0x180f45d35: mov r11, qword ptr [rbp - 0x158]
    r11 = v3491;

    // 0x180f45d3c: mov r9, r11
    r9 = v8476;

    // 0x180f45d3f: xor r9, r8
    r9 = v8474;

    // 0x180f45d46: mov rax, qword ptr [rbp - 0xa8]
    rax = v2818;

    // 0x180f45d51: mov rsi, r9
    rsi = v8487;

    // 0x180f45d59: imul r10, qword ptr [rbp - 0x20]
    r10 = v6677;

    // 0x180f45d5e: mov rdx, r9
    rdx = v8487;

    // 0x180f45d74: mov r14, r11
    r14 = v8476;

    // 0x180f45d77: xor r14, rbx
    r14 = v8541;

    // 0x180f45d7e: mov rsi, r14
    rsi = v8552;

    // 0x180f45d8a: mov r12, r14
    r12 = v8552;

    // 0x180f45da0: mov r15, r11
    r15 = v8476;

    // 0x180f45da3: xor r15, r13
    r15 = v8593;

    // 0x180f45daa: mov rsi, r15
    rsi = v8604;

    // 0x180f45db9: mov r8, r15
    r8 = v8604;

    // 0x180f45dc5: xor r12, r14
    r12 = v8552;

    // 0x180f45dcc: xor r8, r15
    r8 = v8604;

    // 0x180f45dd9: mov r15, r11
    r15 = v8476;

    // 0x180f45ddc: mov rbx, r11
    rbx = v8476;

    // 0x180f45ddf: xor rbx, r9
    rbx = v8666;

    // 0x180f45de6: mov rsi, rbx
    rsi = v8679;

    // 0x180f45df5: mov r11, rbx
    r11 = v8679;

    // 0x180f45e2f: mov r11, r15
    r11 = v8668;

    // 0x180f45e32: xor r11, r9
    r11 = v8759;

    // 0x180f45e39: mov rsi, r11
    rsi = v8770;

    // 0x180f45e44: mov rbx, r11
    rbx = v8770;

    // 0x180f45e50: xor rbx, r11
    rbx = v8770;

    // 0x180f45e71: mov r13, qword ptr [rbp - 0x88]
    r13 = v2846;

    // 0x180f45e78: imul r10, r13
    r10 = v8567;

    // 0x180f45ea2: mov r12, qword ptr [rbp - 0x250]
    r12 = v2805;

    // 0x180f45ea9: mov r11, r12
    r11 = v8900;

    // 0x180f45eac: xor r11, r9
    r11 = v8898;

    // 0x180f45eb3: mov rsi, r11
    rsi = v8911;

    // 0x180f45ebb: mov r8, r11
    r8 = v8911;

    // 0x180f45ed1: mov r15, r12
    r15 = v8900;

    // 0x180f45ed4: xor r15, r14
    r15 = v8944;

    // 0x180f45edb: mov rsi, r15
    rsi = v8955;

    // 0x180f45ee3: xor r8, r11
    r8 = v8911;

    // 0x180f45eea: mov r11, r15
    r11 = v8955;

    // 0x180f45f0a: mov r15, r12
    r15 = v8900;

    // 0x180f45f0d: xor r15, r14
    r15 = v9017;

    // 0x180f45f14: mov rsi, r15
    rsi = v9028;

    // 0x180f45f29: mov r11, r15
    r11 = v9028;

    // 0x180f45f35: xor r11, r15
    r11 = v9028;

    // 0x180f45f49: mov r15, r12
    r15 = v8900;

    // 0x180f45f4c: xor r15, r14
    r15 = v9088;

    // 0x180f45f53: mov rsi, r15
    rsi = v9099;

    // 0x180f45f68: mov r11, r15
    r11 = v9099;

    // 0x180f45f77: xor r11, r15
    r11 = v9099;

    // 0x180f45fa6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2818;

    // 0x180f45fb0: mov r10, rax
    r10 = v9210;

    // 0x180f45fc1: sub rsi, rdx
    rsi = v9230;

    // 0x180f45fce: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8118;

    // 0x180f45fd5: xor r9, r8
    r9 = v9240;

    // 0x180f45fdc: mov rax, r9
    rax = v9251;

    // 0x180f45fe7: imul rsi, r10
    rsi = v9232;

    // 0x180f45feb: add rsi, rdx
    rsi = v9268;

    // 0x180f45fee: mov rdx, r9
    rdx = v9251;

    // 0x180f4600b: mov rax, rdx
    rax = v9309;

    // 0x180f4601e: mov r8, rcx
    r8 = v9339;

    // 0x180f4602b: mov r15, qword ptr [rbp - 0x180]
    r15 = v6710;

    // 0x180f46032: mov rdi, r15
    rdi = v9351;

    // 0x180f46035: xor rdi, rdx
    rdi = v9349;

    // 0x180f4603c: mov rax, rdi
    rax = v9362;

    // 0x180f46047: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8447;

    // 0x180f46058: imul r8, rcx
    r8 = v9347;

    // 0x180f46073: mov r8, rdi
    r8 = v9362;

    // 0x180f4607c: shr r8, cl
    r8 = v9434;

    // 0x180f46089: mov r14, r15
    r14 = v9351;

    // 0x180f4608c: xor r14, r9
    r14 = v9450;

    // 0x180f46093: mov rax, r14
    rax = v9461;

    // 0x180f460a6: mov rdi, r14
    rdi = v9461;

    // 0x180f460b9: mov rax, qword ptr [rbp - 0x138]
    rax = v6537;

    // 0x180f460c6: mov rdx, r13
    rdx = v8855;

    // 0x180f460d2: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7497;

    // 0x180f460e8: or rcx, rax
    rcx = v9556;

    // 0x180f460f2: mov r11, rbx
    r11 = v9424;

    // 0x180f46121: mov r9, r15
    r9 = v9351;

    // 0x180f46124: xor r9, r8
    r9 = v9633;

    // 0x180f4612b: mov rax, r9
    rax = v9644;

    // 0x180f46137: mov r14, r9
    r14 = v9644;

    // 0x180f46178: mov r10, r15
    r10 = v9351;

    // 0x180f4617b: mov r14, r15
    r14 = v9351;

    // 0x180f4617e: xor r14, r9
    r14 = v9734;

    // 0x180f46185: mov rax, r14
    rax = v9747;

    // 0x180f4618e: mov r15, r14
    r15 = v9747;

    // 0x180f461c6: mov r14, r10
    r14 = v9736;

    // 0x180f461c9: xor r14, r9
    r14 = v9826;

    // 0x180f461d0: mov rax, r14
    rax = v9837;

    // 0x180f461d9: mov r10, r14
    r10 = v9837;

    // 0x180f461ee: mov r15, rax
    r15 = v9879;

    // 0x180f46206: mov rdi, r10
    rdi = v9910;

    // 0x180f46216: mov r9, qword ptr [rbp - 0x280]
    r9 = v2962;

    // 0x180f4621d: xor r9, r8
    r9 = v9938;

    // 0x180f46224: mov rax, r9
    rax = v9949;

    // 0x180f4622d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9399;

    // 0x180f46237: sub rdi, r11
    rdi = v9966;

    // 0x180f4623a: mov r10, r9
    r10 = v9949;

    // 0x180f46269: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5513;

    // 0x180f46276: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f46286: mov r8, qword ptr [rbp - 0x98]
    r8 = v4570;

    // 0x180f46297: mov r9, rcx
    r9 = v10052;

    // 0x180f4629a: mov rcx, rdi
    rcx = v10054;

    // 0x180f462a7: sub rbx, r11
    rbx = v9424;

    // 0x180f462aa: sub rbx, rax
    rbx = v10114;

    // 0x180f462b1: mov rcx, r10
    rcx = v10021;

    // 0x180f462ba: sub rcx, r11
    rcx = v10144;

    // 0x180f462bd: sub rcx, rax
    rcx = v10152;

    // 0x180f462c0: sub rcx, rbx
    rcx = v10160;

    // 0x180f462da: add rsi, r11
    rsi = v10194;

    // 0x180f462dd: add rsi, rax
    rsi = v10202;

    // 0x180f462e0: add rsi, rbx
    rsi = v10210;

    // 0x180f462f0: mov r8, rax
    r8 = v10228;

    // 0x180f462f3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3558;

    // 0x180f46312: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8118;

    // 0x180f46319: mov rsi, r9
    rsi = v10264;

    // 0x180f4631c: xor rsi, rdx
    rsi = v10262;

    // 0x180f46323: mov rax, rsi
    rax = v10275;

    // 0x180f4632c: add r8, rdi
    r8 = v10236;

    // 0x180f4633c: mov rdi, rsi
    rdi = v10275;

    // 0x180f4634d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7628;

    // 0x180f46358: mov r11, rcx
    r11 = v10347;

    // 0x180f4635e: mov r8, rdi
    r8 = v10356;

    // 0x180f4636b: mov rdi, r9
    rdi = v10264;

    // 0x180f4636e: xor rdi, rsi
    rdi = v10365;

    // 0x180f46375: mov rax, rdi
    rax = v10376;

    // 0x180f46389: mov rdx, rdi
    rdx = v10376;

    // 0x180f463a3: mov r12, qword ptr [rbp - 0x50]
    r12 = v4715;

    // 0x180f46410: sub r11, qword ptr [rbp - 0x168]
    r11 = t1;

    // 0x180f46417: imul r11, qword ptr [rbp - 0x20]
    r11 = v10602;

    // 0x180f464a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10560;

    // 0x180f464f2: mov rdx, rax
    rdx = v10918;

    // 0x180f46531: mov rax, qword ptr [rbp - 0x38]
    rax = v10801;

    // 0x180f465aa: mov r9, qword ptr [rbp - 0x50]
    r9 = v4715;

    // 0x180f465ba: mov rax, r9
    rax = v11203;

    // 0x180f46659: mov r15, qword ptr [rbp - 0x2a0]
    r15 = v10998;

    // 0x180f46663: mov rax, qword ptr [rbp - 0x298]
    rax = v10918;

    // 0x180f46715: mov rax, qword ptr [rbp - 0x190]
    rax = v3753;

    // 0x180f4671c: mov r8, qword ptr [rbp - 0x70]
    r8 = v11160;

    // 0x180f46741: mov rsi, r8
    rsi = v11737;

    // 0x180f4677c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3346;

    // 0x180f46783: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10610;

    // 0x180f4678a: lea rax, [rdi + rdx]
    rax = t2;

    // 0x180f4678e: imul rdx, rcx
    rdx = t3;

    // 0x180f46792: sub rsi, rax
    rsi = t4;

    // 0x180f46795: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9381;

    // 0x180f4679c: imul rsi, r13
    rsi = v11889;

    // 0x180f467a0: add rdi, rsi
    rdi = t5;

    // 0x180f467a3: mov rcx, rdi
    rcx = v11903;

    // 0x180f467a6: add rsi, rax
    rsi = t6;

    // 0x180f467a9: sub rdx, rdi
    rdx = t7;

    // 0x180f467ac: mov r14, qword ptr [rbp - 0x150]
    r14 = v9574;

    // 0x180f467b3: mov rax, r14
    rax = v11929;

    // 0x180f467b6: imul rax, rdx
    rax = v11921;

    // 0x180f467ba: add rcx, rax
    rcx = t8;

    // 0x180f467bd: sub rdx, rax
    rdx = t9;

    // 0x180f467c0: add rsi, rax
    rsi = t10;

    // 0x180f467c3: mov rax, rcx
    rax = v11937;

    // 0x180f467c6: neg rax
    rax = t11;

    // 0x180f467ce: sub rdx, rax
    rdx = v11945;

    // 0x180f467d1: add rsi, rax
    rsi = v11953;

    // 0x180f467d4: mov rax, qword ptr [rbp - 0x240]
    rax = v10096;

    // 0x180f467e6: imul rdx, rax
    rdx = v11975;

    // 0x180f467ea: add rsi, rdx
    rsi = t12;

    // 0x180f46809: mov rax, qword ptr [rbp - 0x180]
    rax = v6710;

    // 0x180f46812: mov r12, qword ptr [rbp - 0x160]
    r12 = v5676;

    // 0x180f46836: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6774;

    // 0x180f46846: sete sil
    rsi = t13;

    // 0x180f4689d: mov r9, rdx
    r9 = v12229;

    // 0x180f468a0: xor r9, r8
    r9 = v12243;

    // 0x180f468a7: mov rax, r9
    rax = v12254;

    // 0x180f468c9: mov rsi, r9
    rsi = v12254;

    // 0x180f468e8: mov r10, rdx
    r10 = v12229;

    // 0x180f468eb: xor r10, r9
    r10 = v12328;

    // 0x180f468f2: mov rax, r10
    rax = v12339;

    // 0x180f468ff: mov r8, r10
    r8 = v12339;

    // 0x180f4693b: mov r9, rdx
    r9 = v12229;

    // 0x180f4693e: xor r9, rdi
    r9 = v12424;

    // 0x180f46945: mov rax, r9
    rax = v12435;

    // 0x180f4694e: mov r10, r9
    r10 = v12435;

    // 0x180f46983: xor rdx, rdi
    rdx = v12502;

    // 0x180f4698a: mov rax, rdx
    rax = v12511;

    // 0x180f46993: mov r9, rdx
    r9 = v12511;

    // 0x180f469bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6704;

    // 0x180f469c4: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v7547;

    // 0x180f469ce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8857;

    // 0x180f46a00: mov r9, r12
    r9 = v12055;

    // 0x180f46a06: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v3359;

    // 0x180f46a0d: sub rdx, rdi
    rdx = t14;

    // 0x180f46a10: mov r12, qword ptr [rbp - 0x20]
    r12 = v9210;

    // 0x180f46a14: imul rdx, r12
    rdx = v12661;

    // 0x180f46a26: imul r11, rdi
    r11 = t15;

    // 0x180f46a2a: add rdi, rdx
    rdi = t16;

    // 0x180f46a31: sub rsi, rdi
    rsi = t17;

    // 0x180f46a34: mov rax, r13
    rax = v11897;

    // 0x180f46a37: or rax, r14
    rax = v12703;

    // 0x180f46a3a: imul rsi, rax
    rsi = v12695;

    // 0x180f46a3e: mov r8, rax
    r8 = v12705;

    // 0x180f46a45: sub r9, rdi
    r9 = t17;

    // 0x180f46a48: add rdi, rsi
    rdi = t18;

    // 0x180f46a4b: sub r9, rsi
    r9 = t19;

    // 0x180f46a4e: add rsi, rdx
    rsi = t20;

    // 0x180f46a51: mov rax, r11
    rax = v12679;

    // 0x180f46a54: sub rax, rsi
    rax = t21;

    // 0x180f46a57: mov r11, qword ptr [rbp - 0x10]
    r11 = v9879;

    // 0x180f46a5f: add rdi, r9
    rdi = v12737;

    // 0x180f46a62: sub rax, r9
    rax = v12763;

    // 0x180f46a65: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11993;

    // 0x180f46a69: imul rax, rcx
    rax = v12785;

    // 0x180f46a6d: add rax, rdi
    rax = t22;

    // 0x180f46a77: mov r15, qword ptr [rbp - 0x2f0]
    r15 = v3385;

    // 0x180f46a7e: mov rdx, r15
    rdx = v12818;

    // 0x180f46a81: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3491;

    // 0x180f46a88: sub rdx, rsi
    rdx = v12820;

    // 0x180f46a8b: mov r10, qword ptr [rbp - 0x108]
    r10 = v9186;

    // 0x180f46a96: add rdx, rsi
    rdx = v12822;

    // 0x180f46a99: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3703;

    // 0x180f46aa0: mov rsi, rdi
    rsi = v12846;

    // 0x180f46aa3: sub rsi, rdx
    rsi = v12848;

    // 0x180f46aa6: mov rax, rsi
    rax = v12850;

    // 0x180f46abb: sub rdi, rdx
    rdi = v12866;

    // 0x180f46abe: sub rdi, rax
    rdi = v12870;

    // 0x180f46ac1: mov r9, r8
    r9 = v12716;

    // 0x180f46ac8: sub rsi, rax
    rsi = v12850;

    // 0x180f46acb: sub rsi, r9
    rsi = v12892;

    // 0x180f46ad2: sub rdi, r9
    rdi = v12878;

    // 0x180f46ad5: sub rdi, rsi
    rdi = v12912;

    // 0x180f46ad8: mov r14, r15
    r14 = v12818;

    // 0x180f46adb: imul r14, rbx
    r14 = t23;

    // 0x180f46adf: sub r14, rdx
    r14 = v12930;

    // 0x180f46ae2: sub r14, rax
    r14 = v12934;

    // 0x180f46ae5: add rax, rdx
    rax = v12838;

    // 0x180f46ae8: sub r14, rsi
    r14 = v12942;

    // 0x180f46aeb: sub r14, r9
    r14 = v12958;

    // 0x180f46aee: add rax, r9
    rax = v12888;

    // 0x180f46af1: add rax, rsi
    rax = v12908;

    // 0x180f46af4: mov r11, qword ptr [rbp - 0x130]
    r11 = v10054;

    // 0x180f46aff: sub r14, rdi
    r14 = v12966;

    // 0x180f46b02: add rax, rdi
    rax = v12992;

    // 0x180f46b05: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10074;

    // 0x180f46b1a: imul r14, rdx
    r14 = v12996;

    // 0x180f46b1e: add rax, r14
    rax = v13032;

    // 0x180f46b32: mov r14, qword ptr [rbp - 0x118]
    r14 = v6704;

    // 0x180f46b3d: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3398;

    // 0x180f46b44: mov rdx, r9
    rdx = v13063;

    // 0x180f46b47: imul r9, rsi
    r9 = t24;

    // 0x180f46b4b: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3463;

    // 0x180f46b52: sub rdx, rsi
    rdx = t25;

    // 0x180f46b55: mov rdi, r10
    rdi = v12832;

    // 0x180f46b5c: add rsi, rdi
    rsi = v13071;

    // 0x180f46b5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v8118;

    // 0x180f46b66: sub rax, rsi
    rax = t26;

    // 0x180f46b69: mov r10, r12
    r10 = v12669;

    // 0x180f46b6c: imul rax, r12
    rax = v13097;

    // 0x180f46b70: sub r14, rsi
    r14 = t26;

    // 0x180f46b73: sub r9, rsi
    r9 = t27;

    // 0x180f46b76: add rsi, rax
    rsi = t28;

    // 0x180f46b79: sub r14, rax
    r14 = t29;

    // 0x180f46b7c: sub r9, rax
    r9 = t30;

    // 0x180f46b7f: add rax, rdi
    rax = v13107;

    // 0x180f46b82: sub rdx, rax
    rdx = t31;

    // 0x180f46b85: mov rdi, r14
    rdi = v13135;

    // 0x180f46b88: imul rdi, r13
    rdi = v13167;

    // 0x180f46b8c: mov r8, r13
    r8 = v11897;

    // 0x180f46b8f: add rsi, rdi
    rsi = t32;

    // 0x180f46b92: mov r14, rdi
    r14 = v13169;

    // 0x180f46b95: mov rdi, r9
    rdi = v13143;

    // 0x180f46b98: sub rdi, r14
    rdi = t33;

    // 0x180f46b9b: sub rdx, r14
    rdx = t34;

    // 0x180f46b9e: mov rax, qword ptr [rbp - 0x150]
    rax = v9574;

    // 0x180f46ba5: imul rax, rdi
    rax = v13187;

    // 0x180f46ba9: add rsi, rax
    rsi = t35;

    // 0x180f46bac: sub rdx, rax
    rdx = t36;

    // 0x180f46baf: sub rdi, rax
    rdi = t37;

    // 0x180f46bb2: mov r12, qword ptr [rbp - 0x10]
    r12 = v9879;

    // 0x180f46bba: add rsi, rdx
    rsi = v13209;

    // 0x180f46bbd: sub rdi, rdx
    rdi = v13225;

    // 0x180f46bc0: imul rdi, rcx
    rdi = v13247;

    // 0x180f46bc4: add rdi, rsi
    rdi = t38;

    // 0x180f46bce: mov r13, qword ptr [rbp - 0x170]
    r13 = v4709;

    // 0x180f46bd5: mov rsi, r13
    rsi = v13278;

    // 0x180f46bd8: mov r15, qword ptr [rbp - 0x300]
    r15 = v3411;

    // 0x180f46bdf: sub rsi, r15
    rsi = v13280;

    // 0x180f46be2: mov r9, rsi
    r9 = v13284;

    // 0x180f46be9: mov rbx, r10
    rbx = v13105;

    // 0x180f46bfe: sub rdi, r15
    rdi = v13304;

    // 0x180f46c01: sub rdi, r9
    rdi = v13308;

    // 0x180f46c04: mov rax, qword ptr [rbp - 0x40]
    rax = v12705;

    // 0x180f46c10: add r9, rax
    r9 = v13326;

    // 0x180f46c13: sub rsi, r9
    rsi = v13284;

    // 0x180f46c1a: sub rdi, rax
    rdi = v13316;

    // 0x180f46c1d: sub rdi, rsi
    rdi = v13352;

    // 0x180f46c24: sub rdx, r9
    rdx = v13368;

    // 0x180f46c27: add rax, r10
    rax = v13330;

    // 0x180f46c2a: sub rdx, rsi
    rdx = v13372;

    // 0x180f46c2d: add rax, rsi
    rax = v13348;

    // 0x180f46c34: sub rdx, rdi
    rdx = v13388;

    // 0x180f46c37: add rax, rdi
    rax = v13404;

    // 0x180f46c42: add rax, rdx
    rax = v13424;

    // 0x180f46c4c: mov rdx, qword ptr [rbp - 0x278]
    rdx = v3437;

    // 0x180f46c53: mov rsi, qword ptr [rbp - 0x308]
    rsi = v3424;

    // 0x180f46c5a: sub rdx, rsi
    rdx = t39;

    // 0x180f46c60: or rcx, qword ptr [rbp - 0x138]
    rcx = v13459;

    // 0x180f46c67: or rcx, r12
    rcx = v13466;

    // 0x180f46c74: imul rcx, rdx
    rcx = v13451;

    // 0x180f46c78: add rcx, rsi
    rcx = t40;

    // 0x180f46c97: mov rax, qword ptr [rbp - 0x178]
    rax = v5678;

    // 0x180f46cc2: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5739;

    // 0x180f46e0d: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3753;

    // 0x180f46e14: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4777;

    // 0x180f46e3a: mov r15, rsi
    r15 = v14137;

    // 0x180f46eb4: mov rax, qword ptr [rbp - 0x50]
    rax = v4715;

    // 0x180f46ed0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4819;

    // 0x180f46f36: mov r10, rdx
    r10 = v14557;

    // 0x180f46f39: xor r10, r12
    r10 = v14571;

    // 0x180f46f40: mov r8, r10
    r8 = v14582;

    // 0x180f46f61: mov rdi, r10
    rdi = v14582;

    // 0x180f46f81: mov r14, rdx
    r14 = v14557;

    // 0x180f46f84: xor r14, r10
    r14 = v14656;

    // 0x180f46f8b: mov r8, r14
    r8 = v14667;

    // 0x180f46f98: mov rsi, r14
    rsi = v14667;

    // 0x180f46fa2: shr rsi, cl
    rsi = v14688;

    // 0x180f46fe2: mov r10, rdx
    r10 = v14557;

    // 0x180f46fe5: xor r10, rsi
    r10 = v14761;

    // 0x180f46fec: mov r8, r10
    r8 = v14772;

    // 0x180f46ff5: mov rbx, r10
    rbx = v14772;

    // 0x180f47026: xor rdx, rsi
    rdx = v14835;

    // 0x180f4702d: mov r8, rdx
    r8 = v14844;

    // 0x180f47036: mov r10, rdx
    r10 = v14844;

    // 0x180f471fc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v14986;

    // 0x180f4720b: mov rdx, rax
    rdx = v15500;

    // 0x180f4722f: mov r11, qword ptr [rbp - 0x198]
    r11 = v2673;

    // 0x180f47236: mov rsi, qword ptr [rbp - 0x248]
    rsi = v10290;

    // 0x180f47240: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12015;

    // 0x180f4724b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12799;

    // 0x180f47256: mov rsi, qword ptr [rbp - 0x168]
    rsi = v13036;

    // 0x180f47261: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v13259;

    // 0x180f4726f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13428;

    // 0x180f4727d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v13498;

    // 0x180f472fe: mov rax, rcx
    rax = v15805;

    // 0x180f47301: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3437;

    // 0x180f47308: sub rax, rdi
    rax = t41;

    // 0x180f4730b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9210;

    // 0x180f4730f: imul rax, rsi
    rax = v15827;

    // 0x180f4731d: lea rdx, [rdi + rax]
    rdx = t42;

    // 0x180f47321: imul rdi, rcx
    rdi = t43;

    // 0x180f47328: mov r8, qword ptr [rbp - 0x178]
    r8 = v5678;

    // 0x180f47333: sub rcx, rdx
    rcx = t44;

    // 0x180f47336: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12705;

    // 0x180f4733a: imul rcx, rbx
    rcx = v15862;

    // 0x180f4733e: add rax, rcx
    rax = t45;

    // 0x180f47341: sub rdi, rax
    rdi = t46;

    // 0x180f47344: sub r8, rdx
    r8 = t44;

    // 0x180f47347: sub r8, rcx
    r8 = t47;

    // 0x180f4734a: add rcx, rdx
    rcx = t48;

    // 0x180f4734d: mov r10, qword ptr [rbp - 0x10]
    r10 = v9879;

    // 0x180f47355: mov rax, rdi
    rax = v15884;

    // 0x180f47358: sub rax, r8
    rax = v15922;

    // 0x180f4735b: add rcx, r8
    rcx = v15908;

    // 0x180f4735e: imul rax, qword ptr [rbp - 0x38]
    rax = v15924;

    // 0x180f47363: add rcx, rax
    rcx = t49;

    // 0x180f4737b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4715;

    // 0x180f47383: mov r8, qword ptr [rbp - 0x318]
    r8 = v3450;

    // 0x180f4738a: sub rdx, r8
    rdx = t50;

    // 0x180f4738d: mov rdi, rdx
    rdi = v15975;

    // 0x180f47390: imul rdi, rsi
    rdi = v15983;

    // 0x180f47394: sub rcx, r8
    rcx = t50;

    // 0x180f47397: sub rcx, rdi
    rcx = t51;

    // 0x180f473b6: add r14, r9
    r14 = v16011;

    // 0x180f473b9: imul r14, rsi
    r14 = v16013;

    // 0x180f473d1: imul rsi, rbx
    rsi = v16046;

    // 0x180f473d9: imul rbx, rcx
    rbx = v15997;

    // 0x180f473dd: lea r14, [rdi + r8]
    r14 = t52;

    // 0x180f473e1: add rdi, rbx
    rdi = t53;

    // 0x180f473e4: sub rdx, rdi
    rdx = t54;

    // 0x180f473eb: sub rcx, rbx
    rcx = t55;

    // 0x180f473ee: sub rcx, rdx
    rcx = v16095;

    // 0x180f473f1: imul rcx, qword ptr [rbp - 0x130]
    rcx = v16103;

    // 0x180f473f9: imul rax, r8
    rax = t56;

    // 0x180f473fd: sub rax, rdi
    rax = t57;

    // 0x180f47400: sub rax, rdx
    rax = v16119;

    // 0x180f47403: sub rax, rcx
    rax = t58;

    // 0x180f47406: imul rax, qword ptr [rbp - 0x98]
    rax = v16135;

    // 0x180f4740e: add rbx, r14
    rbx = t59;

    // 0x180f47411: add rbx, rdx
    rbx = v16147;

    // 0x180f47414: add rbx, rcx
    rbx = t60;

    // 0x180f47417: add rbx, rax
    rbx = t61;

    // 0x180f47421: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v10431;

    // 0x180f4744a: mov rcx, qword ptr [rbp - 0x250]
    rcx = v2805;

    // 0x180f47451: sub rax, rcx
    rax = v16210;

    // 0x180f47472: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9381;

    // 0x180f4747d: add rdx, rcx
    rdx = v16214;

    // 0x180f47480: sub rax, rdx
    rax = v16236;

    // 0x180f47490: mov rax, qword ptr [rbp - 0x240]
    rax = v10096;

    // 0x180f4749e: or rax, r10
    rax = v16277;

    // 0x180f474a1: mov rsi, rax
    rsi = v16284;

    // 0x180f474ae: mov r8, qword ptr [rbp - 0x280]
    r8 = v2962;

    // 0x180f474b5: mov r15, r8
    r15 = v16295;

    // 0x180f474b8: xor r15, r14
    r15 = v16293;

    // 0x180f474bf: mov rax, r15
    rax = v16306;

    // 0x180f474c2: mov dil, byte ptr [rbp - 1]
    rdi = t62;

    // 0x180f474c6: mov ecx, edi
    rcx = t63;

    // 0x180f474cb: mov r10, qword ptr [rbp - 0x188]
    r10 = v9556;

    // 0x180f474d9: mov r12, r15
    r12 = v16306;

    // 0x180f474ef: mov rcx, r8
    rcx = v16295;

    // 0x180f474f2: xor rcx, r13
    rcx = v16355;

    // 0x180f474f9: mov rax, rcx
    rax = v16366;

    // 0x180f474fc: mov r8, rcx
    r8 = v16366;

    // 0x180f474ff: mov ecx, edi
    rcx = t64;

    // 0x180f4750b: mov r14, r8
    r14 = v16372;

    // 0x180f4753c: sub rax, rdx
    rax = v16442;

    // 0x180f4753f: sub rax, rbx
    rax = v16446;

    // 0x180f47557: add rbx, rdx
    rbx = v16249;

    // 0x180f4755a: add rbx, rcx
    rbx = v16472;

    // 0x180f4755d: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2673;

    // 0x180f4756b: or r11, r10
    r11 = v16243;

    // 0x180f4757c: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6710;

    // 0x180f47587: mov r8, qword ptr [rbp - 0x328]
    r8 = v3476;

    // 0x180f4758e: sub rdx, r8
    rdx = v16516;

    // 0x180f47591: mov rdi, rdx
    rdi = v16524;

    // 0x180f47594: mov r10, qword ptr [rbp - 0x20]
    r10 = v9210;

    // 0x180f4759c: sub rcx, r8
    rcx = v16518;

    // 0x180f4759f: sub rcx, rdi
    rcx = v16540;

    // 0x180f475ae: mov r8, r11
    r8 = v16556;

    // 0x180f475b1: add rdi, r11
    rdi = v16556;

    // 0x180f475b4: sub rax, rdi
    rax = v16560;

    // 0x180f475b7: sub rdx, rdi
    rdx = v16524;

    // 0x180f475ba: add r8, rcx
    r8 = v16564;

    // 0x180f475bd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9529;

    // 0x180f475c8: sub rdx, rcx
    rdx = v16584;

    // 0x180f475cb: sub rax, rcx
    rax = v16576;

    // 0x180f475ce: add r8, rcx
    r8 = v16602;

    // 0x180f475d6: sub rax, rdx
    rax = v16614;

    // 0x180f475d9: add r8, rdx
    r8 = v16630;

    // 0x180f475e1: add r8, rax
    r8 = v16650;

    // 0x180f475f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2846;

    // 0x180f47612: mov r11, qword ptr [rbp - 0x288]
    r11 = v3333;

    // 0x180f47658: mov rax, qword ptr [rbp - 0x80]
    rax = v15805;

    // 0x180f476d2: mov r10, qword ptr [rbp - 0x320]
    r10 = v4557;

    // 0x180f47773: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2673;

    // 0x180f477ad: mov r11, qword ptr [rbp - 0x20]
    r11 = v9210;

    // 0x180f4780d: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x180f47848: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16054;

    // 0x180f47861: sub r9, rcx
    r9 = v17430;

    // 0x180f47876: add rax, qword ptr [rbp - 0x290]
    rax = v3372;

    // 0x180f47884: add rax, rcx
    rax = v17490;

    // 0x180f47887: add rax, r9
    rax = v17498;

    // 0x180f478a5: pop rbp
    rbp = v2057;

    // 0x180eb3e1a: mov rbp, rsp
    rbp = v17545;

    // 0x180eb3e1d: sub rsp, 0x230
    rsp = 0x7fff001fec00;

    // 0x180eb3e24: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180eb3e2c: mov r8, qword ptr [r12 + 0x170]
    r8 = v16484;

    // 0x180eb3ea3: add rdi, rcx
    rdi = v17696;

    // 0x180eb3ef2: add rdx, rcx
    rdx = v17762;

    // 0x180eb3ef9: mov r11, rcx
    r11 = v17762;

    // 0x180eb3f0b: mov rcx, qword ptr [r12 + 0x190]
    rcx = v16654;

    // 0x180eb3f3a: mov r8, rsi
    r8 = v17839;

    // 0x180eb3f3d: xor r8, rdx
    r8 = v17860;

    // 0x180eb3f44: mov rax, r8
    rax = v17871;

    // 0x180eb3f4d: mov r15, r8
    r15 = v17871;

    // 0x180eb3f66: mov r9, rsi
    r9 = v17839;

    // 0x180eb3f69: xor r9, r8
    r9 = v17911;

    // 0x180eb3f70: mov rax, r9
    rax = v17922;

    // 0x180eb3f7d: mov rdx, r9
    rdx = v17922;

    // 0x180eb3f9d: mov r9, rsi
    r9 = v17839;

    // 0x180eb3fa7: xor r9, r8
    r9 = v17977;

    // 0x180eb3fae: mov rax, r9
    rax = v17999;

    // 0x180eb3fc8: mov rdx, r9
    rdx = v17999;

    // 0x180eb4001: xor rsi, r8
    rsi = v18099;

    // 0x180eb4008: mov rax, rsi
    rax = v18108;

    // 0x180eb4011: mov r10, rsi
    r10 = v18108;

    // 0x180eb4045: add r11, qword ptr [r12 + 0x180]
    r11 = v17801;

    // 0x180eb4070: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17655;

    // 0x180eb4074: mov rax, rdx
    rax = v18238;

    // 0x180eb408f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17567;

    // 0x180eb4096: add r9, rcx
    r9 = v18277;

    // 0x180eb40a6: mov rcx, rdx
    rcx = v18238;

    // 0x180eb40ca: mov r11, qword ptr [rbp - 0x68]
    r11 = v17569;

    // 0x180eb40ce: mov r14, r11
    r14 = v18336;

    // 0x180eb40d1: xor r14, r10
    r14 = v18334;

    // 0x180eb40d8: mov rsi, rbx
    rsi = v17582;

    // 0x180eb40e5: mov rdx, r14
    rdx = v18347;

    // 0x180eb40ed: add r8, rax
    r8 = v18326;

    // 0x180eb40f0: mov r15, r14
    r15 = v18347;

    // 0x180eb4106: mov r13, r12
    r13 = v17372;

    // 0x180eb4109: mov r12, r11
    r12 = v18336;

    // 0x180eb410c: xor r12, rax
    r12 = v18416;

    // 0x180eb4113: mov rdx, r12
    rdx = v18429;

    // 0x180eb411b: xor r15, r14
    r15 = v18347;

    // 0x180eb4122: mov r10, r12
    r10 = v18429;

    // 0x180eb4135: mov rcx, r10
    rcx = v18480;

    // 0x180eb414e: add rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x180eb41b0: mov r12, r11
    r12 = v18336;

    // 0x180eb41b3: xor r12, r15
    r12 = v18615;

    // 0x180eb41ba: mov rdx, r12
    rdx = v18626;

    // 0x180eb41d4: mov rax, qword ptr [r13]
    rax = v15544;

    // 0x180eb41df: mov rax, qword ptr [r13 + 8]
    rax = v15557;

    // 0x180eb41ea: mov rax, qword ptr [r13 + 0x38]
    rax = v15570;

    // 0x180eb41f5: mov rax, qword ptr [r13 + 0x78]
    rax = v15583;

    // 0x180eb4200: mov rax, qword ptr [r13 + 0x80]
    rax = v15596;

    // 0x180eb420e: mov rax, qword ptr [r13 + 0x88]
    rax = v15609;

    // 0x180eb421c: mov rax, qword ptr [r13 + 0xb8]
    rax = v15944;

    // 0x180eb422a: mov rax, qword ptr [r13 + 0xc8]
    rax = v16171;

    // 0x180eb4238: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180eb4254: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180eb426c: mov rax, qword ptr [rbp - 0x138]
    rax = v17725;

    // 0x180eb4273: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17704;

    // 0x180eb427a: mov rdi, r12
    rdi = v18626;

    // 0x180eb4286: xor rdi, r12
    rdi = v18626;

    // 0x180eb428d: mov r13, qword ptr [rbp - 0x50]
    r13 = v18480;

    // 0x180eb42d8: xor r11, rdi
    r11 = v18914;

    // 0x180eb42df: mov rdx, r11
    rdx = v18923;

    // 0x180eb42f5: mov r8, r11
    r8 = v18923;

    // 0x180eb4301: xor r8, r11
    r8 = v18923;

    // 0x180eb4339: mov r12, qword ptr [rbp - 0x48]
    r12 = v18533;

    // 0x180eb4345: mov rbx, rdx
    rbx = v19033;

    // 0x180eb4354: mov r15, qword ptr [rbp - 0x60]
    r15 = v17582;

    // 0x180eb438b: mov rdx, rdi
    rdx = v19118;

    // 0x180eb4395: mov r11, qword ptr [rbp - 0x18]
    r11 = v17655;

    // 0x180eb439c: sub r14, rcx
    r14 = v19135;

    // 0x180eb439f: mov r9, qword ptr [rbp - 0x70]
    r9 = v17567;

    // 0x180eb43a6: add r10, rcx
    r10 = v19153;

    // 0x180eb43a9: or rdx, rax
    rdx = v19120;

    // 0x180eb43ac: imul r14, rdx
    r14 = v19143;

    // 0x180eb43e7: sub rdi, r8
    rdi = v19234;

    // 0x180eb43ed: add rcx, r8
    rcx = v19250;

    // 0x180eb43f0: imul rdi, rdx
    rdi = v19242;

    // 0x180eb444b: sub rcx, r8
    rcx = v19346;

    // 0x180eb444e: mov rax, r9
    rax = v19151;

    // 0x180eb4454: add rdi, r8
    rdi = v19364;

    // 0x180eb4457: imul rcx, rdx
    rcx = v19354;

    // 0x180eb44ab: sub rdi, r9
    rdi = v19449;

    // 0x180eb44ae: imul rdi, rdx
    rdi = v19457;

    // 0x180eb44b5: add r13, r9
    r13 = v19469;

    // 0x180eb44c8: mov rdi, r12
    rdi = v19040;

    // 0x180eb44db: mov rdi, rax
    rdi = v19362;

    // 0x180eb44de: mov r8, rax
    r8 = v19362;

    // 0x180eb44ee: mov r14, qword ptr [rbp - 0x128]
    r14 = v18788;

    // 0x180eb44f5: mov rdx, r14
    rdx = v19544;

    // 0x180eb44f8: sub rdx, rax
    rdx = t65;

    // 0x180eb44fb: mov r11, qword ptr [rbp - 0x20]
    r11 = v17640;

    // 0x180eb4503: sub rdi, rdx
    rdi = v19536;

    // 0x180eb4517: mov r9, rbx
    r9 = v19048;

    // 0x180eb451e: add rax, r10
    rax = v19572;

    // 0x180eb4525: add rax, rdx
    rax = v19558;

    // 0x180eb4528: lea rdx, [rax + rbp]
    rdx = v17557;

    // 0x180eb453d: mov rbx, qword ptr [rbp - 0x98]
    rbx = v19069;

    // 0x180eb4556: mov r10, qword ptr [rbp - 0x40]
    r10 = v17805;

    // 0x180eb455e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v17782;

    // 0x180eb4588: add rdi, rdx
    rdi = v19695;

    // 0x180eb458f: adc r10, rax
    r10 = v19714;

    // 0x180eb45a3: mov rsi, r14
    rsi = v19544;

    // 0x180eb45a6: mov rax, r8
    rax = v19524;

    // 0x180eb45a9: sub rsi, r8
    rsi = t66;

    // 0x180eb45ac: add rsi, rdx
    rsi = t67;

    // 0x180eb45bc: sub rsi, rdx
    rsi = t68;

    // 0x180eb45c9: add r8, rsi
    r8 = t69;

    // 0x180eb45ed: add r8, rdx
    r8 = v19802;

    // 0x180eb4604: add rdx, r10
    rdx = v19876;

    // 0x180eb4607: mov r12, qword ptr [rbp - 0xa0]
    r12 = v19099;

    // 0x180eb4612: mov r9, qword ptr [rbp - 0x18]
    r9 = v17655;

    // 0x180eb4616: mov rsi, r9
    rsi = v19902;

    // 0x180eb461c: sub rsi, rdx
    rsi = v19906;

    // 0x180eb462f: add r8, rdx
    r8 = v19932;

    // 0x180eb4636: add r8, rdi
    r8 = v19940;

    // 0x180eb4671: sub rcx, rdi
    rcx = v20011;

    // 0x180eb4681: add rdi, rdx
    rdi = v19973;

    // 0x180eb4695: add rcx, rsi
    rcx = v20055;

    // 0x180eb46ac: mov rcx, r9
    rcx = v19902;

    // 0x180eb46c6: mov rbx, rax
    rbx = v19782;

    // 0x180eb46c9: add rsi, rdx
    rsi = v20111;

    // 0x180eb46e0: mov rdx, rax
    rdx = v20142;

    // 0x180eb46f4: mov r14, rax
    r14 = v20162;

    // 0x180eb46f7: xor r14, r10
    r14 = v20164;

    // 0x180eb4709: mov rsi, r14
    rsi = v20175;

    // 0x180eb470f: shr rsi, cl
    rsi = v20196;

    // 0x180eb4712: mov r12, qword ptr [rbp - 0x48]
    r12 = v18533;

    // 0x180eb4719: mov r11, r14
    r11 = v20175;

    // 0x180eb4732: xor r11, r14
    r11 = v20175;

    // 0x180eb473f: mov r12, rax
    r12 = v20162;

    // 0x180eb4742: xor r12, r14
    r12 = v20252;

    // 0x180eb4749: mov rsi, r12
    rsi = v20263;

    // 0x180eb474f: shr rsi, cl
    rsi = v20267;

    // 0x180eb4756: mov r10, r12
    r10 = v20263;

    // 0x180eb4762: xor r10, r12
    r10 = v20263;

    // 0x180eb4776: mov r12, rax
    r12 = v20162;

    // 0x180eb4779: mov r14, rax
    r14 = v20162;

    // 0x180eb4783: xor r12, rdi
    r12 = v20318;

    // 0x180eb478a: mov rsi, r12
    rsi = v20342;

    // 0x180eb4794: shr rsi, cl
    rsi = v20346;

    // 0x180eb47a4: mov r10, r12
    r10 = v20342;

    // 0x180eb47b0: xor r10, r12
    r10 = v20342;

    // 0x180eb47e9: mov r10, r14
    r10 = v20322;

    // 0x180eb47ec: xor r10, rax
    r10 = v20451;

    // 0x180eb47f3: mov rsi, r10
    rsi = v20462;

    // 0x180eb47f9: shr rsi, cl
    rsi = v20466;

    // 0x180eb4806: mov r14, qword ptr [rbp - 0x120]
    r14 = v19289;

    // 0x180eb4811: mov r8, r10
    r8 = v20462;

    // 0x180eb4834: movsd xmm0, qword ptr [rbp - 0x40]
    zmm0 = 0xffffffffffffffff;

    // 0x180eb484f: mov rdi, rcx
    rdi = v20553;

    // 0x180eb4878: add r8, rdx
    r8 = v20608;

    // 0x180eb488c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17655;

    // 0x180eb48ad: mov r9, qword ptr [rbp - 0x48]
    r9 = v18533;

    // 0x180eb48b1: mov rsi, r9
    rsi = v20673;

    // 0x180eb48c9: add rdx, rax
    rdx = v20637;

    // 0x180eb48e1: add r10, r14
    r10 = v20717;

    // 0x180eb48f1: mov rsi, r9
    rsi = v20673;

    // 0x180eb490b: add rax, rcx
    rax = v20770;

    // 0x180eb4916: sub rax, r10
    rax = v20778;

    // 0x180eb4930: mov r12, qword ptr [rbp - 0x140]
    r12 = v17839;

    // 0x180eb4937: xor r12, r11
    r12 = v20808;

    // 0x180eb493e: mov rsi, r12
    rsi = v20819;

    // 0x180eb494a: add rdx, r10
    rdx = v20834;

    // 0x180eb494d: mov rax, r12
    rax = v20819;

    // 0x180eb4959: mov r9, qword ptr [rbp - 0x98]
    r9 = v19069;

    // 0x180eb4964: add rdx, r14
    rdx = v20842;

    // 0x180eb4978: mov r8, qword ptr [rbp - 0x68]
    r8 = v17569;

    // 0x180eb497c: mov r13, r8
    r13 = v20895;

    // 0x180eb497f: xor r13, rcx
    r13 = v20893;

    // 0x180eb498f: mov rsi, r13
    rsi = v20906;

    // 0x180eb499b: mov r14, r13
    r14 = v20906;

    // 0x180eb49b1: mov r12, r8
    r12 = v20895;

    // 0x180eb49b4: xor r12, r11
    r12 = v20963;

    // 0x180eb49bb: mov rdi, r12
    rdi = v20974;

    // 0x180eb49d0: mov rsi, r12
    rsi = v20974;

    // 0x180eb49dc: xor r14, r13
    r14 = v20906;

    // 0x180eb49ed: xor rsi, r12
    rsi = v20974;

    // 0x180eb49f4: mov rax, qword ptr [rbp - 0x30]
    rax = v20616;

    // 0x180eb4a29: sub rcx, r10
    rcx = v21099;

    // 0x180eb4a5a: mov rsi, r8
    rsi = v20895;

    // 0x180eb4a5d: xor rsi, rdi
    rsi = v21160;

    // 0x180eb4a64: mov r11, rsi
    r11 = v21171;

    // 0x180eb4a71: movlhps xmm1, xmm0
    zmm1 = 0xffffffffffffffffa02dcb38b917d326;

    // 0x180eb4a74: mov r13, rsi
    r13 = v21171;

    // 0x180eb4a81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19619;

    // 0x180eb4a88: mov r9, qword ptr [rbp - 0xe0]
    r9 = v19648;

    // 0x180eb4ac9: mov r12, r8
    r12 = v20895;

    // 0x180eb4acc: mov r11, r8
    r11 = v20895;

    // 0x180eb4acf: xor r11, r9
    r11 = v21287;

    // 0x180eb4ad6: mov rsi, r11
    rsi = v21300;

    // 0x180eb4ae8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v19952;

    // 0x180eb4aef: mov r13, qword ptr [rbp - 0xc0]
    r13 = v20059;

    // 0x180eb4afa: mov r15, r11
    r15 = v21300;

    // 0x180eb4b10: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v20121;

    // 0x180eb4b29: mov rsi, qword ptr [rbp - 0x30]
    rsi = v21043;

    // 0x180eb4b37: mov r8, qword ptr [rbp - 0x20]
    r8 = v17640;

    // 0x180eb4b6b: mov r9, rcx
    r9 = v21446;

    // 0x180eb4b7c: mov r8, r12
    r8 = v21289;

    // 0x180eb4b7f: xor r8, rdi
    r8 = v21452;

    // 0x180eb4b86: mov rsi, r8
    rsi = v21463;

    // 0x180eb4b91: mov r13, r9
    r13 = v21478;

    // 0x180eb4b98: mov rdx, r8
    rdx = v21463;

    // 0x180eb4ba4: xor rdx, r8
    rdx = v21463;

    // 0x180eb4bae: mov rdi, rdx
    rdi = v21527;

    // 0x180eb4bb8: mov rax, qword ptr [rbp - 0x10]
    rax = v21109;

    // 0x180eb4bbc: add rax, r10
    rax = v21075;

    // 0x180eb4bcd: mov r9, r15
    r9 = v21431;

    // 0x180eb4bd0: xor r9, rdx
    r9 = v21568;

    // 0x180eb4bd7: mov rsi, r9
    rsi = v21579;

    // 0x180eb4be2: mov r10, rdi
    r10 = v21534;

    // 0x180eb4be5: sub r10, rax
    r10 = v21596;

    // 0x180eb4be8: mov r8, r9
    r8 = v21579;

    // 0x180eb4c0e: mov r10, r15
    r10 = v21431;

    // 0x180eb4c11: xor r10, r9
    r10 = v21641;

    // 0x180eb4c18: mov rsi, r10
    rsi = v21652;

    // 0x180eb4c24: mov rdx, r10
    rdx = v21652;

    // 0x180eb4c44: mov r11, r15
    r11 = v21431;

    // 0x180eb4c47: xor r11, r10
    r11 = v21707;

    // 0x180eb4c4e: mov rsi, r11
    rsi = v21718;

    // 0x180eb4c63: mov r8, r11
    r8 = v21718;

    // 0x180eb4c6f: xor r8, r11
    r8 = v21718;

    // 0x180eb4c83: mov r11, r15
    r11 = v21431;

    // 0x180eb4c86: xor r11, r10
    r11 = v21778;

    // 0x180eb4c8d: mov rsi, r11
    rsi = v21789;

    // 0x180eb4ca5: mov r14, rax
    r14 = v21813;

    // 0x180eb4caf: mov r8, r11
    r8 = v21789;

    // 0x180eb4cbb: xor r8, r11
    r8 = v21789;

    // 0x180eb4cf3: mov r8, r12
    r8 = v21289;

    // 0x180eb4cf6: xor r8, rdx
    r8 = v21918;

    // 0x180eb4cfd: mov rsi, r8
    rsi = v21929;

    // 0x180eb4d05: add rdi, qword ptr [rbp - 0x10]
    rdi = v21549;

    // 0x180eb4d09: mov r10, r8
    r10 = v21929;

    // 0x180eb4d15: xor r10, r8
    r10 = v21929;

    // 0x180eb4d31: sub rdx, rdi
    rdx = v21999;

    // 0x180eb4d34: mov r12, qword ptr [rbp - 0xa0]
    r12 = v19099;

    // 0x180eb4d46: mov r9, r10
    r9 = v21981;

    // 0x180eb4d49: sub r9, rdi
    r9 = v22033;

    // 0x180eb4d4c: sub r9, rdx
    r9 = v22035;

    // 0x180eb4d59: mov rax, r15
    rax = v21431;

    // 0x180eb4d5c: mov r11, r15
    r11 = v21431;

    // 0x180eb4d5f: xor r11, r10
    r11 = v22051;

    // 0x180eb4d66: mov rsi, r11
    rsi = v22064;

    // 0x180eb4d70: shr rsi, cl
    rsi = v22068;

    // 0x180eb4d80: mov r9, r11
    r9 = v22064;

    // 0x180eb4d96: mov r14, rax
    r14 = v22053;

    // 0x180eb4d99: xor r14, rbx
    r14 = v22109;

    // 0x180eb4da0: mov rsi, r14
    rsi = v22120;

    // 0x180eb4da6: shr rsi, cl
    rsi = v22124;

    // 0x180eb4db0: mov r11, r14
    r11 = v22120;

    // 0x180eb4dbc: xor r11, r14
    r11 = v22120;

    // 0x180eb4dd0: mov r14, rax
    r14 = v22053;

    // 0x180eb4dd3: mov r13, rax
    r13 = v22053;

    // 0x180eb4ddd: xor r14, rbx
    r14 = v22182;

    // 0x180eb4de4: mov rsi, r14
    rsi = v22206;

    // 0x180eb4ded: shr rsi, cl
    rsi = v22210;

    // 0x180eb4dfd: mov r15, r14
    r15 = v22206;

    // 0x180eb4e09: xor r15, r14
    r15 = v22206;

    // 0x180eb4e1d: mov r14, r13
    r14 = v22186;

    // 0x180eb4e20: xor r14, rbx
    r14 = v22268;

    // 0x180eb4e27: mov rsi, r14
    rsi = v22279;

    // 0x180eb4e2c: shr rsi, cl
    rsi = v22283;

    // 0x180eb4e3c: mov r15, r14
    r15 = v22279;

    // 0x180eb4e4b: xor r15, r14
    r15 = v22279;

    // 0x180eb4e62: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19048;

    // 0x180eb4e71: mov r14, qword ptr [rbp - 0x98]
    r14 = v19069;

    // 0x180eb4e7b: mov r15, qword ptr [rbp - 0x60]
    r15 = v17582;

    // 0x180eb4e86: add r10, rdi
    r10 = v21944;

    // 0x180eb4e93: sub r9, r10
    r9 = v22402;

    // 0x180eb4ebd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v20162;

    // 0x180eb4ec4: xor rbx, r11
    rbx = v22454;

    // 0x180eb4ecb: mov rsi, rbx
    rsi = v22465;

    // 0x180eb4ed0: shr rsi, cl
    rsi = v22469;

    // 0x180eb4ed3: mov r12, rbx
    r12 = v22465;

    // 0x180eb4ef4: mov rcx, r12
    rcx = v22509;

    // 0x180eb4ef7: sub rcx, rdi
    rcx = v22527;

    // 0x180eb4efa: sub rcx, rdx
    rcx = v22529;

    // 0x180eb4efd: sub rcx, r8
    rcx = v22537;

    // 0x180eb4f00: sub rcx, r9
    rcx = v22545;

    // 0x180eb4f10: add r10, qword ptr [rbp - 0x130]
    r10 = v18658;

    // 0x180eb4f17: add r10, r9
    r10 = v22571;

    // 0x180eb4f27: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20553;

    // 0x180eb4f35: mov r10, rcx
    r10 = v22606;

    // 0x180eb4f38: add rsi, rdx
    rsi = v22589;

    // 0x180eb4f50: mov r12, qword ptr [rbp - 0x88]
    r12 = v18671;

    // 0x180eb4f57: imul rdi, r12
    rdi = t70;

    // 0x180eb4f5b: mov r8, qword ptr [rbp - 0x58]
    r8 = v21081;

    // 0x180eb4f5f: mov r11, r8
    r11 = v22648;

    // 0x180eb4f70: mov rcx, r11
    rcx = v22652;

    // 0x180eb4f77: add rcx, rdi
    rcx = v22644;

    // 0x180eb4f99: add r13, rsi
    r13 = 0x8c46b3a47c89d1b2;

    // 0x180eb4fa6: imul rsi, r12
    rsi = t71;

    // 0x180eb4faa: add rsi, r11
    rsi = v22705;

    // 0x180eb4fad: mov r9, qword ptr [rbp - 0x18]
    r9 = v21478;

    // 0x180eb4fb5: add rcx, rsi
    rcx = v22664;

    // 0x180eb4fbc: imul rdi, r12
    rdi = t72;

    // 0x180eb4fc0: add rdi, r13
    rdi = t73;

    // 0x180eb4fc3: add rdi, r11
    rdi = v22737;

    // 0x180eb4fc6: sub rdi, rsi
    rdi = v22745;

    // 0x180eb4fc9: sub r11, rsi
    r11 = v22672;

    // 0x180eb4fcc: imul rdx, r12
    rdx = t74;

    // 0x180eb4fd0: add r11, rdx
    r11 = v22769;

    // 0x180eb4fd3: mov r14, qword ptr [rbp - 0x38]
    r14 = v22011;

    // 0x180eb4fdb: add rcx, rdi
    rcx = v22723;

    // 0x180eb4fde: sub r11, rdi
    r11 = v22773;

    // 0x180eb4fe1: mov rax, r10
    rax = v22617;

    // 0x180eb4fe4: mov r15, qword ptr [rbp - 0x28]
    r15 = v22357;

    // 0x180eb4fe8: or rax, r15
    rax = v22805;

    // 0x180eb4ff2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v22412;

    // 0x180eb4ff6: or rax, rbx
    rax = v22825;

    // 0x180eb5001: add r11, rcx
    r11 = v22787;

    // 0x180eb500b: movabs rsi, 0x1f5e714eaf268174
    rsi = 0x1f5e714eaf268174;

    // 0x180eb5019: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18684;

    // 0x180eb5020: imul rdi, rdx
    rdi = t75;

    // 0x180eb5024: mov rcx, r9
    rcx = v22717;

    // 0x180eb5027: or rcx, r8
    rcx = v22648;

    // 0x180eb502e: mov r11, r8
    r11 = v22648;

    // 0x180eb5035: mov r9, rdx
    r9 = v22872;

    // 0x180eb5038: movabs r8, 0xe0a18eb150d97e8c
    r8 = 0xe0a18eb150d97e8c;

    // 0x180eb5042: mov rdx, rcx
    rdx = v22900;

    // 0x180eb5049: add rdx, rdi
    rdx = v22874;

    // 0x180eb504c: imul rcx, rsi
    rcx = 0x0;

    // 0x180eb5054: imul rdi, r9
    rdi = t76;

    // 0x1803ec1e3: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec1e8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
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
    *(uint8_t*)0x7fff001fee7f = t84;
    *(uint8_t*)0x7fff001fee7e = t85;
    *(uint8_t*)0x7fff001fee7d = t86;
    *(uint8_t*)0x7fff001fee7c = t87;
    *(uint8_t*)0x7fff001fee7b = t88;
    *(uint8_t*)0x7fff001fee7a = t89;
    *(uint8_t*)0x7fff001fee79 = t90;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t91;
    *(uint8_t*)0x7fff001fee26 = t92;
    *(uint8_t*)0x7fff001fee25 = t93;
    *(uint8_t*)0x7fff001fee24 = t94;
    *(uint8_t*)0x7fff001fee23 = t95;
    *(uint8_t*)0x7fff001fee22 = t96;
    *(uint8_t*)0x7fff001fee21 = t97;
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
    *(uint8_t*)0x7fff001feebf = t98;
    *(uint8_t*)0x7fff001feebe = t99;
    *(uint8_t*)0x7fff001feebd = t100;
    *(uint8_t*)0x7fff001feebc = t101;
    *(uint8_t*)0x7fff001feebb = t102;
    *(uint8_t*)0x7fff001feeba = t103;
    *(uint8_t*)0x7fff001feeb9 = t104;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t105;
    *(uint8_t*)0x7fff001feec6 = t106;
    *(uint8_t*)0x7fff001feec5 = t107;
    *(uint8_t*)0x7fff001feec4 = t108;
    *(uint8_t*)0x7fff001feec3 = t109;
    *(uint8_t*)0x7fff001feec2 = t110;
    *(uint8_t*)0x7fff001feec1 = t111;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t112;
    *(uint8_t*)0x7fff001feee6 = t113;
    *(uint8_t*)0x7fff001feee5 = t114;
    *(uint8_t*)0x7fff001feee4 = t115;
    *(uint8_t*)0x7fff001feee3 = t116;
    *(uint8_t*)0x7fff001feee2 = t117;
    *(uint8_t*)0x7fff001feee1 = t118;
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
    *(uint8_t*)0x7fff001feeff = t119;
    *(uint8_t*)0x7fff001feefe = t120;
    *(uint8_t*)0x7fff001feefd = t121;
    *(uint8_t*)0x7fff001feefc = t122;
    *(uint8_t*)0x7fff001feefb = t123;
    *(uint8_t*)0x7fff001feefa = t124;
    *(uint8_t*)0x7fff001feef9 = t125;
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
    *(uint8_t*)0x7fff001fef0f = t126;
    *(uint8_t*)0x7fff001fef0e = t127;
    *(uint8_t*)0x7fff001fef0d = t128;
    *(uint8_t*)0x7fff001fef0c = t129;
    *(uint8_t*)0x7fff001fef0b = t130;
    *(uint8_t*)0x7fff001fef0a = t131;
    *(uint8_t*)0x7fff001fef09 = t132;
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
    *(uint8_t*)0x7fff001fef37 = t133;
    *(uint8_t*)0x7fff001fef36 = t134;
    *(uint8_t*)0x7fff001fef35 = t135;
    *(uint8_t*)0x7fff001fef34 = t136;
    *(uint8_t*)0x7fff001fef33 = t137;
    *(uint8_t*)0x7fff001fef32 = t138;
    *(uint8_t*)0x7fff001fef31 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef7f = t147;
    *(uint8_t*)0x7fff001fef7e = t148;
    *(uint8_t*)0x7fff001fef7d = t149;
    *(uint8_t*)0x7fff001fef7c = t150;
    *(uint8_t*)0x7fff001fef7b = t151;
    *(uint8_t*)0x7fff001fef7a = t152;
    *(uint8_t*)0x7fff001fef79 = t153;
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
    *(uint8_t*)0x7fff001fefbf = t154;
    *(uint8_t*)0x7fff001fefbe = t155;
    *(uint8_t*)0x7fff001fefbd = t156;
    *(uint8_t*)0x7fff001fefbc = t157;
    *(uint8_t*)0x7fff001fefbb = t158;
    *(uint8_t*)0x7fff001fefba = t159;
    *(uint8_t*)0x7fff001fefb9 = t160;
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

    // 0x1803ec1f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181508955: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181508966: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f44ba8: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f44bbb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x180f44bc7: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v2805;

    // 0x180f44bf0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x59a5c0920960658c;

    // 0x180f44bf7: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x180f44c2c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x180f44c40: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x180f44cd6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44cde: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x180f44cee: mov qword ptr [rbp - 0x280], r13
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v2962;

    // 0x180f44d25: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3104;

    // 0x180f44d35: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44d86: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44d8d: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x15;
    *(uint8_t*)0x7fff001febae = 0xb0;
    *(uint8_t*)0x7fff001febad = 0xf1;
    *(uint8_t*)0x7fff001febac = 0xc4;
    *(uint8_t*)0x7fff001febab = 0xb0;
    *(uint8_t*)0x7fff001febaa = 0xcd;
    *(uint8_t*)0x7fff001feba9 = 0x2d;
    *(uint64_t*)0x7fff001feba8 = v3333;

    // 0x180f44d99: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t161;
    *(uint8_t*)0x7fff001fecce = t162;
    *(uint8_t*)0x7fff001feccd = t163;
    *(uint8_t*)0x7fff001feccc = t164;
    *(uint8_t*)0x7fff001feccb = t165;
    *(uint8_t*)0x7fff001fecca = t166;
    *(uint8_t*)0x7fff001fecc9 = t167;
    *(uint64_t*)0x7fff001fecc8 = v3346;

    // 0x180f44da5: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t168;
    *(uint8_t*)0x7fff001feb4e = t169;
    *(uint8_t*)0x7fff001feb4d = t170;
    *(uint8_t*)0x7fff001feb4c = t171;
    *(uint8_t*)0x7fff001feb4b = t172;
    *(uint8_t*)0x7fff001feb4a = t173;
    *(uint8_t*)0x7fff001feb49 = t174;
    *(uint64_t*)0x7fff001feb48 = v3359;

    // 0x180f44db1: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint8_t*)0x7fff001feba3 = 0x7f;
    *(uint8_t*)0x7fff001feba2 = 0xff;
    *(uint8_t*)0x7fff001feba1 = 0xb6;
    *(uint64_t*)0x7fff001feba0 = v3372;

    // 0x180f44dbd: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t175;
    *(uint8_t*)0x7fff001feb46 = t176;
    *(uint8_t*)0x7fff001feb45 = t177;
    *(uint8_t*)0x7fff001feb44 = t178;
    *(uint8_t*)0x7fff001feb43 = t179;
    *(uint8_t*)0x7fff001feb42 = t180;
    *(uint8_t*)0x7fff001feb41 = t181;
    *(uint64_t*)0x7fff001feb40 = v3385;

    // 0x180f44dcc: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t182;
    *(uint8_t*)0x7fff001fec86 = t183;
    *(uint8_t*)0x7fff001fec85 = t184;
    *(uint8_t*)0x7fff001fec84 = t185;
    *(uint8_t*)0x7fff001fec83 = t186;
    *(uint8_t*)0x7fff001fec82 = t187;
    *(uint8_t*)0x7fff001fec81 = t188;
    *(uint64_t*)0x7fff001fec80 = v3398;

    // 0x180f44ddb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3411;

    // 0x180f44dea: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t189;
    *(uint8_t*)0x7fff001feb2e = t190;
    *(uint8_t*)0x7fff001feb2d = t191;
    *(uint8_t*)0x7fff001feb2c = t192;
    *(uint8_t*)0x7fff001feb2b = t193;
    *(uint8_t*)0x7fff001feb2a = t194;
    *(uint8_t*)0x7fff001feb29 = t195;
    *(uint64_t*)0x7fff001feb28 = v3424;

    // 0x180f44df9: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t196;
    *(uint8_t*)0x7fff001febbe = t197;
    *(uint8_t*)0x7fff001febbd = t198;
    *(uint8_t*)0x7fff001febbc = t199;
    *(uint8_t*)0x7fff001febbb = t200;
    *(uint8_t*)0x7fff001febba = t201;
    *(uint8_t*)0x7fff001febb9 = t202;
    *(uint64_t*)0x7fff001febb8 = v3437;

    // 0x180f44e08: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t203;
    *(uint8_t*)0x7fff001feb1e = t204;
    *(uint8_t*)0x7fff001feb1d = t205;
    *(uint8_t*)0x7fff001feb1c = t206;
    *(uint8_t*)0x7fff001feb1b = t207;
    *(uint8_t*)0x7fff001feb1a = t208;
    *(uint8_t*)0x7fff001feb19 = t209;
    *(uint64_t*)0x7fff001feb18 = v3450;

    // 0x180f44e17: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t210;
    *(uint8_t*)0x7fff001feb3e = t211;
    *(uint8_t*)0x7fff001feb3d = t212;
    *(uint8_t*)0x7fff001feb3c = t213;
    *(uint8_t*)0x7fff001feb3b = t214;
    *(uint8_t*)0x7fff001feb3a = t215;
    *(uint8_t*)0x7fff001feb39 = t216;
    *(uint64_t*)0x7fff001feb38 = v3463;

    // 0x180f44e26: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3476;

    // 0x180f44e3b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3491;

    // 0x180f44e4a: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint32_t*)0x7fff001febfc = 0x1;

    // 0x180f44e64: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3519;

    // 0x180f44e7b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3558;

    // 0x180f44ee7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3672;

    // 0x180f44f10: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180f44f23: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3753;

    // 0x180f44f4a: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3791;

    // 0x180f44f56: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3703;

    // 0x180f44f64: mov dword ptr [rbp - 0x214], ecx
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x180f44f94: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fa3: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fad: mov qword ptr [rbp - 0x310], r11
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3884;

    // 0x180f44fc0: mov dword ptr [rbp - 0x210], r14d
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180f44fc7: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fda: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45057: mov qword ptr [rbp - 0x198], r12
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x180f450ff: mov dword ptr [rbp - 0x204], ecx
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x180f45108: mov dword ptr [rbp - 0x200], edi
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180f45129: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45132: mov dword ptr [rbp - 0x22c], esi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint32_t*)0x7fff001fec04 = 0x1;

    // 0x180f45141: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x1;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x180f45160: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v4557;

    // 0x180f4516a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4570;

    // 0x180f45202: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4715;

    // 0x180f45209: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4709;

    // 0x180f45234: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4777;

    // 0x180f45247: mov dword ptr [rbp - 0x1f4], edx
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x180f45255: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4819;

    // 0x180f45265: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180f45279: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45283: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452ae: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452b6: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452c7: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452df: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v5023;

    // 0x180f453db: mov dword ptr [rbp - 0x1f0], ebx
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180f453fd: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x180f4543f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45445: mov dword ptr [rbp - 0x224], ecx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x180f45464: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5513;

    // 0x180f4546f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v5531;

    // 0x180f45511: mov dword ptr [rbp - 0x1dc], ecx
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180f45523: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5678;

    // 0x180f45538: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v5739;

    // 0x180f45549: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5748;

    // 0x180f45563: mov dword ptr [rbp - 0x1d8], r9d
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180f4557b: mov dword ptr [rbp - 0x1ec], eax
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x180f45584: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v5676;

    // 0x180f4558f: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455a1: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v5847;

    // 0x180f455ac: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455b2: mov dword ptr [rbp - 0x1d4], esi
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x180f455bf: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455d1: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f456be: mov dword ptr [rbp - 0x1d0], edi
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x180f456ce: mov dword ptr [rbp - 0x1e0], esi
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180f456e6: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6361;

    // 0x180f456ff: mov dword ptr [rbp - 0x220], ecx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x1;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x180f45740: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45746: mov dword ptr [rbp - 0x21c], ecx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint32_t*)0x7fff001fec14 = 0x1;

    // 0x180f4577d: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6537;

    // 0x180f457e0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6646;

    // 0x180f457f7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6677;

    // 0x180f45831: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6704;

    // 0x180f4584e: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6774;

    // 0x180f4585b: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6710;

    // 0x180f45883: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458a4: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458ac: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458bb: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458cc: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v6995;

    // 0x180f459c4: mov dword ptr [rbp - 0x1cc], esi
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x180f459e2: mov dword ptr [rbp - 0x20c], ecx
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x180f45a24: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45a2b: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7445;

    // 0x180f45a35: mov dword ptr [rbp - 0x208], ecx
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x180f45a4c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7476;

    // 0x180f45a54: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v7497;

    // 0x180f45a5e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7515;

    // 0x180f45a78: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0xff;
    *(uint8_t*)0x7fff001feb8e = 0xff;
    *(uint8_t*)0x7fff001feb8d = 0xff;
    *(uint8_t*)0x7fff001feb8c = 0xff;
    *(uint8_t*)0x7fff001feb8b = 0xff;
    *(uint8_t*)0x7fff001feb8a = 0xff;
    *(uint8_t*)0x7fff001feb89 = 0xfe;
    *(uint64_t*)0x7fff001feb88 = v7547;

    // 0x180f45a85: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180f45a94: cmp word ptr [rbp - 0x70], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45ab5: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7628;

    // 0x180f45aef: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45b6c: cmp word ptr [rbp - 0x48], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45b77: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45ba8: cmp word ptr [rbp - 0x64], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45bb0: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45be5: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45beb: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45c6c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45c7e: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v8118;

    // 0x180f45cba: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45ceb: mov dword ptr [rbp - 0x1fc], ebx
    *(uint32_t*)0x7fff001fec34 = 0x1;

    // 0x180f45d05: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45d1a: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v8447;

    // 0x180f45e5a: mov qword ptr [rbp - 0x2e0], r12
    *(uint8_t*)0x7fff001feb57 = 0x32;
    *(uint8_t*)0x7fff001feb56 = 0xc9;
    *(uint8_t*)0x7fff001feb55 = 0xcb;
    *(uint8_t*)0x7fff001feb54 = 0x5f;
    *(uint8_t*)0x7fff001feb53 = 0xa2;
    *(uint8_t*)0x7fff001feb52 = 0x1c;
    *(uint8_t*)0x7fff001feb51 = 0x27;
    *(uint64_t*)0x7fff001feb50 = v8821;

    // 0x180f45e7c: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v8857;

    // 0x180f45f9b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9186;

    // 0x180f45fb3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9210;

    // 0x180f46004: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0xf4;
    *(uint8_t*)0x7fff001feb5e = 0xde;
    *(uint8_t*)0x7fff001feb5d = 0x25;
    *(uint8_t*)0x7fff001feb5c = 0x39;
    *(uint8_t*)0x7fff001feb5b = 0xa5;
    *(uint8_t*)0x7fff001feb5a = 0x52;
    *(uint8_t*)0x7fff001feb59 = 0xee;
    *(uint64_t*)0x7fff001feb58 = v9309;

    // 0x180f46051: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9381;

    // 0x180f4605c: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v9399;

    // 0x180f460cb: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v9529;

    // 0x180f460e1: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v9556;

    // 0x180f460eb: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9574;

    // 0x180f46108: cmp r8, rax
    *(bytes<0>*)<sym> = 0x52d04f6bb6c7d268;

    // 0x180f46111: mov dword ptr [rbp - 0x1e8], ecx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180f4615f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb0e5867b2cb3c370;

    // 0x180f46168: mov dword ptr [rbp - 0x1e4], ecx
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x180f461b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x81b89c2cec6ce1a9;

    // 0x180f461f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9879;

    // 0x180f461ff: mov qword ptr [rbp - 0x2d0], r10
    *(uint8_t*)0x7fff001feb67 = 0x93;
    *(uint8_t*)0x7fff001feb66 = 0x6e;
    *(uint8_t*)0x7fff001feb65 = 0x23;
    *(uint8_t*)0x7fff001feb64 = 0xc0;
    *(uint8_t*)0x7fff001feb63 = 0x49;
    *(uint8_t*)0x7fff001feb62 = 0xb5;
    *(uint8_t*)0x7fff001feb61 = 0xd3;
    *(uint64_t*)0x7fff001feb60 = v9910;

    // 0x180f4625e: mov qword ptr [rbp - 0x2c8], r10
    *(uint8_t*)0x7fff001feb6f = 0x2d;
    *(uint8_t*)0x7fff001feb6e = 0x99;
    *(uint8_t*)0x7fff001feb6d = 0xe8;
    *(uint8_t*)0x7fff001feb6c = 0xd4;
    *(uint8_t*)0x7fff001feb6b = 0x5;
    *(uint8_t*)0x7fff001feb6a = 0x57;
    *(uint8_t*)0x7fff001feb69 = 0xe7;
    *(uint64_t*)0x7fff001feb68 = v10021;

    // 0x180f4627f: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v10054;

    // 0x180f46290: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v10074;

    // 0x180f462a0: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10096;

    // 0x180f462fd: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10240;

    // 0x180f4632f: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0xb3;
    *(uint8_t*)0x7fff001febee = 0x54;
    *(uint8_t*)0x7fff001febed = 0x9d;
    *(uint8_t*)0x7fff001febec = 0x21;
    *(uint8_t*)0x7fff001febeb = 0x1e;
    *(uint8_t*)0x7fff001febea = 0x49;
    *(uint8_t*)0x7fff001febe9 = 0xbd;
    *(uint64_t*)0x7fff001febe8 = v10290;

    // 0x180f46382: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0xe;
    *(uint8_t*)0x7fff001feb7e = 0xd;
    *(uint8_t*)0x7fff001feb7d = 0x7e;
    *(uint8_t*)0x7fff001feb7c = 0x6;
    *(uint8_t*)0x7fff001feb7b = 0xe7;
    *(uint8_t*)0x7fff001feb7a = 0xa9;
    *(uint8_t*)0x7fff001feb79 = 0x4c;
    *(uint64_t*)0x7fff001feb78 = v10391;

    // 0x180f4639c: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x1e;
    *(uint8_t*)0x7fff001feb76 = 0xb5;
    *(uint8_t*)0x7fff001feb75 = 0xda;
    *(uint8_t*)0x7fff001feb74 = 0xb6;
    *(uint8_t*)0x7fff001feb73 = 0x88;
    *(uint8_t*)0x7fff001feb72 = 0x84;
    *(uint8_t*)0x7fff001feb71 = 0x90;
    *(uint64_t*)0x7fff001feb70 = v10431;

    // 0x180f463fc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10560;

    // 0x180f4641c: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t217;
    *(uint8_t*)0x7fff001fed36 = t218;
    *(uint8_t*)0x7fff001fed35 = t219;
    *(uint8_t*)0x7fff001fed34 = t220;
    *(uint8_t*)0x7fff001fed33 = t221;
    *(uint8_t*)0x7fff001fed32 = t222;
    *(uint8_t*)0x7fff001fed31 = t223;
    *(uint64_t*)0x7fff001fed30 = v10610;

    // 0x180f46453: mov dword ptr [rbp - 0x1c0], eax
    *(uint32_t*)0x7fff001fec70 = 0x3f;

    // 0x180f46470: mov dword ptr [rbp - 0x1c4], esi
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x180f464ac: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10801;

    // 0x180f464f5: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10918;

    // 0x180f464fe: cmp word ptr [rbp - 0xb4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46509: mov dword ptr [rbp - 0xb4], ecx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180f46511: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4651b: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x180f4652a: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10998;

    // 0x180f46538: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11019;

    // 0x180f46567: mov dword ptr [rbp - 0x1bc], r15d
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x180f46578: cmp word ptr [rbp - 0x70], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46580: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11160;

    // 0x180f465a4: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180f465dc: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180f46605: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180f46612: mov dword ptr [rbp - 0xbc], r15d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180f46619: shr dword ptr [rbp - 0x24], 6
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180f46621: shr dword ptr [rbp - 0x144], 6
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180f46628: shr dword ptr [rbp - 0x5c], 6
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180f46637: cmp word ptr [rbp - 0x54], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4663e: mov dword ptr [rbp - 0x54], eax
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180f46652: mov dword ptr [rbp - 0xac], r15d
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180f46675: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180f4667a: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4669e: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466ee: cmp ax, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466f6: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466fe: cmp word ptr [rbp - 0x1bc], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4673a: cmp word ptr [rbp - 0x64], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46746: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f467e2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11993;

    // 0x180f467ed: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t224;
    *(uint8_t*)0x7fff001fed36 = t225;
    *(uint8_t*)0x7fff001fed35 = t226;
    *(uint8_t*)0x7fff001fed34 = t227;
    *(uint8_t*)0x7fff001fed33 = t228;
    *(uint8_t*)0x7fff001fed32 = t229;
    *(uint8_t*)0x7fff001fed31 = t230;
    *(uint64_t*)0x7fff001fed30 = v12015;

    // 0x180f4682c: cmp word ptr [rbp - 0x1d8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46840: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46850: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v12113;

    // 0x180f46869: cmp word ptr [rbp - 0x1d4], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46926: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4696e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f469b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f469cb: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x180f469d8: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180f469df: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180f469f6: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x180f46a41: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12705;

    // 0x180f46a70: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t231;
    *(uint8_t*)0x7fff001feda6 = t232;
    *(uint8_t*)0x7fff001feda5 = t233;
    *(uint8_t*)0x7fff001feda4 = t234;
    *(uint8_t*)0x7fff001feda3 = t235;
    *(uint8_t*)0x7fff001feda2 = t236;
    *(uint8_t*)0x7fff001feda1 = t237;
    *(uint64_t*)0x7fff001feda0 = v12799;

    // 0x180f46b13: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v13014;

    // 0x180f46b21: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t238;
    *(uint8_t*)0x7fff001fecce = t239;
    *(uint8_t*)0x7fff001feccd = t240;
    *(uint8_t*)0x7fff001feccc = t241;
    *(uint8_t*)0x7fff001feccb = t242;
    *(uint8_t*)0x7fff001fecca = t243;
    *(uint8_t*)0x7fff001fecc9 = t244;
    *(uint64_t*)0x7fff001fecc8 = v13036;

    // 0x180f46bc7: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t245;
    *(uint8_t*)0x7fff001fec86 = t246;
    *(uint8_t*)0x7fff001fec85 = t247;
    *(uint8_t*)0x7fff001fec84 = t248;
    *(uint8_t*)0x7fff001fec83 = t249;
    *(uint8_t*)0x7fff001fec82 = t250;
    *(uint8_t*)0x7fff001fec81 = t251;
    *(uint64_t*)0x7fff001fec80 = v13259;

    // 0x180f46c45: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13428;

    // 0x180f46c7b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t252;
    *(uint8_t*)0x7fff001fed3e = t253;
    *(uint8_t*)0x7fff001fed3d = t254;
    *(uint8_t*)0x7fff001fed3c = t255;
    *(uint8_t*)0x7fff001fed3b = t256;
    *(uint8_t*)0x7fff001fed3a = t257;
    *(uint8_t*)0x7fff001fed39 = t258;
    *(uint64_t*)0x7fff001fed38 = v13498;

    // 0x180f46c91: mov dword ptr [rbp - 0x64], eax
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180f46cce: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46ce0: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46cf8: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d03: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d13: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d5d: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180f46d84: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180f46d98: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d9f: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180f46da7: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46db4: mov dword ptr [rbp - 0x158], ebx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180f46dd5: mov dword ptr [rbp - 0xc4], r8d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180f46ddf: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180f46df0: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180f46dfa: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180f46e1f: cmp word ptr [rbp - 0x1f8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e2b: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e40: cmp word ptr [rbp - 0x1f4], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e53: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e60: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e9d: mov dword ptr [rbp - 0xcc], r8d
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180f46ea9: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180f46ec5: cmp word ptr [rbp - 0x214], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46eda: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46ee9: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v14439;

    // 0x180f46f02: cmp word ptr [rbp - 0x210], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46fb6: mov dword ptr [rbp - 0xc8], r9d
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x180f46fca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f47016: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4705c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f47086: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180f47095: mov qword ptr [rbp - 0x1a8], r15
    *(uint64_t*)0x7fff001fec88 = v14986;

    // 0x180f470a2: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f470b3: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f470f1: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180f47128: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180f47140: mov dword ptr [rbp - 0xd0], r15d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180f47179: mov dword ptr [rbp - 0x128], r12d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180f4718b: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f471b7: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f471c1: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4722c: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4723d: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb3;
    *(uint8_t*)0x7fff001fee46 = 0x54;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0x1e;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0xbd;
    *(uint64_t*)0x7fff001fee40 = v15544;

    // 0x180f47247: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
    *(uint64_t*)0x7fff001fee48 = v15557;

    // 0x180f47252: mov qword ptr [r11 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t266;
    *(uint8_t*)0x7fff001fee7e = t267;
    *(uint8_t*)0x7fff001fee7d = t268;
    *(uint8_t*)0x7fff001fee7c = t269;
    *(uint8_t*)0x7fff001fee7b = t270;
    *(uint8_t*)0x7fff001fee7a = t271;
    *(uint8_t*)0x7fff001fee79 = t272;
    *(uint64_t*)0x7fff001fee78 = v15570;

    // 0x180f4725d: mov qword ptr [r11 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v15583;

    // 0x180f47268: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
    *(uint64_t*)0x7fff001feec0 = v15596;

    // 0x180f47276: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15609;

    // 0x180f47284: mov qword ptr [r11 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t287;
    *(uint8_t*)0x7fff001feee6 = t288;
    *(uint8_t*)0x7fff001feee5 = t289;
    *(uint8_t*)0x7fff001feee4 = t290;
    *(uint8_t*)0x7fff001feee3 = t291;
    *(uint8_t*)0x7fff001feee2 = t292;
    *(uint8_t*)0x7fff001feee1 = t293;
    *(uint64_t*)0x7fff001feee0 = v15622;

    // 0x180f4729c: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472ac: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472e5: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472ee: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472fa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15805;

    // 0x180f47366: mov qword ptr [r11 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t294;
    *(uint8_t*)0x7fff001feefe = t295;
    *(uint8_t*)0x7fff001feefd = t296;
    *(uint8_t*)0x7fff001feefc = t297;
    *(uint8_t*)0x7fff001feefb = t298;
    *(uint8_t*)0x7fff001feefa = t299;
    *(uint8_t*)0x7fff001feef9 = t300;
    *(uint64_t*)0x7fff001feef8 = v15944;

    // 0x180f473bd: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v16021;

    // 0x180f473d5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbb = 0xfb;
    *(uint8_t*)0x7fff001fedba = 0x7e;
    *(uint8_t*)0x7fff001fedb9 = 0xd;
    *(uint64_t*)0x7fff001fedb8 = v16054;

    // 0x180f4741a: mov qword ptr [r11 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t301;
    *(uint8_t*)0x7fff001fef0e = t302;
    *(uint8_t*)0x7fff001fef0d = t303;
    *(uint8_t*)0x7fff001fef0c = t304;
    *(uint8_t*)0x7fff001fef0b = t305;
    *(uint8_t*)0x7fff001fef0a = t306;
    *(uint8_t*)0x7fff001fef09 = t307;
    *(uint64_t*)0x7fff001fef08 = v16171;

    // 0x180f474c6: mov ecx, edi
    *(bytes<0>*)<sym> = t308;

    // 0x180f474ff: mov ecx, edi
    *(bytes<0>*)<sym> = t308;

    // 0x180f47564: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16484;

    // 0x180f475e4: mov qword ptr [rsi + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16654;

    // 0x180f47602: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x180f47683: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v16805;

    // 0x180f476a3: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180f4770f: mov dword ptr [rbp - 0xd4], r10d
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x180f4777a: mov dword ptr [rsi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = 0x3b;
    *(uint8_t*)0x7fff001fefda = 0xc4;
    *(uint8_t*)0x7fff001fefd9 = 0x63;
    *(uint32_t*)0x7fff001fefd8 = 0x3bc4635d;

    // 0x180f47814: mov dword ptr [r12 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = 0x33;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0xb7;
    *(uint8_t*)0x7fff001fefdc = 0x1f;
    *(uint32_t*)0x7fff001fefdc = 0x3317b71f;

    // 0x180f4782e: mov dword ptr [r12 + 0x1a0], r15d
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x180eb3e19: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v17540;

    // 0x180eb3e34: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17569;

    // 0x180eb3e59: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbc91bf8949594b87;

    // 0x180eb3e5f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17610;

    // 0x180eb3e73: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbc91bf8949594b88;

    // 0x180eb3e81: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v17567;

    // 0x180eb3e88: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17655;

    // 0x180eb3ea6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v17704;

    // 0x180eb3eb8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17725;

    // 0x180eb3ecc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17742;

    // 0x180eb3ef5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17782;

    // 0x180eb3f07: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17805;

    // 0x180eb3f13: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17824;

    // 0x180eb3fa0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17839;

    // 0x180eb3fde: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v17937;

    // 0x180eb4031: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbc21087f26247bf0;

    // 0x180eb403e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18173;

    // 0x180eb404d: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x5f;
    *(uint8_t*)0x7fff001fec2e = 0xd2;
    *(uint8_t*)0x7fff001fec2d = 0x34;
    *(uint8_t*)0x7fff001fec2c = 0xc7;
    *(uint8_t*)0x7fff001fec2b = 0x46;
    *(uint8_t*)0x7fff001fec2a = 0xe8;
    *(uint8_t*)0x7fff001fec29 = 0x2c;
    *(uint64_t*)0x7fff001fec28 = v18191;

    // 0x180eb405c: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v18210;

    // 0x180eb4087: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v17640;

    // 0x180eb40db: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x33;
    *(uint8_t*)0x7fff001fedd6 = 0x17;
    *(uint8_t*)0x7fff001fedd5 = 0xb7;
    *(uint8_t*)0x7fff001fedd4 = 0x1f;
    *(uint8_t*)0x7fff001fedd3 = 0x3b;
    *(uint8_t*)0x7fff001fedd2 = 0xc4;
    *(uint8_t*)0x7fff001fedd1 = 0x63;
    *(uint64_t*)0x7fff001fedd0 = v17582;

    // 0x180eb4138: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v18480;

    // 0x180eb4152: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v18503;

    // 0x180eb4171: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18533;

    // 0x180eb4193: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5953572884dbdf2f;

    // 0x180eb4199: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18593;

    // 0x180eb41a3: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180eb41bf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x32;

    // 0x180eb41c5: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v18418;

    // 0x180eb41d8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0x54;
    *(uint8_t*)0x7fff001fed05 = 0x9d;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0x1e;
    *(uint8_t*)0x7fff001fed02 = 0x49;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v18658;

    // 0x180eb41e3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint8_t*)0x7fff001fedab = t320;
    *(uint8_t*)0x7fff001fedaa = t321;
    *(uint8_t*)0x7fff001feda9 = t322;
    *(uint64_t*)0x7fff001feda8 = v18671;

    // 0x180eb41ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t323;
    *(uint8_t*)0x7fff001fed66 = t324;
    *(uint8_t*)0x7fff001fed65 = t325;
    *(uint8_t*)0x7fff001fed64 = t326;
    *(uint8_t*)0x7fff001fed63 = t327;
    *(uint8_t*)0x7fff001fed62 = t328;
    *(uint8_t*)0x7fff001fed61 = t329;
    *(uint64_t*)0x7fff001fed60 = v18684;

    // 0x180eb41f9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t330;
    *(uint8_t*)0x7fff001fed46 = t331;
    *(uint8_t*)0x7fff001fed45 = t332;
    *(uint8_t*)0x7fff001fed44 = t333;
    *(uint8_t*)0x7fff001fed43 = t334;
    *(uint8_t*)0x7fff001fed42 = t335;
    *(uint8_t*)0x7fff001fed41 = t336;
    *(uint64_t*)0x7fff001fed40 = v18697;

    // 0x180eb4207: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t337;
    *(uint8_t*)0x7fff001fed86 = t338;
    *(uint8_t*)0x7fff001fed85 = t339;
    *(uint8_t*)0x7fff001fed84 = t340;
    *(uint8_t*)0x7fff001fed83 = t341;
    *(uint8_t*)0x7fff001fed82 = t342;
    *(uint8_t*)0x7fff001fed81 = t343;
    *(uint64_t*)0x7fff001fed80 = v18710;

    // 0x180eb4215: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18723;

    // 0x180eb4223: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t344;
    *(uint8_t*)0x7fff001fec96 = t345;
    *(uint8_t*)0x7fff001fec95 = t346;
    *(uint8_t*)0x7fff001fec94 = t347;
    *(uint8_t*)0x7fff001fec93 = t348;
    *(uint8_t*)0x7fff001fec92 = t349;
    *(uint8_t*)0x7fff001fec91 = t350;
    *(uint64_t*)0x7fff001fec90 = v18736;

    // 0x180eb4231: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t351;
    *(uint8_t*)0x7fff001fed3e = t352;
    *(uint8_t*)0x7fff001fed3d = t353;
    *(uint8_t*)0x7fff001fed3c = t354;
    *(uint8_t*)0x7fff001fed3b = t355;
    *(uint8_t*)0x7fff001fed3a = t356;
    *(uint8_t*)0x7fff001fed39 = t357;
    *(uint64_t*)0x7fff001fed38 = v18749;

    // 0x180eb423f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t358;
    *(uint8_t*)0x7fff001fec8e = t359;
    *(uint8_t*)0x7fff001fec8d = t360;
    *(uint8_t*)0x7fff001fec8c = t361;
    *(uint8_t*)0x7fff001fec8b = t362;
    *(uint8_t*)0x7fff001fec8a = t363;
    *(uint8_t*)0x7fff001fec89 = t364;
    *(uint64_t*)0x7fff001fec88 = v18762;

    // 0x180eb424d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x60;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint64_t*)0x7fff001fec78 = v18775;

    // 0x180eb425b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t365;
    *(uint8_t*)0x7fff001fed0e = t366;
    *(uint8_t*)0x7fff001fed0d = t367;
    *(uint8_t*)0x7fff001fed0c = t368;
    *(uint8_t*)0x7fff001fed0b = t369;
    *(uint8_t*)0x7fff001fed0a = t370;
    *(uint8_t*)0x7fff001fed09 = t371;
    *(uint64_t*)0x7fff001fed08 = v18788;

    // 0x180eb4277: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x7fff001ff172 = 0x0;

    // 0x180eb42a2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92cc60872406fada;

    // 0x180eb42b3: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18875;

    // 0x180eb42bd: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18888;

    // 0x180eb42c7: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v18901;

    // 0x180eb42f1: mov dword ptr [rcx + r8], esi
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint32_t*)0x7fff001ff173 = 0x0;

    // 0x180eb431c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9b552202bdfcef9f;

    // 0x180eb4322: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19009;

    // 0x180eb4331: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180eb4358: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x71683a2e400f0ba4;

    // 0x180eb435e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19069;

    // 0x180eb4371: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8e36a20c5a198b8e;

    // 0x180eb4384: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8e36a20c5a198b8d;

    // 0x180eb438e: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19118;

    // 0x180eb4411: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x6b;
    *(uint8_t*)0x7fff001fed16 = 0x42;
    *(uint8_t*)0x7fff001fed15 = 0x5c;
    *(uint8_t*)0x7fff001fed14 = 0x4a;
    *(uint8_t*)0x7fff001fed13 = 0x7c;
    *(uint8_t*)0x7fff001fed12 = 0x4a;
    *(uint8_t*)0x7fff001fed11 = 0x1f;
    *(uint64_t*)0x7fff001fed10 = v19289;

    // 0x180eb4422: mov qword ptr [rdi + rcx], rax
    *(uint64_t*)0x7fff001fecd0 = v19289;

    // 0x180eb4482: mov qword ptr [r9 + rdi], r8
    *(uint64_t*)0x7fff001fecd0 = v19403;

    // 0x180eb451a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v19048;

    // 0x180eb4533: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v19619;

    // 0x180eb4548: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v19648;

    // 0x180eb454f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19099;

    // 0x180eb4576: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xa0;
    *(uint8_t*)0x7fff001fec5e = 0x2d;
    *(uint8_t*)0x7fff001fec5d = 0xcb;
    *(uint8_t*)0x7fff001fec5c = 0x38;
    *(uint8_t*)0x7fff001fec5b = 0xb9;
    *(uint8_t*)0x7fff001fec5a = 0x17;
    *(uint8_t*)0x7fff001fec59 = 0xd3;
    *(uint64_t*)0x7fff001fec58 = v19695;

    // 0x180eb4581: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0xff;
    *(uint8_t*)0x7fff001fec55 = 0xff;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v19714;

    // 0x180eb458b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v19733;

    // 0x180eb4592: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v19752;

    // 0x180eb4639: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v19952;

    // 0x180eb4698: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20059;

    // 0x180eb46cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v20121;

    // 0x180eb46e3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x71;
    *(uint8_t*)0x7fff001fedb6 = 0x76;
    *(uint8_t*)0x7fff001fedb5 = 0x46;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xd;
    *(uint8_t*)0x7fff001fedb2 = 0xc4;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint64_t*)0x7fff001fedb0 = v20142;

    // 0x180eb477c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20162;

    // 0x180eb4790: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x40;

    // 0x180eb47b7: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v20278;

    // 0x180eb47d9: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180eb480d: mov qword ptr [rcx + r13], r14
    *(uint64_t*)0x7fff001fecd0 = v20479;

    // 0x180eb4831: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdfa1e79487c1272;

    // 0x180eb4841: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180eb4852: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20553;

    // 0x180eb4863: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x6a;
    *(uint8_t*)0x7fff001fec9e = 0x1d;
    *(uint8_t*)0x7fff001fec9d = 0x92;
    *(uint8_t*)0x7fff001fec9c = 0x77;
    *(uint8_t*)0x7fff001fec9b = 0x8f;
    *(uint8_t*)0x7fff001fec9a = 0x5d;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v20579;

    // 0x180eb487b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v20616;

    // 0x180eb49fc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v21043;

    // 0x180eb4a1b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21081;

    // 0x180eb4a30: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v21109;

    // 0x180eb4a49: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21147;

    // 0x180eb4a8f: movups xmmword ptr [r9 + rcx], xmm1
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint8_t*)0x7fff001fecd7 = 0xa0;
    *(uint8_t*)0x7fff001fecd6 = 0x2d;
    *(uint8_t*)0x7fff001fecd5 = 0xcb;
    *(uint8_t*)0x7fff001fecd4 = 0x38;
    *(uint128_t*)0x7fff001fecd0 = 0xffffffffffffffffa02dcb38b917d326;

    // 0x180eb4ab1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21265;

    // 0x180eb4af6: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v21319;

    // 0x180eb4b1b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21354;

    // 0x180eb4b2d: mov dword ptr [rsi + rcx], eax
    *(uint8_t*)0x7fff001fecd3 = 0x95;
    *(uint8_t*)0x7fff001fecd2 = 0x1;
    *(uint8_t*)0x7fff001fecd1 = 0x83;
    *(uint32_t*)0x7fff001fecd0 = 0x950183f4;

    // 0x180eb4b4f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8c69b8623e88a566;

    // 0x180eb4b64: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21433;

    // 0x180eb4b94: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21478;

    // 0x180eb4bb1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xbd;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x50;
    *(uint8_t*)0x7fff001fed52 = 0xe3;
    *(uint8_t*)0x7fff001fed51 = 0x4e;
    *(uint64_t*)0x7fff001fed50 = v21527;

    // 0x180eb4bbf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21549;

    // 0x180eb4ca8: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xf2;
    *(uint8_t*)0x7fff001feca6 = 0x15;
    *(uint8_t*)0x7fff001feca5 = 0xf7;
    *(uint8_t*)0x7fff001feca4 = 0xdb;
    *(uint8_t*)0x7fff001feca3 = 0xcf;
    *(uint8_t*)0x7fff001feca2 = 0xd7;
    *(uint8_t*)0x7fff001feca1 = 0xab;
    *(uint64_t*)0x7fff001feca0 = v21813;

    // 0x180eb4cdb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21889;

    // 0x180eb4d20: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0xda;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0xa9;
    *(uint8_t*)0x7fff001fed5b = 0x9d;
    *(uint8_t*)0x7fff001fed5a = 0x99;
    *(uint8_t*)0x7fff001fed59 = 0xbf;
    *(uint64_t*)0x7fff001fed58 = v21981;

    // 0x180eb4d3e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22011;

    // 0x180eb4dd6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22053;

    // 0x180eb4e69: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22357;

    // 0x180eb4e99: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22412;

    // 0x180eb4ead: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180eb4eed: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x8;
    *(uint8_t*)0x7fff001fed6e = 0x8b;
    *(uint8_t*)0x7fff001fed6d = 0xd7;
    *(uint8_t*)0x7fff001fed6c = 0x3a;
    *(uint8_t*)0x7fff001fed6b = 0xf0;
    *(uint8_t*)0x7fff001fed6a = 0x30;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v22509;

    // 0x180eb4f3b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xf4;
    *(uint8_t*)0x7fff001fed7e = 0x96;
    *(uint8_t*)0x7fff001fed7d = 0x57;
    *(uint8_t*)0x7fff001fed7c = 0x2e;
    *(uint8_t*)0x7fff001fed7b = 0x64;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x99;
    *(uint64_t*)0x7fff001fed78 = v22619;

    // 0x180eb4feb: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22807;

    // 0x180eb4ff9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22827;

    // 0x180eb5004: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t372;
    *(uint8_t*)0x7fff001fecae = t373;
    *(uint8_t*)0x7fff001fecad = t374;
    *(uint8_t*)0x7fff001fecac = t375;
    *(uint8_t*)0x7fff001fecab = t376;
    *(uint8_t*)0x7fff001fecaa = t377;
    *(uint8_t*)0x7fff001feca9 = t378;
    *(uint64_t*)0x7fff001feca8 = v22849;

    // 0x180eb502a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22880;
```
