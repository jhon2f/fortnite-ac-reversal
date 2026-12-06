# Devirtualized pseudocode — chain bdll_180398b2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398b2b` |
| seed | `0xf45454f0c58e7a3f` |
| insns_emulated | `1021` |
| expected_insns | `15425` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x18039e6f2)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18039e6f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 891 |
| raw mem_writes | 1119 |
| stmts after lifting | 2010 |
| constant-only writes before fold | 1321 |
| constant-only writes after fold  | 1321 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0xc3d51643616beee4
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18039e6f2
```

## CSE common sub-expressions

```
    t1 = (v3103 ^ v3075)
    t2 = (v4519 ^ v4517)
    t3 = (v4521 * v4517)
    t4 = (v4532 >> 0x3c)
    t5 = (v4541 >> 0x20)
    t6 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
    t7 = (v4550 ^ v4528)
    t8 = (v4583 * v4517)
    t9 = (v4596 ^ v4594)
   t10 = (v4598 * v4594)
   t11 = (v4609 >> 0x3c)
   t12 = (v4618 >> 0x20)
   t13 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t14 = (v4627 ^ v4605)
   t15 = (v4634 * v4594)
   t16 = (v4590 ^ v4641)
   t17 = (v4654 ^ v4652)
   t18 = (v4656 * v4652)
   t19 = (v4667 >> 0x3c)
   t20 = (v4676 >> 0x20)
   t21 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t22 = (v4692 ^ v4645)
   t23 = (v4685 ^ v4663)
   t24 = (v4701 * v4652)
   t25 = (v4708 ^ v4641)
   t26 = (v4719 ^ v4712)
   t27 = (v4721 | v4694)
   t28 = concat(0x0, ((v4783 == 1) ? 0x1 : 0x0))
   t29 = (v4789 ^ v4787)
   t30 = (v4791 * v4787)
   t31 = (v4802 >> 0x3c)
   t32 = (v4811 >> 0x20)
   t33 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t34 = (v4820 ^ v4798)
   t35 = (v4827 * v4787)
   t36 = (v4834 ^ v4641)
   t37 = concat(0x0, ((v4860 == 1) ? 0x1 : 0x0))
   t38 = (v3075 ^ v4866)
   t39 = (v4868 * v4866)
   t40 = (v4879 >> 0x3c)
   t41 = (v4888 >> 0x20)
   t42 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
   t43 = zext<?>(v4904)
   t44 = (v4897 ^ v4875)
   t45 = (v4923 * v4866)
   t46 = (v4930 ^ v4641)
   t47 = (v5062 + v4974)
   t48 = (v5072 * v4905)
   t49 = -(v5080)
   t50 = (v5092 + v5084)
   t51 = (v5455 + v5084)
   t52 = (v5520 + v5470)
   t53 = (v5084 + v5541)
   t54 = (v5609 + v5601)
   t55 = (v5619 + v5080)
   t56 = (v5651 + v5643)
   t57 = (v5772 * v5774)
   t58 = (v5780 * v5776)
   t59 = (v5782 + v5774)
   t60 = (v5866 * v5776)
   t61 = (v5872 - v5774)
   t62 = -(v6187)
   t63 = -(v6201)
   t64 = (v6209 * v5770)
   t65 = (v6221 - v6201)
   t66 = (v6201 + v6217)
   t67 = (v6223 - v6217)
   t68 = -(v6267)
   t69 = (v6934 - v6966)
   t70 = (v6962 - v6982)
   t71 = (v6990 * v7000)
   t72 = (v6953 - v6998)
   t73 = -(v6998)
   t74 = (v6998 + v7002)
   t75 = (v7041 - v7002)
   t76 = (v7068 - v7002)
   t77 = -(v7146)
   t78 = -(v7222)
   t79 = (v7326 * v7322)
   t80 = (v7328 + v7318)
   t81 = (v7348 * v7322)
   t82 = (v7350 + v7340)
   t83 = (v7588 + v4974)
   t84 = (v7590 + v7606)
   t85 = (v7614 * v7000)
   t86 = (v7622 - v7630)
   t87 = (v7642 + v7634)
   t88 = (v7666 + v7630)
   t89 = (v7682 + v7674)
   t90 = (v7743 * v7000)
   t91 = -(v7751)
   t92 = (v7763 + v7755)
   t93 = (v7785 + v7777)
   t94 = (v7809 + v7807)
   t95 = (v7823 + v7751)
   t96 = (v7857 + v5685)
   t97 = (v7875 + v7873)
   t98 = extract<63:56>(v2059)
   t99 = extract<55:48>(v2059)
  t100 = extract<47:40>(v2059)
  t101 = extract<39:32>(v2059)
  t102 = extract<31:24>(v2059)
  t103 = extract<23:16>(v2059)
  t104 = extract<15:8>(v2059)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2054)
  t141 = extract<55:48>(v2054)
  t142 = extract<47:40>(v2054)
  t143 = extract<39:32>(v2054)
  t144 = extract<31:24>(v2054)
  t145 = extract<23:16>(v2054)
  t146 = extract<15:8>(v2054)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2247)
  t155 = extract<55:48>(v2247)
  t156 = extract<47:40>(v2247)
  t157 = extract<39:32>(v2247)
  t158 = extract<31:24>(v2247)
  t159 = extract<23:16>(v2247)
  t160 = extract<15:8>(v2247)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2805)
  t183 = extract<55:48>(v2805)
  t184 = extract<47:40>(v2805)
  t185 = extract<39:32>(v2805)
  t186 = extract<31:24>(v2805)
  t187 = extract<23:16>(v2805)
  t188 = extract<15:8>(v2805)
  t189 = extract<63:56>(v2818)
  t190 = extract<55:48>(v2818)
  t191 = extract<47:40>(v2818)
  t192 = extract<39:32>(v2818)
  t193 = extract<31:24>(v2818)
  t194 = extract<23:16>(v2818)
  t195 = extract<15:8>(v2818)
  t196 = extract<63:56>(v3021)
  t197 = extract<55:48>(v3021)
  t198 = extract<47:40>(v3021)
  t199 = extract<39:32>(v3021)
  t200 = extract<31:24>(v3021)
  t201 = extract<23:16>(v3021)
  t202 = extract<15:8>(v3021)
  t203 = extract<63:56>(v3034)
  t204 = extract<55:48>(v3034)
  t205 = extract<47:40>(v3034)
  t206 = extract<39:32>(v3034)
  t207 = extract<31:24>(v3034)
  t208 = extract<23:16>(v3034)
  t209 = extract<15:8>(v3034)
  t210 = extract<63:56>(v3049)
  t211 = extract<55:48>(v3049)
  t212 = extract<47:40>(v3049)
  t213 = extract<39:32>(v3049)
  t214 = extract<31:24>(v3049)
  t215 = extract<23:16>(v3049)
  t216 = extract<15:8>(v3049)
  t217 = extract<63:56>(v3332)
  t218 = extract<55:48>(v3332)
  t219 = extract<47:40>(v3332)
  t220 = extract<39:32>(v3332)
  t221 = extract<31:24>(v3332)
  t222 = extract<23:16>(v3332)
  t223 = extract<15:8>(v3332)
  t224 = (v4838 - v4845)
  t225 = (extract<31:0>(v4864) & extract<31:0>(v4785))
  t226 = extract<63:56>(v4905)
  t227 = extract<55:48>(v4905)
  t228 = extract<47:40>(v4905)
  t229 = extract<39:32>(v4905)
  t230 = extract<31:24>(v4904)
  t231 = extract<23:16>(v4904)
  t232 = extract<15:8>(v4904)
  t233 = extract<63:56>(v4974)
  t234 = extract<55:48>(v4974)
  t235 = extract<47:40>(v4974)
  t236 = extract<39:32>(v4974)
  t237 = extract<31:24>(v4974)
  t238 = extract<23:16>(v4974)
  t239 = extract<15:8>(v4974)
  t240 = extract<63:56>(v5685)
  t241 = extract<55:48>(v5685)
  t242 = extract<47:40>(v5685)
  t243 = extract<39:32>(v5685)
  t244 = extract<31:24>(v5685)
  t245 = extract<23:16>(v5685)
  t246 = extract<15:8>(v5685)
  t247 = extract<63:56>(v6162)
  t248 = extract<55:48>(v6162)
  t249 = extract<47:40>(v6162)
  t250 = extract<39:32>(v6162)
  t251 = extract<31:24>(v6162)
  t252 = extract<23:16>(v6162)
  t253 = extract<15:8>(v6162)
  t254 = extract<63:56>(v6825)
  t255 = extract<55:48>(v6825)
  t256 = extract<47:40>(v6825)
  t257 = extract<39:32>(v6825)
  t258 = extract<31:24>(v6825)
  t259 = extract<23:16>(v6825)
  t260 = extract<15:8>(v6825)
  t261 = extract<63:56>(v6851)
  t262 = extract<55:48>(v6851)
  t263 = extract<47:40>(v6851)
  t264 = extract<39:32>(v6851)
  t265 = extract<31:24>(v6851)
  t266 = extract<23:16>(v6851)
  t267 = extract<15:8>(v6851)
  t268 = extract<63:56>(v6287)
  t269 = extract<55:48>(v6287)
  t270 = extract<47:40>(v6287)
  t271 = extract<39:32>(v6287)
  t272 = extract<31:24>(v6287)
  t273 = extract<23:16>(v6287)
  t274 = extract<15:8>(v6287)
  t275 = extract<63:56>(v7203)
  t276 = extract<55:48>(v7203)
  t277 = extract<47:40>(v7203)
  t278 = extract<39:32>(v7203)
  t279 = extract<31:24>(v7203)
  t280 = extract<23:16>(v7203)
  t281 = extract<15:8>(v7203)
  t282 = extract<63:56>(v7293)
  t283 = extract<55:48>(v7293)
  t284 = extract<47:40>(v7293)
  t285 = extract<39:32>(v7293)
  t286 = extract<31:24>(v7293)
  t287 = extract<23:16>(v7293)
  t288 = extract<15:8>(v7293)
  t289 = extract<63:56>(v7366)
  t290 = extract<55:48>(v7366)
  t291 = extract<47:40>(v7366)
  t292 = extract<39:32>(v7366)
  t293 = extract<31:24>(v7366)
  t294 = extract<23:16>(v7366)
  t295 = extract<15:8>(v7366)
  t296 = extract<63:56>(v7698)
  t297 = extract<55:48>(v7698)
  t298 = extract<47:40>(v7698)
  t299 = extract<39:32>(v7698)
  t300 = extract<31:24>(v7698)
  t301 = extract<23:16>(v7698)
  t302 = extract<15:8>(v7698)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801df135: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18168648b: mov rbp, rsp
    rbp = v2770;

    // 0x181686495: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816864a0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816864a9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816864b2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816864be: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816864d0: mov rcx, rdx
    rcx = v2844;

    // 0x1816864d3: mov rdi, rdx
    rdi = v2844;

    // 0x1816864eb: mov rsi, rcx
    rsi = v2896;

    // 0x1816864f2: or rax, rsi
    rax = v2850;

    // 0x1816864f5: mov rsi, rdi
    rsi = v2859;

    // 0x18168651d: or rax, rdi
    rax = v2969;

    // 0x181686520: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x181686544: mov rcx, rsi
    rcx = v2999;

    // 0x181686547: mov r8, rsi
    r8 = v2999;

    // 0x181686551: mov r11, rdx
    r11 = v2997;

    // 0x18168655c: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181686565: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181686574: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18168657c: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18168658b: mov rsi, r12
    rsi = v2673;

    // 0x181686595: mov r12, qword ptr [r12 + 0x178]
    r12 = v2057;

    // 0x1816865b9: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v2247;

    // 0x1816865c3: mov rdi, r9
    rdi = v3047;

    // 0x1816865ca: mov rbx, r8
    rbx = v3003;

    // 0x1816865da: mov rdx, r10
    rdx = v2983;

    // 0x1816865f4: mov r8, r11
    r8 = v3017;

    // 0x18168660f: mov r13, rdx
    r13 = v3134;

    // 0x18168662d: mov r14, r15
    r14 = v3178;

    // 0x181686630: xor r14, rbx
    r14 = v3220;

    // 0x181686637: mov rcx, r14
    rcx = v3231;

    // 0x18168663e: mov rdi, r14
    rdi = v3231;

    // 0x181686645: shr rdi, cl
    rdi = v3246;

    // 0x181686666: mov r14, r15
    r14 = v3178;

    // 0x181686669: xor r14, rbx
    r14 = v3281;

    // 0x181686670: mov rcx, r14
    rcx = v3292;

    // 0x181686677: mov rax, r14
    rax = v3292;

    // 0x181686688: xor rsi, r12
    rsi = t1;

    // 0x181686695: mov rsi, rax
    rsi = v3328;

    // 0x1816866b7: mov rbx, r15
    rbx = v3178;

    // 0x1816866ba: xor rbx, rdi
    rbx = v3385;

    // 0x1816866c1: mov rcx, rbx
    rcx = v3396;

    // 0x1816866c8: mov r14, rbx
    r14 = v3396;

    // 0x181686704: mov rbx, r15
    rbx = v3178;

    // 0x181686707: xor rbx, rax
    rbx = v3484;

    // 0x18168670e: mov rcx, rbx
    rcx = v3495;

    // 0x181686715: mov r14, rbx
    r14 = v3495;

    // 0x18168675d: imul r11, rax
    r11 = v3262;

    // 0x181686780: mov rsi, r13
    rsi = v3189;

    // 0x18168678d: mov r10, r15
    r10 = v3178;

    // 0x18168679a: mov rcx, r15
    rcx = v3178;

    // 0x1816867b6: mov r11, rdx
    r11 = v3635;

    // 0x1816867bd: mov rbx, rdx
    rbx = v3635;

    // 0x1816867c6: mov r14, r15
    r14 = v3178;

    // 0x1816867c9: sub r14, rdx
    r14 = v3752;

    // 0x1816867cc: mov rdi, r14
    rdi = v3754;

    // 0x1816867ea: add r14, r10
    r14 = v3813;

    // 0x181686806: mov rbx, r15
    rbx = v3178;

    // 0x18168680f: sub rdx, r15
    rdx = v3635;

    // 0x181686852: or rax, rdi
    rax = v3764;

    // 0x18168685f: mov rdi, rax
    rdi = v4017;

    // 0x181686862: xor rdi, r15
    rdi = v4024;

    // 0x181686869: mov rcx, rdi
    rcx = v4035;

    // 0x181686870: mov r10, rdi
    r10 = v4035;

    // 0x181686887: mov r11, rax
    r11 = v4017;

    // 0x18168688a: xor r11, r13
    r11 = v4071;

    // 0x181686891: mov rcx, r11
    rcx = v4082;

    // 0x181686898: mov rdi, r11
    rdi = v4082;

    // 0x18168689f: shr rdi, cl
    rdi = v4097;

    // 0x1816868ba: mov r15, rax
    r15 = v4017;

    // 0x1816868bd: xor r15, r11
    r15 = v4133;

    // 0x1816868c4: mov rcx, r15
    rcx = v4144;

    // 0x1816868cb: mov r13, r15
    r13 = v4144;

    // 0x181686906: xor rax, r11
    rax = v4216;

    // 0x18168690d: mov rcx, rax
    rcx = v4225;

    // 0x181686914: mov r15, rax
    r15 = v4225;

    // 0x181686943: mov r13, rsi
    r13 = v3646;

    // 0x181686952: mov rax, rcx
    rax = v4331;

    // 0x181686955: mov r10, rcx
    r10 = v4331;

    // 0x18168697f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3017;

    // 0x18168698a: add rcx, r8
    rcx = v4359;

    // 0x18168699b: mov rdx, r15
    rdx = v4409;

    // 0x1816869a2: mov rcx, r15
    rcx = v4409;

    // 0x1816869e8: mov r8, r12
    r8 = v3075;

    // 0x1816869eb: xor r8, rax
    r8 = t2;

    // 0x1816869ee: imul r8, rax
    r8 = t3;

    // 0x1816869f2: mov rcx, r8
    rcx = v4528;

    // 0x1816869f5: shr rcx, 0x3c
    rcx = t4;

    // 0x1816869f9: mov rsi, r8
    rsi = v4528;

    // 0x1816869fc: shr rsi, 0x20
    rsi = t5;

    // 0x181686a00: shr rsi, cl
    rsi = t6;

    // 0x181686a0d: xor rsi, r8
    rsi = t7;

    // 0x181686a10: imul rsi, rax
    rsi = t8;

    // 0x181686a1e: mov rdi, r12
    rdi = v3075;

    // 0x181686a21: xor rdi, rax
    rdi = t9;

    // 0x181686a24: imul rdi, rax
    rdi = t10;

    // 0x181686a28: mov rcx, rdi
    rcx = v4605;

    // 0x181686a2b: shr rcx, 0x3c
    rcx = t11;

    // 0x181686a2f: mov rdx, rdi
    rdx = v4605;

    // 0x181686a32: shr rdx, 0x20
    rdx = t12;

    // 0x181686a36: shr rdx, cl
    rdx = t13;

    // 0x181686a39: xor rdx, rdi
    rdx = t14;

    // 0x181686a3c: imul rdx, rax
    rdx = t15;

    // 0x181686a40: xor rsi, rdx
    rsi = t16;

    // 0x181686a4d: mov rdi, r12
    rdi = v3075;

    // 0x181686a50: xor rdi, rax
    rdi = t17;

    // 0x181686a53: imul rdi, rax
    rdi = t18;

    // 0x181686a57: mov rcx, rdi
    rcx = v4663;

    // 0x181686a5a: shr rcx, 0x3c
    rcx = t19;

    // 0x181686a5e: mov r8, rdi
    r8 = v4663;

    // 0x181686a61: shr r8, 0x20
    r8 = t20;

    // 0x181686a65: shr r8, cl
    r8 = t21;

    // 0x181686a72: xor rcx, rsi
    rcx = t22;

    // 0x181686a75: xor r8, rdi
    r8 = t23;

    // 0x181686a78: imul r8, rax
    r8 = t24;

    // 0x181686a7c: xor r8, rdx
    r8 = t25;

    // 0x181686a89: xor rax, r8
    rax = t26;

    // 0x181686ab2: mov r9, rsi
    r9 = v4741;

    // 0x181686abb: or rax, rcx
    rax = t27;

    // 0x181686abe: sete sil
    rsi = t28;

    // 0x181686acc: mov rdi, r12
    rdi = v3075;

    // 0x181686acf: xor rdi, rax
    rdi = t29;

    // 0x181686ad2: imul rdi, rax
    rdi = t30;

    // 0x181686ad6: mov rcx, rdi
    rcx = v4798;

    // 0x181686ad9: shr rcx, 0x3c
    rcx = t31;

    // 0x181686add: mov r8, rdi
    r8 = v4798;

    // 0x181686ae0: shr r8, 0x20
    r8 = t32;

    // 0x181686ae4: shr r8, cl
    r8 = t33;

    // 0x181686ae7: xor r8, rdi
    r8 = t34;

    // 0x181686aea: imul r8, rax
    r8 = t35;

    // 0x181686aee: xor r8, rdx
    r8 = t36;

    // 0x181686b00: sete cl
    rcx = t37;

    // 0x181686b03: mov rdi, rcx
    rdi = v4862;

    // 0x181686b10: xor r12, rax
    r12 = t38;

    // 0x181686b13: imul r12, rax
    r12 = t39;

    // 0x181686b17: mov rcx, r12
    rcx = v4875;

    // 0x181686b1a: shr rcx, 0x3c
    rcx = t40;

    // 0x181686b1e: mov r8, r12
    r8 = v4875;

    // 0x181686b21: shr r8, 0x20
    r8 = t41;

    // 0x181686b25: shr r8, cl
    r8 = t42;

    // 0x181686b28: and edi, esi
    rdi = t43;

    // 0x181686b2e: xor r8, r12
    r8 = t44;

    // 0x181686b31: imul r8, rax
    r8 = t45;

    // 0x181686b3f: mov rsi, r15
    rsi = v4409;

    // 0x181686b42: xor rsi, rax
    rsi = v4934;

    // 0x181686b49: mov rcx, rsi
    rcx = v4945;

    // 0x181686b50: mov r12, rsi
    r12 = v4945;

    // 0x181686b5a: xor r8, rdx
    r8 = t46;

    // 0x181686b75: mov rdx, r15
    rdx = v4409;

    // 0x181686b78: xor rdx, rax
    rdx = v5003;

    // 0x181686b7f: mov rcx, rdx
    rcx = v5014;

    // 0x181686b86: mov rsi, rdx
    rsi = v5014;

    // 0x181686ba1: mov r11, r9
    r11 = v4758;

    // 0x181686bb2: add rdx, r8
    rdx = t47;

    // 0x181686bb5: add rdx, r11
    rdx = v5064;

    // 0x181686bb8: imul rdx, rdi
    rdx = t48;

    // 0x181686bbc: sub r11, rdx
    r11 = t49;

    // 0x181686bc9: add r9, r11
    r9 = t50;

    // 0x181686bd3: mov rcx, rbx
    rcx = v4393;

    // 0x181686be4: mov r8, rbx
    r8 = v4393;

    // 0x181686bee: or rax, rdi
    rax = v5117;

    // 0x181686c1e: mov rsi, r15
    rsi = v4409;

    // 0x181686c21: xor rsi, rax
    rsi = v5216;

    // 0x181686c28: mov rcx, rsi
    rcx = v5227;

    // 0x181686c2f: mov rdi, rsi
    rdi = v5227;

    // 0x181686c65: mov rsi, r15
    rsi = v4409;

    // 0x181686c68: xor rsi, rax
    rsi = v5302;

    // 0x181686c6f: mov rcx, rsi
    rcx = v5313;

    // 0x181686c76: mov rdi, rsi
    rdi = v5313;

    // 0x181686c90: mov r13, rbx
    r13 = v4393;

    // 0x181686cb5: mov r8, r15
    r8 = v4409;

    // 0x181686cb8: xor r8, rax
    r8 = v5404;

    // 0x181686cbf: mov rcx, r8
    rcx = v5415;

    // 0x181686cc6: mov rdi, r8
    rdi = v5415;

    // 0x181686cda: add rdi, r11
    rdi = t51;

    // 0x181686cdd: sub rdi, r9
    rdi = v5462;

    // 0x181686cea: mov r10, qword ptr [rbp - 0x78]
    r10 = v3178;

    // 0x181686cee: mov r8, r10
    r8 = v5480;

    // 0x181686cf1: xor r8, rax
    r8 = v5478;

    // 0x181686cf8: mov rcx, r8
    rcx = v5491;

    // 0x181686cff: mov r12, r8
    r12 = v5491;

    // 0x181686d13: add rcx, rdi
    rcx = t52;

    // 0x181686d32: mov rsi, rax
    rsi = v5561;

    // 0x181686d3c: add r11, r12
    r11 = t53;

    // 0x181686d3f: sub r11, r9
    r11 = v5585;

    // 0x181686d42: sub r11, rcx
    r11 = v5593;

    // 0x181686d4f: add rax, r11
    rax = t54;

    // 0x181686d52: add r14, qword ptr [rbp - 0xa0]
    r14 = v2792;

    // 0x181686d59: add r14, rdx
    r14 = t55;

    // 0x181686d5c: add r14, r9
    r14 = v5627;

    // 0x181686d5f: add r14, rcx
    r14 = v5635;

    // 0x181686d6c: add rdx, r14
    rdx = t56;

    // 0x181686d6f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3599;

    // 0x181686d7e: add rdx, rax
    rdx = v5653;

    // 0x181686d85: mov rax, qword ptr [rbp - 0x98]
    rax = v2844;

    // 0x181686d8c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x181686d90: sub rdx, rax
    rdx = v5706;

    // 0x181686d93: or rsi, rcx
    rsi = v5663;

    // 0x181686d96: mov rcx, rsi
    rcx = v5716;

    // 0x181686d99: mov r12, rsi
    r12 = v5716;

    // 0x181686d9c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5159;

    // 0x181686da0: or rcx, rbx
    rcx = v5727;

    // 0x181686dae: add rdx, rax
    rdx = v5704;

    // 0x181686db5: mov r14, qword ptr [rbp - 0x58]
    r14 = v4905;

    // 0x181686db9: mov rsi, r14
    rsi = v5770;

    // 0x181686dbc: mov r11, qword ptr [rbp - 0x28]
    r11 = v2818;

    // 0x181686dc0: imul rsi, r11
    rsi = t57;

    // 0x181686dce: imul rax, rsi
    rax = t58;

    // 0x181686dd2: add rax, r11
    rax = t59;

    // 0x181686ddd: mov rdi, rcx
    rdi = v5794;

    // 0x181686de0: or rdi, rdx
    rdi = v5796;

    // 0x181686de6: lea r8, [rcx + rdx]
    r8 = v5796;

    // 0x181686df4: add rcx, rdi
    rcx = v5807;

    // 0x181686e0f: imul rdi, rsi
    rdi = t60;

    // 0x181686e13: mov rsi, rdi
    rsi = v5868;

    // 0x181686e16: mov r13, rdi
    r13 = v5868;

    // 0x181686e19: sub rsi, r11
    rsi = t61;

    // 0x181686e2d: add rcx, rsi
    rcx = v5876;

    // 0x181686e30: add rcx, r9
    rcx = v5900;

    // 0x181686e3b: add rax, rcx
    rax = v5786;

    // 0x181686e41: mov rdi, r8
    rdi = v5928;

    // 0x181686e44: or rdi, rdx
    rdi = v5796;

    // 0x181686e4a: add rdi, r8
    rdi = v5939;

    // 0x181686e54: add r8, rdx
    r8 = v5796;

    // 0x181686e6f: add rdi, r9
    rdi = v6004;

    // 0x181686e72: add rdi, rsi
    rdi = v5876;

    // 0x181686e75: sub rdi, rcx
    rdi = v6026;

    // 0x181686e78: sub r13, rcx
    r13 = v5874;

    // 0x181686e80: add rax, rdi
    rax = v5920;

    // 0x181686e83: sub r13, rdi
    r13 = v6042;

    // 0x181686e86: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4473;

    // 0x181686e8a: mov rcx, rdi
    rcx = v6070;

    // 0x181686e91: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4453;

    // 0x181686e98: lea rsi, [r8 + rcx]
    rsi = v6081;

    // 0x181686e9c: mov r10, qword ptr [rbp - 8]
    r10 = v4564;

    // 0x181686ea0: mov rcx, r10
    rcx = v6085;

    // 0x181686eb4: or rsi, rcx
    rsi = v6098;

    // 0x181686ec6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4301;

    // 0x181686ed3: add r13, rax
    r13 = v6054;

    // 0x181686eeb: mov rax, qword ptr [rbp - 0x30]
    rax = v3021;

    // 0x181686eef: sub rsi, rax
    rsi = t62;

    // 0x181686ef7: add rax, rsi
    rax = v6187;

    // 0x181686efa: sub rdx, rax
    rdx = t63;

    // 0x181686efd: imul rdx, r14
    rdx = t64;

    // 0x181686f01: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3332;

    // 0x181686f08: sub rcx, rax
    rcx = t65;

    // 0x181686f0b: add rax, rdx
    rax = t66;

    // 0x181686f0e: sub rcx, rdx
    rcx = t67;

    // 0x181686f11: add rdx, rsi
    rdx = v6217;

    // 0x181686f18: add rax, rcx
    rax = v6231;

    // 0x181686f1b: add rdx, rcx
    rdx = v6247;

    // 0x181686f1e: neg rdx
    rdx = t68;

    // 0x181686f25: add rdx, rax
    rdx = v6259;

    // 0x181686f2b: mov r9, r8
    r9 = v6081;

    // 0x181686f37: mov rax, qword ptr [rbp - 0xd8]
    rax = v4429;

    // 0x181686f9e: mov r8, r10
    r8 = v6085;

    // 0x181686fd5: and r13d, edi
    r13 = 0x0;

    // 0x181686fdc: or rcx, rdi
    rcx = v6418;

    // 0x181686fe6: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4728;

    // 0x18168702a: mov r11, r8
    r11 = v6645;

    // 0x181687045: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x18168704c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5685;

    // 0x181687054: mov r10, qword ptr [rbp - 0x38]
    r10 = v5751;

    // 0x18168705d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6162;

    // 0x181687078: mov rdx, r11
    rdx = v6776;

    // 0x181687093: or rcx, rdx
    rcx = v6920;

    // 0x181687096: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3890;

    // 0x1816870b8: imul rax, rcx
    rax = v6960;

    // 0x1816870bc: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3034;

    // 0x1816870c3: sub rcx, rdx
    rcx = t69;

    // 0x1816870c6: mov r10, qword ptr [rbp - 0x80]
    r10 = v4741;

    // 0x1816870ce: add rdx, rcx
    rdx = v6966;

    // 0x1816870d1: sub rax, rdx
    rax = t70;

    // 0x1816870d4: mov rsi, rdx
    rsi = v6982;

    // 0x1816870d7: mov r9, qword ptr [rbp - 0x58]
    r9 = v4905;

    // 0x1816870db: imul rax, r9
    rax = t71;

    // 0x1816870e3: mov r8, qword ptr [rbp - 0x110]
    r8 = v3959;

    // 0x1816870f4: sub rdi, rsi
    rdi = t72;

    // 0x1816870f7: add rdi, rdx
    rdi = v7033;

    // 0x1816870fa: mov rdx, r8
    rdx = v7014;

    // 0x181687101: mov r8, qword ptr [rbp - 0x118]
    r8 = v3909;

    // 0x181687108: sub r8, rsi
    r8 = t73;

    // 0x18168710b: add r8, rdx
    r8 = v7060;

    // 0x18168710e: lea rdx, [rsi + rax]
    rdx = t74;

    // 0x181687112: sub rdi, rax
    rdi = t75;

    // 0x181687115: sub r8, rax
    r8 = t76;

    // 0x181687118: add rax, rcx
    rax = v7002;

    // 0x18168711b: mov r14, qword ptr [rbp - 0x90]
    r14 = v5117;

    // 0x181687126: add rdx, rdi
    rdx = v7076;

    // 0x181687129: sub r8, rdi
    r8 = v7086;

    // 0x18168712c: add rax, rdi
    rax = v7094;

    // 0x18168712f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5146;

    // 0x181687137: add rdx, r8
    rdx = v7108;

    // 0x18168713a: add rax, r8
    rax = v7124;

    // 0x181687147: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4301;

    // 0x18168714e: neg rax
    rax = t77;

    // 0x181687151: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5725;

    // 0x181687162: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4409;

    // 0x18168716c: add rax, rdx
    rax = v7138;

    // 0x181687177: mov rax, qword ptr [rbp - 0x138]
    rax = v3049;

    // 0x18168717e: sub rdi, rax
    rdi = t78;

    // 0x181687185: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3178;

    // 0x18168718c: sub rdx, rax
    rdx = t78;

    // 0x18168718f: sub rdx, rdi
    rdx = v7245;

    // 0x181687196: add rdx, rdi
    rdx = v7232;

    // 0x181687199: add rax, rdx
    rax = v7222;

    // 0x1816871a3: add rdx, rax
    rdx = v7273;

    // 0x1816871c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6105;

    // 0x1816871c4: mov rcx, rdi
    rcx = v7318;

    // 0x1816871c7: imul rcx, r9
    rcx = v7000;

    // 0x1816871d5: imul rdx, rcx
    rdx = t79;

    // 0x1816871d9: add rdx, rdi
    rdx = t80;

    // 0x1816871e9: imul rdi, rcx
    rdi = t81;

    // 0x1816871ed: add rdi, rax
    rdi = t82;

    // 0x1816871f8: add rdi, rdx
    rdi = v7332;

    // 0x181687203: mov rax, qword ptr [rbp - 0x140]
    rax = v3090;

    // 0x181687217: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3077;

    // 0x181687237: mov r8, qword ptr [rbp - 0x88]
    r8 = v3017;

    // 0x181687246: mov r15d, eax
    r15 = 0x0;

    // 0x181687249: mov rax, qword ptr [rbp - 0x130]
    rax = v3471;

    // 0x181687256: and ebx, r8d
    rbx = 0x0;

    // 0x181687259: mov r11, r8
    r11 = v7434;

    // 0x18168725e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4331;

    // 0x181687271: mov r8, rax
    r8 = v7504;

    // 0x18168727b: add rdx, rdi
    rdx = v7518;

    // 0x18168727e: add rax, rsi
    rax = v7158;

    // 0x181687281: adc rdx, rcx
    rdx = v7395;

    // 0x1816872b8: add rax, qword ptr [rbp - 0xf8]
    rax = t83;

    // 0x1816872bf: mov r8, r10
    r8 = v6976;

    // 0x1816872c9: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2831;

    // 0x1816872d3: add rax, rcx
    rax = t84;

    // 0x1816872dd: imul rax, r9
    rax = t85;

    // 0x1816872e1: sub rcx, rax
    rcx = t86;

    // 0x1816872ee: add rdx, rcx
    rdx = t87;

    // 0x1816872f1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x181687302: add rsi, rcx
    rsi = v7654;

    // 0x181687305: add rsi, rax
    rsi = t88;

    // 0x181687312: add rax, rsi
    rax = t89;

    // 0x181687315: mov r11, qword ptr [rbp - 0x20]
    r11 = v5663;

    // 0x18168731d: add rax, rdx
    rax = v7684;

    // 0x18168733a: mov rsi, r8
    rsi = v7598;

    // 0x181687359: add rax, rsi
    rax = v7741;

    // 0x18168735c: imul rax, r9
    rax = t90;

    // 0x181687360: sub rsi, rax
    rsi = t91;

    // 0x18168736d: add rcx, rsi
    rcx = t92;

    // 0x181687375: sub rsi, rcx
    rsi = v7755;

    // 0x181687382: add rdx, rsi
    rdx = t93;

    // 0x181687385: imul rdx, qword ptr [rbp - 0xe8]
    rdx = 0x0;

    // 0x18168738d: sub rsi, rdx
    rsi = v7777;

    // 0x181687390: mov r8, rsi
    r8 = v7799;

    // 0x18168739d: add rsi, r8
    rsi = t94;

    // 0x1816873a0: imul rsi, r11
    rsi = 0x0;

    // 0x1816873a4: add r10, rdi
    r10 = v7604;

    // 0x1816873a7: add r10, rax
    r10 = t95;

    // 0x1816873aa: add r10, rcx
    r10 = v7831;

    // 0x1816873ad: mov rax, r10
    rax = v7839;

    // 0x1816873b0: add rax, rdx
    rax = v7847;

    // 0x1816873b3: add rax, rsi
    rax = v7849;

    // 0x1816873b6: add rax, qword ptr [rbp - 0x18]
    rax = t96;

    // 0x1816873ba: mov rcx, rax
    rcx = v7865;

    // 0x1816873c7: add rax, rcx
    rax = t97;

    // 0x1816873d1: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x18039e6e2: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7698;

    // 0x18039e6ea: mov rax, qword ptr [r12 + 0x170]
    rax = v7366;

    // 0x180398b33: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x180398b38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee7f = t105;
    *(uint8_t*)0x7fff001fee7e = t106;
    *(uint8_t*)0x7fff001fee7d = t107;
    *(uint8_t*)0x7fff001fee7c = t108;
    *(uint8_t*)0x7fff001fee7b = t109;
    *(uint8_t*)0x7fff001fee7a = t110;
    *(uint8_t*)0x7fff001fee79 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001feebf = t119;
    *(uint8_t*)0x7fff001feebe = t120;
    *(uint8_t*)0x7fff001feebd = t121;
    *(uint8_t*)0x7fff001feebc = t122;
    *(uint8_t*)0x7fff001feebb = t123;
    *(uint8_t*)0x7fff001feeba = t124;
    *(uint8_t*)0x7fff001feeb9 = t125;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t126;
    *(uint8_t*)0x7fff001feec6 = t127;
    *(uint8_t*)0x7fff001feec5 = t128;
    *(uint8_t*)0x7fff001feec4 = t129;
    *(uint8_t*)0x7fff001feec3 = t130;
    *(uint8_t*)0x7fff001feec2 = t131;
    *(uint8_t*)0x7fff001feec1 = t132;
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
    *(uint8_t*)0x7fff001feee7 = t133;
    *(uint8_t*)0x7fff001feee6 = t134;
    *(uint8_t*)0x7fff001feee5 = t135;
    *(uint8_t*)0x7fff001feee4 = t136;
    *(uint8_t*)0x7fff001feee3 = t137;
    *(uint8_t*)0x7fff001feee2 = t138;
    *(uint8_t*)0x7fff001feee1 = t139;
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
    *(uint8_t*)0x7fff001feeff = t140;
    *(uint8_t*)0x7fff001feefe = t141;
    *(uint8_t*)0x7fff001feefd = t142;
    *(uint8_t*)0x7fff001feefc = t143;
    *(uint8_t*)0x7fff001feefb = t144;
    *(uint8_t*)0x7fff001feefa = t145;
    *(uint8_t*)0x7fff001feef9 = t146;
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
    *(uint8_t*)0x7fff001fef0f = t147;
    *(uint8_t*)0x7fff001fef0e = t148;
    *(uint8_t*)0x7fff001fef0d = t149;
    *(uint8_t*)0x7fff001fef0c = t150;
    *(uint8_t*)0x7fff001fef0b = t151;
    *(uint8_t*)0x7fff001fef0a = t152;
    *(uint8_t*)0x7fff001fef09 = t153;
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
    *(uint8_t*)0x7fff001fef37 = t154;
    *(uint8_t*)0x7fff001fef36 = t155;
    *(uint8_t*)0x7fff001fef35 = t156;
    *(uint8_t*)0x7fff001fef34 = t157;
    *(uint8_t*)0x7fff001fef33 = t158;
    *(uint8_t*)0x7fff001fef32 = t159;
    *(uint8_t*)0x7fff001fef31 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef7f = t168;
    *(uint8_t*)0x7fff001fef7e = t169;
    *(uint8_t*)0x7fff001fef7d = t170;
    *(uint8_t*)0x7fff001fef7c = t171;
    *(uint8_t*)0x7fff001fef7b = t172;
    *(uint8_t*)0x7fff001fef7a = t173;
    *(uint8_t*)0x7fff001fef79 = t174;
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
    *(uint8_t*)0x7fff001fefbf = t175;
    *(uint8_t*)0x7fff001fefbe = t176;
    *(uint8_t*)0x7fff001fefbd = t177;
    *(uint8_t*)0x7fff001fefbc = t178;
    *(uint8_t*)0x7fff001fefbb = t179;
    *(uint8_t*)0x7fff001fefba = t180;
    *(uint8_t*)0x7fff001fefb9 = t181;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x180398b42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801df146: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801df157: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18168648a: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181686499: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x4f;
    *(uint8_t*)0x7fff001fed96 = 0x6e;
    *(uint8_t*)0x7fff001fed95 = 0x9a;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0x93;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816864a5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t182;
    *(uint8_t*)0x7fff001fedfe = t183;
    *(uint8_t*)0x7fff001fedfd = t184;
    *(uint8_t*)0x7fff001fedfc = t185;
    *(uint8_t*)0x7fff001fedfb = t186;
    *(uint8_t*)0x7fff001fedfa = t187;
    *(uint8_t*)0x7fff001fedf9 = t188;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1816864ae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t189;
    *(uint8_t*)0x7fff001fee0e = t190;
    *(uint8_t*)0x7fff001fee0d = t191;
    *(uint8_t*)0x7fff001fee0c = t192;
    *(uint8_t*)0x7fff001fee0b = t193;
    *(uint8_t*)0x7fff001fee0a = t194;
    *(uint8_t*)0x7fff001fee09 = t195;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1816864b7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x1816864d6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x1816864e3: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816864fe: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181686532: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc490a3ecc6e54f0c;

    // 0x181686561: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t196;
    *(uint8_t*)0x7fff001fee06 = t197;
    *(uint8_t*)0x7fff001fee05 = t198;
    *(uint8_t*)0x7fff001fee04 = t199;
    *(uint8_t*)0x7fff001fee03 = t200;
    *(uint8_t*)0x7fff001fee02 = t201;
    *(uint8_t*)0x7fff001fee01 = t202;
    *(uint64_t*)0x7fff001fee00 = v3021;

    // 0x18168656d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t203;
    *(uint8_t*)0x7fff001fed0e = t204;
    *(uint8_t*)0x7fff001fed0d = t205;
    *(uint8_t*)0x7fff001fed0c = t206;
    *(uint8_t*)0x7fff001fed0b = t207;
    *(uint8_t*)0x7fff001fed0a = t208;
    *(uint8_t*)0x7fff001fed09 = t209;
    *(uint64_t*)0x7fff001fed08 = v3034;

    // 0x181686584: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t210;
    *(uint8_t*)0x7fff001fecfe = t211;
    *(uint8_t*)0x7fff001fecfd = t212;
    *(uint8_t*)0x7fff001fecfc = t213;
    *(uint8_t*)0x7fff001fecfb = t214;
    *(uint8_t*)0x7fff001fecfa = t215;
    *(uint8_t*)0x7fff001fecf9 = t216;
    *(uint64_t*)0x7fff001fecf8 = v3049;

    // 0x18168658e: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1816865a4: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3077;

    // 0x1816865b2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3090;

    // 0x1816865c0: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x10 = 0x0;

    // 0x1816865c6: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3047;

    // 0x1816865f7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3017;

    // 0x181686619: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3191;

    // 0x18168668b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t217;
    *(uint8_t*)0x7fff001fed36 = t218;
    *(uint8_t*)0x7fff001fed35 = t219;
    *(uint8_t*)0x7fff001fed34 = t220;
    *(uint8_t*)0x7fff001fed33 = t221;
    *(uint8_t*)0x7fff001fed32 = t222;
    *(uint8_t*)0x7fff001fed31 = t223;
    *(uint64_t*)0x7fff001fed30 = v3332;

    // 0x1816866a4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816866aa: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1816866dc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3328;

    // 0x1816866ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816866f3: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3471;

    // 0x181686739: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181686741: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x181686759: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3599;

    // 0x1816867a1: cmp rdi, r10
    *(bytes<0>*)<sym> = v3661;

    // 0x1816867d2: cmp rdi, r10
    *(bytes<0>*)<sym> = v3764;

    // 0x1816867da: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1816867f0: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181686802: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3178;

    // 0x181686812: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3890;

    // 0x18168681c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3909;

    // 0x181686823: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3909;

    // 0x18168682a: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181686835: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3959;

    // 0x181686958: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4331;

    // 0x1816869ad: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4429;

    // 0x1816869bf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4453;

    // 0x1816869cc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4473;

    // 0x1816869d7: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181686a09: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4564;

    // 0x181686a90: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4728;

    // 0x181686ab5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4741;

    // 0x181686afd: cmp r8, rax
    *(bytes<0>*)<sym> = t224;

    // 0x181686b28: and edi, esi
    *(bytes<0>*)<sym> = t225;

    // 0x181686b2a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t226;
    *(uint8_t*)0x7fff001fedde = t227;
    *(uint8_t*)0x7fff001feddd = t228;
    *(uint8_t*)0x7fff001feddc = t229;
    *(uint8_t*)0x7fff001feddb = t230;
    *(uint8_t*)0x7fff001fedda = t231;
    *(uint8_t*)0x7fff001fedd9 = t232;
    *(uint64_t*)0x7fff001fedd8 = v4905;

    // 0x181686b5d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t233;
    *(uint8_t*)0x7fff001fed3e = t234;
    *(uint8_t*)0x7fff001fed3d = t235;
    *(uint8_t*)0x7fff001fed3c = t236;
    *(uint8_t*)0x7fff001fed3b = t237;
    *(uint8_t*)0x7fff001fed3a = t238;
    *(uint8_t*)0x7fff001fed39 = t239;
    *(uint64_t*)0x7fff001fed38 = v4974;

    // 0x181686bcc: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x82;
    *(uint8_t*)0x7fff001fedd6 = 0xb6;
    *(uint8_t*)0x7fff001fedd5 = 0x4a;
    *(uint8_t*)0x7fff001fedd4 = 0xa6;
    *(uint8_t*)0x7fff001fedd3 = 0x3e;
    *(uint8_t*)0x7fff001fedd2 = 0xac;
    *(uint8_t*)0x7fff001fedd1 = 0x15;
    *(uint64_t*)0x7fff001fedd0 = v4301;

    // 0x181686bd8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5117;

    // 0x181686bea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5146;

    // 0x181686bf1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5159;

    // 0x181686c08: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5bd12781a383a3d;

    // 0x181686c11: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181686c4f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb5c9823df60c2814;

    // 0x181686c58: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x181686ca2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xaed7295d2bb3ac5a;

    // 0x181686ca8: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x181686d21: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x25;
    *(uint8_t*)0x7fff001fed56 = 0xc1;
    *(uint8_t*)0x7fff001fed55 = 0xfb;
    *(uint8_t*)0x7fff001fed54 = 0x2e;
    *(uint8_t*)0x7fff001fed53 = 0x81;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v5541;

    // 0x181686d35: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5561;

    // 0x181686d76: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5663;

    // 0x181686d81: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t240;
    *(uint8_t*)0x7fff001fee1e = t241;
    *(uint8_t*)0x7fff001fee1d = t242;
    *(uint8_t*)0x7fff001fee1c = t243;
    *(uint8_t*)0x7fff001fee1b = t244;
    *(uint8_t*)0x7fff001fee1a = t245;
    *(uint8_t*)0x7fff001fee19 = t246;
    *(uint64_t*)0x7fff001fee18 = v5685;

    // 0x181686da3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5729;

    // 0x181686db1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5751;

    // 0x181686ded: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181686dfe: cmp r8, rcx
    *(bytes<0>*)<sym> = v5815;

    // 0x181686e5a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181686e61: cmp r8, rdi
    *(bytes<0>*)<sym> = v5963;

    // 0x181686eb7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6105;

    // 0x181686ebb: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5725;

    // 0x181686ed6: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t247;
    *(uint8_t*)0x7fff001fed8e = t248;
    *(uint8_t*)0x7fff001fed8d = t249;
    *(uint8_t*)0x7fff001fed8c = t250;
    *(uint8_t*)0x7fff001fed8b = t251;
    *(uint8_t*)0x7fff001fed8a = t252;
    *(uint8_t*)0x7fff001fed89 = t253;
    *(uint64_t*)0x7fff001fed88 = v6162;

    // 0x181686f43: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4409;

    // 0x181686f79: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181686f83: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181686f93: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181686fb2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6531;

    // 0x181686fc2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181686fce: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6585;

    // 0x181686ff2: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18168700a: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687012: cmp dword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18168701f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687032: test dword ptr [rbp - 8], 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687042: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687050: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t254;
    *(uint8_t*)0x7fff001fee46 = t255;
    *(uint8_t*)0x7fff001fee45 = t256;
    *(uint8_t*)0x7fff001fee44 = t257;
    *(uint8_t*)0x7fff001fee43 = t258;
    *(uint8_t*)0x7fff001fee42 = t259;
    *(uint8_t*)0x7fff001fee41 = t260;
    *(uint64_t*)0x7fff001fee40 = v6825;

    // 0x181687058: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6838;

    // 0x181687064: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
    *(uint64_t*)0x7fff001fee78 = v6851;

    // 0x181687069: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v6287;

    // 0x1816870df: cmp rdi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18168716f: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
    *(uint64_t*)0x7fff001feec0 = v7203;

    // 0x1816871a6: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t282;
    *(uint8_t*)0x7fff001fef0e = t283;
    *(uint8_t*)0x7fff001fef0d = t284;
    *(uint8_t*)0x7fff001fef0c = t285;
    *(uint8_t*)0x7fff001fef0b = t286;
    *(uint8_t*)0x7fff001fef0a = t287;
    *(uint8_t*)0x7fff001fef09 = t288;
    *(uint64_t*)0x7fff001fef08 = v7293;

    // 0x1816871fb: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v7366;

    // 0x18168729e: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7548;

    // 0x1816872a6: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7558;

    // 0x181687320: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t296;
    *(uint8_t*)0x7fff001fefde = t297;
    *(uint8_t*)0x7fff001fefdd = t298;
    *(uint8_t*)0x7fff001fefdc = t299;
    *(uint8_t*)0x7fff001fefdb = t300;
    *(uint8_t*)0x7fff001fefda = t301;
    *(uint8_t*)0x7fff001fefd9 = t302;
    *(uint64_t*)0x7fff001fefd8 = v7698;
```
