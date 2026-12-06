# Devirtualized pseudocode — chain bdll_1803c0c4a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c0c4a` |
| seed | `0xa7192866745bcd17` |
| insns_emulated | `883` |
| expected_insns | `791` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 790 |
| raw mem_writes | 1018 |
| stmts after lifting | 1808 |
| constant-only writes before fold | 1169 |
| constant-only writes after fold  | 1169 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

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
    t1 = (v3382 + v3114)
    t2 = (v3403 + v3114)
    t3 = (v3424 + v3163)
    t4 = (v3456 + v3163)
    t5 = (v3114 + v2247)
    t6 = (v4074 - v5252)
    t7 = (v5278 - v5270)
    t8 = (v5254 - v5296)
    t9 = (v5280 - v5292)
   t10 = (v5360 - v5356)
   t11 = (v5376 - v5270)
   t12 = (v5378 - v5292)
   t13 = (v5292 + v5270)
   t14 = (v5386 - v5356)
   t15 = (v5418 + v5356)
   t16 = (v5368 - v5436)
   t17 = (v5426 + v5436)
   t18 = (v5534 - v5528)
   t19 = (v5600 - v5542)
   t20 = (v5634 - v5676)
   t21 = (v5688 - v5676)
   t22 = (v5690 - v5708)
   t23 = (v5698 + v5708)
   t24 = (v5790 - v5818)
   t25 = (v5896 - v5930)
   t26 = (v5942 - v5960)
   t27 = (v5994 - v6022)
   t28 = (v6072 - v6090)
   t29 = (v6102 + v6134)
   t30 = (v6146 - v6148)
   t31 = concat(extract<63:8>(v5460), 0x1)
   t32 = (v6282 - v6148)
   t33 = (v6284 - v6278)
   t34 = (v6300 + v6278)
   t35 = (v6148 + v6304)
   t36 = -(v6304)
   t37 = (v6367 - v6395)
   t38 = (v6449 - v6445)
   t39 = (v6487 + v6465)
   t40 = (v6887 * v6885)
   t41 = (v6893 >> 0x20)
   t42 = (v6902 >> 0x3c)
   t43 = (v6895 >> (zext<64>(extract<7:0>(v6904)) & 0x3f))
   t44 = (v6911 ^ v6889)
   t45 = (v6918 * v6885)
   t46 = (v6925 ^ v6883)
   t47 = (v6936 * v6929)
   t48 = (v6942 ^ v6938)
   t49 = (v6929 * v6959)
   t50 = (v6965 ^ v6961)
   t51 = extract<63:0>(bvudiv(0x0, zext<?>(v6773)))
   t52 = extract<63:0>(bvurem(0x0, zext<?>(v6773)))
   t53 = extract<63:56>(v2059)
   t54 = extract<55:48>(v2059)
   t55 = extract<47:40>(v2059)
   t56 = extract<39:32>(v2059)
   t57 = extract<31:24>(v2059)
   t58 = extract<23:16>(v2059)
   t59 = extract<15:8>(v2059)
   t60 = extract<63:56>(v2050)
   t61 = extract<55:48>(v2050)
   t62 = extract<47:40>(v2050)
   t63 = extract<39:32>(v2050)
   t64 = extract<31:24>(v2050)
   t65 = extract<23:16>(v2050)
   t66 = extract<15:8>(v2050)
   t67 = extract<63:56>(v2056)
   t68 = extract<55:48>(v2056)
   t69 = extract<47:40>(v2056)
   t70 = extract<39:32>(v2056)
   t71 = extract<31:24>(v2056)
   t72 = extract<23:16>(v2056)
   t73 = extract<15:8>(v2056)
   t74 = extract<63:56>(v2048)
   t75 = extract<55:48>(v2048)
   t76 = extract<47:40>(v2048)
   t77 = extract<39:32>(v2048)
   t78 = extract<31:24>(v2048)
   t79 = extract<23:16>(v2048)
   t80 = extract<15:8>(v2048)
   t81 = extract<63:56>(v2049)
   t82 = extract<55:48>(v2049)
   t83 = extract<47:40>(v2049)
   t84 = extract<39:32>(v2049)
   t85 = extract<31:24>(v2049)
   t86 = extract<23:16>(v2049)
   t87 = extract<15:8>(v2049)
   t88 = extract<63:56>(v2055)
   t89 = extract<55:48>(v2055)
   t90 = extract<47:40>(v2055)
   t91 = extract<39:32>(v2055)
   t92 = extract<31:24>(v2055)
   t93 = extract<23:16>(v2055)
   t94 = extract<15:8>(v2055)
   t95 = extract<63:56>(v2054)
   t96 = extract<55:48>(v2054)
   t97 = extract<47:40>(v2054)
   t98 = extract<39:32>(v2054)
   t99 = extract<31:24>(v2054)
  t100 = extract<23:16>(v2054)
  t101 = extract<15:8>(v2054)
  t102 = extract<63:56>(v2051)
  t103 = extract<55:48>(v2051)
  t104 = extract<47:40>(v2051)
  t105 = extract<39:32>(v2051)
  t106 = extract<31:24>(v2051)
  t107 = extract<23:16>(v2051)
  t108 = extract<15:8>(v2051)
  t109 = extract<63:56>(v2247)
  t110 = extract<55:48>(v2247)
  t111 = extract<47:40>(v2247)
  t112 = extract<39:32>(v2247)
  t113 = extract<31:24>(v2247)
  t114 = extract<23:16>(v2247)
  t115 = extract<15:8>(v2247)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2053)
  t124 = extract<55:48>(v2053)
  t125 = extract<47:40>(v2053)
  t126 = extract<39:32>(v2053)
  t127 = extract<31:24>(v2053)
  t128 = extract<23:16>(v2053)
  t129 = extract<15:8>(v2053)
  t130 = extract<63:56>(v2057)
  t131 = extract<55:48>(v2057)
  t132 = extract<47:40>(v2057)
  t133 = extract<39:32>(v2057)
  t134 = extract<31:24>(v2057)
  t135 = extract<23:16>(v2057)
  t136 = extract<15:8>(v2057)
  t137 = extract<63:56>(v3384)
  t138 = extract<55:48>(v3384)
  t139 = extract<47:40>(v3384)
  t140 = extract<39:32>(v3384)
  t141 = extract<31:24>(v3384)
  t142 = extract<23:16>(v3384)
  t143 = extract<15:8>(v3384)
  t144 = extract<63:56>(v3405)
  t145 = extract<55:48>(v3405)
  t146 = extract<47:40>(v3405)
  t147 = extract<39:32>(v3405)
  t148 = extract<31:24>(v3405)
  t149 = extract<23:16>(v3405)
  t150 = extract<15:8>(v3405)
  t151 = extract<63:56>(v3437)
  t152 = extract<55:48>(v3437)
  t153 = extract<47:40>(v3437)
  t154 = extract<39:32>(v3437)
  t155 = extract<31:24>(v3437)
  t156 = extract<23:16>(v3437)
  t157 = extract<15:8>(v3437)
  t158 = extract<63:56>(v3458)
  t159 = extract<55:48>(v3458)
  t160 = extract<47:40>(v3458)
  t161 = extract<39:32>(v3458)
  t162 = extract<31:24>(v3458)
  t163 = extract<23:16>(v3458)
  t164 = extract<15:8>(v3458)
  t165 = extract<63:56>(v3477)
  t166 = extract<55:48>(v3477)
  t167 = extract<47:40>(v3477)
  t168 = extract<39:32>(v3477)
  t169 = extract<31:24>(v3477)
  t170 = extract<23:16>(v3477)
  t171 = extract<15:8>(v3477)
  t172 = extract<63:56>(v4061)
  t173 = extract<55:48>(v4061)
  t174 = extract<47:40>(v4061)
  t175 = extract<39:32>(v4061)
  t176 = extract<31:24>(v4061)
  t177 = extract<23:16>(v4061)
  t178 = extract<15:8>(v4061)
  t179 = extract<63:56>(v4076)
  t180 = extract<55:48>(v4076)
  t181 = extract<47:40>(v4076)
  t182 = extract<39:32>(v4076)
  t183 = extract<31:24>(v4076)
  t184 = extract<23:16>(v4076)
  t185 = extract<15:8>(v4076)
  t186 = extract<63:56>(v4089)
  t187 = extract<55:48>(v4089)
  t188 = extract<47:40>(v4089)
  t189 = extract<39:32>(v4089)
  t190 = extract<31:24>(v4089)
  t191 = extract<23:16>(v4089)
  t192 = extract<15:8>(v4089)
  t193 = extract<63:56>(v4115)
  t194 = extract<55:48>(v4115)
  t195 = extract<47:40>(v4115)
  t196 = extract<39:32>(v4115)
  t197 = extract<31:24>(v4115)
  t198 = extract<23:16>(v4115)
  t199 = extract<15:8>(v4115)
  t200 = extract<63:56>(v5460)
  t201 = extract<55:48>(v5460)
  t202 = extract<47:40>(v5460)
  t203 = extract<39:32>(v5460)
  t204 = extract<31:24>(v5460)
  t205 = extract<23:16>(v5460)
  t206 = extract<15:8>(v5460)
  t207 = extract<63:56>(v5732)
  t208 = extract<55:48>(v5732)
  t209 = extract<47:40>(v5732)
  t210 = extract<39:32>(v5732)
  t211 = extract<31:24>(v5732)
  t212 = extract<23:16>(v5732)
  t213 = extract<15:8>(v5732)
  t214 = extract<63:56>(v6138)
  t215 = extract<55:48>(v6138)
  t216 = extract<47:40>(v6138)
  t217 = extract<39:32>(v6138)
  t218 = extract<31:24>(v6138)
  t219 = extract<23:16>(v6138)
  t220 = extract<15:8>(v6138)
  t221 = extract<63:56>(v6334)
  t222 = extract<55:48>(v6334)
  t223 = extract<47:40>(v6334)
  t224 = extract<39:32>(v6334)
  t225 = extract<31:24>(v6334)
  t226 = extract<23:16>(v6334)
  t227 = extract<15:8>(v6334)
  t228 = extract<63:56>(v6495)
  t229 = extract<55:48>(v6495)
  t230 = extract<47:40>(v6495)
  t231 = extract<39:32>(v6495)
  t232 = extract<31:24>(v6495)
  t233 = extract<23:16>(v6495)
  t234 = extract<15:8>(v6495)
  t235 = extract<63:56>(v6809)
  t236 = extract<55:48>(v6809)
  t237 = extract<47:40>(v6809)
  t238 = extract<39:32>(v6809)
  t239 = extract<31:24>(v6809)
  t240 = extract<23:16>(v6809)
  t241 = extract<15:8>(v6809)
  t242 = extract<63:56>(v6767)
  t243 = extract<55:48>(v6767)
  t244 = extract<47:40>(v6767)
  t245 = extract<39:32>(v6767)
  t246 = extract<31:24>(v6767)
  t247 = extract<23:16>(v6767)
  t248 = extract<15:8>(v6767)
  t249 = extract<63:56>(v6801)
  t250 = extract<55:48>(v6801)
  t251 = extract<47:40>(v6801)
  t252 = extract<39:32>(v6801)
  t253 = extract<31:24>(v6801)
  t254 = extract<23:16>(v6801)
  t255 = extract<15:8>(v6801)
  t256 = (v6795 & v6944)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181320087: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e651ab: mov rbp, rsp
    rbp = v2770;

    // 0x180e651b5: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180e651ba: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180e651c9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180e65222: imul rdx, rax
    rdx = v2881;

    // 0x180e6525c: imul rcx, rax
    rcx = v2950;

    // 0x180e65274: mov r11, r10
    r11 = v2979;

    // 0x180e65284: mov r10, rdi
    r10 = v2807;

    // 0x180e6529a: imul rdi, r11
    rdi = v3012;

    // 0x180e6529e: mov r13, r11
    r13 = v2981;

    // 0x180e652c6: mov rcx, r9
    rcx = v2794;

    // 0x180e652cc: mov rsi, rcx
    rsi = v3094;

    // 0x180e65318: mov rsi, r8
    rsi = v2792;

    // 0x180e6532e: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180e65340: mov r8, r15
    r8 = v3210;

    // 0x180e65343: xor r8, rsi
    r8 = v3212;

    // 0x180e6534a: mov rcx, r8
    rcx = v3223;

    // 0x180e65351: mov rdi, r8
    rdi = v3223;

    // 0x180e65368: mov r11, r15
    r11 = v3210;

    // 0x180e6536b: xor r11, r10
    r11 = v3259;

    // 0x180e65372: mov rcx, r11
    rcx = v3270;

    // 0x180e65379: mov r8, r11
    r8 = v3270;

    // 0x180e6539b: mov r11, r15
    r11 = v3210;

    // 0x180e6539e: xor r11, r10
    r11 = v3321;

    // 0x180e653a5: mov rcx, r11
    rcx = v3332;

    // 0x180e653ac: mov rbx, r11
    rbx = v3332;

    // 0x180e653ca: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e653cf: add rcx, r9
    rcx = t1;

    // 0x180e653d9: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180e653e1: add rcx, r9
    rcx = t2;

    // 0x180e653eb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e653fa: add rcx, r14
    rcx = t3;

    // 0x180e65404: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e6540c: add rcx, r14
    rcx = t4;

    // 0x180e65416: add r9, qword ptr [r12 + 0xf0]
    r9 = t5;

    // 0x180e65425: imul rax, r13
    rax = v3202;

    // 0x180e6544f: mov r11, r15
    r11 = v3210;

    // 0x180e65452: xor r11, r10
    r11 = v3543;

    // 0x180e65459: mov rcx, r11
    rcx = v3554;

    // 0x180e65460: mov rbx, r11
    rbx = v3554;

    // 0x180e6549e: mov r10, r15
    r10 = v3210;

    // 0x180e654a1: xor r10, r8
    r10 = v3642;

    // 0x180e654a8: mov rcx, r10
    rcx = v3653;

    // 0x180e654af: mov r11, r10
    r11 = v3653;

    // 0x180e654e3: mov rax, rcx
    rax = v3730;

    // 0x180e654f4: mov r11, r15
    r11 = v3210;

    // 0x180e654f7: xor r11, r10
    r11 = v3750;

    // 0x180e654fe: mov rcx, r11
    rcx = v3761;

    // 0x180e65505: mov r8, r11
    r8 = v3761;

    // 0x180e65519: mov r14, r15
    r14 = v3210;

    // 0x180e6551c: xor r14, rbx
    r14 = v3790;

    // 0x180e65523: mov rcx, r14
    rcx = v3801;

    // 0x180e6552a: mov rdi, r14
    rdi = v3801;

    // 0x180e6555c: mov r11, r15
    r11 = v3210;

    // 0x180e6555f: xor r11, r8
    r11 = v3868;

    // 0x180e65566: mov rcx, r11
    rcx = v3879;

    // 0x180e6556d: mov rbx, r11
    rbx = v3879;

    // 0x180e65574: shr rbx, cl
    rbx = v3894;

    // 0x180e65592: mov rax, qword ptr [rbp - 0x20]
    rax = v2992;

    // 0x180e65596: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2849;

    // 0x180e655aa: sub r11, rsi
    r11 = v3961;

    // 0x180e655ad: imul r11, rax
    r11 = v3963;

    // 0x180e655c9: mov r9, r12
    r9 = v2673;

    // 0x180e655cc: mov r12, r15
    r12 = v3210;

    // 0x180e655cf: xor r12, r8
    r12 = v3995;

    // 0x180e655d6: mov rcx, r12
    rcx = v4008;

    // 0x180e655dd: mov r13, r12
    r13 = v4008;

    // 0x180e655ee: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180e655f8: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x180e65603: mov r14, qword ptr [r9 + 0x38]
    r14 = v2050;

    // 0x180e65607: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x180e65612: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180e6562b: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x180e65675: mov r9, rcx
    r9 = v4192;

    // 0x180e65686: mov rdx, r15
    rdx = v3210;

    // 0x180e65689: xor rdx, rax
    rdx = v4212;

    // 0x180e65690: mov rcx, rdx
    rcx = v4223;

    // 0x180e65697: mov r8, rdx
    r8 = v4223;

    // 0x180e656ab: add r11, rsi
    r11 = v3971;

    // 0x180e656c2: add r12, r11
    r12 = v4270;

    // 0x180e656cf: mov rdi, r15
    rdi = v3210;

    // 0x180e656d2: xor rdi, rsi
    rdi = v4308;

    // 0x180e656d9: mov rcx, rdi
    rcx = v4319;

    // 0x180e656e0: mov rdx, rdi
    rdx = v4319;

    // 0x180e656e7: shr rdx, cl
    rdx = v4334;

    // 0x180e656f4: mov r11, r15
    r11 = v3210;

    // 0x180e656f7: xor r11, r8
    r11 = v4348;

    // 0x180e656fe: mov rcx, r11
    rcx = v4359;

    // 0x180e65705: mov rax, r11
    rax = v4359;

    // 0x180e65737: mov rdi, r15
    rdi = v3210;

    // 0x180e6573a: xor rdi, rdx
    rdi = v4426;

    // 0x180e65741: mov rcx, rdi
    rcx = v4437;

    // 0x180e65748: mov r8, rdi
    r8 = v4437;

    // 0x180e65769: mov r9, qword ptr [rbp - 0x20]
    r9 = v2992;

    // 0x180e65770: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2910;

    // 0x180e6578b: imul r10, rdx
    r10 = v4508;

    // 0x180e6579f: mov rsi, r15
    rsi = v3210;

    // 0x180e657a2: xor rsi, rdx
    rsi = v4542;

    // 0x180e657a9: mov rcx, rsi
    rcx = v4553;

    // 0x180e657b0: mov r8, rsi
    r8 = v4553;

    // 0x180e657d9: mov r11, rdx
    r11 = v4624;

    // 0x180e657e6: mov r8, r15
    r8 = v3210;

    // 0x180e657e9: xor r8, rsi
    r8 = v4628;

    // 0x180e657f0: mov rcx, r8
    rcx = v4639;

    // 0x180e657f7: mov rdx, r8
    rdx = v4639;

    // 0x180e65807: mov r13, r11
    r13 = v4670;

    // 0x180e65828: mov r8, r15
    r8 = v3210;

    // 0x180e6582b: xor r8, rax
    r8 = v4724;

    // 0x180e65832: mov rcx, r8
    rcx = v4735;

    // 0x180e65839: mov r11, r8
    r11 = v4735;

    // 0x180e65861: mov r8, r15
    r8 = v3210;

    // 0x180e65864: xor r8, rdx
    r8 = v4785;

    // 0x180e6586b: mov rcx, r8
    rcx = v4796;

    // 0x180e65872: mov rax, r8
    rax = v4796;

    // 0x180e6589d: mov r11, r15
    r11 = v3210;

    // 0x180e658a0: xor r11, rdx
    r11 = v4852;

    // 0x180e658a7: mov rcx, r11
    rcx = v4863;

    // 0x180e658ae: mov rbx, r11
    rbx = v4863;

    // 0x180e658d3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2981;

    // 0x180e658dc: lea r13, [r10 + rdi]
    r13 = v4529;

    // 0x180e658f8: imul rdx, r9
    rdx = v4946;

    // 0x180e6590c: mov r9, r15
    r9 = v3210;

    // 0x180e6590f: xor r9, r8
    r9 = v4980;

    // 0x180e65916: mov rcx, r9
    rcx = v4991;

    // 0x180e6591d: mov r11, r9
    r11 = v4991;

    // 0x180e65947: mov r8, qword ptr [rbp - 0x10]
    r8 = v3496;

    // 0x180e6595d: xor r15, r9
    r15 = v5070;

    // 0x180e65964: mov rcx, r15
    rcx = v5079;

    // 0x180e6596b: mov r11, r15
    r11 = v5079;

    // 0x180e6598b: mov rax, r11
    rax = v5128;

    // 0x180e65994: sub rax, rdi
    rax = v5156;

    // 0x180e659c2: mov r11, rsi
    r11 = v5110;

    // 0x180e659c9: add rax, rcx
    rax = v5208;

    // 0x180e659d0: mov r10, qword ptr [rbp - 0x90]
    r10 = v4115;

    // 0x180e659d7: sub r14, r10
    r14 = t6;

    // 0x180e659da: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3730;

    // 0x180e659de: mov rdx, rdi
    rdx = v5262;

    // 0x180e659e5: add r10, rdx
    r10 = v5252;

    // 0x180e659e8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4102;

    // 0x180e659ec: sub rcx, r10
    rcx = t7;

    // 0x180e659ef: mov r9, qword ptr [rbp - 0x48]
    r9 = v3943;

    // 0x180e659f3: mov rax, r9
    rax = v5288;

    // 0x180e659f6: imul rax, rcx
    rax = v5280;

    // 0x180e659fa: add rdx, rax
    rdx = v5292;

    // 0x180e659fd: sub r14, rdx
    r14 = t8;

    // 0x180e65a00: mov rdx, r14
    rdx = v5304;

    // 0x180e65a03: mov r15, qword ptr [rbp - 0x18]
    r15 = v4192;

    // 0x180e65a0b: sub rcx, rax
    rcx = t9;

    // 0x180e65a0e: sub rcx, rdx
    rcx = v5320;

    // 0x180e65a11: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4670;

    // 0x180e65a15: or rsi, qword ptr [rbp - 0x78]
    rsi = v4516;

    // 0x180e65a1d: imul rcx, rsi
    rcx = v5328;

    // 0x180e65a21: sub r14, rdx
    r14 = v5304;

    // 0x180e65a24: sub r14, rcx
    r14 = t10;

    // 0x180e65a27: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4076;

    // 0x180e65a2b: sub rsi, r10
    rsi = t11;

    // 0x180e65a2e: sub rsi, rax
    rsi = t12;

    // 0x180e65a31: add rax, r10
    rax = t13;

    // 0x180e65a34: sub rsi, rcx
    rsi = t14;

    // 0x180e65a37: sub rsi, rdx
    rsi = v5402;

    // 0x180e65a3a: add rax, rdx
    rax = v5394;

    // 0x180e65a3d: add rax, rcx
    rax = t15;

    // 0x180e65a40: mov r13, qword ptr [rbp - 0x60]
    r13 = v4954;

    // 0x180e65a44: imul rsi, r13
    rsi = v5410;

    // 0x180e65a48: sub r14, rsi
    r14 = t16;

    // 0x180e65a4b: add rax, rsi
    rax = t17;

    // 0x180e65a52: add rax, r14
    rax = v5448;

    // 0x180e65a5f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2992;

    // 0x180e65a66: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3074;

    // 0x180e65a7e: mov rcx, rdi
    rcx = v5262;

    // 0x180e65a81: mov r14, rdi
    r14 = v5262;

    // 0x180e65a84: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3384;

    // 0x180e65a8f: sub rdx, rcx
    rdx = v5491;

    // 0x180e65a92: imul rdx, r9
    rdx = v5520;

    // 0x180e65a96: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3405;

    // 0x180e65a9d: sub r11, rcx
    r11 = v5532;

    // 0x180e65aa0: lea r9, [rcx + rdx]
    r9 = v5528;

    // 0x180e65aa4: sub r11, rdx
    r11 = t18;

    // 0x180e65ac1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2794;

    // 0x180e65ad2: mov rsi, r10
    rsi = v5514;

    // 0x180e65ad5: sub rsi, r9
    rsi = t19;

    // 0x180e65ad8: mov rdx, rsi
    rdx = v5602;

    // 0x180e65adf: mov r10, rdi
    r10 = v5561;

    // 0x180e65ae5: sub r10, rdx
    r10 = v5618;

    // 0x180e65ae8: sub r11, rdx
    r11 = v5544;

    // 0x180e65aeb: sub rsi, rdx
    rsi = v5602;

    // 0x180e65af1: add r9, rdx
    r9 = v5650;

    // 0x180e65b01: imul r10, qword ptr [rbp - 0x10]
    r10 = v5668;

    // 0x180e65b06: sub r11, r10
    r11 = t20;

    // 0x180e65b09: mov rdx, rsi
    rdx = v5642;

    // 0x180e65b0c: sub rdx, r10
    rdx = t21;

    // 0x180e65b12: mov rsi, r11
    rsi = v5680;

    // 0x180e65b15: imul rsi, r13
    rsi = v5706;

    // 0x180e65b19: sub rdx, rsi
    rdx = t22;

    // 0x180e65b1c: add r9, rsi
    r9 = t23;

    // 0x180e65b24: add r9, rdx
    r9 = v5720;

    // 0x180e65b34: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3124;

    // 0x180e65b58: add r8, qword ptr [rbp - 0xd8]
    r8 = v3163;

    // 0x180e65b5f: mov rcx, r14
    rcx = v5512;

    // 0x180e65b62: mov rbx, r14
    rbx = v5512;

    // 0x180e65b65: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3437;

    // 0x180e65b70: mov r14, rdx
    r14 = v5761;

    // 0x180e65b73: sub r14, rbx
    r14 = v5796;

    // 0x180e65b76: imul r14, qword ptr [rbp - 0x48]
    r14 = v5798;

    // 0x180e65b7b: sub r8, rbx
    r8 = v5778;

    // 0x180e65b7e: lea r15, [rbx + r14]
    r15 = v5806;

    // 0x180e65b98: sub rsi, r15
    rsi = t24;

    // 0x180e65b9b: mov rbx, rsi
    rbx = v5854;

    // 0x180e65b9e: mov r11, qword ptr [rbp - 0x18]
    r11 = v4192;

    // 0x180e65ba6: mov r14, r10
    r14 = v5838;

    // 0x180e65bac: sub r14, rbx
    r14 = v5872;

    // 0x180e65baf: sub r8, rbx
    r8 = v5820;

    // 0x180e65bb2: sub rsi, rbx
    rsi = v5854;

    // 0x180e65bb8: add r15, rbx
    r15 = v5904;

    // 0x180e65bc8: imul r14, qword ptr [rbp - 0x10]
    r14 = v5922;

    // 0x180e65bd0: sub rsi, r14
    rsi = t25;

    // 0x180e65bd6: mov r12, qword ptr [rbp - 0x60]
    r12 = v4954;

    // 0x180e65bda: imul r8, r12
    r8 = v5934;

    // 0x180e65bde: sub rsi, r8
    rsi = t26;

    // 0x180e65be4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5110;

    // 0x180e65bec: add r15, rsi
    r15 = v5982;

    // 0x180e65bef: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3458;

    // 0x180e65bfa: sub rdx, rcx
    rdx = v5761;

    // 0x180e65bfd: mov r14, qword ptr [rbp - 0x48]
    r14 = v3943;

    // 0x180e65c01: imul rdx, r14
    rdx = v6000;

    // 0x180e65c05: sub r10, rcx
    r10 = v5838;

    // 0x180e65c08: lea r8, [rcx + rdx]
    r8 = v6010;

    // 0x180e65c0f: sub rsi, r8
    rsi = t27;

    // 0x180e65c12: mov rdx, rsi
    rdx = v6032;

    // 0x180e65c19: sub r10, rdx
    r10 = v6024;

    // 0x180e65c2c: sub rsi, rdx
    rsi = v6032;

    // 0x180e65c2f: add r13, rdx
    r13 = v6064;

    // 0x180e65c32: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5338;

    // 0x180e65c36: imul r10, rcx
    r10 = v6056;

    // 0x180e65c3a: sub rsi, r10
    rsi = t28;

    // 0x180e65c40: mov r11, rbx
    r11 = v5980;

    // 0x180e65c43: mov rdx, rbx
    rdx = v5980;

    // 0x180e65c46: mov rbx, r12
    rbx = v5958;

    // 0x180e65c49: or rdx, r12
    rdx = v5958;

    // 0x180e65c50: imul rsi, rdx
    rsi = v6094;

    // 0x180e65c54: add r13, rsi
    r13 = t29;

    // 0x180e65c57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4061;

    // 0x180e65c5e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4089;

    // 0x180e65c65: sub r10, rdx
    r10 = t30;

    // 0x180e65c68: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4168;

    // 0x180e65c76: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3997;

    // 0x180e65c7d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5233;

    // 0x180e65c9f: setne al
    rax = t31;

    // 0x180e65cb2: or al, byte ptr [rbp - 1]
    rax = t31;

    // 0x180e65cbd: mov r13, rcx
    r13 = v6088;

    // 0x180e65cc0: imul rax, r10
    rax = v6150;

    // 0x180e65cc4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4102;

    // 0x180e65cc8: sub rsi, rdx
    rsi = t32;

    // 0x180e65ccb: sub rsi, rax
    rsi = t33;

    // 0x180e65cce: imul rsi, rbx
    rsi = v6292;

    // 0x180e65cd2: add rsi, rax
    rsi = t34;

    // 0x180e65cd5: add rdx, rsi
    rdx = t35;

    // 0x180e65cd8: neg rsi
    rsi = t36;

    // 0x180e65cdf: mov r15, r11
    r15 = v6110;

    // 0x180e65ce2: add rsi, rdx
    rsi = v6312;

    // 0x180e65cf7: mov r9, qword ptr [rbp - 0x70]
    r9 = v3730;

    // 0x180e65d0d: mov r10, qword ptr [rbp - 0x100]
    r10 = v3477;

    // 0x180e65d18: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5491;

    // 0x180e65d1c: sub rcx, r9
    rcx = v6373;

    // 0x180e65d1f: imul rcx, r14
    rcx = v6375;

    // 0x180e65d23: sub rdi, r9
    rdi = v5561;

    // 0x180e65d26: add r9, rcx
    r9 = v6383;

    // 0x180e65d2c: sub r10, r9
    r10 = t37;

    // 0x180e65d2f: mov rsi, r10
    rsi = v6411;

    // 0x180e65d32: mov r11, qword ptr [rbp - 0x18]
    r11 = v4192;

    // 0x180e65d3a: sub rdi, rsi
    rdi = v6403;

    // 0x180e65d4a: imul rdi, r13
    rdi = v6437;

    // 0x180e65d4e: sub r10, rsi
    r10 = v6411;

    // 0x180e65d51: sub r10, rdi
    r10 = t38;

    // 0x180e65d54: imul r10, qword ptr [rbp - 0x20]
    r10 = v6457;

    // 0x180e65d59: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5581;

    // 0x180e65d60: add rcx, rsi
    rcx = v6471;

    // 0x180e65d66: add rcx, r10
    rcx = t39;

    // 0x180e65d9b: add rcx, r8
    rcx = v6543;

    // 0x180e65d9e: imul rcx, r14
    rcx = v6545;

    // 0x180e65db6: sub r8, rdx
    r8 = v6557;

    // 0x180e65dc6: imul rsi, qword ptr [rbp - 0x78]
    rsi = v6589;

    // 0x180e65de0: sub r8, rdi
    r8 = v6601;

    // 0x180e65df0: imul r9, rbx
    r9 = v6633;

    // 0x180e65e08: add rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x180e65e12: add rax, rdx
    rax = v6675;

    // 0x180e65e18: add rax, rdi
    rax = v6691;

    // 0x180e65e1e: add rax, r10
    rax = v6707;

    // 0x180e65e39: pop rbp
    rbp = v2057;

    // 0x18039e87b: mov rsp, r12
    rsp = v6167;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5460;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5732;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5986;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6138;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6334;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6495;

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
    r10 = v6783;

    // 0x18014a178: mov rax, rcx
    rax = v6781;

    // 0x18014a185: mov rsi, rcx
    rsi = v6781;

    // 0x18014a188: imul rsi, r11
    rsi = t40;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6889;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t41;

    // 0x18014a193: mov rcx, rsi
    rcx = v6889;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t42;

    // 0x18014a19a: shr rdx, cl
    rdx = t43;

    // 0x18014a19d: xor rdx, rsi
    rdx = t44;

    // 0x18014a1a0: imul rdx, r11
    rdx = t45;

    // 0x18014a1a4: xor rdx, rax
    rdx = t46;

    // 0x18014a1b1: imul rax, rdx
    rax = t47;

    // 0x18014a1bf: xor rcx, rax
    rcx = t48;

    // 0x18014a1d1: imul rdx, rax
    rdx = t49;

    // 0x18014a1df: xor rsi, rdx
    rsi = t50;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6944;

    // 0x18014a1ea: mov rax, r11
    rax = v6974;

    // 0x18014a1f0: div r8
    rax = t51;
    rdx = t52;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t53;
    *(uint8_t*)0x7fff001fee4e = t54;
    *(uint8_t*)0x7fff001fee4d = t55;
    *(uint8_t*)0x7fff001fee4c = t56;
    *(uint8_t*)0x7fff001fee4b = t57;
    *(uint8_t*)0x7fff001fee4a = t58;
    *(uint8_t*)0x7fff001fee49 = t59;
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
    *(uint8_t*)0x7fff001fee7f = t60;
    *(uint8_t*)0x7fff001fee7e = t61;
    *(uint8_t*)0x7fff001fee7d = t62;
    *(uint8_t*)0x7fff001fee7c = t63;
    *(uint8_t*)0x7fff001fee7b = t64;
    *(uint8_t*)0x7fff001fee7a = t65;
    *(uint8_t*)0x7fff001fee79 = t66;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t67;
    *(uint8_t*)0x7fff001fee26 = t68;
    *(uint8_t*)0x7fff001fee25 = t69;
    *(uint8_t*)0x7fff001fee24 = t70;
    *(uint8_t*)0x7fff001fee23 = t71;
    *(uint8_t*)0x7fff001fee22 = t72;
    *(uint8_t*)0x7fff001fee21 = t73;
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
    *(uint8_t*)0x7fff001feebf = t74;
    *(uint8_t*)0x7fff001feebe = t75;
    *(uint8_t*)0x7fff001feebd = t76;
    *(uint8_t*)0x7fff001feebc = t77;
    *(uint8_t*)0x7fff001feebb = t78;
    *(uint8_t*)0x7fff001feeba = t79;
    *(uint8_t*)0x7fff001feeb9 = t80;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t81;
    *(uint8_t*)0x7fff001feec6 = t82;
    *(uint8_t*)0x7fff001feec5 = t83;
    *(uint8_t*)0x7fff001feec4 = t84;
    *(uint8_t*)0x7fff001feec3 = t85;
    *(uint8_t*)0x7fff001feec2 = t86;
    *(uint8_t*)0x7fff001feec1 = t87;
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
    *(uint8_t*)0x7fff001feee7 = t88;
    *(uint8_t*)0x7fff001feee6 = t89;
    *(uint8_t*)0x7fff001feee5 = t90;
    *(uint8_t*)0x7fff001feee4 = t91;
    *(uint8_t*)0x7fff001feee3 = t92;
    *(uint8_t*)0x7fff001feee2 = t93;
    *(uint8_t*)0x7fff001feee1 = t94;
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
    *(uint8_t*)0x7fff001feeff = t95;
    *(uint8_t*)0x7fff001feefe = t96;
    *(uint8_t*)0x7fff001feefd = t97;
    *(uint8_t*)0x7fff001feefc = t98;
    *(uint8_t*)0x7fff001feefb = t99;
    *(uint8_t*)0x7fff001feefa = t100;
    *(uint8_t*)0x7fff001feef9 = t101;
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
    *(uint8_t*)0x7fff001fef0f = t102;
    *(uint8_t*)0x7fff001fef0e = t103;
    *(uint8_t*)0x7fff001fef0d = t104;
    *(uint8_t*)0x7fff001fef0c = t105;
    *(uint8_t*)0x7fff001fef0b = t106;
    *(uint8_t*)0x7fff001fef0a = t107;
    *(uint8_t*)0x7fff001fef09 = t108;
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
    *(uint8_t*)0x7fff001fef37 = t109;
    *(uint8_t*)0x7fff001fef36 = t110;
    *(uint8_t*)0x7fff001fef35 = t111;
    *(uint8_t*)0x7fff001fef34 = t112;
    *(uint8_t*)0x7fff001fef33 = t113;
    *(uint8_t*)0x7fff001fef32 = t114;
    *(uint8_t*)0x7fff001fef31 = t115;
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
    *(uint8_t*)0x7fff001fef67 = t116;
    *(uint8_t*)0x7fff001fef66 = t117;
    *(uint8_t*)0x7fff001fef65 = t118;
    *(uint8_t*)0x7fff001fef64 = t119;
    *(uint8_t*)0x7fff001fef63 = t120;
    *(uint8_t*)0x7fff001fef62 = t121;
    *(uint8_t*)0x7fff001fef61 = t122;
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
    *(uint8_t*)0x7fff001fef7f = t123;
    *(uint8_t*)0x7fff001fef7e = t124;
    *(uint8_t*)0x7fff001fef7d = t125;
    *(uint8_t*)0x7fff001fef7c = t126;
    *(uint8_t*)0x7fff001fef7b = t127;
    *(uint8_t*)0x7fff001fef7a = t128;
    *(uint8_t*)0x7fff001fef79 = t129;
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
    *(uint8_t*)0x7fff001fefbf = t130;
    *(uint8_t*)0x7fff001fefbe = t131;
    *(uint8_t*)0x7fff001fefbd = t132;
    *(uint8_t*)0x7fff001fefbc = t133;
    *(uint8_t*)0x7fff001fefbb = t134;
    *(uint8_t*)0x7fff001fefba = t135;
    *(uint8_t*)0x7fff001fefb9 = t136;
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

    // 0x1803c0c61: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181320098: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813200a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e651aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t130;
    *(uint8_t*)0x7fff001fee36 = t131;
    *(uint8_t*)0x7fff001fee35 = t132;
    *(uint8_t*)0x7fff001fee34 = t133;
    *(uint8_t*)0x7fff001fee33 = t134;
    *(uint8_t*)0x7fff001fee32 = t135;
    *(uint8_t*)0x7fff001fee31 = t136;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e651c2: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x180e651e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6b673f9e76d2ed87;

    // 0x180e651eb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180e651fb: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x6b673f9e76d2ed88;

    // 0x180e65201: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x180e65232: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x4b496ee3ec48082a;

    // 0x180e65238: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x180e6526d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x20509a433f554726;

    // 0x180e652a1: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2981;

    // 0x180e652a5: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x180e652c2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3074;

    // 0x180e652ec: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xfa;
    *(uint8_t*)0x7fff001fed3e = 0xaa;
    *(uint8_t*)0x7fff001fed3d = 0xaf;
    *(uint8_t*)0x7fff001fed3c = 0x25;
    *(uint8_t*)0x7fff001fed3b = 0x24;
    *(uint8_t*)0x7fff001fed3a = 0x43;
    *(uint8_t*)0x7fff001fed39 = 0x65;
    *(uint64_t*)0x7fff001fed38 = v3124;

    // 0x180e652f3: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2992;

    // 0x180e653d2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t137;
    *(uint8_t*)0x7fff001fed96 = t138;
    *(uint8_t*)0x7fff001fed95 = t139;
    *(uint8_t*)0x7fff001fed94 = t140;
    *(uint8_t*)0x7fff001fed93 = t141;
    *(uint8_t*)0x7fff001fed92 = t142;
    *(uint8_t*)0x7fff001fed91 = t143;
    *(uint64_t*)0x7fff001fed90 = v3384;

    // 0x180e653e4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t144;
    *(uint8_t*)0x7fff001fed8e = t145;
    *(uint8_t*)0x7fff001fed8d = t146;
    *(uint8_t*)0x7fff001fed8c = t147;
    *(uint8_t*)0x7fff001fed8b = t148;
    *(uint8_t*)0x7fff001fed8a = t149;
    *(uint8_t*)0x7fff001fed89 = t150;
    *(uint64_t*)0x7fff001fed88 = v3405;

    // 0x180e653f3: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0xc2;
    *(uint8_t*)0x7fff001fed5c = 0x36;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x3b;
    *(uint8_t*)0x7fff001fed59 = 0xf6;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x180e653fd: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t151;
    *(uint8_t*)0x7fff001fed56 = t152;
    *(uint8_t*)0x7fff001fed55 = t153;
    *(uint8_t*)0x7fff001fed54 = t154;
    *(uint8_t*)0x7fff001fed53 = t155;
    *(uint8_t*)0x7fff001fed52 = t156;
    *(uint8_t*)0x7fff001fed51 = t157;
    *(uint64_t*)0x7fff001fed50 = v3437;

    // 0x180e6540f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t158;
    *(uint8_t*)0x7fff001fed46 = t159;
    *(uint8_t*)0x7fff001fed45 = t160;
    *(uint8_t*)0x7fff001fed44 = t161;
    *(uint8_t*)0x7fff001fed43 = t162;
    *(uint8_t*)0x7fff001fed42 = t163;
    *(uint8_t*)0x7fff001fed41 = t164;
    *(uint64_t*)0x7fff001fed40 = v3458;

    // 0x180e6541e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t165;
    *(uint8_t*)0x7fff001fed36 = t166;
    *(uint8_t*)0x7fff001fed35 = t167;
    *(uint8_t*)0x7fff001fed34 = t168;
    *(uint8_t*)0x7fff001fed33 = t169;
    *(uint8_t*)0x7fff001fed32 = t170;
    *(uint8_t*)0x7fff001fed31 = t171;
    *(uint64_t*)0x7fff001fed30 = v3477;

    // 0x180e65429: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3496;

    // 0x180e65442: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x180e65488: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180e654cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf0611058a5bc76e7;

    // 0x180e654d6: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x180e654e6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3730;

    // 0x180e6559c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3943;

    // 0x180e655b4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xf5;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0xf6;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v3975;

    // 0x180e655e7: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3997;

    // 0x180e655f1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x5;
    *(uint8_t*)0x7fff001fedae = 0x5e;
    *(uint8_t*)0x7fff001fedad = 0xf7;
    *(uint8_t*)0x7fff001fedac = 0xef;
    *(uint8_t*)0x7fff001fedab = 0xd1;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0xae;
    *(uint64_t*)0x7fff001feda8 = v4048;

    // 0x180e655fc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t172;
    *(uint8_t*)0x7fff001fed6e = t173;
    *(uint8_t*)0x7fff001fed6d = t174;
    *(uint8_t*)0x7fff001fed6c = t175;
    *(uint8_t*)0x7fff001fed6b = t176;
    *(uint8_t*)0x7fff001fed6a = t177;
    *(uint8_t*)0x7fff001fed69 = t178;
    *(uint64_t*)0x7fff001fed68 = v4061;

    // 0x180e6560e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t179;
    *(uint8_t*)0x7fff001fedfe = t180;
    *(uint8_t*)0x7fff001fedfd = t181;
    *(uint8_t*)0x7fff001fedfc = t182;
    *(uint8_t*)0x7fff001fedfb = t183;
    *(uint8_t*)0x7fff001fedfa = t184;
    *(uint8_t*)0x7fff001fedf9 = t185;
    *(uint64_t*)0x7fff001fedf8 = v4076;

    // 0x180e65619: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t186;
    *(uint8_t*)0x7fff001fed7e = t187;
    *(uint8_t*)0x7fff001fed7d = t188;
    *(uint8_t*)0x7fff001fed7c = t189;
    *(uint8_t*)0x7fff001fed7b = t190;
    *(uint8_t*)0x7fff001fed7a = t191;
    *(uint8_t*)0x7fff001fed79 = t192;
    *(uint64_t*)0x7fff001fed78 = v4089;

    // 0x180e65627: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v4102;

    // 0x180e65632: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t193;
    *(uint8_t*)0x7fff001feda6 = t194;
    *(uint8_t*)0x7fff001feda5 = t195;
    *(uint8_t*)0x7fff001feda4 = t196;
    *(uint8_t*)0x7fff001feda3 = t197;
    *(uint8_t*)0x7fff001feda2 = t198;
    *(uint8_t*)0x7fff001feda1 = t199;
    *(uint64_t*)0x7fff001feda0 = v4115;

    // 0x180e65643: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x180320c9f = 0x0;
    *(uint8_t*)0x180320c9e = 0x0;
    *(uint8_t*)0x180320c9d = 0x0;
    *(uint8_t*)0x180320c9c = 0x0;
    *(uint8_t*)0x180320c9b = 0x0;
    *(uint8_t*)0x180320c9a = 0x0;
    *(uint8_t*)0x180320c99 = 0x0;
    *(uint64_t*)0x180320c98 = v3210;

    // 0x180e65661: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xfc;
    *(uint8_t*)0x7fff001fed86 = 0xe7;
    *(uint8_t*)0x7fff001fed85 = 0xd0;
    *(uint8_t*)0x7fff001fed84 = 0x25;
    *(uint8_t*)0x7fff001fed83 = 0xe3;
    *(uint8_t*)0x7fff001fed82 = 0x65;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4168;

    // 0x180e65678: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4192;

    // 0x180e65787: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4516;

    // 0x180e657d3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd4375acb2cee75d8;

    // 0x180e6580a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4670;

    // 0x180e658f4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4954;

    // 0x180e65940: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf3289ffa12deb0d;

    // 0x180e65984: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x83;
    *(uint8_t*)0x7fff001fed9e = 0xe4;
    *(uint8_t*)0x7fff001fed9d = 0x7e;
    *(uint8_t*)0x7fff001fed9c = 0x84;
    *(uint8_t*)0x7fff001fed9b = 0xd4;
    *(uint8_t*)0x7fff001fed9a = 0x7c;
    *(uint8_t*)0x7fff001fed99 = 0xe7;
    *(uint64_t*)0x7fff001fed98 = v5128;

    // 0x180e659c5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5110;

    // 0x180e659cc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x9f;
    *(uint8_t*)0x7fff001fee0e = 0x6e;
    *(uint8_t*)0x7fff001fee0d = 0x17;
    *(uint8_t*)0x7fff001fee0c = 0x50;
    *(uint8_t*)0x7fff001fee0b = 0x12;
    *(uint8_t*)0x7fff001fee0a = 0x78;
    *(uint8_t*)0x7fff001fee09 = 0xcf;
    *(uint64_t*)0x7fff001fee08 = v5233;

    // 0x180e65a19: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5338;

    // 0x180e65a7a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xb0;
    *(uint8_t*)0x7fff001fedfe = 0xfb;
    *(uint8_t*)0x7fff001fedfd = 0xe9;
    *(uint8_t*)0x7fff001fedfc = 0x1a;
    *(uint8_t*)0x7fff001fedfb = 0x46;
    *(uint8_t*)0x7fff001fedfa = 0x7;
    *(uint8_t*)0x7fff001fedf9 = 0x9c;
    *(uint64_t*)0x7fff001fedf8 = v5491;

    // 0x180e65ace: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x72;
    *(uint8_t*)0x7fff001fedf6 = 0x83;
    *(uint8_t*)0x7fff001fedf5 = 0x5d;
    *(uint8_t*)0x7fff001fedf4 = 0xfb;
    *(uint8_t*)0x7fff001fedf3 = 0x8b;
    *(uint8_t*)0x7fff001fedf2 = 0x7c;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v5581;

    // 0x180e65c4c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6116;

    // 0x180e65c81: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x9f;
    *(uint8_t*)0x7fff001fee46 = 0x6e;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0x50;
    *(uint8_t*)0x7fff001fee43 = 0x12;
    *(uint8_t*)0x7fff001fee42 = 0x78;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v6169;

    // 0x180e65c85: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t200;
    *(uint8_t*)0x7fff001fee7e = t201;
    *(uint8_t*)0x7fff001fee7d = t202;
    *(uint8_t*)0x7fff001fee7c = t203;
    *(uint8_t*)0x7fff001fee7b = t204;
    *(uint8_t*)0x7fff001fee7a = t205;
    *(uint8_t*)0x7fff001fee79 = t206;
    *(uint64_t*)0x7fff001fee78 = v5460;

    // 0x180e65c8a: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v5732;

    // 0x180e65c8f: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5986;

    // 0x180e65c97: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t214;
    *(uint8_t*)0x7fff001feee6 = t215;
    *(uint8_t*)0x7fff001feee5 = t216;
    *(uint8_t*)0x7fff001feee4 = t217;
    *(uint8_t*)0x7fff001feee3 = t218;
    *(uint8_t*)0x7fff001feee2 = t219;
    *(uint8_t*)0x7fff001feee1 = t220;
    *(uint64_t*)0x7fff001feee0 = v6138;

    // 0x180e65ce5: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t221;
    *(uint8_t*)0x7fff001fef0e = t222;
    *(uint8_t*)0x7fff001fef0d = t223;
    *(uint8_t*)0x7fff001fef0c = t224;
    *(uint8_t*)0x7fff001fef0b = t225;
    *(uint8_t*)0x7fff001fef0a = t226;
    *(uint8_t*)0x7fff001fef09 = t227;
    *(uint64_t*)0x7fff001fef08 = v6334;

    // 0x180e65d69: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t228;
    *(uint8_t*)0x7fff001fef36 = t229;
    *(uint8_t*)0x7fff001fef35 = t230;
    *(uint8_t*)0x7fff001fef34 = t231;
    *(uint8_t*)0x7fff001fef33 = t232;
    *(uint8_t*)0x7fff001fef32 = t233;
    *(uint8_t*)0x7fff001fef31 = t234;
    *(uint64_t*)0x7fff001fef30 = v6495;

    // 0x180e65d89: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0xa8;
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0x94;
    *(uint64_t*)0x7fff001fefd8 = v6524;

    // 0x18039e87e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x18039e883;

    // 0x18039e88b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x18039e890;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t235;
    *(uint8_t*)0x7fff001feff6 = t236;
    *(uint8_t*)0x7fff001feff5 = t237;
    *(uint8_t*)0x7fff001feff4 = t238;
    *(uint8_t*)0x7fff001feff3 = t239;
    *(uint8_t*)0x7fff001feff2 = t240;
    *(uint8_t*)0x7fff001feff1 = t241;
    *(uint64_t*)0x7fff001feff0 = v6809;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t242;
    *(uint8_t*)0x7fff001fefee = t243;
    *(uint8_t*)0x7fff001fefed = t244;
    *(uint8_t*)0x7fff001fefec = t245;
    *(uint8_t*)0x7fff001fefeb = t246;
    *(uint8_t*)0x7fff001fefea = t247;
    *(uint8_t*)0x7fff001fefe9 = t248;
    *(uint64_t*)0x7fff001fefe8 = v6767;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t249;
    *(uint8_t*)0x7fff001fefe6 = t250;
    *(uint8_t*)0x7fff001fefe5 = t251;
    *(uint8_t*)0x7fff001fefe4 = t252;
    *(uint8_t*)0x7fff001fefe3 = t253;
    *(uint8_t*)0x7fff001fefe2 = t254;
    *(uint8_t*)0x7fff001fefe1 = t255;
    *(uint64_t*)0x7fff001fefe0 = v6801;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6795;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t256;
```
