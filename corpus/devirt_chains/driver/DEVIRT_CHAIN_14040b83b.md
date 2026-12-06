# Devirtualized pseudocode — chain driver_14040b83b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b83b` |
| seed | `0x21f9eafc706a283` |
| insns_emulated | `4000` |
| expected_insns | `733` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8dadbf6694bb18c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 745 |
| raw mem_writes | 7291 |
| stmts after lifting | 8036 |
| constant-only writes before fold | 7388 |
| constant-only writes after fold  | 7388 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6832 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x63bf82065052b7d9
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8dadbf6694bb18c6
```

## CSE common sub-expressions

```
    t1 = (v3354 ^ v3352)
    t2 = (v3358 * v3352)
    t3 = (v3369 >> 0x3c)
    t4 = (v3378 >> 0x20)
    t5 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
    t6 = (v3396 ^ v3394)
    t7 = (v3398 * v3394)
    t8 = (v3409 >> 0x3c)
    t9 = (v3418 >> 0x20)
   t10 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t11 = (v3387 ^ v3365)
   t12 = (v3434 * v3352)
   t13 = (v3427 ^ v3405)
   t14 = (v3445 * v3394)
   t15 = (v3441 ^ v3452)
   t16 = (v3463 + v3456)
   t17 = (v3475 ^ v3473)
   t18 = (v3477 * v3473)
   t19 = (v3488 >> 0x3c)
   t20 = (v3497 >> 0x20)
   t21 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t22 = (v3506 ^ v3484)
   t23 = (v3513 * v3473)
   t24 = (v3520 ^ v3452)
   t25 = (v3531 ^ v3524)
   t26 = (v3542 ^ v3540)
   t27 = (v3557 * v3540)
   t28 = (v3568 >> 0x3c)
   t29 = (v3577 >> 0x20)
   t30 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t31 = (v3586 ^ v3564)
   t32 = (v3593 * v3540)
   t33 = (v3600 ^ v3452)
   t34 = (v3611 ^ v3604)
   t35 = (v3613 | v3533)
   t36 = concat(0x0, ((v3636 == 1) ? 0x1 : 0x0))
   t37 = (v3741 ^ v3739)
   t38 = (v3743 * v3739)
   t39 = (v3754 >> 0x3c)
   t40 = (v3763 >> 0x20)
   t41 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t42 = (v3772 ^ v3750)
   t43 = (v3792 * v3739)
   t44 = (v3799 ^ v3452)
   t45 = concat(0x0, ((v3825 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3869)
   t47 = (v3870 * v3465)
   t48 = (v4054 - v3877)
   t49 = (v3877 + v3640)
   t50 = -(v3877)
   t51 = (v4305 - v4096)
   t52 = (v4315 + v4307)
   t53 = (v4317 + v4298)
   t54 = (v4096 + v4064)
   t55 = (v4343 ^ v4339)
   t56 = (v4345 * v4339)
   t57 = (v4356 >> 0x3c)
   t58 = (v4365 >> 0x20)
   t59 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t60 = (v4374 ^ v4352)
   t61 = (v4397 * v4339)
   t62 = (v4410 ^ v4408)
   t63 = (v4412 * v4408)
   t64 = (v4423 >> 0x3c)
   t65 = (v4432 >> 0x20)
   t66 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t67 = (v4441 ^ v4419)
   t68 = (v4448 * v4408)
   t69 = (v4455 ^ v4404)
   t70 = (v4468 ^ v4466)
   t71 = (v4470 * v4466)
   t72 = (v4481 >> 0x3c)
   t73 = (v4490 >> 0x20)
   t74 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t75 = (v4506 ^ v4459)
   t76 = (v4499 ^ v4477)
   t77 = (v4515 * v4466)
   t78 = (v4522 ^ v4404)
   t79 = (v4533 ^ v4526)
   t80 = (v4535 | v4508)
   t81 = (v4551 ^ v4549)
   t82 = (v4555 * v4549)
   t83 = (v4566 >> 0x3c)
   t84 = (v4575 >> 0x20)
   t85 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t86 = (v4584 ^ v4562)
   t87 = (v4591 * v4549)
   t88 = (v4598 ^ v4404)
   t89 = (v4609 ^ v4602)
   t90 = (v4631 + v4389)
   t91 = (v4611 | v4542)
   t92 = concat(0x0, ((v4670 == 1) ? 0x1 : 0x0))
   t93 = (v4700 ^ v4698)
   t94 = (v4702 * v4698)
   t95 = (v4713 >> 0x3c)
   t96 = (v4722 >> 0x20)
   t97 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
   t98 = (v4731 ^ v4709)
   t99 = (v4738 * v4698)
  t100 = (v4745 ^ v4404)
  t101 = (v4389 + v4749)
  t102 = (v4766 + v4758)
  t103 = (v4840 + v4792)
  t104 = (v4389 + v5190)
  t105 = (v5229 + v5221)
  t106 = (v5412 & v5414)
  t107 = (v5416 + v5416)
  t108 = (v5431 + v5414)
  t109 = (v5433 - v5423)
  t110 = (v5453 & v5451)
  t111 = (v5441 & v5451)
  t112 = (v5469 >> 0x29)
  t113 = (v5414 >> 0x28)
  t114 = zext<?>(v5485)
  t115 = zext<?>(v5501)
  t116 = (v5443 & v5451)
  t117 = zext<?>(v5525)
  t118 = zext<?>(v5534)
  t119 = (v5535 << 0x29)
  t120 = (v5543 | v5510)
  t121 = (v5557 - v5550)
  t122 = (v5947 - v5945)
  t123 = (v5937 + v5949)
  t124 = (v5989 + v5987)
  t125 = (v6007 + v5999)
  t126 = (v6040 + v4749)
  t127 = (v6295 + v5256)
  t128 = (v6119 + v6303)
  t129 = (v6311 + 0x86a41)
  t130 = (v6495 * v6493)
  t131 = (v6501 >> 0x20)
  t132 = (v6510 >> 0x3c)
  t133 = (v6503 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t134 = (v6519 ^ v6497)
  t135 = (v6528 * v6493)
  t136 = (v6535 ^ v6489)
  t137 = (v6560 * v6539)
  t138 = -(v6562)
  t139 = (v6578 * v6539)
  t140 = (v6584 ^ v6489)
  t141 = (v6586 ^ v6580)
  t142 = (v6600 * v6539)
  t143 = (v6606 - v6602)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2056)
  t173 = extract<55:48>(v2056)
  t174 = extract<47:40>(v2056)
  t175 = extract<39:32>(v2056)
  t176 = extract<31:24>(v2056)
  t177 = extract<23:16>(v2056)
  t178 = extract<15:8>(v2056)
  t179 = extract<63:56>(v2051)
  t180 = extract<55:48>(v2051)
  t181 = extract<47:40>(v2051)
  t182 = extract<39:32>(v2051)
  t183 = extract<31:24>(v2051)
  t184 = extract<23:16>(v2051)
  t185 = extract<15:8>(v2051)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v2403)
  t208 = extract<55:48>(v2403)
  t209 = extract<47:40>(v2403)
  t210 = extract<39:32>(v2403)
  t211 = extract<31:24>(v2403)
  t212 = extract<23:16>(v2403)
  t213 = extract<15:8>(v2403)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2049)
  t222 = extract<55:48>(v2049)
  t223 = extract<47:40>(v2049)
  t224 = extract<39:32>(v2049)
  t225 = extract<31:24>(v2049)
  t226 = extract<23:16>(v2049)
  t227 = extract<15:8>(v2049)
  t228 = extract<63:56>(v3356)
  t229 = extract<55:48>(v3356)
  t230 = extract<47:40>(v3356)
  t231 = extract<39:32>(v3356)
  t232 = extract<31:24>(v3356)
  t233 = extract<23:16>(v3356)
  t234 = extract<15:8>(v3356)
  t235 = extract<63:56>(v3653)
  t236 = extract<55:48>(v3653)
  t237 = extract<47:40>(v3653)
  t238 = extract<39:32>(v3653)
  t239 = extract<31:24>(v3653)
  t240 = extract<23:16>(v3653)
  t241 = extract<15:8>(v3653)
  t242 = extract<63:56>(v3666)
  t243 = extract<55:48>(v3666)
  t244 = extract<47:40>(v3666)
  t245 = extract<39:32>(v3666)
  t246 = extract<31:24>(v3666)
  t247 = extract<23:16>(v3666)
  t248 = extract<15:8>(v3666)
  t249 = extract<63:56>(v3679)
  t250 = extract<55:48>(v3679)
  t251 = extract<47:40>(v3679)
  t252 = extract<39:32>(v3679)
  t253 = extract<31:24>(v3679)
  t254 = extract<23:16>(v3679)
  t255 = extract<15:8>(v3679)
  t256 = extract<63:56>(v3705)
  t257 = extract<55:48>(v3705)
  t258 = extract<47:40>(v3705)
  t259 = extract<39:32>(v3705)
  t260 = extract<31:24>(v3705)
  t261 = extract<23:16>(v3705)
  t262 = extract<15:8>(v3705)
  t263 = (v3803 - v3810)
  t264 = (extract<31:0>(v3827) & extract<31:0>(v3737))
  t265 = extract<63:56>(v4064)
  t266 = extract<55:48>(v4064)
  t267 = extract<47:40>(v4064)
  t268 = extract<39:32>(v4064)
  t269 = extract<31:24>(v4064)
  t270 = extract<23:16>(v4064)
  t271 = extract<15:8>(v4064)
  t272 = extract<63:56>(v4077)
  t273 = extract<55:48>(v4077)
  t274 = extract<47:40>(v4077)
  t275 = extract<39:32>(v4077)
  t276 = extract<31:24>(v4077)
  t277 = extract<23:16>(v4077)
  t278 = extract<15:8>(v4077)
  t279 = extract<63:56>(v5256)
  t280 = extract<55:48>(v5256)
  t281 = extract<47:40>(v5256)
  t282 = extract<39:32>(v5256)
  t283 = extract<31:24>(v5256)
  t284 = extract<23:16>(v5256)
  t285 = extract<15:8>(v5256)
  t286 = (extract<31:0>(v5478) & 0x1fc80f)
  t287 = (v5462 - v5455)
  t288 = (extract<31:0>(v5471) + zext<?>(v5495))
  t289 = (v5462 - v5510)
  t290 = (v5501 - (v5485 + zext<?>(v5519)))
  t291 = (v5525 + 0xfe407)
  t292 = extract<63:56>(v5571)
  t293 = extract<55:48>(v5571)
  t294 = extract<47:40>(v5571)
  t295 = extract<39:32>(v5571)
  t296 = extract<31:24>(v5571)
  t297 = extract<23:16>(v5571)
  t298 = extract<15:8>(v5571)
  t299 = extract<63:56>(v6021)
  t300 = extract<55:48>(v6021)
  t301 = extract<47:40>(v6021)
  t302 = extract<39:32>(v6021)
  t303 = extract<31:24>(v6021)
  t304 = extract<23:16>(v6021)
  t305 = extract<15:8>(v6021)
  t306 = extract<63:56>(v6367)
  t307 = extract<55:48>(v6367)
  t308 = extract<47:40>(v6367)
  t309 = extract<39:32>(v6367)
  t310 = extract<31:24>(v6367)
  t311 = extract<23:16>(v6367)
  t312 = extract<15:8>(v6367)
  t313 = extract<63:56>(v6375)
  t314 = extract<55:48>(v6375)
  t315 = extract<47:40>(v6375)
  t316 = extract<39:32>(v6375)
  t317 = extract<31:24>(v6375)
  t318 = extract<23:16>(v6375)
  t319 = extract<15:8>(v6375)
  t320 = extract<63:56>(v6407)
  t321 = extract<55:48>(v6407)
  t322 = extract<47:40>(v6407)
  t323 = extract<39:32>(v6407)
  t324 = extract<31:24>(v6407)
  t325 = extract<23:16>(v6407)
  t326 = extract<15:8>(v6407)
  t327 = extract<63:56>(v6405)
  t328 = extract<55:48>(v6405)
  t329 = extract<47:40>(v6405)
  t330 = extract<39:32>(v6405)
  t331 = extract<31:24>(v6405)
  t332 = extract<23:16>(v6405)
  t333 = extract<15:8>(v6405)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab64d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426f8247: mov rbp, rsp
    rbp = v2770;

    // 0x1426f8251: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1426f8259: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1426f8276: mov rax, rcx
    rax = v2816;

    // 0x1426f8279: mov r11, rcx
    r11 = v2816;

    // 0x1426f827f: mov rcx, rax
    rcx = v2822;

    // 0x1426f82aa: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1426f82e7: add rsi, rdi
    rsi = v2937;

    // 0x1426f830e: add rdi, r8
    rdi = v2984;

    // 0x1426f8369: mov r11, rax
    r11 = v3054;

    // 0x1426f836f: mov rcx, rax
    rcx = v3054;

    // 0x1426f8395: sub r14, r9
    r14 = v3139;

    // 0x1426f839b: add r8, r9
    r8 = v3155;

    // 0x1426f83a6: add r8, r14
    r8 = v3163;

    // 0x1426f83f5: add r9, r14
    r9 = v3270;

    // 0x1426f841d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1426f8421: mov rcx, qword ptr [rcx + 0x88]
    rcx = v2058;

    // 0x1426f8432: mov r14, rcx
    r14 = v3350;

    // 0x1426f8435: mov rdx, rcx
    rdx = v3350;

    // 0x1426f8438: xor r14, r10
    r14 = t1;

    // 0x1426f843b: imul r14, r10
    r14 = t2;

    // 0x1426f843f: mov rcx, r14
    rcx = v3365;

    // 0x1426f8442: shr rcx, 0x3c
    rcx = t3;

    // 0x1426f8446: mov rbx, r14
    rbx = v3365;

    // 0x1426f8449: shr rbx, 0x20
    rbx = t4;

    // 0x1426f844d: shr rbx, cl
    rbx = t5;

    // 0x1426f845a: mov r13, rdx
    r13 = v3356;

    // 0x1426f845d: xor r13, r15
    r13 = t6;

    // 0x1426f8460: imul r13, r15
    r13 = t7;

    // 0x1426f8464: mov rcx, r13
    rcx = v3405;

    // 0x1426f8467: shr rcx, 0x3c
    rcx = t8;

    // 0x1426f846b: mov r11, r13
    r11 = v3405;

    // 0x1426f846e: shr r11, 0x20
    r11 = t9;

    // 0x1426f8472: shr r11, cl
    r11 = t10;

    // 0x1426f8475: xor rbx, r14
    rbx = t11;

    // 0x1426f8478: imul rbx, r10
    rbx = t12;

    // 0x1426f847c: xor r11, r13
    r11 = t13;

    // 0x1426f847f: imul r11, r15
    r11 = t14;

    // 0x1426f8483: xor rbx, r11
    rbx = t15;

    // 0x1426f8490: add r10, rbx
    r10 = t16;

    // 0x1426f849d: mov r14, rdx
    r14 = v3356;

    // 0x1426f84a0: xor r14, rbx
    r14 = t17;

    // 0x1426f84a3: imul r14, rbx
    r14 = t18;

    // 0x1426f84a7: mov rcx, r14
    rcx = v3484;

    // 0x1426f84aa: shr rcx, 0x3c
    rcx = t19;

    // 0x1426f84ae: mov r15, r14
    r15 = v3484;

    // 0x1426f84b1: shr r15, 0x20
    r15 = t20;

    // 0x1426f84b5: shr r15, cl
    r15 = t21;

    // 0x1426f84b8: xor r15, r14
    r15 = t22;

    // 0x1426f84bb: imul r15, rbx
    r15 = t23;

    // 0x1426f84bf: xor r15, r11
    r15 = t24;

    // 0x1426f84cc: xor r14, r15
    r14 = t25;

    // 0x1426f84d9: mov r15, rdx
    r15 = v3356;

    // 0x1426f84dc: mov r12, rdx
    r12 = v3356;

    // 0x1426f84e6: xor r15, rbx
    r15 = t26;

    // 0x1426f84e9: imul r15, rbx
    r15 = t27;

    // 0x1426f84ed: mov rcx, r15
    rcx = v3564;

    // 0x1426f84f0: shr rcx, 0x3c
    rcx = t28;

    // 0x1426f84f4: mov r13, r15
    r13 = v3564;

    // 0x1426f84f7: shr r13, 0x20
    r13 = t29;

    // 0x1426f84fb: shr r13, cl
    r13 = t30;

    // 0x1426f84fe: xor r13, r15
    r13 = t31;

    // 0x1426f8501: imul r13, rbx
    r13 = t32;

    // 0x1426f8505: xor r13, r11
    r13 = t33;

    // 0x1426f8512: xor rcx, r13
    rcx = t34;

    // 0x1426f851c: or rcx, r14
    rcx = t35;

    // 0x1426f851f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x1426f8523: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x1426f852d: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x1426f8535: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x1426f8540: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x1426f854e: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2406;

    // 0x1426f855c: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x1426f858a: sete bl
    rbx = t36;

    // 0x1426f8597: mov rdi, r12
    rdi = v3544;

    // 0x1426f859a: xor rdi, rsi
    rdi = t37;

    // 0x1426f859d: imul rdi, rsi
    rdi = t38;

    // 0x1426f85a1: mov rcx, rdi
    rcx = v3750;

    // 0x1426f85a4: shr rcx, 0x3c
    rcx = t39;

    // 0x1426f85a8: mov r14, rdi
    r14 = v3750;

    // 0x1426f85ab: shr r14, 0x20
    r14 = t40;

    // 0x1426f85af: shr r14, cl
    r14 = t41;

    // 0x1426f85c0: xor r14, rdi
    r14 = t42;

    // 0x1426f85c3: imul r14, rsi
    r14 = t43;

    // 0x1426f85c7: xor r14, r11
    r14 = t44;

    // 0x1426f85da: sete r15b
    r15 = t45;

    // 0x1426f85e8: mov r8, r13
    r8 = v3735;

    // 0x1426f85eb: xor r8, rdi
    r8 = v3829;

    // 0x1426f85f2: mov rcx, r8
    rcx = v3840;

    // 0x1426f85f9: mov rsi, r8
    rsi = v3840;

    // 0x1426f8603: and r15d, ebx
    r15 = t46;

    // 0x1426f8606: imul r15, r10
    r15 = t47;

    // 0x1426f861b: mov r10, r13
    r10 = v3735;

    // 0x1426f861e: xor r10, r8
    r10 = v3892;

    // 0x1426f8625: mov rcx, r10
    rcx = v3903;

    // 0x1426f862c: mov rdi, r10
    rdi = v3903;

    // 0x1426f864a: mov r10, r13
    r10 = v3735;

    // 0x1426f864d: mov r14, r13
    r14 = v3735;

    // 0x1426f8650: xor r10, r8
    r10 = v3950;

    // 0x1426f8657: mov rcx, r10
    rcx = v3963;

    // 0x1426f865e: mov r11, r10
    r11 = v3963;

    // 0x1426f868c: mov r10, rdi
    r10 = v4021;

    // 0x1426f868f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1426f86ab: sub rdi, r15
    rdi = t48;

    // 0x1426f86ae: lea r9, [r15 + rdx]
    r9 = t49;

    // 0x1426f86b9: neg r15
    r15 = t50;

    // 0x1426f86c0: imul rdi, r8
    rdi = v4056;

    // 0x1426f86d8: mov r10, r14
    r10 = v3954;

    // 0x1426f86e2: xor r10, r8
    r10 = v4120;

    // 0x1426f86e9: mov rcx, r10
    rcx = v4142;

    // 0x1426f86f0: mov r11, r10
    r11 = v4142;

    // 0x1426f86f7: shr r11, cl
    r11 = v4157;

    // 0x1426f871d: mov rdx, rcx
    rdx = v4223;

    // 0x1426f872a: mov r10, r14
    r10 = v3954;

    // 0x1426f872d: xor r10, r8
    r10 = v4227;

    // 0x1426f8734: mov rcx, r10
    rcx = v4238;

    // 0x1426f873b: mov rbx, r10
    rbx = v4238;

    // 0x1426f8759: mov r11, r15
    r11 = v4077;

    // 0x1426f875c: sub r11, rdi
    r11 = t51;

    // 0x1426f8769: add rsi, r11
    rsi = t52;

    // 0x1426f876c: add rsi, rbx
    rsi = t53;

    // 0x1426f876f: lea r12, [rdi + r9]
    r12 = t54;

    // 0x1426f8781: mov r9, qword ptr [rbp - 0x40]
    r9 = v3653;

    // 0x1426f8785: mov r8, r9
    r8 = v4341;

    // 0x1426f8788: xor r8, rdi
    r8 = t55;

    // 0x1426f878b: imul r8, rdi
    r8 = t56;

    // 0x1426f878f: mov rcx, r8
    rcx = v4352;

    // 0x1426f8792: shr rcx, 0x3c
    rcx = t57;

    // 0x1426f8796: mov rdx, r8
    rdx = v4352;

    // 0x1426f8799: shr rdx, 0x20
    rdx = t58;

    // 0x1426f879d: shr rdx, cl
    rdx = t59;

    // 0x1426f87a0: add r12, rsi
    r12 = v4333;

    // 0x1426f87a3: sub r11, rsi
    r11 = v4307;

    // 0x1426f87a6: xor rdx, r8
    rdx = t60;

    // 0x1426f87a9: imul rdx, rdi
    rdx = t61;

    // 0x1426f87b7: mov r8, r9
    r8 = v4341;

    // 0x1426f87ba: xor r8, rdi
    r8 = t62;

    // 0x1426f87bd: imul r8, rdi
    r8 = t63;

    // 0x1426f87c1: mov rcx, r8
    rcx = v4419;

    // 0x1426f87c4: shr rcx, 0x3c
    rcx = t64;

    // 0x1426f87c8: mov rsi, r8
    rsi = v4419;

    // 0x1426f87cb: shr rsi, 0x20
    rsi = t65;

    // 0x1426f87cf: shr rsi, cl
    rsi = t66;

    // 0x1426f87d2: xor rsi, r8
    rsi = t67;

    // 0x1426f87d5: imul rsi, rdi
    rsi = t68;

    // 0x1426f87d9: xor rsi, rdx
    rsi = t69;

    // 0x1426f87e6: mov r8, r9
    r8 = v4341;

    // 0x1426f87e9: xor r8, rdi
    r8 = t70;

    // 0x1426f87ec: imul r8, rdi
    r8 = t71;

    // 0x1426f87f0: mov rcx, r8
    rcx = v4477;

    // 0x1426f87f3: shr rcx, 0x3c
    rcx = t72;

    // 0x1426f87f7: mov r10, r8
    r10 = v4477;

    // 0x1426f87fa: shr r10, 0x20
    r10 = t73;

    // 0x1426f87fe: shr r10, cl
    r10 = t74;

    // 0x1426f880b: xor rcx, rsi
    rcx = t75;

    // 0x1426f880e: xor r10, r8
    r10 = t76;

    // 0x1426f8811: imul r10, rdi
    r10 = t77;

    // 0x1426f8815: xor r10, rdx
    r10 = t78;

    // 0x1426f8822: xor rsi, r10
    rsi = t79;

    // 0x1426f8825: or rsi, rcx
    rsi = t80;

    // 0x1426f8832: mov r8, r9
    r8 = v4341;

    // 0x1426f8835: mov r15, r9
    r15 = v4341;

    // 0x1426f8838: xor r8, rdi
    r8 = t81;

    // 0x1426f883b: imul r8, rdi
    r8 = t82;

    // 0x1426f883f: mov rcx, r8
    rcx = v4562;

    // 0x1426f8842: shr rcx, 0x3c
    rcx = t83;

    // 0x1426f8846: mov r10, r8
    r10 = v4562;

    // 0x1426f8849: shr r10, 0x20
    r10 = t84;

    // 0x1426f884d: shr r10, cl
    r10 = t85;

    // 0x1426f8850: xor r10, r8
    r10 = t86;

    // 0x1426f8853: imul r10, rdi
    r10 = t87;

    // 0x1426f8857: xor r10, rdx
    r10 = t88;

    // 0x1426f8864: xor rcx, r10
    rcx = t89;

    // 0x1426f8867: mov r8, r13
    r8 = v4030;

    // 0x1426f886d: mov r9, qword ptr [rbp - 0x20]
    r9 = v2867;

    // 0x1426f887e: add r14, r11
    r14 = t90;

    // 0x1426f888e: or rcx, rsi
    rcx = t91;

    // 0x1426f8899: sete dil
    rdi = t92;

    // 0x1426f88a0: mov r10, r9
    r10 = v4678;

    // 0x1426f88b1: mov rsi, r15
    rsi = v4553;

    // 0x1426f88b4: xor rsi, rax
    rsi = t93;

    // 0x1426f88b7: imul rsi, rax
    rsi = t94;

    // 0x1426f88bb: mov rcx, rsi
    rcx = v4709;

    // 0x1426f88be: shr rcx, 0x3c
    rcx = t95;

    // 0x1426f88c2: mov r15, rsi
    r15 = v4709;

    // 0x1426f88c5: shr r15, 0x20
    r15 = t96;

    // 0x1426f88c9: shr r15, cl
    r15 = t97;

    // 0x1426f88cc: xor r15, rsi
    r15 = t98;

    // 0x1426f88cf: imul r15, rax
    r15 = t99;

    // 0x1426f88d3: xor r15, rdx
    r15 = t100;

    // 0x1426f88d6: lea rax, [r11 + r15]
    rax = t101;

    // 0x1426f88da: sub rax, r14
    rax = v4756;

    // 0x1426f88e7: add r9, rax
    r9 = t102;

    // 0x1426f88f2: add r12, rax
    r12 = v4381;

    // 0x1426f88f5: mov r10, r11
    r10 = v4389;

    // 0x1426f88f8: sub r10, rax
    r10 = v4790;

    // 0x1426f8905: mov rsi, r13
    rsi = v4674;

    // 0x1426f8908: xor r13, rbx
    r13 = v4800;

    // 0x1426f890f: mov rcx, r13
    rcx = v4811;

    // 0x1426f8916: mov rdx, r13
    rdx = v4811;

    // 0x1426f892a: add rdi, r10
    rdi = t103;

    // 0x1426f893e: mov rbx, rsi
    rbx = v4802;

    // 0x1426f8941: xor rbx, r10
    rbx = v4861;

    // 0x1426f8948: mov rcx, rbx
    rcx = v4872;

    // 0x1426f894f: mov r13, rbx
    r13 = v4872;

    // 0x1426f897a: mov rax, rsi
    rax = v4802;

    // 0x1426f897d: xor rax, rdx
    rax = v4928;

    // 0x1426f8984: mov rcx, rax
    rcx = v4939;

    // 0x1426f898b: mov rbx, rax
    rbx = v4939;

    // 0x1426f89af: mov r8, qword ptr [rbp - 0x10]
    r8 = v3050;

    // 0x1426f89c1: add r12, rdi
    r12 = v4782;

    // 0x1426f89d4: mov rbx, rsi
    rbx = v4802;

    // 0x1426f89db: xor rbx, rdx
    rbx = v5040;

    // 0x1426f89e2: mov rcx, rbx
    rcx = v5062;

    // 0x1426f89e9: mov r10, rbx
    r10 = v5062;

    // 0x1426f8a1a: mov rdx, rcx
    rdx = v5132;

    // 0x1426f8a27: xor rsi, rax
    rsi = v5141;

    // 0x1426f8a2e: mov rcx, rsi
    rcx = v5150;

    // 0x1426f8a35: mov r8, rsi
    r8 = v5150;

    // 0x1426f8a49: add r11, r8
    r11 = t104;

    // 0x1426f8a4c: sub r11, r14
    r11 = v5197;

    // 0x1426f8a4f: sub r11, r9
    r11 = v5205;

    // 0x1426f8a52: sub r11, rdi
    r11 = v5213;

    // 0x1426f8a5f: add r14, r11
    r14 = t105;

    // 0x1426f8a62: mov r10, rdx
    r10 = v5139;

    // 0x1426f8a6d: add r14, r12
    r14 = v5023;

    // 0x1426f8a70: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x1426f8a7e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3720;

    // 0x1426f8a85: mov r9, qword ptr [rbp - 0x40]
    r9 = v3653;

    // 0x1426f8a89: sub r9, rsi
    r9 = v5294;

    // 0x1426f8a91: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4205;

    // 0x1426f8aa3: mov rax, qword ptr [rbp - 0x60]
    rax = v4641;

    // 0x1426f8aa7: or rax, qword ptr [rbp - 0x20]
    rax = v4678;

    // 0x1426f8aab: mov rcx, rax
    rcx = v5340;

    // 0x1426f8aae: mov r13, rax
    r13 = v5340;

    // 0x1426f8ab1: or rcx, qword ptr [rbp - 0x38]
    rcx = v5006;

    // 0x1426f8ab9: or rcx, rax
    rcx = v5358;

    // 0x1426f8abc: or rcx, r10
    rcx = v5239;

    // 0x1426f8abf: mov rax, r9
    rax = v5296;

    // 0x1426f8ac6: add rax, rsi
    rax = v5287;

    // 0x1426f8ac9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x1426f8ade: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3356;

    // 0x1426f8ae5: and rsi, rdx
    rsi = t106;

    // 0x1426f8ae8: add rsi, rsi
    rsi = t107;

    // 0x1426f8af5: add rax, rdx
    rax = t108;

    // 0x1426f8af8: mov rdi, rax
    rdi = v5433;

    // 0x1426f8afb: sub rax, rsi
    rax = t109;

    // 0x1426f8b08: mov r10, rdx
    r10 = v5414;

    // 0x1426f8b0b: and r10, rsi
    r10 = t110;

    // 0x1426f8b0e: and rdi, rsi
    rdi = t111;

    // 0x1426f8b11: mov r11, rdx
    r11 = v5414;

    // 0x1426f8b14: shr r11, 0x29
    r11 = t112;

    // 0x1426f8b18: shr rdx, 0x28
    rdx = t113;

    // 0x1426f8b1c: and edx, 0x1fc80f
    rdx = t114;

    // 0x1426f8b25: adc r11d, 0
    r11 = t115;

    // 0x1426f8b29: and rax, rsi
    rax = t116;

    // 0x1426f8b2f: sbb r11d, edx
    r11 = t117;

    // 0x1426f8b32: add r11d, 0xfe407
    r11 = t118;

    // 0x1426f8b39: shl r11, 0x29
    r11 = t119;

    // 0x1426f8b3d: or r11, rax
    r11 = t120;

    // 0x1426f8b40: mov rax, qword ptr [rbp - 0xa8]
    rax = v3666;

    // 0x1426f8b47: sub rax, r11
    rax = t121;

    // 0x1426f8b4e: add rax, r11
    rax = v5550;

    // 0x1426f8b63: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2880;

    // 0x1426f8b6e: mov rax, r13
    rax = v5349;

    // 0x1426f8b71: mov r9, r13
    r9 = v5349;

    // 0x1426f8b74: or rax, qword ptr [rbp - 0x50]
    rax = v4036;

    // 0x1426f8b78: or rax, qword ptr [rbp - 0x18]
    rax = v5604;

    // 0x1426f8b7c: mov r11, rax
    r11 = v5611;

    // 0x1426f8b7f: imul r11, rdx
    r11 = v5594;

    // 0x1426f8ba9: mov r13, qword ptr [rbp - 0x38]
    r13 = v5006;

    // 0x1426f8bad: or r13, qword ptr [rbp - 0x10]
    r13 = v5139;

    // 0x1426f8bb5: add r11, r12
    r11 = v5630;

    // 0x1426f8bbf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3720;

    // 0x1426f8bc3: mov rdi, rdx
    rdi = v5688;

    // 0x1426f8bd5: and r11, rsi
    r11 = v5451;

    // 0x1426f8bf6: or r12, rdx
    r12 = v5742;

    // 0x1426f8bf9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3679;

    // 0x1426f8c00: sub rdx, r12
    rdx = v5787;

    // 0x1426f8c07: add rdx, r12
    rdx = v5780;

    // 0x1426f8c1f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3692;

    // 0x1426f8c3c: add r10, rdi
    r10 = v5826;

    // 0x1426f8c51: add rax, rdi
    rax = v5850;

    // 0x1426f8c58: add rax, r10
    rax = v5840;

    // 0x1426f8c62: mov rax, qword ptr [rbp - 0xc0]
    rax = v3705;

    // 0x1426f8c69: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3954;

    // 0x1426f8c70: sub rax, rdx
    rax = v5889;

    // 0x1426f8c77: add rax, rdx
    rax = v5891;

    // 0x1426f8c8b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1426f8c9f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3640;

    // 0x1426f8ca6: mov rax, qword ptr [rbp - 0x70]
    rax = v4077;

    // 0x1426f8caa: sub rax, rdx
    rax = t122;

    // 0x1426f8cad: add rcx, rax
    rcx = t123;

    // 0x1426f8cb0: add rax, qword ptr [rbp - 0x68]
    rax = v5949;

    // 0x1426f8cb4: mov r10, r9
    r10 = v5602;

    // 0x1426f8cbb: sub rax, rcx
    rax = v5965;

    // 0x1426f8cbe: mov rsi, rax
    rsi = v5979;

    // 0x1426f8ccb: add rax, rsi
    rax = t124;

    // 0x1426f8cce: add rcx, qword ptr [rbp - 0x90]
    rcx = v4064;

    // 0x1426f8cdf: add rsi, rcx
    rsi = t125;

    // 0x1426f8ce6: add rsi, rax
    rsi = v6009;

    // 0x1426f8cfa: add rcx, r15
    rcx = t126;

    // 0x1426f8d0f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x1426f8d1c: sub rax, rcx
    rax = v6073;

    // 0x1426f8d30: add rcx, rdx
    rcx = v6065;

    // 0x1426f8d33: add rcx, rsi
    rcx = v6103;

    // 0x1426f8d66: add rdx, rcx
    rdx = v6162;

    // 0x1426f8d7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4036;

    // 0x1426f8d7e: imul rcx, rdx
    rcx = v6189;

    // 0x1426f8d93: imul rdi, rdx
    rdi = v6199;

    // 0x1426f8da9: sub rdi, rdx
    rdi = v6207;

    // 0x1426f8dbd: sub rdi, rsi
    rdi = v6225;

    // 0x1426f8dc0: mov r8, rdi
    r8 = v6247;

    // 0x1426f8dd7: add rcx, rdx
    rcx = v6271;

    // 0x1426f8dda: add rcx, rsi
    rcx = v6279;

    // 0x1426f8ddd: add rcx, rdi
    rcx = v6287;

    // 0x1426f8de0: add rcx, r14
    rcx = t127;

    // 0x1426f8de3: add rax, rcx
    rax = t128;

    // 0x1426f8de6: add rax, 0x86a41
    rax = t129;

    // 0x1426f8dec: mov r12, rbx
    r12 = v5388;

    // 0x1426f8df6: pop rbp
    rbp = v2057;

    // 0x14038dda4: mov rsp, r12
    rsp = v6327;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5380;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5571;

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
    r9 = v5801;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5870;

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
    rdx = v5905;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6361;

    // 0x14014ff7b: mov rax, rcx
    rax = v6355;

    // 0x14014ff88: mov r10, rsi
    r10 = v6489;

    // 0x14014ff8b: imul r10, r8
    r10 = t130;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6497;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t131;

    // 0x14014ff96: mov rcx, r10
    rcx = v6497;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t132;

    // 0x14014ff9d: shr rbx, cl
    rbx = t133;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6411;

    // 0x14014ffa3: xor rbx, r10
    rbx = t134;

    // 0x14014ffa6: imul rbx, r8
    rbx = t135;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t136;

    // 0x14014ffb1: or rax, r9
    rax = v6385;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t137;

    // 0x14014ffc9: neg rcx
    rcx = t138;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t139;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t140;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t141;

    // 0x14014fff8: imul rdx, rbx
    rdx = t142;

    // 0x140150003: sub r9, rdx
    r9 = t143;

    // 0x140150006: mov rdx, rax
    rdx = v6553;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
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
    *(uint8_t*)0x7fff001fee77 = t151;
    *(uint8_t*)0x7fff001fee76 = t152;
    *(uint8_t*)0x7fff001fee75 = t153;
    *(uint8_t*)0x7fff001fee74 = t154;
    *(uint8_t*)0x7fff001fee73 = t155;
    *(uint8_t*)0x7fff001fee72 = t156;
    *(uint8_t*)0x7fff001fee71 = t157;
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
    *(uint8_t*)0x7fff001fee97 = t158;
    *(uint8_t*)0x7fff001fee96 = t159;
    *(uint8_t*)0x7fff001fee95 = t160;
    *(uint8_t*)0x7fff001fee94 = t161;
    *(uint8_t*)0x7fff001fee93 = t162;
    *(uint8_t*)0x7fff001fee92 = t163;
    *(uint8_t*)0x7fff001fee91 = t164;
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
    *(uint8_t*)0x7fff001feecf = t165;
    *(uint8_t*)0x7fff001feece = t166;
    *(uint8_t*)0x7fff001feecd = t167;
    *(uint8_t*)0x7fff001feecc = t168;
    *(uint8_t*)0x7fff001feecb = t169;
    *(uint8_t*)0x7fff001feeca = t170;
    *(uint8_t*)0x7fff001feec9 = t171;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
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
    *(uint8_t*)0x7fff001fef2f = t179;
    *(uint8_t*)0x7fff001fef2e = t180;
    *(uint8_t*)0x7fff001fef2d = t181;
    *(uint8_t*)0x7fff001fef2c = t182;
    *(uint8_t*)0x7fff001fef2b = t183;
    *(uint8_t*)0x7fff001fef2a = t184;
    *(uint8_t*)0x7fff001fef29 = t185;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t186;
    *(uint8_t*)0x7fff001fef3e = t187;
    *(uint8_t*)0x7fff001fef3d = t188;
    *(uint8_t*)0x7fff001fef3c = t189;
    *(uint8_t*)0x7fff001fef3b = t190;
    *(uint8_t*)0x7fff001fef3a = t191;
    *(uint8_t*)0x7fff001fef39 = t192;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef97 = t207;
    *(uint8_t*)0x7fff001fef96 = t208;
    *(uint8_t*)0x7fff001fef95 = t209;
    *(uint8_t*)0x7fff001fef94 = t210;
    *(uint8_t*)0x7fff001fef93 = t211;
    *(uint8_t*)0x7fff001fef92 = t212;
    *(uint8_t*)0x7fff001fef91 = t213;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t214;
    *(uint8_t*)0x7fff001fef9e = t215;
    *(uint8_t*)0x7fff001fef9d = t216;
    *(uint8_t*)0x7fff001fef9c = t217;
    *(uint8_t*)0x7fff001fef9b = t218;
    *(uint8_t*)0x7fff001fef9a = t219;
    *(uint8_t*)0x7fff001fef99 = t220;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t221;
    *(uint8_t*)0x7fff001fefb6 = t222;
    *(uint8_t*)0x7fff001fefb5 = t223;
    *(uint8_t*)0x7fff001fefb4 = t224;
    *(uint8_t*)0x7fff001fefb3 = t225;
    *(uint8_t*)0x7fff001fefb2 = t226;
    *(uint8_t*)0x7fff001fefb1 = t227;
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

    // 0x14040b852: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab64e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab64f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426f8246: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426f8261: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1426f829f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xef5a4ea41a0ebc88;

    // 0x1426f82a6: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x1426f82be: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e5011721375c75e;

    // 0x1426f82c4: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1426f82d1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e5011721375c75d;

    // 0x1426f82d7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1426f8343: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe4275b4f47283244;

    // 0x1426f8358: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2880;

    // 0x1426f837d: cmp r14, 0x48
    *(bytes<0>*)<sym> = 0x97456c3000;

    // 0x1426f839e: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3050;

    // 0x1426f83b3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x8d;
    *(uint8_t*)0x7fff001fee0e = 0xef;
    *(uint8_t*)0x7fff001fee0d = 0xd9;
    *(uint8_t*)0x7fff001fee0c = 0xd;
    *(uint8_t*)0x7fff001fee0b = 0x1a;
    *(uint8_t*)0x7fff001fee0a = 0x59;
    *(uint8_t*)0x7fff001fee09 = 0x24;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1426f83c7: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1426f8409: cmp rax, r11
    *(bytes<0>*)<sym> = 0x50;

    // 0x1426f84df: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t228;
    *(uint8_t*)0x7fff001fed9e = t229;
    *(uint8_t*)0x7fff001fed9d = t230;
    *(uint8_t*)0x7fff001fed9c = t231;
    *(uint8_t*)0x7fff001fed9b = t232;
    *(uint8_t*)0x7fff001fed9a = t233;
    *(uint8_t*)0x7fff001fed99 = t234;
    *(uint64_t*)0x7fff001fed98 = v3356;

    // 0x1426f8526: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xc;
    *(uint8_t*)0x7fff001fed96 = 0xe6;
    *(uint8_t*)0x7fff001fed95 = 0xd8;
    *(uint8_t*)0x7fff001fed94 = 0x5;
    *(uint8_t*)0x7fff001fed93 = 0x4f;
    *(uint8_t*)0x7fff001fed92 = 0xd2;
    *(uint8_t*)0x7fff001fed91 = 0x7f;
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x1426f8531: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t235;
    *(uint8_t*)0x7fff001fedf6 = t236;
    *(uint8_t*)0x7fff001fedf5 = t237;
    *(uint8_t*)0x7fff001fedf4 = t238;
    *(uint8_t*)0x7fff001fedf3 = t239;
    *(uint8_t*)0x7fff001fedf2 = t240;
    *(uint8_t*)0x7fff001fedf1 = t241;
    *(uint64_t*)0x7fff001fedf0 = v3653;

    // 0x1426f8539: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t242;
    *(uint8_t*)0x7fff001fed8e = t243;
    *(uint8_t*)0x7fff001fed8d = t244;
    *(uint8_t*)0x7fff001fed8c = t245;
    *(uint8_t*)0x7fff001fed8b = t246;
    *(uint8_t*)0x7fff001fed8a = t247;
    *(uint8_t*)0x7fff001fed89 = t248;
    *(uint64_t*)0x7fff001fed88 = v3666;

    // 0x1426f8547: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t249;
    *(uint8_t*)0x7fff001fed86 = t250;
    *(uint8_t*)0x7fff001fed85 = t251;
    *(uint8_t*)0x7fff001fed84 = t252;
    *(uint8_t*)0x7fff001fed83 = t253;
    *(uint8_t*)0x7fff001fed82 = t254;
    *(uint8_t*)0x7fff001fed81 = t255;
    *(uint64_t*)0x7fff001fed80 = v3679;

    // 0x1426f8555: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3692;

    // 0x1426f8563: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t256;
    *(uint8_t*)0x7fff001fed76 = t257;
    *(uint8_t*)0x7fff001fed75 = t258;
    *(uint8_t*)0x7fff001fed74 = t259;
    *(uint8_t*)0x7fff001fed73 = t260;
    *(uint8_t*)0x7fff001fed72 = t261;
    *(uint8_t*)0x7fff001fed71 = t262;
    *(uint64_t*)0x7fff001fed70 = v3705;

    // 0x1426f8578: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3720;

    // 0x1426f85bc: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3282;

    // 0x1426f85d7: cmp r14, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x1426f8603: and r15d, ebx
    *(bytes<0>*)<sym> = t264;

    // 0x1426f869d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4036;

    // 0x1426f86b2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t265;
    *(uint8_t*)0x7fff001feda6 = t266;
    *(uint8_t*)0x7fff001feda5 = t267;
    *(uint8_t*)0x7fff001feda4 = t268;
    *(uint8_t*)0x7fff001feda3 = t269;
    *(uint8_t*)0x7fff001feda2 = t270;
    *(uint8_t*)0x7fff001feda1 = t271;
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x1426f86bc: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t272;
    *(uint8_t*)0x7fff001fedc6 = t273;
    *(uint8_t*)0x7fff001fedc5 = t274;
    *(uint8_t*)0x7fff001fedc4 = t275;
    *(uint8_t*)0x7fff001fedc3 = t276;
    *(uint8_t*)0x7fff001fedc2 = t277;
    *(uint8_t*)0x7fff001fedc1 = t278;
    *(uint64_t*)0x7fff001fedc0 = v4077;

    // 0x1426f86c7: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x7d;
    *(uint8_t*)0x7fff001fedb6 = 0xf5;
    *(uint8_t*)0x7fff001fedb5 = 0xea;
    *(uint8_t*)0x7fff001fedb4 = 0x8f;
    *(uint8_t*)0x7fff001fedb3 = 0xeb;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0x7b;
    *(uint64_t*)0x7fff001fedb0 = v4100;

    // 0x1426f86db: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3954;

    // 0x1426f8716: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x45;
    *(uint8_t*)0x7fff001fedbe = 0xef;
    *(uint8_t*)0x7fff001fedbd = 0xf3;
    *(uint8_t*)0x7fff001fedbc = 0x41;
    *(uint8_t*)0x7fff001fedbb = 0x16;
    *(uint8_t*)0x7fff001fedba = 0x9;
    *(uint8_t*)0x7fff001fedb9 = 0xa;
    *(uint64_t*)0x7fff001fedb8 = v4205;

    // 0x1426f874b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4269;

    // 0x1426f8884: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4641;

    // 0x1426f88a3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4678;

    // 0x1426f89b9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5006;

    // 0x1426f89d7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4802;

    // 0x1426f8a0a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x34d9654ffa1a0f5;

    // 0x1426f8a65: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5139;

    // 0x1426f8acd: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t279;
    *(uint8_t*)0x7fff001fee46 = t280;
    *(uint8_t*)0x7fff001fee45 = t281;
    *(uint8_t*)0x7fff001fee44 = t282;
    *(uint8_t*)0x7fff001fee43 = t283;
    *(uint8_t*)0x7fff001fee42 = t284;
    *(uint8_t*)0x7fff001fee41 = t285;
    *(uint64_t*)0x7fff001fee40 = v5256;

    // 0x1426f8ad0: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5380;

    // 0x1426f8b1c: and edx, 0x1fc80f
    *(bytes<0>*)<sym> = t286;

    // 0x1426f8b22: cmp rdi, r10
    *(bytes<0>*)<sym> = t287;

    // 0x1426f8b25: adc r11d, 0
    *(bytes<0>*)<sym> = t288;

    // 0x1426f8b2c: cmp rdi, rax
    *(bytes<0>*)<sym> = t289;

    // 0x1426f8b2f: sbb r11d, edx
    *(bytes<0>*)<sym> = t290;

    // 0x1426f8b32: add r11d, 0xfe407
    *(bytes<0>*)<sym> = t291;

    // 0x1426f8b51: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
    *(uint64_t*)0x7fff001fee70 = v5571;

    // 0x1426f8bb8: mov qword ptr [rbx + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5669;

    // 0x1426f8bdb: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426f8be8: cmp r11, rdx
    *(bytes<0>*)<sym> = v5710;

    // 0x1426f8c0a: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v5801;

    // 0x1426f8c5b: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5870;

    // 0x1426f8c7a: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5905;

    // 0x1426f8ce9: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t299;
    *(uint8_t*)0x7fff001fefde = t300;
    *(uint8_t*)0x7fff001fefdd = t301;
    *(uint8_t*)0x7fff001fefdc = t302;
    *(uint8_t*)0x7fff001fefdb = t303;
    *(uint8_t*)0x7fff001fefda = t304;
    *(uint8_t*)0x7fff001fefd9 = t305;
    *(uint64_t*)0x7fff001fefd8 = v6021;

    // 0x1426f8d4a: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6129;

    // 0x1426f8d69: mov qword ptr [rbx + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6170;

    // 0x14038dda7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14038ddac;

    // 0x14038ddb4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14038ddb8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t306;
    *(uint8_t*)0x7fff001feff6 = t307;
    *(uint8_t*)0x7fff001feff5 = t308;
    *(uint8_t*)0x7fff001feff4 = t309;
    *(uint8_t*)0x7fff001feff3 = t310;
    *(uint8_t*)0x7fff001feff2 = t311;
    *(uint8_t*)0x7fff001feff1 = t312;
    *(uint64_t*)0x7fff001feff0 = v6367;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t313;
    *(uint8_t*)0x7fff001fefee = t314;
    *(uint8_t*)0x7fff001fefed = t315;
    *(uint8_t*)0x7fff001fefec = t316;
    *(uint8_t*)0x7fff001fefeb = t317;
    *(uint8_t*)0x7fff001fefea = t318;
    *(uint8_t*)0x7fff001fefe9 = t319;
    *(uint64_t*)0x7fff001fefe8 = v6375;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t320;
    *(uint8_t*)0x7fff001fefe6 = t321;
    *(uint8_t*)0x7fff001fefe5 = t322;
    *(uint8_t*)0x7fff001fefe4 = t323;
    *(uint8_t*)0x7fff001fefe3 = t324;
    *(uint8_t*)0x7fff001fefe2 = t325;
    *(uint8_t*)0x7fff001fefe1 = t326;
    *(uint64_t*)0x7fff001fefe0 = v6407;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t327;
    *(uint8_t*)0x7fff001fefde = t328;
    *(uint8_t*)0x7fff001fefdd = t329;
    *(uint8_t*)0x7fff001fefdc = t330;
    *(uint8_t*)0x7fff001fefdb = t331;
    *(uint8_t*)0x7fff001fefda = t332;
    *(uint8_t*)0x7fff001fefd9 = t333;
    *(uint64_t*)0x7fff001fefd8 = v6405;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x8dadbf6694bb18c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
