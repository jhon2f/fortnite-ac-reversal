# Devirtualized pseudocode — chain driver_14044fa91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044fa91` |
| seed | `0x1ff63cb2d94bb88e` |
| insns_emulated | `4000` |
| expected_insns | `864` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x273a66e62b2fba7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 820 |
| raw mem_writes | 7217 |
| stmts after lifting | 8037 |
| constant-only writes before fold | 7373 |
| constant-only writes after fold  | 7373 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6765 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x273a66e62b2fa27a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x273a66e62b2fba80
```

## CSE common sub-expressions

```
    t1 = (v3361 ^ v3359)
    t2 = (v3365 * v3359)
    t3 = (v3376 >> 0x3c)
    t4 = (v3385 >> 0x20)
    t5 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
    t6 = (v3394 ^ v3372)
    t7 = (v3401 * v3359)
    t8 = (v3416 ^ v3414)
    t9 = (v3418 * v3414)
   t10 = (v3429 >> 0x3c)
   t11 = (v3438 >> 0x20)
   t12 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t13 = (v3447 ^ v3425)
   t14 = (v3454 * v3414)
   t15 = (v3461 ^ v3412)
   t16 = (v3474 ^ v3465)
   t17 = (v3485 ^ v3483)
   t18 = (v3498 * v3483)
   t19 = (v3509 >> 0x3c)
   t20 = (v3518 >> 0x20)
   t21 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t22 = (v3527 ^ v3505)
   t23 = (v3534 * v3483)
   t24 = (v3541 ^ v3472)
   t25 = (v3567 ^ v3565)
   t26 = (v3569 * v3565)
   t27 = (v3580 >> 0x3c)
   t28 = (v3589 >> 0x20)
   t29 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t30 = (v3605 ^ v3545)
   t31 = (v3607 | v3476)
   t32 = (v3598 ^ v3576)
   t33 = (v3621 * v3565)
   t34 = (v3628 ^ v3552)
   t35 = (v3639 ^ v3632)
   t36 = (v3641 | v3614)
   t37 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, v4827)
   t39 = (v5617 ^ v5613)
   t40 = (v5619 * v5613)
   t41 = (v5630 >> 0x3c)
   t42 = (v5639 >> 0x20)
   t43 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t44 = (v5648 ^ v5626)
   t45 = (v5655 * v5613)
   t46 = (v5662 ^ v3472)
   t47 = (v5700 - v5605)
   t48 = (v5758 + v5710)
   t49 = (v5976 * v5615)
   t50 = (v5978 - v5968)
   t51 = (v5980 - v5968)
   t52 = (v6153 - v6151)
   t53 = (v6163 + v6151)
   t54 = (v6214 & v6226)
   t55 = (v6203 >> 0x25)
   t56 = zext<?>(v6258)
   t57 = zext<?>(v6274)
   t58 = zext<?>(v6298)
   t59 = (v6299 << 0x25)
   t60 = (v6321 - v6314)
   t61 = (v6331 + v6314)
   t62 = concat(extract<63:8>(v6235), v4827)
   t63 = (v6394 * v6392)
   t64 = (v6396 - v6400)
   t65 = (v6524 & 0xffffffffffffff00)
   t66 = (v6533 | v6526)
   t67 = (v6542 * v6535)
   t68 = (v6548 * v6535)
   t69 = (v6550 + v6151)
   t70 = (v6585 + v6544)
   t71 = (v6642 * v6644)
   t72 = (v6773 + v5666)
   t73 = (v6874 + v6866)
   t74 = extract<63:56>(v2048)
   t75 = extract<55:48>(v2048)
   t76 = extract<47:40>(v2048)
   t77 = extract<39:32>(v2048)
   t78 = extract<31:24>(v2048)
   t79 = extract<23:16>(v2048)
   t80 = extract<15:8>(v2048)
   t81 = extract<63:56>(v2050)
   t82 = extract<55:48>(v2050)
   t83 = extract<47:40>(v2050)
   t84 = extract<39:32>(v2050)
   t85 = extract<31:24>(v2050)
   t86 = extract<23:16>(v2050)
   t87 = extract<15:8>(v2050)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2058)
   t96 = extract<55:48>(v2058)
   t97 = extract<47:40>(v2058)
   t98 = extract<39:32>(v2058)
   t99 = extract<31:24>(v2058)
  t100 = extract<23:16>(v2058)
  t101 = extract<15:8>(v2058)
  t102 = extract<63:56>(v2056)
  t103 = extract<55:48>(v2056)
  t104 = extract<47:40>(v2056)
  t105 = extract<39:32>(v2056)
  t106 = extract<31:24>(v2056)
  t107 = extract<23:16>(v2056)
  t108 = extract<15:8>(v2056)
  t109 = extract<63:56>(v2051)
  t110 = extract<55:48>(v2051)
  t111 = extract<47:40>(v2051)
  t112 = extract<39:32>(v2051)
  t113 = extract<31:24>(v2051)
  t114 = extract<23:16>(v2051)
  t115 = extract<15:8>(v2051)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2055)
  t124 = extract<55:48>(v2055)
  t125 = extract<47:40>(v2055)
  t126 = extract<39:32>(v2055)
  t127 = extract<31:24>(v2055)
  t128 = extract<23:16>(v2055)
  t129 = extract<15:8>(v2055)
  t130 = extract<63:56>(v2057)
  t131 = extract<55:48>(v2057)
  t132 = extract<47:40>(v2057)
  t133 = extract<39:32>(v2057)
  t134 = extract<31:24>(v2057)
  t135 = extract<23:16>(v2057)
  t136 = extract<15:8>(v2057)
  t137 = extract<63:56>(v2403)
  t138 = extract<55:48>(v2403)
  t139 = extract<47:40>(v2403)
  t140 = extract<39:32>(v2403)
  t141 = extract<31:24>(v2403)
  t142 = extract<23:16>(v2403)
  t143 = extract<15:8>(v2403)
  t144 = extract<63:56>(v2059)
  t145 = extract<55:48>(v2059)
  t146 = extract<47:40>(v2059)
  t147 = extract<39:32>(v2059)
  t148 = extract<31:24>(v2059)
  t149 = extract<23:16>(v2059)
  t150 = extract<15:8>(v2059)
  t151 = extract<63:56>(v2049)
  t152 = extract<55:48>(v2049)
  t153 = extract<47:40>(v2049)
  t154 = extract<39:32>(v2049)
  t155 = extract<31:24>(v2049)
  t156 = extract<23:16>(v2049)
  t157 = extract<15:8>(v2049)
  t158 = extract<63:56>(v3363)
  t159 = extract<55:48>(v3363)
  t160 = extract<47:40>(v3363)
  t161 = extract<39:32>(v3363)
  t162 = extract<31:24>(v3363)
  t163 = extract<23:16>(v3363)
  t164 = extract<15:8>(v3363)
  t165 = extract<63:56>(v3472)
  t166 = extract<55:48>(v3472)
  t167 = extract<47:40>(v3472)
  t168 = extract<39:32>(v3472)
  t169 = extract<31:24>(v3472)
  t170 = extract<23:16>(v3472)
  t171 = extract<15:8>(v3472)
  t172 = extract<63:56>(v4159)
  t173 = extract<55:48>(v4159)
  t174 = extract<47:40>(v4159)
  t175 = extract<39:32>(v4159)
  t176 = extract<31:24>(v4159)
  t177 = extract<23:16>(v4159)
  t178 = extract<15:8>(v4159)
  t179 = extract<63:56>(v4187)
  t180 = extract<55:48>(v4187)
  t181 = extract<47:40>(v4187)
  t182 = extract<39:32>(v4187)
  t183 = extract<31:24>(v4187)
  t184 = extract<23:16>(v4187)
  t185 = extract<15:8>(v4187)
  t186 = extract<63:56>(v4200)
  t187 = extract<55:48>(v4200)
  t188 = extract<47:40>(v4200)
  t189 = extract<39:32>(v4200)
  t190 = extract<31:24>(v4200)
  t191 = extract<23:16>(v4200)
  t192 = extract<15:8>(v4200)
  t193 = extract<63:56>(v4215)
  t194 = extract<55:48>(v4215)
  t195 = extract<47:40>(v4215)
  t196 = extract<39:32>(v4215)
  t197 = extract<31:24>(v4215)
  t198 = extract<23:16>(v4215)
  t199 = extract<15:8>(v4215)
  t200 = extract<63:56>(v4230)
  t201 = extract<55:48>(v4230)
  t202 = extract<47:40>(v4230)
  t203 = extract<39:32>(v4230)
  t204 = extract<31:24>(v4230)
  t205 = extract<23:16>(v4230)
  t206 = extract<15:8>(v4230)
  t207 = extract<63:56>(v4243)
  t208 = extract<55:48>(v4243)
  t209 = extract<47:40>(v4243)
  t210 = extract<39:32>(v4243)
  t211 = extract<31:24>(v4243)
  t212 = extract<23:16>(v4243)
  t213 = extract<15:8>(v4243)
  t214 = extract<63:56>(v4256)
  t215 = extract<55:48>(v4256)
  t216 = extract<47:40>(v4256)
  t217 = extract<39:32>(v4256)
  t218 = extract<31:24>(v4256)
  t219 = extract<23:16>(v4256)
  t220 = extract<15:8>(v4256)
  t221 = extract<63:56>(v4817)
  t222 = extract<55:48>(v4817)
  t223 = extract<47:40>(v4817)
  t224 = extract<39:32>(v4817)
  t225 = extract<31:24>(v4817)
  t226 = extract<23:16>(v4817)
  t227 = extract<15:8>(v4817)
  t228 = extract<63:56>(v5666)
  t229 = extract<55:48>(v5666)
  t230 = extract<47:40>(v5666)
  t231 = extract<39:32>(v5666)
  t232 = extract<31:24>(v5666)
  t233 = extract<23:16>(v5666)
  t234 = extract<15:8>(v5666)
  t235 = extract<63:56>(v6083)
  t236 = extract<55:48>(v6083)
  t237 = extract<47:40>(v6083)
  t238 = extract<39:32>(v6083)
  t239 = extract<31:24>(v6083)
  t240 = extract<23:16>(v6083)
  t241 = extract<15:8>(v6083)
  t242 = extract<63:56>(v6167)
  t243 = extract<55:48>(v6167)
  t244 = extract<47:40>(v6167)
  t245 = extract<39:32>(v6167)
  t246 = extract<31:24>(v6167)
  t247 = extract<23:16>(v6167)
  t248 = extract<15:8>(v6167)
  t249 = extract<63:56>(v6186)
  t250 = extract<55:48>(v6186)
  t251 = extract<47:40>(v6186)
  t252 = extract<39:32>(v6186)
  t253 = extract<31:24>(v6186)
  t254 = extract<23:16>(v6186)
  t255 = extract<15:8>(v6186)
  t256 = extract<31:0>(v6242)
  t257 = (extract<31:0>(v6242) + zext<?>(v6268))
  t258 = (v6274 - (v6258 + zext<?>(v6292)))
  t259 = extract<63:56>(v6335)
  t260 = extract<55:48>(v6335)
  t261 = extract<47:40>(v6335)
  t262 = extract<39:32>(v6335)
  t263 = extract<31:24>(v6335)
  t264 = extract<23:16>(v6335)
  t265 = extract<15:8>(v6335)
  t266 = extract<63:56>(v6589)
  t267 = extract<55:48>(v6589)
  t268 = extract<47:40>(v6589)
  t269 = extract<39:32>(v6589)
  t270 = extract<31:24>(v6589)
  t271 = extract<23:16>(v6589)
  t272 = extract<15:8>(v6589)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158d4b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa11ea: mov rbp, rsp
    rbp = v2770;

    // 0x141aa11f9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aa1205: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141aa1242: mov r9, rcx
    r9 = v2865;

    // 0x141aa1267: imul rcx, r9
    rcx = v2911;

    // 0x141aa128b: mov r10, rcx
    r10 = v2978;

    // 0x141aa12b2: mov r8, rsi
    r8 = v2792;

    // 0x141aa12bc: mov rcx, r8
    rcx = v3034;

    // 0x141aa12c3: mov rax, r8
    rax = v3034;

    // 0x141aa12da: mov r9, rsi
    r9 = v2792;

    // 0x141aa12e4: mov rcx, r9
    rcx = v3081;

    // 0x141aa12eb: mov rdx, r9
    rdx = v3081;

    // 0x141aa1324: mov r8, rsi
    r8 = v2792;

    // 0x141aa132e: mov rcx, r8
    rcx = v3172;

    // 0x141aa1335: mov r9, r8
    r9 = v3172;

    // 0x141aa1371: mov r9, rsi
    r9 = v2792;

    // 0x141aa137b: mov rcx, r9
    rcx = v3281;

    // 0x141aa1382: mov r11, r9
    r11 = v3281;

    // 0x141aa13ae: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141aa13bd: mov r11, rcx
    r11 = v3357;

    // 0x141aa13c0: mov rdx, rcx
    rdx = v3357;

    // 0x141aa13c3: xor r11, rax
    r11 = t1;

    // 0x141aa13c6: imul r11, rax
    r11 = t2;

    // 0x141aa13ca: mov rcx, r11
    rcx = v3372;

    // 0x141aa13cd: shr rcx, 0x3c
    rcx = t3;

    // 0x141aa13d1: mov rbx, r11
    rbx = v3372;

    // 0x141aa13d4: shr rbx, 0x20
    rbx = t4;

    // 0x141aa13d8: shr rbx, cl
    rbx = t5;

    // 0x141aa13db: xor rbx, r11
    rbx = t6;

    // 0x141aa13de: imul rbx, rax
    rbx = t7;

    // 0x141aa13e2: mov r14, rbx
    r14 = v3408;

    // 0x141aa13ef: mov r11, rdx
    r11 = v3363;

    // 0x141aa13f2: xor r11, rax
    r11 = t8;

    // 0x141aa13f5: imul r11, rax
    r11 = t9;

    // 0x141aa13f9: mov rcx, r11
    rcx = v3425;

    // 0x141aa13fc: shr rcx, 0x3c
    rcx = t10;

    // 0x141aa1400: mov rbx, r11
    rbx = v3425;

    // 0x141aa1403: shr rbx, 0x20
    rbx = t11;

    // 0x141aa1407: shr rbx, cl
    rbx = t12;

    // 0x141aa140a: xor rbx, r11
    rbx = t13;

    // 0x141aa140d: imul rbx, rax
    rbx = t14;

    // 0x141aa1411: xor rbx, r14
    rbx = t15;

    // 0x141aa1414: mov r15, r14
    r15 = v3412;

    // 0x141aa1421: xor rax, rbx
    rax = t16;

    // 0x141aa142e: mov r14, rdx
    r14 = v3363;

    // 0x141aa1435: xor r14, rbx
    r14 = t17;

    // 0x141aa1438: imul r14, rbx
    r14 = t18;

    // 0x141aa143c: mov rcx, r14
    rcx = v3505;

    // 0x141aa143f: shr rcx, 0x3c
    rcx = t19;

    // 0x141aa1443: mov r11, r14
    r11 = v3505;

    // 0x141aa1446: shr r11, 0x20
    r11 = t20;

    // 0x141aa144a: shr r11, cl
    r11 = t21;

    // 0x141aa144d: xor r11, r14
    r11 = t22;

    // 0x141aa1450: imul r11, rbx
    r11 = t23;

    // 0x141aa1454: xor r11, r15
    r11 = t24;

    // 0x141aa1457: mov r13, r15
    r13 = v3472;

    // 0x141aa1468: mov r14, rdx
    r14 = v3363;

    // 0x141aa146b: xor r14, rbx
    r14 = t25;

    // 0x141aa146e: imul r14, rbx
    r14 = t26;

    // 0x141aa1472: mov rcx, r14
    rcx = v3576;

    // 0x141aa1475: shr rcx, 0x3c
    rcx = t27;

    // 0x141aa1479: mov r15, r14
    r15 = v3576;

    // 0x141aa147c: shr r15, 0x20
    r15 = t28;

    // 0x141aa1480: shr r15, cl
    r15 = t29;

    // 0x141aa148d: xor rcx, r11
    rcx = t30;

    // 0x141aa1490: or rcx, rax
    rcx = t31;

    // 0x141aa1493: xor r15, r14
    r15 = t32;

    // 0x141aa1496: imul r15, rbx
    r15 = t33;

    // 0x141aa149a: xor r15, r13
    r15 = t34;

    // 0x141aa14a7: xor r11, r15
    r11 = t35;

    // 0x141aa14ad: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x141aa14b6: or r11, rcx
    r11 = t36;

    // 0x141aa14b9: sete dl
    rdx = t37;

    // 0x141aa14c6: mov rbx, rsi
    rbx = v2792;

    // 0x141aa14d0: mov rcx, rbx
    rcx = v3686;

    // 0x141aa14d7: mov r14, rbx
    r14 = v3686;

    // 0x141aa14e8: mov r15, r14
    r15 = v3722;

    // 0x141aa14f5: mov rbx, rsi
    rbx = v2792;

    // 0x141aa14f8: mov r13, rsi
    r13 = v2792;

    // 0x141aa1502: mov rcx, rbx
    rcx = v3741;

    // 0x141aa1509: mov r14, rbx
    r14 = v3741;

    // 0x141aa151a: mov rsi, r15
    rsi = v3726;

    // 0x141aa1537: mov r15, r13
    r15 = v3732;

    // 0x141aa1548: mov rcx, r15
    rcx = v3821;

    // 0x141aa154f: mov rbx, r15
    rbx = v3821;

    // 0x141aa1574: mov r15, r13
    r15 = v3732;

    // 0x141aa157e: mov rcx, r15
    rcx = v3890;

    // 0x141aa1585: mov r10, r12
    r10 = v2673;

    // 0x141aa1588: mov r12, r15
    r12 = v3890;

    // 0x141aa15b9: mov r14, qword ptr [rbp - 0x38]
    r14 = v2978;

    // 0x141aa15c4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3010;

    // 0x141aa15ca: mov r15, r8
    r15 = v3650;

    // 0x141aa15d8: or r9, qword ptr [rbp - 0x18]
    r9 = v3355;

    // 0x141aa15f9: mov rcx, rsi
    rcx = v4045;

    // 0x141aa15fc: or rcx, rax
    rcx = v4058;

    // 0x141aa1606: mov rax, qword ptr [rbp - 0x70]
    rax = v2835;

    // 0x141aa160a: or rax, rdx
    rax = v3966;

    // 0x141aa1611: or rdi, rcx
    rdi = v4020;

    // 0x141aa1614: or rdi, rbx
    rdi = v4111;

    // 0x141aa1617: or rdi, rax
    rdi = v4118;

    // 0x141aa1624: imul rax, rdi
    rax = v4132;

    // 0x141aa163c: imul rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141aa1648: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x141aa1652: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x141aa165d: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x141aa166b: mov r13, qword ptr [r10 + 0xa8]
    r13 = v2315;

    // 0x141aa1672: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x141aa1680: mov r8, qword ptr [r10 + 0xf0]
    r8 = v2406;

    // 0x141aa1687: mov rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x141aa1695: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x141aa16a3: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x141aa16bb: mov rcx, qword ptr [rbp - 8]
    rcx = v2931;

    // 0x141aa16d7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2882;

    // 0x141aa16eb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2865;

    // 0x141aa16ef: imul rcx, r9
    rcx = v4307;

    // 0x141aa1723: mov rcx, rax
    rcx = v4363;

    // 0x141aa1736: imul rsi, r9
    rsi = v4383;

    // 0x141aa176a: imul rdi, r9
    rdi = v4439;

    // 0x141aa178b: add rsi, rcx
    rsi = v4489;

    // 0x141aa1793: mov rcx, r8
    rcx = v4228;

    // 0x141aa179d: mov r12, r8
    r12 = v4228;

    // 0x141aa17b1: mov rdx, r9
    rdx = v4543;

    // 0x141aa17bf: mov rax, rdi
    rax = v4556;

    // 0x141aa17d1: add rax, r8
    rax = v4569;

    // 0x141aa17d4: mov r10, rax
    r10 = v4584;

    // 0x141aa17d7: add rax, rdx
    rax = v4549;

    // 0x141aa17f4: mov r14, rax
    r14 = v4594;

    // 0x141aa17fa: mov r15, rax
    r15 = v4594;

    // 0x141aa17fd: add rax, r8
    rax = v4618;

    // 0x141aa1800: add r14, r14
    r14 = v4622;

    // 0x141aa1803: mov r11, rax
    r11 = v4631;

    // 0x141aa1806: sub rax, r14
    rax = v4631;

    // 0x141aa184f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4228;

    // 0x141aa1865: mov r9, rdx
    r9 = v4611;

    // 0x141aa1885: mov r10, qword ptr [rbp - 0x98]
    r10 = v4243;

    // 0x141aa18c6: mov rax, r9
    rax = v4913;

    // 0x141aa18e6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2865;

    // 0x141aa18ea: imul rcx, r15
    rcx = v4951;

    // 0x141aa1909: mov r9, qword ptr [rbp - 0x20]
    r9 = v2807;

    // 0x141aa194a: mov rax, qword ptr [rbp - 0x30]
    rax = v4339;

    // 0x141aa194e: mov rdi, rax
    rdi = v5055;

    // 0x141aa1951: xor rdi, rsi
    rdi = v5053;

    // 0x141aa1958: mov rcx, rdi
    rcx = v5066;

    // 0x141aa195f: mov rdx, rdi
    rdx = v5066;

    // 0x141aa1973: mov r11, rax
    r11 = v5055;

    // 0x141aa1976: mov r14, rax
    r14 = v5055;

    // 0x141aa1979: xor r11, r8
    r11 = v5095;

    // 0x141aa1980: mov rcx, r11
    rcx = v5108;

    // 0x141aa1987: mov rax, r11
    rax = v5108;

    // 0x141aa19b9: mov rsi, r14
    rsi = v5099;

    // 0x141aa19bc: xor rsi, rdx
    rsi = v5176;

    // 0x141aa19c3: mov rcx, rsi
    rcx = v5187;

    // 0x141aa19ca: mov rdi, rsi
    rdi = v5187;

    // 0x141aa19f5: mov rdi, r14
    rdi = v5099;

    // 0x141aa19f8: xor rdi, rdx
    rdi = v5243;

    // 0x141aa19ff: mov rcx, rdi
    rcx = v5254;

    // 0x141aa1a06: mov r11, rdi
    r11 = v5254;

    // 0x141aa1a39: mov rdi, r14
    rdi = v5099;

    // 0x141aa1a3c: xor rdi, rsi
    rdi = v5326;

    // 0x141aa1a43: mov rcx, rdi
    rcx = v5337;

    // 0x141aa1a4a: mov r11, rdi
    r11 = v5337;

    // 0x141aa1a79: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3239;

    // 0x141aa1a85: mov rax, r9
    rax = v4998;

    // 0x141aa1a95: mov rdi, r15
    rdi = v4969;

    // 0x141aa1aa2: sub rax, r8
    rax = v5455;

    // 0x141aa1aa5: imul rax, rdx
    rax = v5457;

    // 0x141aa1aa9: mov r14, rdx
    r14 = v5446;

    // 0x141aa1ab5: mov rsi, rdx
    rsi = v5485;

    // 0x141aa1ac2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3732;

    // 0x141aa1ac9: mov rdx, r15
    rdx = v5491;

    // 0x141aa1ad3: mov rcx, rdx
    rcx = v5502;

    // 0x141aa1ada: mov r13, rdx
    r13 = v5502;

    // 0x141aa1ae4: mov cl, byte ptr [r10 + rbx]
    rcx = t38;

    // 0x141aa1afc: add rax, r8
    rax = v5465;

    // 0x141aa1aff: mov rcx, r13
    rcx = v5566;

    // 0x141aa1b16: add rdx, rax
    rdx = v5573;

    // 0x141aa1b23: mov r12, qword ptr [rbp - 0x60]
    r12 = v3363;

    // 0x141aa1b27: mov rdi, r12
    rdi = v5615;

    // 0x141aa1b2a: xor rdi, rax
    rdi = t39;

    // 0x141aa1b2d: imul rdi, rax
    rdi = t40;

    // 0x141aa1b31: mov rcx, rdi
    rcx = v5626;

    // 0x141aa1b34: shr rcx, 0x3c
    rcx = t41;

    // 0x141aa1b38: mov rsi, rdi
    rsi = v5626;

    // 0x141aa1b3b: shr rsi, 0x20
    rsi = t42;

    // 0x141aa1b3f: shr rsi, cl
    rsi = t43;

    // 0x141aa1b42: xor rsi, rdi
    rsi = t44;

    // 0x141aa1b45: imul rsi, rax
    rsi = t45;

    // 0x141aa1b49: xor rsi, qword ptr [rbp - 0x58]
    rsi = t46;

    // 0x141aa1b5e: mov r11, qword ptr [rbp - 0x18]
    r11 = v4045;

    // 0x141aa1b66: mov rdi, rsi
    rdi = v5666;

    // 0x141aa1b69: sub rdi, rdx
    rdi = t47;

    // 0x141aa1b6c: sub rdi, rax
    rdi = v5702;

    // 0x141aa1b79: mov rbx, r15
    rbx = v5491;

    // 0x141aa1b83: mov rcx, rbx
    rcx = v5729;

    // 0x141aa1b8a: mov r10, rbx
    r10 = v5729;

    // 0x141aa1b9e: add rcx, rdi
    rcx = t48;

    // 0x141aa1baf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3966;

    // 0x141aa1bbb: add rdi, rdx
    rdi = v5605;

    // 0x141aa1bc1: sub r10, rax
    r10 = v5802;

    // 0x141aa1bc4: sub r10, rcx
    r10 = v5810;

    // 0x141aa1bd4: mov r15, qword ptr [rbp - 0x88]
    r15 = v4058;

    // 0x141aa1bdf: sub r10, rax
    r10 = v5818;

    // 0x141aa1bf6: add rdi, rax
    rdi = v5860;

    // 0x141aa1c06: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4027;

    // 0x141aa1c11: add r10, rcx
    r10 = v5878;

    // 0x141aa1c18: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x141aa1c24: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4273;

    // 0x141aa1c2b: mov rax, rbx
    rax = v5930;

    // 0x141aa1c31: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4230;

    // 0x141aa1c38: sub rcx, rax
    rcx = v5941;

    // 0x141aa1c3b: mov rdx, r14
    rdx = v5469;

    // 0x141aa1c42: imul rcx, r14
    rcx = v5943;

    // 0x141aa1c46: add rcx, rax
    rcx = v5964;

    // 0x141aa1c53: mov rax, r12
    rax = v5615;

    // 0x141aa1c56: imul rdi, r12
    rdi = t49;

    // 0x141aa1c5a: sub rax, rcx
    rax = t50;

    // 0x141aa1c5d: mov r14, rsi
    r14 = v5786;

    // 0x141aa1c60: or r14, r11
    r14 = v5694;

    // 0x141aa1c67: mov r11, qword ptr [rbp - 0x10]
    r11 = v5537;

    // 0x141aa1c6b: or r14, r11
    r14 = v6012;

    // 0x141aa1c6e: mov r8, rax
    r8 = v5984;

    // 0x141aa1c75: sub rdi, rcx
    rdi = t51;

    // 0x141aa1c78: add rcx, r8
    rcx = v5968;

    // 0x141aa1c7b: sub rdi, r8
    rdi = v6027;

    // 0x141aa1c7e: sub rax, r8
    rax = v5984;

    // 0x141aa1c85: add rcx, rdi
    rcx = v6035;

    // 0x141aa1c88: sub rax, rdi
    rax = v6051;

    // 0x141aa1c8f: add rax, rcx
    rax = v6063;

    // 0x141aa1c92: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3903;

    // 0x141aa1ca2: mov rax, qword ptr [rbp - 0xe8]
    rax = v4073;

    // 0x141aa1ca9: or rax, rdx
    rax = v5951;

    // 0x141aa1cac: or rax, rsi
    rax = v6117;

    // 0x141aa1caf: mov rdx, r9
    rdx = v5886;

    // 0x141aa1cb2: mov r10, r9
    r10 = v5886;

    // 0x141aa1cb5: or rdx, r11
    rdx = v6012;

    // 0x141aa1cb8: mov r9, r11
    r9 = v6012;

    // 0x141aa1cbb: or rdx, rax
    rdx = v6124;

    // 0x141aa1cbe: mov r15, qword ptr [rbp - 0x98]
    r15 = v4243;

    // 0x141aa1cc5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4187;

    // 0x141aa1ccc: sub rax, r15
    rax = t52;

    // 0x141aa1ccf: imul rax, rdx
    rax = v6155;

    // 0x141aa1cd3: add rax, r15
    rax = t53;

    // 0x141aa1cdb: mov rax, qword ptr [rbp - 0xf0]
    rax = v4159;

    // 0x141aa1ce7: mov rax, rbx
    rax = v5930;

    // 0x141aa1cea: mov rdi, rbx
    rdi = v5930;

    // 0x141aa1ced: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4200;

    // 0x141aa1cf4: or rdi, r11
    rdi = v6203;

    // 0x141aa1cf7: lea r8, [rbx + r11]
    r8 = v6203;

    // 0x141aa1cfb: mov rcx, r8
    rcx = v6212;

    // 0x141aa1d01: mov rdi, rbx
    rdi = v5930;

    // 0x141aa1d11: and rcx, rsi
    rcx = t54;

    // 0x141aa1d14: shr r11, 0x25
    r11 = t55;

    // 0x141aa1d1e: or ebx, r11d
    rbx = t56;

    // 0x141aa1d24: adc eax, r11d
    rax = t57;

    // 0x141aa1d2d: sbb eax, ebx
    rax = t58;

    // 0x141aa1d2f: shl rax, 0x25
    rax = t59;

    // 0x141aa1d33: or rax, r8
    rax = v6307;

    // 0x141aa1d36: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4215;

    // 0x141aa1d3d: sub rdi, rax
    rdi = t60;

    // 0x141aa1d40: imul rdi, rdx
    rdi = v6323;

    // 0x141aa1d44: add rdi, rax
    rdi = t61;

    // 0x141aa1d58: or rdi, qword ptr [rbp - 0x18]
    rdi = v4045;

    // 0x141aa1d5c: or rdi, r9
    rdi = v6142;

    // 0x141aa1d5f: or rdi, qword ptr [rbp - 0x70]
    rdi = v4093;

    // 0x141aa1d63: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4228;

    // 0x141aa1d6a: mov r8, rbx
    r8 = v6386;

    // 0x141aa1d6d: mov cl, byte ptr [rbp - 0x40]
    rcx = t62;

    // 0x141aa1d70: mov r8b, cl
    r8 = t38;

    // 0x141aa1d7d: imul r11, r8
    r11 = t63;

    // 0x141aa1d81: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4913;

    // 0x141aa1d8c: sub r11, rcx
    r11 = t64;

    // 0x141aa1d8f: lea r8, [rdi + rcx]
    r8 = v6400;

    // 0x141aa1d93: sub r11, rdi
    r11 = v6414;

    // 0x141aa1d96: sub rbx, rdi
    rbx = v6402;

    // 0x141aa1d99: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4058;

    // 0x141aa1da4: add r8, r11
    r8 = v6422;

    // 0x141aa1da7: mov rdi, rbx
    rdi = v6432;

    // 0x141aa1daa: sub rdi, r11
    rdi = v6454;

    // 0x141aa1db1: add rdi, r8
    rdi = v6446;

    // 0x141aa1dc6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x141aa1de2: mov r9, r15
    r9 = v6151;

    // 0x141aa1de5: and r9, 0xffffffffffffff00
    r9 = t65;

    // 0x141aa1df0: or r11, r9
    r11 = t66;

    // 0x141aa1dfd: imul r9, r11
    r9 = t67;

    // 0x141aa1e0b: imul rbx, r11
    rbx = t68;

    // 0x141aa1e0f: add rbx, r15
    rbx = t69;

    // 0x141aa1e1b: or rax, r10
    rax = v6571;

    // 0x141aa1e1e: imul rax, rbx
    rax = v6554;

    // 0x141aa1e22: add rax, r9
    rax = t70;

    // 0x141aa1e2d: mov r9, qword ptr [rbp - 0x30]
    r9 = v4339;

    // 0x141aa1e31: sub rdi, r9
    rdi = v6491;

    // 0x141aa1e41: mov r15, qword ptr [rbp - 0x48]
    r15 = v5469;

    // 0x141aa1e49: add rax, r9
    rax = v6608;

    // 0x141aa1e56: mov r9, qword ptr [rbp - 0x108]
    r9 = v4256;

    // 0x141aa1e5d: imul rdi, r9
    rdi = t71;

    // 0x141aa1e61: sub r9, rax
    r9 = v6644;

    // 0x141aa1e68: sub rdi, rax
    rdi = v6646;

    // 0x141aa1e6b: add rax, r14
    rax = v6658;

    // 0x141aa1e6e: sub rdi, r14
    rdi = v6662;

    // 0x141aa1e71: sub r9, r14
    r9 = v6650;

    // 0x141aa1e78: add rax, rdi
    rax = v6694;

    // 0x141aa1e7b: sub r9, rdi
    r9 = v6686;

    // 0x141aa1e82: mov rbx, r10
    rbx = v6133;

    // 0x141aa1e85: add r9, rax
    r9 = v6698;

    // 0x141aa1e9d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5994;

    // 0x141aa1eaf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5398;

    // 0x141aa1eb7: mov r8, qword ptr [rbp - 0x78]
    r8 = v2794;

    // 0x141aa1ebb: add rax, r8
    rax = v6763;

    // 0x141aa1ec1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4174;

    // 0x141aa1ecb: sub r9, rdi
    r9 = v6781;

    // 0x141aa1ee5: add r9, rdi
    r9 = v6809;

    // 0x141aa1eec: mov r11, rsi
    r11 = v6440;

    // 0x141aa1eef: add r9, r10
    r9 = v6811;

    // 0x141aa1f0c: add r8, qword ptr [rbp - 0x58]
    r8 = t72;

    // 0x141aa1f10: sub r8, rdi
    r8 = v6858;

    // 0x141aa1f1d: add r9, r8
    r9 = t73;

    // 0x141aa1f25: add r13, rdi
    r13 = v6783;

    // 0x141aa1f35: add rdi, r9
    rdi = v6898;

    // 0x141aa1f58: add rdi, rsi
    rdi = v6931;

    // 0x141aa1f5b: imul rdi, r15
    rdi = v6933;

    // 0x141aa1f74: sub rsi, r8
    rsi = v6945;

    // 0x141aa1f88: sub rsi, r9
    rsi = v6967;

    // 0x141aa1f9c: sub rsi, rcx
    rsi = v6989;

    // 0x141aa1fb3: add rax, r8
    rax = v7033;

    // 0x141aa1fb6: add rax, r9
    rax = v7041;

    // 0x141aa1fb9: add rax, rcx
    rax = v7049;

    // 0x141aa1fbc: add rax, r10
    rax = v7057;

    // 0x141aa1fd7: pop rbp
    rbp = v2057;

    // 0x14038f843: mov rsp, r12
    rsp = v6091;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6083;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6167;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6186;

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
    r9 = v6335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6468;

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
    rdi = v6589;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6720;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038f853: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t74;
    *(uint8_t*)0x7fff001fee4e = t75;
    *(uint8_t*)0x7fff001fee4d = t76;
    *(uint8_t*)0x7fff001fee4c = t77;
    *(uint8_t*)0x7fff001fee4b = t78;
    *(uint8_t*)0x7fff001fee4a = t79;
    *(uint8_t*)0x7fff001fee49 = t80;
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
    *(uint8_t*)0x7fff001fee77 = t81;
    *(uint8_t*)0x7fff001fee76 = t82;
    *(uint8_t*)0x7fff001fee75 = t83;
    *(uint8_t*)0x7fff001fee74 = t84;
    *(uint8_t*)0x7fff001fee73 = t85;
    *(uint8_t*)0x7fff001fee72 = t86;
    *(uint8_t*)0x7fff001fee71 = t87;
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
    *(uint8_t*)0x7fff001fee97 = t88;
    *(uint8_t*)0x7fff001fee96 = t89;
    *(uint8_t*)0x7fff001fee95 = t90;
    *(uint8_t*)0x7fff001fee94 = t91;
    *(uint8_t*)0x7fff001fee93 = t92;
    *(uint8_t*)0x7fff001fee92 = t93;
    *(uint8_t*)0x7fff001fee91 = t94;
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
    *(uint8_t*)0x7fff001feecf = t95;
    *(uint8_t*)0x7fff001feece = t96;
    *(uint8_t*)0x7fff001feecd = t97;
    *(uint8_t*)0x7fff001feecc = t98;
    *(uint8_t*)0x7fff001feecb = t99;
    *(uint8_t*)0x7fff001feeca = t100;
    *(uint8_t*)0x7fff001feec9 = t101;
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
    *(uint8_t*)0x7fff001fee27 = t102;
    *(uint8_t*)0x7fff001fee26 = t103;
    *(uint8_t*)0x7fff001fee25 = t104;
    *(uint8_t*)0x7fff001fee24 = t105;
    *(uint8_t*)0x7fff001fee23 = t106;
    *(uint8_t*)0x7fff001fee22 = t107;
    *(uint8_t*)0x7fff001fee21 = t108;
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
    *(uint8_t*)0x7fff001fef2f = t109;
    *(uint8_t*)0x7fff001fef2e = t110;
    *(uint8_t*)0x7fff001fef2d = t111;
    *(uint8_t*)0x7fff001fef2c = t112;
    *(uint8_t*)0x7fff001fef2b = t113;
    *(uint8_t*)0x7fff001fef2a = t114;
    *(uint8_t*)0x7fff001fef29 = t115;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t116;
    *(uint8_t*)0x7fff001fef3e = t117;
    *(uint8_t*)0x7fff001fef3d = t118;
    *(uint8_t*)0x7fff001fef3c = t119;
    *(uint8_t*)0x7fff001fef3b = t120;
    *(uint8_t*)0x7fff001fef3a = t121;
    *(uint8_t*)0x7fff001fef39 = t122;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t123;
    *(uint8_t*)0x7fff001fef46 = t124;
    *(uint8_t*)0x7fff001fef45 = t125;
    *(uint8_t*)0x7fff001fef44 = t126;
    *(uint8_t*)0x7fff001fef43 = t127;
    *(uint8_t*)0x7fff001fef42 = t128;
    *(uint8_t*)0x7fff001fef41 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef97 = t137;
    *(uint8_t*)0x7fff001fef96 = t138;
    *(uint8_t*)0x7fff001fef95 = t139;
    *(uint8_t*)0x7fff001fef94 = t140;
    *(uint8_t*)0x7fff001fef93 = t141;
    *(uint8_t*)0x7fff001fef92 = t142;
    *(uint8_t*)0x7fff001fef91 = t143;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t144;
    *(uint8_t*)0x7fff001fef9e = t145;
    *(uint8_t*)0x7fff001fef9d = t146;
    *(uint8_t*)0x7fff001fef9c = t147;
    *(uint8_t*)0x7fff001fef9b = t148;
    *(uint8_t*)0x7fff001fef9a = t149;
    *(uint8_t*)0x7fff001fef99 = t150;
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
    *(uint8_t*)0x7fff001fefb7 = t151;
    *(uint8_t*)0x7fff001fefb6 = t152;
    *(uint8_t*)0x7fff001fefb5 = t153;
    *(uint8_t*)0x7fff001fefb4 = t154;
    *(uint8_t*)0x7fff001fefb3 = t155;
    *(uint8_t*)0x7fff001fefb2 = t156;
    *(uint8_t*)0x7fff001fefb1 = t157;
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

    // 0x14044faa8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158d4c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14158d4d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aa11e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t130;
    *(uint8_t*)0x7fff001fee36 = t131;
    *(uint8_t*)0x7fff001fee35 = t132;
    *(uint8_t*)0x7fff001fee34 = t133;
    *(uint8_t*)0x7fff001fee33 = t134;
    *(uint8_t*)0x7fff001fee32 = t135;
    *(uint8_t*)0x7fff001fee31 = t136;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa1201: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141aa1226: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116fc9dc98af5475;

    // 0x141aa122c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x141aa123c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116fc9dc98af5476;

    // 0x141aa1245: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141aa1253: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x141aa1271: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2931;

    // 0x141aa1281: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xb4;
    *(uint8_t*)0x7fff001fee16 = 0x25;
    *(uint8_t*)0x7fff001fee15 = 0x18;
    *(uint8_t*)0x7fff001fee14 = 0x9a;
    *(uint8_t*)0x7fff001fee13 = 0x28;
    *(uint8_t*)0x7fff001fee12 = 0x6a;
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141aa1285: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfba8c638b387ea30;

    // 0x141aa128e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2978;

    // 0x141aa129e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd7f7179a54c248f6;

    // 0x141aa12a4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x141aa1312: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x60;
    *(uint8_t*)0x7fff001fede5 = 0xda;
    *(uint8_t*)0x7fff001fede4 = 0xa0;
    *(uint8_t*)0x7fff001fede3 = 0x55;
    *(uint8_t*)0x7fff001fede2 = 0xc5;
    *(uint8_t*)0x7fff001fede1 = 0x8b;
    *(uint64_t*)0x7fff001fede0 = v3141;

    // 0x141aa1346: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x141aa135c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3239;

    // 0x141aa1363: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3257;

    // 0x141aa13a6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x27;
    *(uint8_t*)0x7fff001fedf6 = 0xc;
    *(uint8_t*)0x7fff001fedf5 = 0x53;
    *(uint8_t*)0x7fff001fedf4 = 0xcd;
    *(uint8_t*)0x7fff001fedf3 = 0xa5;
    *(uint8_t*)0x7fff001fedf2 = 0x9d;
    *(uint8_t*)0x7fff001fedf1 = 0x87;
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x141aa1431: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t158;
    *(uint8_t*)0x7fff001fedd6 = t159;
    *(uint8_t*)0x7fff001fedd5 = t160;
    *(uint8_t*)0x7fff001fedd4 = t161;
    *(uint8_t*)0x7fff001fedd3 = t162;
    *(uint8_t*)0x7fff001fedd2 = t163;
    *(uint8_t*)0x7fff001fedd1 = t164;
    *(uint64_t*)0x7fff001fedd0 = v3363;

    // 0x141aa145a: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t165;
    *(uint8_t*)0x7fff001fedde = t166;
    *(uint8_t*)0x7fff001feddd = t167;
    *(uint8_t*)0x7fff001feddc = t168;
    *(uint8_t*)0x7fff001feddb = t169;
    *(uint8_t*)0x7fff001fedda = t170;
    *(uint8_t*)0x7fff001fedd9 = t171;
    *(uint64_t*)0x7fff001fedd8 = v3472;

    // 0x141aa153a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3732;

    // 0x141aa1563: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x76;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0x2f;
    *(uint8_t*)0x7fff001fed63 = 0xc5;
    *(uint8_t*)0x7fff001fed62 = 0x87;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v3781;

    // 0x141aa15c0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3966;

    // 0x141aa15e1: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4027;

    // 0x141aa15eb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4045;

    // 0x141aa15f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4058;

    // 0x141aa15ff: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4073;

    // 0x141aa160d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4093;

    // 0x141aa1635: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3903;

    // 0x141aa1641: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t172;
    *(uint8_t*)0x7fff001fed46 = t173;
    *(uint8_t*)0x7fff001fed45 = t174;
    *(uint8_t*)0x7fff001fed44 = t175;
    *(uint8_t*)0x7fff001fed43 = t176;
    *(uint8_t*)0x7fff001fed42 = t177;
    *(uint8_t*)0x7fff001fed41 = t178;
    *(uint64_t*)0x7fff001fed40 = v4159;

    // 0x141aa164b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x89;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0x12;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0xfe;
    *(uint8_t*)0x7fff001fed91 = 0x5;
    *(uint64_t*)0x7fff001fed90 = v4174;

    // 0x141aa1656: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t179;
    *(uint8_t*)0x7fff001fed56 = t180;
    *(uint8_t*)0x7fff001fed55 = t181;
    *(uint8_t*)0x7fff001fed54 = t182;
    *(uint8_t*)0x7fff001fed53 = t183;
    *(uint8_t*)0x7fff001fed52 = t184;
    *(uint8_t*)0x7fff001fed51 = t185;
    *(uint64_t*)0x7fff001fed50 = v4187;

    // 0x141aa1664: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t186;
    *(uint8_t*)0x7fff001fed3e = t187;
    *(uint8_t*)0x7fff001fed3d = t188;
    *(uint8_t*)0x7fff001fed3c = t189;
    *(uint8_t*)0x7fff001fed3b = t190;
    *(uint8_t*)0x7fff001fed3a = t191;
    *(uint8_t*)0x7fff001fed39 = t192;
    *(uint64_t*)0x7fff001fed38 = v4200;

    // 0x141aa1679: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t193;
    *(uint8_t*)0x7fff001fed36 = t194;
    *(uint8_t*)0x7fff001fed35 = t195;
    *(uint8_t*)0x7fff001fed34 = t196;
    *(uint8_t*)0x7fff001fed33 = t197;
    *(uint8_t*)0x7fff001fed32 = t198;
    *(uint8_t*)0x7fff001fed31 = t199;
    *(uint64_t*)0x7fff001fed30 = v4215;

    // 0x141aa168e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t200;
    *(uint8_t*)0x7fff001fed76 = t201;
    *(uint8_t*)0x7fff001fed75 = t202;
    *(uint8_t*)0x7fff001fed74 = t203;
    *(uint8_t*)0x7fff001fed73 = t204;
    *(uint8_t*)0x7fff001fed72 = t205;
    *(uint8_t*)0x7fff001fed71 = t206;
    *(uint64_t*)0x7fff001fed70 = v4230;

    // 0x141aa169c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t207;
    *(uint8_t*)0x7fff001fed9e = t208;
    *(uint8_t*)0x7fff001fed9d = t209;
    *(uint8_t*)0x7fff001fed9c = t210;
    *(uint8_t*)0x7fff001fed9b = t211;
    *(uint8_t*)0x7fff001fed9a = t212;
    *(uint8_t*)0x7fff001fed99 = t213;
    *(uint64_t*)0x7fff001fed98 = v4243;

    // 0x141aa16aa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t214;
    *(uint8_t*)0x7fff001fed2e = t215;
    *(uint8_t*)0x7fff001fed2d = t216;
    *(uint8_t*)0x7fff001fed2c = t217;
    *(uint8_t*)0x7fff001fed2b = t218;
    *(uint8_t*)0x7fff001fed2a = t219;
    *(uint8_t*)0x7fff001fed29 = t220;
    *(uint64_t*)0x7fff001fed28 = v4256;

    // 0x141aa16c3: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x141aa1708: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x141aa1796: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x141aa17cd: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4569;

    // 0x141aa182d: cmp rax, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa186e: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = v4569;

    // 0x141aa1876: cmp rdx, r10
    *(bytes<0>*)<sym> = v4611;

    // 0x141aa188c: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fed8f = t221;
    *(uint8_t*)0x7fff001fed8e = t222;
    *(uint8_t*)0x7fff001fed8d = t223;
    *(uint8_t*)0x7fff001fed8c = t224;
    *(uint8_t*)0x7fff001fed8b = t225;
    *(uint8_t*)0x7fff001fed8a = t226;
    *(uint8_t*)0x7fff001fed89 = t227;
    *(uint64_t*)0x7fff001fed88 = v4817;

    // 0x141aa18a7: cmp r11, r15
    *(bytes<0>*)<sym> = v4675;

    // 0x141aa18be: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x27;
    *(uint8_t*)0x7fff001fedfe = 0x3a;
    *(uint8_t*)0x7fff001fedfd = 0x66;
    *(uint8_t*)0x7fff001fedfc = 0xe6;
    *(uint8_t*)0x7fff001fedfb = 0x2b;
    *(uint8_t*)0x7fff001fedfa = 0x2f;
    *(uint8_t*)0x7fff001fedf9 = 0xa2;
    *(uint64_t*)0x7fff001fedf8 = v4913;

    // 0x141aa18fb: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x27;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0xe6;
    *(uint8_t*)0x7fff001ff00b = 0x2b;
    *(uint8_t*)0x7fff001ff00a = 0x2f;
    *(uint8_t*)0x7fff001ff009 = 0xa2;
    *(uint64_t*)0x7fff001ff008 = v4975;

    // 0x141aa190d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd7f7179a54c248f5;

    // 0x141aa1a68: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4874cf4622a9497;

    // 0x141aa1a75: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5398;

    // 0x141aa1aed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x141aa1b4d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t228;
    *(uint8_t*)0x7fff001fedde = t229;
    *(uint8_t*)0x7fff001feddd = t230;
    *(uint8_t*)0x7fff001feddc = t231;
    *(uint8_t*)0x7fff001feddb = t232;
    *(uint8_t*)0x7fff001fedda = t233;
    *(uint8_t*)0x7fff001fedd9 = t234;
    *(uint64_t*)0x7fff001fedd8 = v5666;

    // 0x141aa1c14: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x90;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xc3;
    *(uint8_t*)0x7fff001fedcc = 0x2c;
    *(uint8_t*)0x7fff001fedcb = 0x27;
    *(uint8_t*)0x7fff001fedca = 0x15;
    *(uint8_t*)0x7fff001fedc9 = 0x2c;
    *(uint64_t*)0x7fff001fedc8 = v5892;

    // 0x141aa1c3e: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5469;

    // 0x141aa1c63: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5994;

    // 0x141aa1c99: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x90;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0xc3;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x27;
    *(uint8_t*)0x7fff001fee42 = 0x15;
    *(uint8_t*)0x7fff001fee41 = 0x2c;
    *(uint64_t*)0x7fff001fee40 = v5892;

    // 0x141aa1c9d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
    *(uint64_t*)0x7fff001fee48 = v6083;

    // 0x141aa1cd6: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
    *(uint64_t*)0x7fff001fee70 = v6167;

    // 0x141aa1ce2: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v6186;

    // 0x141aa1d1e: or ebx, r11d
    *(bytes<0>*)<sym> = t256;

    // 0x141aa1d21: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6235;

    // 0x141aa1d24: adc eax, r11d
    *(bytes<0>*)<sym> = t257;

    // 0x141aa1d2a: cmp rcx, r8
    *(bytes<0>*)<sym> = v6235;

    // 0x141aa1d2d: sbb eax, ebx
    *(bytes<0>*)<sym> = t258;

    // 0x141aa1d47: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v6335;

    // 0x141aa1db4: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x27;
    *(uint8_t*)0x7fff001fef36 = 0x3a;
    *(uint8_t*)0x7fff001fef35 = 0x66;
    *(uint8_t*)0x7fff001fef34 = 0xe6;
    *(uint8_t*)0x7fff001fef33 = 0x2b;
    *(uint8_t*)0x7fff001fef32 = 0x2f;
    *(uint8_t*)0x7fff001fef31 = 0xa2;
    *(uint64_t*)0x7fff001fef30 = v6468;

    // 0x141aa1e25: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v6589;

    // 0x141aa1e88: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6720;

    // 0x141aa1ef2: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0x68;
    *(uint8_t*)0x7fff001fefdc = 0x98;
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0xb;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v6825;

    // 0x141aa1f38: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x43;
    *(uint8_t*)0x7fff001fefe6 = 0xda;
    *(uint8_t*)0x7fff001fefe5 = 0x32;
    *(uint8_t*)0x7fff001fefe4 = 0x3f;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x93;
    *(uint8_t*)0x7fff001fefe1 = 0x8c;
    *(uint64_t*)0x7fff001fefe0 = v6906;

    // 0x14038f846: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14038f84b;

    // 0x14038f853: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14038f857;

    // 0x273a66e62b2fba7e: add byte ptr [rax], al
    *(uint8_t*)0x273a66e62b2fa27a = 0x6e;
```
