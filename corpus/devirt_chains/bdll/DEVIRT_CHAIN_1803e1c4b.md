# Devirtualized pseudocode — chain bdll_1803e1c4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e1c4b` |
| seed | `0x4979f0d1b8ce1049` |
| insns_emulated | `1086` |
| expected_insns | `994` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 1499 |
| stmts after lifting | 2439 |
| constant-only writes before fold | 1518 |
| constant-only writes after fold  | 1518 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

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
    t1 = (v3298 * v3283)
    t2 = -(v3518)
    t3 = (v3545 + v3564)
    t4 = -(v3585)
    t5 = (v3600 - v3518)
    t6 = (v3619 + v2051)
    t7 = (v3724 + v4125)
    t8 = (v5558 * v5560)
    t9 = (v5566 * v5560)
   t10 = (v5560 - v4104)
   t11 = (v5580 - v5554)
   t12 = (v5562 + v5607)
   t13 = (v5568 + v5607)
   t14 = (v5617 - v5554)
   t15 = (v5633 - v5554)
   t16 = (v5771 * v5773)
   t17 = (v5779 * v5773)
   t18 = (v5773 - v5737)
   t19 = (v5804 - v5767)
   t20 = (v5775 + v5741)
   t21 = (v5781 + v5741)
   t22 = (v5828 - v5767)
   t23 = (v5844 - v5767)
   t24 = (v5812 + v5935)
   t25 = (v5949 * v5951)
   t26 = (v5951 - v5737)
   t27 = (v5965 + v5935)
   t28 = (v6060 - v6056)
   t29 = (v6068 + v6031)
   t30 = (v5953 + v5741)
   t31 = (v6098 - v6056)
   t32 = (v6212 * v3518)
   t33 = (v6214 + v6167)
   t34 = (v6317 + v6315)
   t35 = (v6342 * v6344)
   t36 = (v6344 - v4104)
   t37 = (v6358 + v6315)
   t38 = (v6391 - v5641)
   t39 = (v6401 + v6409)
   t40 = (v6423 - v6419)
   t41 = (v6431 + v6409)
   t42 = (v6346 + v4125)
   t43 = (v6459 - v6419)
   t44 = (v7148 - v6114)
   t45 = (v6366 - v6475)
   t46 = (v7389 * v7391)
   t47 = (v7391 - v7420)
   t48 = (v7420 + v7430)
   t49 = (v7442 - v7434)
   t50 = -(v7460)
   t51 = (v7498 - v7434)
   t52 = (v7553 + v7545)
   t53 = (v7611 + v7603)
   t54 = (v7743 + v6114)
   t55 = (v7813 + v3585)
   t56 = (v7872 + v6475)
   t57 = (v8247 * v8245)
   t58 = (v8253 >> 0x20)
   t59 = (v8262 >> 0x3c)
   t60 = (v8255 >> (zext<64>(extract<7:0>(v8264)) & 0x3f))
   t61 = (v8271 ^ v8249)
   t62 = (v8278 * v8245)
   t63 = (v8285 ^ v8243)
   t64 = (v8296 * v8289)
   t65 = (v8302 ^ v8298)
   t66 = (v8289 * v8319)
   t67 = (v8325 ^ v8321)
   t68 = extract<63:0>(bvudiv(0x0, zext<?>(v8133)))
   t69 = extract<63:0>(bvurem(0x0, zext<?>(v8133)))
   t70 = extract<63:56>(v2059)
   t71 = extract<55:48>(v2059)
   t72 = extract<47:40>(v2059)
   t73 = extract<39:32>(v2059)
   t74 = extract<31:24>(v2059)
   t75 = extract<23:16>(v2059)
   t76 = extract<15:8>(v2059)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2049)
   t99 = extract<55:48>(v2049)
  t100 = extract<47:40>(v2049)
  t101 = extract<39:32>(v2049)
  t102 = extract<31:24>(v2049)
  t103 = extract<23:16>(v2049)
  t104 = extract<15:8>(v2049)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2247)
  t127 = extract<55:48>(v2247)
  t128 = extract<47:40>(v2247)
  t129 = extract<39:32>(v2247)
  t130 = extract<31:24>(v2247)
  t131 = extract<23:16>(v2247)
  t132 = extract<15:8>(v2247)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v3283)
  t155 = extract<55:48>(v3283)
  t156 = extract<47:40>(v3283)
  t157 = extract<39:32>(v3283)
  t158 = extract<31:24>(v3283)
  t159 = extract<23:16>(v3283)
  t160 = extract<15:8>(v3283)
  t161 = extract<63:56>(v3518)
  t162 = extract<55:48>(v3518)
  t163 = extract<47:40>(v3518)
  t164 = extract<39:32>(v3518)
  t165 = extract<31:24>(v3518)
  t166 = extract<23:16>(v3518)
  t167 = extract<15:8>(v3518)
  t168 = extract<63:56>(v3585)
  t169 = extract<55:48>(v3585)
  t170 = extract<47:40>(v3585)
  t171 = extract<39:32>(v3585)
  t172 = extract<31:24>(v3585)
  t173 = extract<23:16>(v3585)
  t174 = extract<15:8>(v3585)
  t175 = extract<63:56>(v3600)
  t176 = extract<55:48>(v3600)
  t177 = extract<47:40>(v3600)
  t178 = extract<39:32>(v3600)
  t179 = extract<31:24>(v3600)
  t180 = extract<23:16>(v3600)
  t181 = extract<15:8>(v3600)
  t182 = extract<63:56>(v3627)
  t183 = extract<55:48>(v3627)
  t184 = extract<47:40>(v3627)
  t185 = extract<39:32>(v3627)
  t186 = extract<31:24>(v3627)
  t187 = extract<23:16>(v3627)
  t188 = extract<15:8>(v3627)
  t189 = extract<63:56>(v3659)
  t190 = extract<55:48>(v3659)
  t191 = extract<47:40>(v3659)
  t192 = extract<39:32>(v3659)
  t193 = extract<31:24>(v3659)
  t194 = extract<23:16>(v3659)
  t195 = extract<15:8>(v3659)
  t196 = extract<63:56>(v3672)
  t197 = extract<55:48>(v3672)
  t198 = extract<47:40>(v3672)
  t199 = extract<39:32>(v3672)
  t200 = extract<31:24>(v3672)
  t201 = extract<23:16>(v3672)
  t202 = extract<15:8>(v3672)
  t203 = extract<63:56>(v3685)
  t204 = extract<55:48>(v3685)
  t205 = extract<47:40>(v3685)
  t206 = extract<39:32>(v3685)
  t207 = extract<31:24>(v3685)
  t208 = extract<23:16>(v3685)
  t209 = extract<15:8>(v3685)
  t210 = extract<63:56>(v3698)
  t211 = extract<55:48>(v3698)
  t212 = extract<47:40>(v3698)
  t213 = extract<39:32>(v3698)
  t214 = extract<31:24>(v3698)
  t215 = extract<23:16>(v3698)
  t216 = extract<15:8>(v3698)
  t217 = extract<63:56>(v3711)
  t218 = extract<55:48>(v3711)
  t219 = extract<47:40>(v3711)
  t220 = extract<39:32>(v3711)
  t221 = extract<31:24>(v3711)
  t222 = extract<23:16>(v3711)
  t223 = extract<15:8>(v3711)
  t224 = extract<63:56>(v4144)
  t225 = extract<55:48>(v4144)
  t226 = extract<47:40>(v4144)
  t227 = extract<39:32>(v4144)
  t228 = extract<31:24>(v4144)
  t229 = extract<23:16>(v4144)
  t230 = extract<15:8>(v4144)
  t231 = extract<63:56>(v5588)
  t232 = extract<55:48>(v5588)
  t233 = extract<47:40>(v5588)
  t234 = extract<39:32>(v5588)
  t235 = extract<31:24>(v5588)
  t236 = extract<23:16>(v5588)
  t237 = extract<15:8>(v5588)
  t238 = extract<63:56>(v5641)
  t239 = extract<55:48>(v5641)
  t240 = extract<47:40>(v5641)
  t241 = extract<39:32>(v5641)
  t242 = extract<31:24>(v5641)
  t243 = extract<23:16>(v5641)
  t244 = extract<15:8>(v5641)
  t245 = extract<63:56>(v5660)
  t246 = extract<55:48>(v5660)
  t247 = extract<47:40>(v5660)
  t248 = extract<39:32>(v5660)
  t249 = extract<31:24>(v5660)
  t250 = extract<23:16>(v5660)
  t251 = extract<15:8>(v5660)
  t252 = extract<63:56>(v5679)
  t253 = extract<55:48>(v5679)
  t254 = extract<47:40>(v5679)
  t255 = extract<39:32>(v5679)
  t256 = extract<31:24>(v5679)
  t257 = extract<23:16>(v5679)
  t258 = extract<15:8>(v5679)
  t259 = extract<63:56>(v5865)
  t260 = extract<55:48>(v5865)
  t261 = extract<47:40>(v5865)
  t262 = extract<39:32>(v5865)
  t263 = extract<31:24>(v5865)
  t264 = extract<23:16>(v5865)
  t265 = extract<15:8>(v5865)
  t266 = extract<63:56>(v5973)
  t267 = extract<55:48>(v5973)
  t268 = extract<47:40>(v5973)
  t269 = extract<39:32>(v5973)
  t270 = extract<31:24>(v5973)
  t271 = extract<23:16>(v5973)
  t272 = extract<15:8>(v5973)
  t273 = extract<63:56>(v6114)
  t274 = extract<55:48>(v6114)
  t275 = extract<47:40>(v6114)
  t276 = extract<39:32>(v6114)
  t277 = extract<31:24>(v6114)
  t278 = extract<23:16>(v6114)
  t279 = extract<15:8>(v6114)
  t280 = extract<63:56>(v6127)
  t281 = extract<55:48>(v6127)
  t282 = extract<47:40>(v6127)
  t283 = extract<39:32>(v6127)
  t284 = extract<31:24>(v6127)
  t285 = extract<23:16>(v6127)
  t286 = extract<15:8>(v6127)
  t287 = extract<63:56>(v6167)
  t288 = extract<55:48>(v6167)
  t289 = extract<47:40>(v6167)
  t290 = extract<39:32>(v6167)
  t291 = extract<31:24>(v6167)
  t292 = extract<23:16>(v6167)
  t293 = extract<15:8>(v6167)
  t294 = extract<63:56>(v6234)
  t295 = extract<55:48>(v6234)
  t296 = extract<47:40>(v6234)
  t297 = extract<39:32>(v6234)
  t298 = extract<31:24>(v6234)
  t299 = extract<23:16>(v6234)
  t300 = extract<15:8>(v6234)
  t301 = extract<63:56>(v6319)
  t302 = extract<55:48>(v6319)
  t303 = extract<47:40>(v6319)
  t304 = extract<39:32>(v6319)
  t305 = extract<31:24>(v6319)
  t306 = extract<23:16>(v6319)
  t307 = extract<15:8>(v6319)
  t308 = extract<63:56>(v6475)
  t309 = extract<55:48>(v6475)
  t310 = extract<47:40>(v6475)
  t311 = extract<39:32>(v6475)
  t312 = extract<31:24>(v6475)
  t313 = extract<23:16>(v6475)
  t314 = extract<15:8>(v6475)
  t315 = extract<63:56>(v7401)
  t316 = extract<55:48>(v7401)
  t317 = extract<47:40>(v7401)
  t318 = extract<39:32>(v7401)
  t319 = extract<31:24>(v7401)
  t320 = extract<23:16>(v7401)
  t321 = extract<15:8>(v7401)
  t322 = extract<63:56>(v7567)
  t323 = extract<55:48>(v7567)
  t324 = extract<47:40>(v7567)
  t325 = extract<39:32>(v7567)
  t326 = extract<31:24>(v7567)
  t327 = extract<23:16>(v7567)
  t328 = extract<15:8>(v7567)
  t329 = extract<63:56>(v7653)
  t330 = extract<55:48>(v7653)
  t331 = extract<47:40>(v7653)
  t332 = extract<39:32>(v7653)
  t333 = extract<31:24>(v7653)
  t334 = extract<23:16>(v7653)
  t335 = extract<15:8>(v7653)
  t336 = extract<63:56>(v7775)
  t337 = extract<55:48>(v7775)
  t338 = extract<47:40>(v7775)
  t339 = extract<39:32>(v7775)
  t340 = extract<31:24>(v7775)
  t341 = extract<23:16>(v7775)
  t342 = extract<15:8>(v7775)
  t343 = extract<63:56>(v7794)
  t344 = extract<55:48>(v7794)
  t345 = extract<47:40>(v7794)
  t346 = extract<39:32>(v7794)
  t347 = extract<31:24>(v7794)
  t348 = extract<23:16>(v7794)
  t349 = extract<15:8>(v7794)
  t350 = extract<63:56>(v7853)
  t351 = extract<55:48>(v7853)
  t352 = extract<47:40>(v7853)
  t353 = extract<39:32>(v7853)
  t354 = extract<31:24>(v7853)
  t355 = extract<23:16>(v7853)
  t356 = extract<15:8>(v7853)
  t357 = extract<63:56>(v7904)
  t358 = extract<55:48>(v7904)
  t359 = extract<47:40>(v7904)
  t360 = extract<39:32>(v7904)
  t361 = extract<31:24>(v7904)
  t362 = extract<23:16>(v7904)
  t363 = extract<15:8>(v7904)
  t364 = extract<63:56>(v8169)
  t365 = extract<55:48>(v8169)
  t366 = extract<47:40>(v8169)
  t367 = extract<39:32>(v8169)
  t368 = extract<31:24>(v8169)
  t369 = extract<23:16>(v8169)
  t370 = extract<15:8>(v8169)
  t371 = extract<63:56>(v8127)
  t372 = extract<55:48>(v8127)
  t373 = extract<47:40>(v8127)
  t374 = extract<39:32>(v8127)
  t375 = extract<31:24>(v8127)
  t376 = extract<23:16>(v8127)
  t377 = extract<15:8>(v8127)
  t378 = extract<63:56>(v8161)
  t379 = extract<55:48>(v8161)
  t380 = extract<47:40>(v8161)
  t381 = extract<39:32>(v8161)
  t382 = extract<31:24>(v8161)
  t383 = extract<23:16>(v8161)
  t384 = extract<15:8>(v8161)
  t385 = (v8155 & v8304)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021b732: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813c8854: mov rbp, rsp
    rbp = v2770;

    // 0x1813c885e: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x1813c8863: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1813c886f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1813c88c4: imul rcx, rbx
    rcx = v2870;

    // 0x1813c891c: mov rsi, rdx
    rsi = v2794;

    // 0x1813c8932: sub rsi, r9
    rsi = v3002;

    // 0x1813c8942: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1813c895b: add r8, r9
    r8 = v3053;

    // 0x1813c8968: mov r14, rsi
    r14 = v3028;

    // 0x1813c896b: xor r14, r11
    r14 = v3069;

    // 0x1813c8972: mov rcx, r14
    rcx = v3080;

    // 0x1813c8979: mov r9, r14
    r9 = v3080;

    // 0x1813c8983: add r8, r10
    r8 = v3061;

    // 0x1813c8997: mov r11, rsi
    r11 = v3028;

    // 0x1813c899a: xor r11, r14
    r11 = v3128;

    // 0x1813c89a1: mov rcx, r11
    rcx = v3139;

    // 0x1813c89a8: mov r10, r11
    r10 = v3139;

    // 0x1813c89bf: mov rdx, r12
    rdx = v2673;

    // 0x1813c89c2: mov r12, rsi
    r12 = v3028;

    // 0x1813c89c5: xor r12, r15
    r12 = v3175;

    // 0x1813c89cc: mov rcx, r12
    rcx = v3188;

    // 0x1813c89d3: mov r11, r12
    r11 = v3188;

    // 0x1813c89f2: mov r15, rsi
    r15 = v3028;

    // 0x1813c89f5: xor r15, r14
    r15 = v3232;

    // 0x1813c89fc: mov rcx, r15
    rcx = v3243;

    // 0x1813c8a03: mov r12, r15
    r12 = v3243;

    // 0x1813c8a14: mov r14, qword ptr [rdx + 0xb8]
    r14 = v2054;

    // 0x1813c8a2f: imul rcx, r14
    rcx = t1;

    // 0x1813c8a33: sub rcx, rsi
    rcx = v3305;

    // 0x1813c8a3a: add rcx, rsi
    rcx = v3028;

    // 0x1813c8aa0: mov r12, rdi
    r12 = v2807;

    // 0x1813c8aa9: mov rbx, r10
    rbx = v3485;

    // 0x1813c8ab3: mov rax, rdx
    rax = v3177;

    // 0x1813c8abd: mov r10, qword ptr [rdx + 8]
    r10 = v2059;

    // 0x1813c8ac1: mov r11, r15
    r11 = v3463;

    // 0x1813c8add: mov r11, r14
    r11 = v3539;

    // 0x1813c8ae0: sub r11, r10
    r11 = t2;

    // 0x1813c8af8: add r11, r15
    r11 = t3;

    // 0x1813c8afb: imul r11, rbx
    r11 = v3577;

    // 0x1813c8b06: sub r14, r11
    r14 = t4;

    // 0x1813c8b0d: sub r14, r10
    r14 = t5;

    // 0x1813c8b10: add r14, qword ptr [rdx + 0xc8]
    r14 = t6;

    // 0x1813c8b1e: mov r10, qword ptr [rdx]
    r10 = v2710;

    // 0x1813c8b28: mov r10, qword ptr [rdx + 0x38]
    r10 = v2050;

    // 0x1813c8b33: mov rdx, qword ptr [rdx + 0x78]
    rdx = v2048;

    // 0x1813c8b3b: mov r10, qword ptr [rax + 0x80]
    r10 = v2049;

    // 0x1813c8b46: mov r10, qword ptr [rax + 0xa0]
    r10 = v2055;

    // 0x1813c8b51: mov r10, qword ptr [rax + 0xf0]
    r10 = v2247;

    // 0x1813c8b5f: mov r15, qword ptr [rax + 0x138]
    r15 = v2053;

    // 0x1813c8bb2: add r8, r10
    r8 = v3802;

    // 0x1813c8bbf: mov r11, rsi
    r11 = v3028;

    // 0x1813c8bc2: xor r11, r10
    r11 = v3818;

    // 0x1813c8bc9: mov rcx, r11
    rcx = v3829;

    // 0x1813c8bd0: mov rax, r11
    rax = v3829;

    // 0x1813c8bf2: mov rdx, rax
    rdx = v3873;

    // 0x1813c8c06: mov rax, rcx
    rax = v3860;

    // 0x1813c8c09: mov r11, rcx
    r11 = v3860;

    // 0x1813c8c0c: xor r11, r10
    r11 = v3893;

    // 0x1813c8c13: mov rcx, r11
    rcx = v3906;

    // 0x1813c8c1a: mov r9, r11
    r9 = v3906;

    // 0x1813c8c2e: mov r14, rax
    r14 = v3895;

    // 0x1813c8c31: xor r14, rbx
    r14 = v3935;

    // 0x1813c8c38: mov rcx, r14
    rcx = v3946;

    // 0x1813c8c3f: mov r8, r14
    r8 = v3946;

    // 0x1813c8c71: mov r10, rax
    r10 = v3895;

    // 0x1813c8c74: mov r13, rax
    r13 = v3895;

    // 0x1813c8c77: xor r10, r9
    r10 = v4013;

    // 0x1813c8c7e: mov rcx, r10
    rcx = v4026;

    // 0x1813c8c85: mov rbx, r10
    rbx = v4026;

    // 0x1813c8cb7: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1813c8cd6: add r15, rdi
    r15 = t7;

    // 0x1813c8cf9: sub r10, r9
    r10 = v4177;

    // 0x1813c8cfc: imul r10, qword ptr [rbp - 0xa0]
    r10 = v4179;

    // 0x1813c8d14: mov r14, r13
    r14 = v4017;

    // 0x1813c8d1b: xor r14, r11
    r14 = v4200;

    // 0x1813c8d22: mov rcx, r14
    rcx = v4222;

    // 0x1813c8d29: mov r15, r14
    r15 = v4222;

    // 0x1813c8d3a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2849;

    // 0x1813c8d55: mov rdi, rax
    rdi = v4295;

    // 0x1813c8d65: mov rbx, r13
    rbx = v4017;

    // 0x1813c8d68: xor rbx, r11
    rbx = v4301;

    // 0x1813c8d6f: mov rcx, rbx
    rcx = v4312;

    // 0x1813c8d76: mov rax, rbx
    rax = v4312;

    // 0x1813c8d97: add r10, r9
    r10 = v4187;

    // 0x1813c8d9a: mov rcx, rax
    rcx = v4370;

    // 0x1813c8db1: add r13, r10
    r13 = v4388;

    // 0x1813c8dbe: mov rdx, rsi
    rdx = v3028;

    // 0x1813c8dc1: xor rdx, r10
    rdx = v4428;

    // 0x1813c8dc8: mov rcx, rdx
    rcx = v4439;

    // 0x1813c8dcf: mov r8, rdx
    r8 = v4439;

    // 0x1813c8de6: mov rbx, rsi
    rbx = v3028;

    // 0x1813c8de9: xor rbx, r11
    rbx = v4475;

    // 0x1813c8df0: mov rcx, rbx
    rcx = v4486;

    // 0x1813c8df7: mov rdx, rbx
    rdx = v4486;

    // 0x1813c8e19: mov r11, rsi
    r11 = v3028;

    // 0x1813c8e1c: xor r11, r10
    r11 = v4537;

    // 0x1813c8e23: mov rcx, r11
    rcx = v4548;

    // 0x1813c8e2a: mov rbx, r11
    rbx = v4548;

    // 0x1813c8e58: mov r10, qword ptr [rbp - 8]
    r10 = v2910;

    // 0x1813c8e94: mov r8, rsi
    r8 = v3028;

    // 0x1813c8e97: xor r8, rax
    r8 = v4678;

    // 0x1813c8e9e: mov rcx, r8
    rcx = v4689;

    // 0x1813c8ea5: mov r10, r8
    r10 = v4689;

    // 0x1813c8eac: shr r10, cl
    r10 = v4704;

    // 0x1813c8ecb: mov r10, rcx
    r10 = v4753;

    // 0x1813c8ed8: mov r8, rsi
    r8 = v3028;

    // 0x1813c8edb: xor r8, rax
    r8 = v4757;

    // 0x1813c8ee2: mov rcx, r8
    rcx = v4768;

    // 0x1813c8ee9: mov r11, r8
    r11 = v4768;

    // 0x1813c8ef9: mov rbx, r10
    rbx = v4799;

    // 0x1813c8f14: mov rax, r11
    rax = v4830;

    // 0x1813c8f1a: sub rax, r15
    rax = v4850;

    // 0x1813c8f27: mov r10, rsi
    r10 = v3028;

    // 0x1813c8f2a: xor r10, r8
    r10 = v4866;

    // 0x1813c8f31: mov rcx, r10
    rcx = v4877;

    // 0x1813c8f38: mov rdx, r10
    rdx = v4877;

    // 0x1813c8f60: mov r10, rsi
    r10 = v3028;

    // 0x1813c8f63: xor r10, rax
    r10 = v4927;

    // 0x1813c8f6a: mov rcx, r10
    rcx = v4938;

    // 0x1813c8f71: mov r8, r10
    r8 = v4938;

    // 0x1813c8f9c: mov r10, rsi
    r10 = v3028;

    // 0x1813c8f9f: xor r10, rdx
    r10 = v4994;

    // 0x1813c8fa6: mov rcx, r10
    rcx = v5005;

    // 0x1813c8fad: mov r11, r10
    r11 = v5005;

    // 0x1813c8fdc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2973;

    // 0x1813c8fe9: add r9, r13
    r9 = v4420;

    // 0x1813c9001: mov rbx, r10
    rbx = v5107;

    // 0x1813c901c: mov r10, rsi
    r10 = v3028;

    // 0x1813c901f: xor r10, rax
    r10 = v5135;

    // 0x1813c9026: mov rcx, r10
    rcx = v5146;

    // 0x1813c902d: mov r11, r10
    r11 = v5146;

    // 0x1813c9056: mov r11, rcx
    r11 = v5217;

    // 0x1813c9059: mov rax, rdi
    rax = v4645;

    // 0x1813c905c: or rax, rbx
    rax = v5113;

    // 0x1813c905f: or rax, qword ptr [rbp - 0x50]
    rax = v3434;

    // 0x1813c9067: or rax, qword ptr [rbp - 0x18]
    rax = v5237;

    // 0x1813c906b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4341;

    // 0x1813c906f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3485;

    // 0x1813c9076: or rdi, r10
    rdi = v5253;

    // 0x1813c9098: or rax, qword ptr [rbp - 0xd8]
    rax = v5244;

    // 0x1813c909f: or rax, rdi
    rax = v5297;

    // 0x1813c90c9: xor rsi, rdi
    rsi = v5343;

    // 0x1813c90d0: mov rcx, rsi
    rcx = v5352;

    // 0x1813c90d7: mov rax, rsi
    rax = v5352;

    // 0x1813c90f9: mov rcx, rax
    rcx = v5412;

    // 0x1813c90ff: sub rcx, r15
    rcx = v5421;

    // 0x1813c9102: sub rcx, qword ptr [rbp - 0x98]
    rcx = v5429;

    // 0x1813c9109: sub rcx, r12
    rcx = v5437;

    // 0x1813c9120: add r9, r12
    r9 = v5463;

    // 0x1813c9134: add rcx, rsi
    rcx = v5481;

    // 0x1813c9148: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2794;

    // 0x1813c9161: mov r14, qword ptr [rbp - 0x78]
    r14 = v3463;

    // 0x1813c9169: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4144;

    // 0x1813c916d: sub rcx, rdx
    rcx = v5544;

    // 0x1813c9170: imul rcx, r10
    rcx = v5546;

    // 0x1813c917e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3672;

    // 0x1813c9182: imul r9, rsi
    r9 = t8;

    // 0x1813c9190: imul rdi, rsi
    rdi = t9;

    // 0x1813c9194: sub rsi, qword ptr [rbp - 0xe0]
    rsi = t10;

    // 0x1813c919b: sub rsi, rdx
    rsi = v5572;

    // 0x1813c919e: sub rsi, rcx
    rsi = t11;

    // 0x1813c91a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4125;

    // 0x1813c91a9: add r9, rsi
    r9 = t12;

    // 0x1813c91ac: sub r9, rdx
    r9 = v5609;

    // 0x1813c91af: add rdi, rsi
    rdi = t13;

    // 0x1813c91b2: sub rdi, rdx
    rdi = v5625;

    // 0x1813c91b5: add rdx, rcx
    rdx = v5554;

    // 0x1813c91bf: sub r9, rcx
    r9 = t14;

    // 0x1813c91c6: sub rdi, rcx
    rdi = t15;

    // 0x1813c91d7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3481;

    // 0x1813c9214: mov r13, qword ptr [rbp - 0x40]
    r13 = v4017;

    // 0x1813c9218: add r13, rcx
    r13 = v5741;

    // 0x1813c921b: sub r13, r9
    r13 = v5751;

    // 0x1813c921e: imul r13, r10
    r13 = v5759;

    // 0x1813c922c: mov r12, qword ptr [rbp - 0x60]
    r12 = v3685;

    // 0x1813c9230: imul r11, r12
    r11 = t16;

    // 0x1813c923e: imul r15, r12
    r15 = t17;

    // 0x1813c9242: sub r12, r8
    r12 = t18;

    // 0x1813c924c: sub r12, r9
    r12 = v5785;

    // 0x1813c924f: sub r12, r13
    r12 = t19;

    // 0x1813c9252: add r11, rcx
    r11 = t20;

    // 0x1813c9255: sub r11, r9
    r11 = v5820;

    // 0x1813c9258: add r15, rcx
    r15 = t21;

    // 0x1813c925b: sub r15, r9
    r15 = v5836;

    // 0x1813c925e: lea rdx, [r9 + r13]
    rdx = v5767;

    // 0x1813c9269: sub r11, r13
    r11 = t22;

    // 0x1813c9270: sub r15, r13
    r15 = t23;

    // 0x1813c9280: mov r11, rdi
    r11 = v5700;

    // 0x1813c92ae: add r12, rdi
    r12 = t24;

    // 0x1813c92bf: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3698;

    // 0x1813c92c3: imul r10, rsi
    r10 = t25;

    // 0x1813c92c7: sub rsi, r8
    rsi = t26;

    // 0x1813c92ca: sub rsi, r13
    rsi = v5957;

    // 0x1813c92cd: add rsi, rdi
    rsi = t27;

    // 0x1813c92d0: mov r8, rsi
    r8 = v5973;

    // 0x1813c92d7: mov rsi, r12
    rsi = v5937;

    // 0x1813c92da: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4341;

    // 0x1813c92e9: mov rbx, r9
    rbx = v5903;

    // 0x1813c92ef: sub rbx, rsi
    rbx = v6015;

    // 0x1813c9303: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5255;

    // 0x1813c930a: mov rsi, r14
    rsi = v6052;

    // 0x1813c930d: imul rsi, r8
    rsi = v5981;

    // 0x1813c9311: sub r9, r13
    r9 = v5903;

    // 0x1813c9314: sub r9, rsi
    r9 = t28;

    // 0x1813c9317: add r9, rdx
    r9 = t29;

    // 0x1813c931a: add r10, rcx
    r10 = t30;

    // 0x1813c931d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4645;

    // 0x1813c9325: sub r10, r13
    r10 = v6084;

    // 0x1813c9328: sub r10, rsi
    r10 = t31;

    // 0x1813c932b: lea rcx, [rsi + r9]
    rcx = v6056;

    // 0x1813c9336: sub r10, r9
    r10 = v6106;

    // 0x1813c933d: mov r8, rdi
    r8 = v5996;

    // 0x1813c9340: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3627;

    // 0x1813c9352: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3600;

    // 0x1813c9356: sub rdi, r8
    rdi = v6165;

    // 0x1813c935d: mov rcx, rdi
    rcx = v6167;

    // 0x1813c9364: sub rsi, r8
    rsi = v6148;

    // 0x1813c9367: sub rsi, rcx
    rsi = v6192;

    // 0x1813c937c: imul rdx, qword ptr [rbp - 0x100]
    rdx = t32;

    // 0x1813c9384: add rdx, rdi
    rdx = t33;

    // 0x1813c9387: sub rdx, rcx
    rdx = v6218;

    // 0x1813c938a: sub rdx, rsi
    rdx = v6226;

    // 0x1813c9391: add rsi, rcx
    rsi = v6188;

    // 0x1813c93b7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4084;

    // 0x1813c93d8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5588;

    // 0x1813c93dc: add rdx, rcx
    rdx = t34;

    // 0x1813c93f2: mov r11, qword ptr [rbp - 0x88]
    r11 = v3711;

    // 0x1813c93f9: imul rbx, r11
    rbx = t35;

    // 0x1813c93fd: sub r11, qword ptr [rbp - 0xe0]
    r11 = t36;

    // 0x1813c9404: sub r11, r10
    r11 = v6350;

    // 0x1813c9407: add r11, rcx
    r11 = t37;

    // 0x1813c940a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4341;

    // 0x1813c9419: mov rdi, r9
    rdi = v6289;

    // 0x1813c941c: sub rdi, qword ptr [rbp - 0x98]
    rdi = t38;

    // 0x1813c9423: sub rdi, rdx
    rdi = v6393;

    // 0x1813c9430: add rdi, rcx
    rdi = t39;

    // 0x1813c9433: imul r14, r11
    r14 = v6366;

    // 0x1813c9437: sub r9, r10
    r9 = v6289;

    // 0x1813c943a: sub r9, r14
    r9 = t40;

    // 0x1813c943d: add r9, rcx
    r9 = t41;

    // 0x1813c9440: add rbx, qword ptr [rbp - 0x28]
    rbx = t42;

    // 0x1813c9449: sub rbx, r10
    rbx = v6447;

    // 0x1813c944c: sub rbx, r14
    rbx = t43;

    // 0x1813c944f: lea rcx, [r14 + r9]
    rcx = v6419;

    // 0x1813c9457: sub rbx, r9
    rbx = v6467;

    // 0x1813c9464: mov rcx, qword ptr [rbp - 8]
    rcx = v5311;

    // 0x1813c9481: add rcx, qword ptr [rbp - 0xb0]
    rcx = v5328;

    // 0x1813c948c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3873;

    // 0x1813c9493: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4370;

    // 0x1813c94b5: lea r9, [rcx + r8]
    r9 = v6540;

    // 0x1813c94b9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4830;

    // 0x1813c94d0: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4799;

    // 0x1813c94db: lea r14, [r9 + rdx]
    r14 = v6577;

    // 0x1813c94df: mov rsi, rdx
    rsi = v6601;

    // 0x1813c94f9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5107;

    // 0x1813c950b: sub rax, rsi
    rax = v6630;

    // 0x1813c950e: sub rax, rdx
    rax = v6655;

    // 0x1813c953b: add rdx, rax
    rdx = v6698;

    // 0x1813c953e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6700;

    // 0x1813c9569: sub rax, rdx
    rax = v6723;

    // 0x1813c9579: mov r14, qword ptr [rbp - 0x30]
    r14 = v4645;

    // 0x1813c9588: sub rax, rsi
    rax = v6756;

    // 0x1813c95a3: sub rax, rsi
    rax = v6791;

    // 0x1813c95be: sub rax, rsi
    rax = v6824;

    // 0x1813c95d2: mov r9, rdi
    r9 = v6411;

    // 0x1813c95e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6319;

    // 0x1813c95e4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6376;

    // 0x1813c95eb: sub rsi, rdi
    rsi = v6903;

    // 0x1813c95ee: sub rsi, r9
    rsi = v6907;

    // 0x1813c95f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5660;

    // 0x1813c95fd: sub rdx, rdi
    rdx = v6938;

    // 0x1813c9600: sub rdx, r9
    rdx = v6940;

    // 0x1813c9603: sub rdx, rsi
    rdx = v6948;

    // 0x1813c9606: mov rax, rcx
    rax = v6638;

    // 0x1813c9611: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5679;

    // 0x1813c9615: sub rcx, rdi
    rcx = v6981;

    // 0x1813c9618: sub rcx, r9
    rcx = v6983;

    // 0x1813c961b: sub rcx, rsi
    rcx = v6991;

    // 0x1813c961e: sub rcx, rdx
    rcx = v6999;

    // 0x1813c9621: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5383;

    // 0x1813c9630: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6033;

    // 0x1813c963c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5998;

    // 0x1813c9643: sub r12, rsi
    r12 = v5937;

    // 0x1813c9646: sub r12, rdi
    r12 = v7051;

    // 0x1813c964d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5865;

    // 0x1813c9651: sub rcx, rsi
    rcx = v7071;

    // 0x1813c9654: sub rcx, rdi
    rcx = v7073;

    // 0x1813c9657: sub rcx, r12
    rcx = v7081;

    // 0x1813c9662: sub r15, rsi
    r15 = v5884;

    // 0x1813c9665: sub r15, rdi
    r15 = v7112;

    // 0x1813c9668: sub r15, r12
    r15 = v7120;

    // 0x1813c966b: sub r15, rcx
    r15 = v7128;

    // 0x1813c9672: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5973;

    // 0x1813c9676: sub rsi, qword ptr [rbp - 0x90]
    rsi = t44;

    // 0x1813c967d: mov r14, rsi
    r14 = v7150;

    // 0x1813c9684: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6127;

    // 0x1813c9688: sub rcx, r14
    rcx = v7164;

    // 0x1813c9693: sub rsi, r14
    rsi = v7150;

    // 0x1813c9696: sub rsi, rcx
    rsi = v7189;

    // 0x1813c96a1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6234;

    // 0x1813c96ad: mov rcx, rax
    rcx = v6964;

    // 0x1813c96b0: mov rax, qword ptr [rbp - 0x80]
    rax = v6167;

    // 0x1813c96b4: sub rax, qword ptr [rbp - 0xa8]
    rax = v7239;

    // 0x1813c96bb: sub rax, rsi
    rax = v7241;

    // 0x1813c96c6: mov rdi, rdx
    rdi = v7015;

    // 0x1813c96c9: sub r11, qword ptr [rbp - 0x38]
    r11 = t45;

    // 0x1813c96cd: mov rax, r11
    rax = v7274;

    // 0x1813c96db: sub rbx, rax
    rbx = v6488;

    // 0x1813c96e2: sub r11, rax
    r11 = v7274;

    // 0x1813c96e5: sub r11, rbx
    r11 = v7311;

    // 0x1813c96ec: mov rax, qword ptr [rbp - 8]
    rax = v6521;

    // 0x1813c96f8: mov rax, qword ptr [rbp - 0x10]
    rax = v6673;

    // 0x1813c9704: mov rax, qword ptr [rbp - 0x28]
    rax = v6867;

    // 0x1813c9710: or rdi, rcx
    rdi = v7237;

    // 0x1813c971d: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3283;

    // 0x1813c9724: imul rax, rcx
    rax = t46;

    // 0x1813c972c: add rax, rcx
    rax = v7391;

    // 0x1813c9736: mov r9, qword ptr [rbp - 0x180]
    r9 = v3564;

    // 0x1813c973d: sub rcx, r9
    rcx = t47;

    // 0x1813c9740: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v7422;

    // 0x1813c9748: add r9, rcx
    r9 = t48;

    // 0x1813c974b: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3659;

    // 0x1813c9752: sub rdx, r9
    rdx = t49;

    // 0x1813c9755: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4341;

    // 0x1813c9759: mov rax, rdx
    rax = v7444;

    // 0x1813c9760: add rcx, rsi
    rcx = v7430;

    // 0x1813c9763: neg rcx
    rcx = t50;

    // 0x1813c976f: sub rax, rdx
    rax = v7454;

    // 0x1813c9776: mov r8, rax
    r8 = v7490;

    // 0x1813c978a: add rdx, r9
    rdx = v7434;

    // 0x1813c978d: sub rax, r9
    rax = t51;

    // 0x1813c9790: sub rax, rsi
    rax = v7513;

    // 0x1813c9793: sub rax, rcx
    rax = v7521;

    // 0x1813c9796: add rdx, r8
    rdx = v7505;

    // 0x1813c9799: sub rax, r8
    rax = v7529;

    // 0x1813c97a6: add rcx, rax
    rcx = t52;

    // 0x1813c97ad: add rcx, rdx
    rcx = v7537;

    // 0x1813c97b0: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3177;

    // 0x1813c97b7: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5493;

    // 0x1813c97d6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5641;

    // 0x1813c97dd: add rcx, rax
    rcx = t53;

    // 0x1813c97e0: add rcx, qword ptr [rbp - 0x88]
    rcx = v7613;

    // 0x1813c97e7: add rcx, qword ptr [rbp - 0x118]
    rcx = v7621;

    // 0x1813c97ee: add rcx, qword ptr [rbp - 0x18]
    rcx = v7629;

    // 0x1813c97f2: add rcx, qword ptr [rbp - 0x68]
    rcx = v7637;

    // 0x1813c97f6: add rcx, qword ptr [rbp - 0x70]
    rcx = v7645;

    // 0x1813c980f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5852;

    // 0x1813c9819: add rdi, qword ptr [rbp - 0xe8]
    rdi = v5998;

    // 0x1813c9820: add rdi, qword ptr [rbp - 0x48]
    rdi = v7034;

    // 0x1813c9824: add rdi, r12
    rdi = v7067;

    // 0x1813c9827: add rdi, qword ptr [rbp - 0x60]
    rdi = v7097;

    // 0x1813c982b: add rdi, r15
    rdi = v7144;

    // 0x1813c9835: add r13, rcx
    r13 = v7674;

    // 0x1813c9838: add r13, qword ptr [rbp - 0x90]
    r13 = t54;

    // 0x1813c983f: add r13, r14
    r13 = v7751;

    // 0x1813c9842: add r13, qword ptr [rbp - 0x50]
    r13 = v7759;

    // 0x1813c9846: add r13, qword ptr [rbp - 0x58]
    r13 = v7767;

    // 0x1813c9851: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7401;

    // 0x1813c9871: add rcx, qword ptr [rbp - 0x100]
    rcx = v3518;

    // 0x1813c9878: add rcx, qword ptr [rbp - 0x198]
    rcx = t55;

    // 0x1813c987f: add rcx, qword ptr [rbp - 0x150]
    rcx = v7821;

    // 0x1813c9886: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7829;

    // 0x1813c988d: add rcx, qword ptr [rbp - 0x40]
    rcx = v7837;

    // 0x1813c9891: add rcx, qword ptr [rbp - 0x80]
    rcx = v7845;

    // 0x1813c989c: add r10, rax
    r10 = v7603;

    // 0x1813c989f: add r10, qword ptr [rbp - 0x38]
    r10 = t56;

    // 0x1813c98a3: add r10, qword ptr [rbp - 0x110]
    r10 = v7880;

    // 0x1813c98aa: add r10, rbx
    r10 = v7888;

    // 0x1813c98ad: add r10, r11
    r10 = v7896;

    // 0x1813c98b7: mov rax, qword ptr [rbp - 0xb8]
    rax = v6500;

    // 0x1813c98be: add rax, qword ptr [rbp - 0x170]
    rax = v5282;

    // 0x1813c98c5: mov rcx, qword ptr [rbp - 8]
    rcx = v7333;

    // 0x1813c98c9: add rcx, rax
    rcx = v7925;

    // 0x1813c98d3: mov rax, qword ptr [rbp - 0xf8]
    rax = v3873;

    // 0x1813c98e1: add rax, qword ptr [rbp - 0xd0]
    rax = v7956;

    // 0x1813c98e8: add rax, qword ptr [rbp - 0xc8]
    rax = v7964;

    // 0x1813c98ef: add rax, qword ptr [rbp - 0xb0]
    rax = v7972;

    // 0x1813c98f6: mov rcx, rax
    rcx = v7980;

    // 0x1813c9906: add rax, qword ptr [rbp - 0x10]
    rax = v7992;

    // 0x1813c9911: mov r12, rdx
    r12 = v7575;

    // 0x1813c9923: add rax, qword ptr [rbp - 0x190]
    rax = v2792;

    // 0x1813c9931: add rax, qword ptr [rbp - 0x138]
    rax = v8035;

    // 0x1813c9938: add rax, qword ptr [rbp - 0x130]
    rax = v8043;

    // 0x1813c993f: add rax, qword ptr [rbp - 0x128]
    rax = v8051;

    // 0x1813c9946: add rax, qword ptr [rbp - 0x120]
    rax = v8059;

    // 0x1813c994d: add rax, qword ptr [rbp - 0x28]
    rax = v8067;

    // 0x1813c9968: pop rbp
    rbp = v2057;

    // 0x1803f1522: mov rsp, r12
    rsp = v8019;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7567;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7653;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7724;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7775;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7794;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7853;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7904;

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
    rax = v7935;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8143;

    // 0x18014a178: mov rax, rcx
    rax = v8141;

    // 0x18014a185: mov rsi, rcx
    rsi = v8141;

    // 0x18014a188: imul rsi, r11
    rsi = t57;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8249;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t58;

    // 0x18014a193: mov rcx, rsi
    rcx = v8249;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t59;

    // 0x18014a19a: shr rdx, cl
    rdx = t60;

    // 0x18014a19d: xor rdx, rsi
    rdx = t61;

    // 0x18014a1a0: imul rdx, r11
    rdx = t62;

    // 0x18014a1a4: xor rdx, rax
    rdx = t63;

    // 0x18014a1b1: imul rax, rdx
    rax = t64;

    // 0x18014a1bf: xor rcx, rax
    rcx = t65;

    // 0x18014a1d1: imul rdx, rax
    rdx = t66;

    // 0x18014a1df: xor rsi, rdx
    rsi = t67;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8304;

    // 0x18014a1ea: mov rax, r11
    rax = v8334;

    // 0x18014a1f0: div r8
    rax = t68;
    rdx = t69;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee7f = t77;
    *(uint8_t*)0x7fff001fee7e = t78;
    *(uint8_t*)0x7fff001fee7d = t79;
    *(uint8_t*)0x7fff001fee7c = t80;
    *(uint8_t*)0x7fff001fee7b = t81;
    *(uint8_t*)0x7fff001fee7a = t82;
    *(uint8_t*)0x7fff001fee79 = t83;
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
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001feebf = t91;
    *(uint8_t*)0x7fff001feebe = t92;
    *(uint8_t*)0x7fff001feebd = t93;
    *(uint8_t*)0x7fff001feebc = t94;
    *(uint8_t*)0x7fff001feebb = t95;
    *(uint8_t*)0x7fff001feeba = t96;
    *(uint8_t*)0x7fff001feeb9 = t97;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t98;
    *(uint8_t*)0x7fff001feec6 = t99;
    *(uint8_t*)0x7fff001feec5 = t100;
    *(uint8_t*)0x7fff001feec4 = t101;
    *(uint8_t*)0x7fff001feec3 = t102;
    *(uint8_t*)0x7fff001feec2 = t103;
    *(uint8_t*)0x7fff001feec1 = t104;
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
    *(uint8_t*)0x7fff001feee7 = t105;
    *(uint8_t*)0x7fff001feee6 = t106;
    *(uint8_t*)0x7fff001feee5 = t107;
    *(uint8_t*)0x7fff001feee4 = t108;
    *(uint8_t*)0x7fff001feee3 = t109;
    *(uint8_t*)0x7fff001feee2 = t110;
    *(uint8_t*)0x7fff001feee1 = t111;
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
    *(uint8_t*)0x7fff001feeff = t112;
    *(uint8_t*)0x7fff001feefe = t113;
    *(uint8_t*)0x7fff001feefd = t114;
    *(uint8_t*)0x7fff001feefc = t115;
    *(uint8_t*)0x7fff001feefb = t116;
    *(uint8_t*)0x7fff001feefa = t117;
    *(uint8_t*)0x7fff001feef9 = t118;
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
    *(uint8_t*)0x7fff001fef0f = t119;
    *(uint8_t*)0x7fff001fef0e = t120;
    *(uint8_t*)0x7fff001fef0d = t121;
    *(uint8_t*)0x7fff001fef0c = t122;
    *(uint8_t*)0x7fff001fef0b = t123;
    *(uint8_t*)0x7fff001fef0a = t124;
    *(uint8_t*)0x7fff001fef09 = t125;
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
    *(uint8_t*)0x7fff001fef37 = t126;
    *(uint8_t*)0x7fff001fef36 = t127;
    *(uint8_t*)0x7fff001fef35 = t128;
    *(uint8_t*)0x7fff001fef34 = t129;
    *(uint8_t*)0x7fff001fef33 = t130;
    *(uint8_t*)0x7fff001fef32 = t131;
    *(uint8_t*)0x7fff001fef31 = t132;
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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef7f = t140;
    *(uint8_t*)0x7fff001fef7e = t141;
    *(uint8_t*)0x7fff001fef7d = t142;
    *(uint8_t*)0x7fff001fef7c = t143;
    *(uint8_t*)0x7fff001fef7b = t144;
    *(uint8_t*)0x7fff001fef7a = t145;
    *(uint8_t*)0x7fff001fef79 = t146;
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
    *(uint8_t*)0x7fff001fefbf = t147;
    *(uint8_t*)0x7fff001fefbe = t148;
    *(uint8_t*)0x7fff001fefbd = t149;
    *(uint8_t*)0x7fff001fefbc = t150;
    *(uint8_t*)0x7fff001fefbb = t151;
    *(uint8_t*)0x7fff001fefba = t152;
    *(uint8_t*)0x7fff001fefb9 = t153;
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

    // 0x1803e1c62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021b743: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021b754: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813c8853: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813c886b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1813c888e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb83ff493f45828b;

    // 0x1813c88a1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb83ff493f45828c;

    // 0x1813c88c8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2849;

    // 0x1813c88d8: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfd39a83114618102;

    // 0x1813c88de: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x1813c8913: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xc4569dd47bbba5de;

    // 0x1813c894e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2973;

    // 0x1813c8a1b: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = t154;
    *(uint8_t*)0x7fff001fec96 = t155;
    *(uint8_t*)0x7fff001fec95 = t156;
    *(uint8_t*)0x7fff001fec94 = t157;
    *(uint8_t*)0x7fff001fec93 = t158;
    *(uint8_t*)0x7fff001fec92 = t159;
    *(uint8_t*)0x7fff001fec91 = t160;
    *(uint64_t*)0x7fff001fec90 = v3283;

    // 0x1813c8a55: cmp r12, r14
    *(bytes<0>*)<sym> = 0x4d89625e3d9d88d7;

    // 0x1813c8a5b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x1813c8a75: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3405;

    // 0x1813c8a8b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3434;

    // 0x1813c8a9c: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3463;

    // 0x1813c8aac: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3485;

    // 0x1813c8ab6: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v3177;

    // 0x1813c8ac8: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3522;

    // 0x1813c8ae3: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t161;
    *(uint8_t*)0x7fff001fed36 = t162;
    *(uint8_t*)0x7fff001fed35 = t163;
    *(uint8_t*)0x7fff001fed34 = t164;
    *(uint8_t*)0x7fff001fed33 = t165;
    *(uint8_t*)0x7fff001fed32 = t166;
    *(uint8_t*)0x7fff001fed31 = t167;
    *(uint64_t*)0x7fff001fed30 = v3518;

    // 0x1813c8af1: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3564;

    // 0x1813c8aff: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t168;
    *(uint8_t*)0x7fff001fec9e = t169;
    *(uint8_t*)0x7fff001fec9d = t170;
    *(uint8_t*)0x7fff001fec9c = t171;
    *(uint8_t*)0x7fff001fec9b = t172;
    *(uint8_t*)0x7fff001fec9a = t173;
    *(uint8_t*)0x7fff001fec99 = t174;
    *(uint64_t*)0x7fff001fec98 = v3585;

    // 0x1813c8b09: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t175;
    *(uint8_t*)0x7fff001fedb6 = t176;
    *(uint8_t*)0x7fff001fedb5 = t177;
    *(uint8_t*)0x7fff001fedb4 = t178;
    *(uint8_t*)0x7fff001fedb3 = t179;
    *(uint8_t*)0x7fff001fedb2 = t180;
    *(uint8_t*)0x7fff001fedb1 = t181;
    *(uint64_t*)0x7fff001fedb0 = v3600;

    // 0x1813c8b17: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t182;
    *(uint8_t*)0x7fff001fed8e = t183;
    *(uint8_t*)0x7fff001fed8d = t184;
    *(uint8_t*)0x7fff001fed8c = t185;
    *(uint8_t*)0x7fff001fed8b = t186;
    *(uint8_t*)0x7fff001fed8a = t187;
    *(uint8_t*)0x7fff001fed89 = t188;
    *(uint64_t*)0x7fff001fed88 = v3627;

    // 0x1813c8b21: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xbc;
    *(uint8_t*)0x7fff001fed2e = 0x9f;
    *(uint8_t*)0x7fff001fed2d = 0x86;
    *(uint8_t*)0x7fff001fed2c = 0xce;
    *(uint8_t*)0x7fff001fed2b = 0x22;
    *(uint8_t*)0x7fff001fed2a = 0x85;
    *(uint8_t*)0x7fff001fed29 = 0x2d;
    *(uint64_t*)0x7fff001fed28 = v3646;

    // 0x1813c8b2c: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t189;
    *(uint8_t*)0x7fff001fecbe = t190;
    *(uint8_t*)0x7fff001fecbd = t191;
    *(uint8_t*)0x7fff001fecbc = t192;
    *(uint8_t*)0x7fff001fecbb = t193;
    *(uint8_t*)0x7fff001fecba = t194;
    *(uint8_t*)0x7fff001fecb9 = t195;
    *(uint64_t*)0x7fff001fecb8 = v3659;

    // 0x1813c8b37: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t196;
    *(uint8_t*)0x7fff001fedc6 = t197;
    *(uint8_t*)0x7fff001fedc5 = t198;
    *(uint8_t*)0x7fff001fedc4 = t199;
    *(uint8_t*)0x7fff001fedc3 = t200;
    *(uint8_t*)0x7fff001fedc2 = t201;
    *(uint8_t*)0x7fff001fedc1 = t202;
    *(uint64_t*)0x7fff001fedc0 = v3672;

    // 0x1813c8b42: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t203;
    *(uint8_t*)0x7fff001fedd6 = t204;
    *(uint8_t*)0x7fff001fedd5 = t205;
    *(uint8_t*)0x7fff001fedd4 = t206;
    *(uint8_t*)0x7fff001fedd3 = t207;
    *(uint8_t*)0x7fff001fedd2 = t208;
    *(uint8_t*)0x7fff001fedd1 = t209;
    *(uint64_t*)0x7fff001fedd0 = v3685;

    // 0x1813c8b4d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t210;
    *(uint8_t*)0x7fff001fedde = t211;
    *(uint8_t*)0x7fff001feddd = t212;
    *(uint8_t*)0x7fff001feddc = t213;
    *(uint8_t*)0x7fff001feddb = t214;
    *(uint8_t*)0x7fff001fedda = t215;
    *(uint8_t*)0x7fff001fedd9 = t216;
    *(uint64_t*)0x7fff001fedd8 = v3698;

    // 0x1813c8b58: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t217;
    *(uint8_t*)0x7fff001fedae = t218;
    *(uint8_t*)0x7fff001fedad = t219;
    *(uint8_t*)0x7fff001fedac = t220;
    *(uint8_t*)0x7fff001fedab = t221;
    *(uint8_t*)0x7fff001fedaa = t222;
    *(uint8_t*)0x7fff001feda9 = t223;
    *(uint64_t*)0x7fff001feda8 = v3711;

    // 0x1813c8b70: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x1803208cf = 0x0;
    *(uint8_t*)0x1803208ce = 0x0;
    *(uint8_t*)0x1803208cd = 0x0;
    *(uint8_t*)0x1803208cc = 0x0;
    *(uint8_t*)0x1803208cb = 0x0;
    *(uint8_t*)0x1803208ca = 0x0;
    *(uint8_t*)0x1803208c9 = 0x0;
    *(uint64_t*)0x1803208c8 = v3321;

    // 0x1813c8b88: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x1813c8bf5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xcd;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x6b;
    *(uint8_t*)0x7fff001fed3c = 0x44;
    *(uint8_t*)0x7fff001fed3b = 0x4e;
    *(uint8_t*)0x7fff001fed3a = 0xb9;
    *(uint8_t*)0x7fff001fed39 = 0xc9;
    *(uint64_t*)0x7fff001fed38 = v3873;

    // 0x1813c8cb3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4084;

    // 0x1813c8cbe: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x26;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0x1a;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0xf2;
    *(uint8_t*)0x7fff001fed52 = 0x7d;
    *(uint8_t*)0x7fff001fed51 = 0x7d;
    *(uint64_t*)0x7fff001fed50 = v4104;

    // 0x1813c8cd2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4125;

    // 0x1813c8cd9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t224;
    *(uint8_t*)0x7fff001fedee = t225;
    *(uint8_t*)0x7fff001feded = t226;
    *(uint8_t*)0x7fff001fedec = t227;
    *(uint8_t*)0x7fff001fedeb = t228;
    *(uint8_t*)0x7fff001fedea = t229;
    *(uint8_t*)0x7fff001fede9 = t230;
    *(uint64_t*)0x7fff001fede8 = v4144;

    // 0x1813c8d17: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4017;

    // 0x1813c8d4f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6ee6d20975040951;

    // 0x1813c8d82: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4341;

    // 0x1813c8d90: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4370;

    // 0x1813c8e5f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0x43;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0x9a;
    *(uint8_t*)0x7fff001fed43 = 0xc5;
    *(uint8_t*)0x7fff001fed42 = 0x96;
    *(uint8_t*)0x7fff001fed41 = 0x3c;
    *(uint64_t*)0x7fff001fed40 = v3481;

    // 0x1813c8e7d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4645;

    // 0x1813c8ec5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x315117151ac22e99;

    // 0x1813c8efc: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4799;

    // 0x1813c8f0d: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4830;

    // 0x1813c8fd2: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v5061;

    // 0x1813c9004: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5107;

    // 0x1813c9050: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1573dadc4d39b46a;

    // 0x1813c9079: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5255;

    // 0x1813c9091: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5282;

    // 0x1813c90a6: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5311;

    // 0x1813c90b8: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5328;

    // 0x1813c90e8: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5383;

    // 0x1813c9137: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x1a;
    *(uint8_t*)0x7fff001fecce = 0xd9;
    *(uint8_t*)0x7fff001feccd = 0x6d;
    *(uint8_t*)0x7fff001feccc = 0x9e;
    *(uint8_t*)0x7fff001feccb = 0x72;
    *(uint8_t*)0x7fff001fecca = 0x4b;
    *(uint8_t*)0x7fff001fecc9 = 0xa9;
    *(uint64_t*)0x7fff001fecc8 = v5493;

    // 0x1813c91a1: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t231;
    *(uint8_t*)0x7fff001fee1e = t232;
    *(uint8_t*)0x7fff001fee1d = t233;
    *(uint8_t*)0x7fff001fee1c = t234;
    *(uint8_t*)0x7fff001fee1b = t235;
    *(uint8_t*)0x7fff001fee1a = t236;
    *(uint8_t*)0x7fff001fee19 = t237;
    *(uint64_t*)0x7fff001fee18 = v5588;

    // 0x1813c91b8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t238;
    *(uint8_t*)0x7fff001fed9e = t239;
    *(uint8_t*)0x7fff001fed9d = t240;
    *(uint8_t*)0x7fff001fed9c = t241;
    *(uint8_t*)0x7fff001fed9b = t242;
    *(uint8_t*)0x7fff001fed9a = t243;
    *(uint8_t*)0x7fff001fed99 = t244;
    *(uint64_t*)0x7fff001fed98 = v5641;

    // 0x1813c91c2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t245;
    *(uint8_t*)0x7fff001fedce = t246;
    *(uint8_t*)0x7fff001fedcd = t247;
    *(uint8_t*)0x7fff001fedcc = t248;
    *(uint8_t*)0x7fff001fedcb = t249;
    *(uint8_t*)0x7fff001fedca = t250;
    *(uint8_t*)0x7fff001fedc9 = t251;
    *(uint64_t*)0x7fff001fedc8 = v5660;

    // 0x1813c91c9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t252;
    *(uint8_t*)0x7fff001fedc6 = t253;
    *(uint8_t*)0x7fff001fedc5 = t254;
    *(uint8_t*)0x7fff001fedc4 = t255;
    *(uint8_t*)0x7fff001fedc3 = t256;
    *(uint8_t*)0x7fff001fedc2 = t257;
    *(uint8_t*)0x7fff001fedc1 = t258;
    *(uint64_t*)0x7fff001fedc0 = v5679;

    // 0x1813c9245: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x79;
    *(uint8_t*)0x7fff001fecd6 = 0x6d;
    *(uint8_t*)0x7fff001fecd5 = 0xd5;
    *(uint8_t*)0x7fff001fecd4 = 0x80;
    *(uint8_t*)0x7fff001fecd3 = 0x61;
    *(uint8_t*)0x7fff001fecd2 = 0xcc;
    *(uint8_t*)0x7fff001fecd1 = 0x30;
    *(uint64_t*)0x7fff001fecd0 = v5737;

    // 0x1813c9262: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xe3;
    *(uint8_t*)0x7fff001fecde = 0x2;
    *(uint8_t*)0x7fff001fecdd = 0xf0;
    *(uint8_t*)0x7fff001fecdc = 0x10;
    *(uint8_t*)0x7fff001fecdb = 0xa;
    *(uint8_t*)0x7fff001fecda = 0xae;
    *(uint8_t*)0x7fff001fecd9 = 0xdc;
    *(uint64_t*)0x7fff001fecd8 = v5852;

    // 0x1813c926c: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t259;
    *(uint8_t*)0x7fff001fedd6 = t260;
    *(uint8_t*)0x7fff001fedd5 = t261;
    *(uint8_t*)0x7fff001fedd4 = t262;
    *(uint8_t*)0x7fff001fedd3 = t263;
    *(uint8_t*)0x7fff001fedd2 = t264;
    *(uint8_t*)0x7fff001fedd1 = t265;
    *(uint64_t*)0x7fff001fedd0 = v5865;

    // 0x1813c92d3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t266;
    *(uint8_t*)0x7fff001fedde = t267;
    *(uint8_t*)0x7fff001feddd = t268;
    *(uint8_t*)0x7fff001feddc = t269;
    *(uint8_t*)0x7fff001feddb = t270;
    *(uint8_t*)0x7fff001fedda = t271;
    *(uint8_t*)0x7fff001fedd9 = t272;
    *(uint64_t*)0x7fff001fedd8 = v5973;

    // 0x1813c92e2: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5998;

    // 0x1813c92ff: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6033;

    // 0x1813c932f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t273;
    *(uint8_t*)0x7fff001feda6 = t274;
    *(uint8_t*)0x7fff001feda5 = t275;
    *(uint8_t*)0x7fff001feda4 = t276;
    *(uint8_t*)0x7fff001feda3 = t277;
    *(uint8_t*)0x7fff001feda2 = t278;
    *(uint8_t*)0x7fff001feda1 = t279;
    *(uint64_t*)0x7fff001feda0 = v6114;

    // 0x1813c9339: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v6127;

    // 0x1813c934b: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6150;

    // 0x1813c9359: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v6167;

    // 0x1813c938d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t294;
    *(uint8_t*)0x7fff001fedf6 = t295;
    *(uint8_t*)0x7fff001fedf5 = t296;
    *(uint8_t*)0x7fff001fedf4 = t297;
    *(uint8_t*)0x7fff001fedf3 = t298;
    *(uint8_t*)0x7fff001fedf2 = t299;
    *(uint8_t*)0x7fff001fedf1 = t300;
    *(uint64_t*)0x7fff001fedf0 = v6234;

    // 0x1813c9394: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6253;

    // 0x1813c93df: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v6319;

    // 0x1813c9412: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6376;

    // 0x1813c9453: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v6475;

    // 0x1813c946c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6500;

    // 0x1813c9488: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6521;

    // 0x1813c94ae: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6562;

    // 0x1813c94e2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6601;

    // 0x1813c9504: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6640;

    // 0x1813c951e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6673;

    // 0x1813c9546: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x8e;
    *(uint8_t*)0x7fff001fecf6 = 0xcb;
    *(uint8_t*)0x7fff001fecf5 = 0x94;
    *(uint8_t*)0x7fff001fecf4 = 0xad;
    *(uint8_t*)0x7fff001fecf3 = 0xc1;
    *(uint8_t*)0x7fff001fecf2 = 0x94;
    *(uint8_t*)0x7fff001fecf1 = 0xa9;
    *(uint64_t*)0x7fff001fecf0 = v6708;

    // 0x1813c9562: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6741;

    // 0x1813c9581: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6776;

    // 0x1813c959c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6809;

    // 0x1813c95b7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6842;

    // 0x1813c95ce: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6867;

    // 0x1813c95d9: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6888;

    // 0x1813c95f5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6923;

    // 0x1813c960d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6966;

    // 0x1813c962c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7017;

    // 0x1813c9638: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7034;

    // 0x1813c965e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7097;

    // 0x1813c968f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7174;

    // 0x1813c969d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7205;

    // 0x1813c96a9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7222;

    // 0x1813c96c2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7257;

    // 0x1813c96d4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7284;

    // 0x1813c96f4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7333;

    // 0x1813c9700: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7350;

    // 0x1813c970c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7367;

    // 0x1813c972f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t315;
    *(uint8_t*)0x7fff001fed76 = t316;
    *(uint8_t*)0x7fff001fed75 = t317;
    *(uint8_t*)0x7fff001fed74 = t318;
    *(uint8_t*)0x7fff001fed73 = t319;
    *(uint8_t*)0x7fff001fed72 = t320;
    *(uint8_t*)0x7fff001fed71 = t321;
    *(uint64_t*)0x7fff001fed70 = v7401;

    // 0x1813c97be: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0xd9;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0x9e;
    *(uint8_t*)0x7fff001fee43 = 0x72;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0xa9;
    *(uint64_t*)0x7fff001fee40 = v7577;

    // 0x1813c97c1: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t322;
    *(uint8_t*)0x7fff001fee7e = t323;
    *(uint8_t*)0x7fff001fee7d = t324;
    *(uint8_t*)0x7fff001fee7c = t325;
    *(uint8_t*)0x7fff001fee7b = t326;
    *(uint8_t*)0x7fff001fee7a = t327;
    *(uint8_t*)0x7fff001fee79 = t328;
    *(uint64_t*)0x7fff001fee78 = v7567;

    // 0x1813c97fa: mov qword ptr [rdx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v7653;

    // 0x1813c982e: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7724;

    // 0x1813c984a: mov qword ptr [rdx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
    *(uint64_t*)0x7fff001feee0 = v7775;

    // 0x1813c9858: mov qword ptr [rdx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
    *(uint64_t*)0x7fff001feef8 = v7794;

    // 0x1813c9895: mov qword ptr [rdx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
    *(uint64_t*)0x7fff001fef08 = v7853;

    // 0x1813c98b0: mov qword ptr [rdx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
    *(uint64_t*)0x7fff001fef30 = v7904;

    // 0x1813c98cc: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x1813c990a: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6b;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0x4a;
    *(uint8_t*)0x7fff001fefdc = 0x1c;
    *(uint8_t*)0x7fff001fefdb = 0x72;
    *(uint8_t*)0x7fff001fefda = 0xe;
    *(uint8_t*)0x7fff001fefd9 = 0x59;
    *(uint64_t*)0x7fff001fefd8 = v8000;

    // 0x1803f1525: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803f152a;

    // 0x1803f1532: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1537;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t364;
    *(uint8_t*)0x7fff001feff6 = t365;
    *(uint8_t*)0x7fff001feff5 = t366;
    *(uint8_t*)0x7fff001feff4 = t367;
    *(uint8_t*)0x7fff001feff3 = t368;
    *(uint8_t*)0x7fff001feff2 = t369;
    *(uint8_t*)0x7fff001feff1 = t370;
    *(uint64_t*)0x7fff001feff0 = v8169;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t371;
    *(uint8_t*)0x7fff001fefee = t372;
    *(uint8_t*)0x7fff001fefed = t373;
    *(uint8_t*)0x7fff001fefec = t374;
    *(uint8_t*)0x7fff001fefeb = t375;
    *(uint8_t*)0x7fff001fefea = t376;
    *(uint8_t*)0x7fff001fefe9 = t377;
    *(uint64_t*)0x7fff001fefe8 = v8127;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t378;
    *(uint8_t*)0x7fff001fefe6 = t379;
    *(uint8_t*)0x7fff001fefe5 = t380;
    *(uint8_t*)0x7fff001fefe4 = t381;
    *(uint8_t*)0x7fff001fefe3 = t382;
    *(uint8_t*)0x7fff001fefe2 = t383;
    *(uint8_t*)0x7fff001fefe1 = t384;
    *(uint64_t*)0x7fff001fefe0 = v8161;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8155;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t385;
```
