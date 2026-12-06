# Devirtualized pseudocode — chain bdll_1803fecfd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fecfd` |
| seed | `0x6a8fb05906c852b2` |
| insns_emulated | `1048` |
| expected_insns | `956` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 1033 |
| stmts after lifting | 1985 |
| constant-only writes before fold | 1180 |
| constant-only writes after fold  | 1180 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd9b765af26e783d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2853)
    t2 = (v2931 + v2901)
    t3 = (v2952 + v2901)
    t4 = (v3012 + v2993)
    t5 = (v3074 - v2853)
    t6 = -(v3736)
    t7 = (v3738 - v3707)
    t8 = (v3767 + v3757)
    t9 = (v3757 + v3789)
   t10 = (v3807 - v3783)
   t11 = (v3823 + v3815)
   t12 = (v3707 + v3734)
   t13 = (v3783 + v3833)
   t14 = (v3860 + v3852)
   t15 = (v3862 + v3870)
   t16 = (v4059 + v3734)
   t17 = (v4061 + v4041)
   t18 = (v4112 - v4102)
   t19 = (v4127 + v4119)
   t20 = (v4143 - v4102)
   t21 = (v4102 + v4137)
   t22 = (v4150 - v4137)
   t23 = (v4174 + v4166)
   t24 = (v4184 + v4158)
   t25 = (v3126 - v2853)
   t26 = (v4241 + v4220)
   t27 = (v4256 + v4248)
   t28 = (v2853 + v4285)
   t29 = (v4220 - v4285)
   t30 = (v4316 + v4297)
   t31 = (v4334 + v4297)
   t32 = (v4289 + v4349)
   t33 = (v4341 - v4349)
   t34 = (v4369 + v4361)
   t35 = (v6092 - v6094)
   t36 = -(v6094)
   t37 = (v6120 + v6148)
   t38 = (v6136 - v6148)
   t39 = (v6128 - v6148)
   t40 = (v6184 + v6212)
   t41 = (v6200 - v6212)
   t42 = (v6192 - v6212)
   t43 = (v6248 + v6274)
   t44 = (v6264 - v6274)
   t45 = (v6376 + v6374)
   t46 = (v6386 + v6374)
   t47 = (v6400 - v6396)
   t48 = (v6386 - v6396)
   t49 = (v6424 + v6396)
   t50 = (v6408 + v6374)
   t51 = (v6446 + v6374)
   t52 = (v6454 - v6482)
   t53 = (v6470 - v6482)
   t54 = (v6462 + v6482)
   t55 = (v6486 + v6374)
   t56 = (v6532 - v6548)
   t57 = (v6540 + v6548)
   t58 = (v6593 + v6591)
   t59 = (v6611 + v6609)
   t60 = (v6629 + v6621)
   t61 = (v6595 - v6645)
   t62 = (v6673 - v6639)
   t63 = (v6697 + v6689)
   t64 = (v6717 - v6639)
   t65 = (v6739 - v6735)
   t66 = (v6647 - v6747)
   t67 = (v6781 + v6773)
   t68 = (v6645 + v6801)
   t69 = (v6809 + v6747)
   t70 = (v6825 - v6843)
   t71 = (v6833 + v6843)
   t72 = (v6890 + v6892)
   t73 = (v6894 + v6609)
   t74 = (v6958 + v6801)
   t75 = (v6995 - v6997)
   t76 = (v7011 - v6997)
   t77 = (v7021 + v7041)
   t78 = (v7031 - v7041)
   t79 = (v7023 - v7041)
   t80 = (v7147 + v7175)
   t81 = (v7163 - v7175)
   t82 = (v7155 - v7175)
   t83 = (v7211 + v7235)
   t84 = (v7227 - v7235)
   t85 = (v7280 + v7282)
   t86 = (v7284 + v2901)
   t87 = (v7300 + v6353)
   t88 = (v7325 - v4041)
   t89 = (v7337 + v7327)
   t90 = (v7357 + v7327)
   t91 = (v7377 + v7369)
   t92 = (v7087 + v7367)
   t93 = (v7399 - v7395)
   t94 = (v7345 - v7407)
   t95 = (v7439 + v7431)
   t96 = (v7449 + v7407)
   t97 = (v7459 - v7477)
   t98 = (v7467 + v7477)
   t99 = (v7830 * v7828)
  t100 = (v7836 >> 0x20)
  t101 = (v7845 >> 0x3c)
  t102 = (v7838 >> (zext<64>(extract<7:0>(v7847)) & 0x3f))
  t103 = (v7854 ^ v7832)
  t104 = (v7861 * v7828)
  t105 = (v7868 ^ v7826)
  t106 = (v7879 * v7872)
  t107 = (v7885 ^ v7881)
  t108 = (v7872 * v7902)
  t109 = (v7908 ^ v7904)
  t110 = (v7927 * v7824)
  t111 = extract<127:64>((zext<?>(v7927) * zext<?>(v7824)))
  t112 = extract<63:0>(bvudiv(concat(v7930, v7929), zext<?>(v7716)))
  t113 = extract<63:0>(bvurem(concat(v7930, v7929), zext<?>(v7716)))
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2247)
  t171 = extract<55:48>(v2247)
  t172 = extract<47:40>(v2247)
  t173 = extract<39:32>(v2247)
  t174 = extract<31:24>(v2247)
  t175 = extract<23:16>(v2247)
  t176 = extract<15:8>(v2247)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2805)
  t199 = extract<55:48>(v2805)
  t200 = extract<47:40>(v2805)
  t201 = extract<39:32>(v2805)
  t202 = extract<31:24>(v2805)
  t203 = extract<23:16>(v2805)
  t204 = extract<15:8>(v2805)
  t205 = extract<63:56>(v2933)
  t206 = extract<55:48>(v2933)
  t207 = extract<47:40>(v2933)
  t208 = extract<39:32>(v2933)
  t209 = extract<31:24>(v2933)
  t210 = extract<23:16>(v2933)
  t211 = extract<15:8>(v2933)
  t212 = extract<63:56>(v2954)
  t213 = extract<55:48>(v2954)
  t214 = extract<47:40>(v2954)
  t215 = extract<39:32>(v2954)
  t216 = extract<31:24>(v2954)
  t217 = extract<23:16>(v2954)
  t218 = extract<15:8>(v2954)
  t219 = extract<63:56>(v3014)
  t220 = extract<55:48>(v3014)
  t221 = extract<47:40>(v3014)
  t222 = extract<39:32>(v3014)
  t223 = extract<31:24>(v3014)
  t224 = extract<23:16>(v3014)
  t225 = extract<15:8>(v3014)
  t226 = extract<63:56>(v3046)
  t227 = extract<55:48>(v3046)
  t228 = extract<47:40>(v3046)
  t229 = extract<39:32>(v3046)
  t230 = extract<31:24>(v3046)
  t231 = extract<23:16>(v3046)
  t232 = extract<15:8>(v3046)
  t233 = extract<63:56>(v3059)
  t234 = extract<55:48>(v3059)
  t235 = extract<47:40>(v3059)
  t236 = extract<39:32>(v3059)
  t237 = extract<31:24>(v3059)
  t238 = extract<23:16>(v3059)
  t239 = extract<15:8>(v3059)
  t240 = extract<63:56>(v3074)
  t241 = extract<55:48>(v3074)
  t242 = extract<47:40>(v3074)
  t243 = extract<39:32>(v3074)
  t244 = extract<31:24>(v3074)
  t245 = extract<23:16>(v3074)
  t246 = extract<15:8>(v3074)
  t247 = extract<63:56>(v3087)
  t248 = extract<55:48>(v3087)
  t249 = extract<47:40>(v3087)
  t250 = extract<39:32>(v3087)
  t251 = extract<31:24>(v3087)
  t252 = extract<23:16>(v3087)
  t253 = extract<15:8>(v3087)
  t254 = extract<63:56>(v3100)
  t255 = extract<55:48>(v3100)
  t256 = extract<47:40>(v3100)
  t257 = extract<39:32>(v3100)
  t258 = extract<31:24>(v3100)
  t259 = extract<23:16>(v3100)
  t260 = extract<15:8>(v3100)
  t261 = extract<63:56>(v3738)
  t262 = extract<55:48>(v3738)
  t263 = extract<47:40>(v3738)
  t264 = extract<39:32>(v3738)
  t265 = extract<31:24>(v3738)
  t266 = extract<23:16>(v3738)
  t267 = extract<15:8>(v3738)
  t268 = extract<63:56>(v3833)
  t269 = extract<55:48>(v3833)
  t270 = extract<47:40>(v3833)
  t271 = extract<39:32>(v3833)
  t272 = extract<31:24>(v3833)
  t273 = extract<23:16>(v3833)
  t274 = extract<15:8>(v3833)
  t275 = extract<63:56>(v3874)
  t276 = extract<55:48>(v3874)
  t277 = extract<47:40>(v3874)
  t278 = extract<39:32>(v3874)
  t279 = extract<31:24>(v3874)
  t280 = extract<23:16>(v3874)
  t281 = extract<15:8>(v3874)
  t282 = extract<63:56>(v4069)
  t283 = extract<55:48>(v4069)
  t284 = extract<47:40>(v4069)
  t285 = extract<39:32>(v4069)
  t286 = extract<31:24>(v4069)
  t287 = extract<23:16>(v4069)
  t288 = extract<15:8>(v4069)
  t289 = extract<63:56>(v4199)
  t290 = extract<55:48>(v4199)
  t291 = extract<47:40>(v4199)
  t292 = extract<39:32>(v4199)
  t293 = extract<31:24>(v4199)
  t294 = extract<23:16>(v4199)
  t295 = extract<15:8>(v4199)
  t296 = extract<63:56>(v6311)
  t297 = extract<55:48>(v6311)
  t298 = extract<47:40>(v6311)
  t299 = extract<39:32>(v6311)
  t300 = extract<31:24>(v6311)
  t301 = extract<23:16>(v6311)
  t302 = extract<15:8>(v6311)
  t303 = extract<63:56>(v6572)
  t304 = extract<55:48>(v6572)
  t305 = extract<47:40>(v6572)
  t306 = extract<39:32>(v6572)
  t307 = extract<31:24>(v6572)
  t308 = extract<23:16>(v6572)
  t309 = extract<15:8>(v6572)
  t310 = extract<63:56>(v6869)
  t311 = extract<55:48>(v6869)
  t312 = extract<47:40>(v6869)
  t313 = extract<39:32>(v6869)
  t314 = extract<31:24>(v6869)
  t315 = extract<23:16>(v6869)
  t316 = extract<15:8>(v6869)
  t317 = extract<63:56>(v6962)
  t318 = extract<55:48>(v6962)
  t319 = extract<47:40>(v6962)
  t320 = extract<39:32>(v6962)
  t321 = extract<31:24>(v6962)
  t322 = extract<23:16>(v6962)
  t323 = extract<15:8>(v6962)
  t324 = extract<63:56>(v7259)
  t325 = extract<55:48>(v7259)
  t326 = extract<47:40>(v7259)
  t327 = extract<39:32>(v7259)
  t328 = extract<31:24>(v7259)
  t329 = extract<23:16>(v7259)
  t330 = extract<15:8>(v7259)
  t331 = extract<63:56>(v7304)
  t332 = extract<55:48>(v7304)
  t333 = extract<47:40>(v7304)
  t334 = extract<39:32>(v7304)
  t335 = extract<31:24>(v7304)
  t336 = extract<23:16>(v7304)
  t337 = extract<15:8>(v7304)
  t338 = extract<63:56>(v7503)
  t339 = extract<55:48>(v7503)
  t340 = extract<47:40>(v7503)
  t341 = extract<39:32>(v7503)
  t342 = extract<31:24>(v7503)
  t343 = extract<23:16>(v7503)
  t344 = extract<15:8>(v7503)
  t345 = extract<63:56>(v7752)
  t346 = extract<55:48>(v7752)
  t347 = extract<47:40>(v7752)
  t348 = extract<39:32>(v7752)
  t349 = extract<31:24>(v7752)
  t350 = extract<23:16>(v7752)
  t351 = extract<15:8>(v7752)
  t352 = extract<63:56>(v7710)
  t353 = extract<55:48>(v7710)
  t354 = extract<47:40>(v7710)
  t355 = extract<39:32>(v7710)
  t356 = extract<31:24>(v7710)
  t357 = extract<23:16>(v7710)
  t358 = extract<15:8>(v7710)
  t359 = extract<63:56>(v7744)
  t360 = extract<55:48>(v7744)
  t361 = extract<47:40>(v7744)
  t362 = extract<39:32>(v7744)
  t363 = extract<31:24>(v7744)
  t364 = extract<23:16>(v7744)
  t365 = extract<15:8>(v7744)
  t366 = (v7738 & v7887)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021d95d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811791cd: mov rbp, rsp
    rbp = v2770;

    // 0x1811791d7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811791e3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1811791f2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x181179226: sub rdx, r10
    rdx = t1;

    // 0x181179229: imul rdx, r15
    rdx = v2855;

    // 0x181179241: mov rax, rsi
    rax = v2792;

    // 0x181179247: mov rsi, rax
    rsi = v2889;

    // 0x18117924a: mov rdi, rax
    rdi = v2889;

    // 0x18117925b: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181179260: add r8, rsi
    r8 = t2;

    // 0x18117926a: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x181179272: add r8, rsi
    r8 = t3;

    // 0x18117929a: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1811792a2: add rsi, rdi
    rsi = t4;

    // 0x1811792ac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811792b4: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1811792c0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811792cc: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1811792d1: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x1811792e0: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1811792ef: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1811792fb: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181179307: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x181179313: mov rdi, r8
    rdi = v3128;

    // 0x181179339: add rdx, rdi
    rdx = v3173;

    // 0x18117933c: imul rdx, r15
    rdx = v3181;

    // 0x181179374: add rdi, r8
    rdi = v3251;

    // 0x1811793bc: imul r14, r13
    r14 = v3326;

    // 0x1811793f3: imul rax, r12
    rax = v3365;

    // 0x181179433: imul rdi, r13
    rdi = v3463;

    // 0x181179467: imul r8, r12
    r8 = v3502;

    // 0x18117946e: sub rbx, r10
    rbx = t5;

    // 0x181179471: imul rbx, r15
    rbx = v3540;

    // 0x181179479: mov rdi, rsi
    rdi = v3072;

    // 0x1811794bd: imul rdx, r15
    rdx = v3603;

    // 0x1811794da: imul r8, r13
    r8 = v3642;

    // 0x18117950f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3100;

    // 0x181179513: mov rax, rbx
    rax = v3734;

    // 0x181179516: neg rax
    rax = t6;

    // 0x181179520: sub rax, r14
    rax = t7;

    // 0x181179530: add r8, rax
    r8 = t8;

    // 0x181179533: imul r8, r13
    r8 = v3775;

    // 0x18117954b: add rax, r9
    rax = t9;

    // 0x18117954e: sub rax, r8
    rax = t10;

    // 0x18117955b: add r9, rax
    r9 = t11;

    // 0x18117955e: add r14, rbx
    r14 = t12;

    // 0x181179565: add r8, r14
    r8 = t13;

    // 0x181179572: add rax, r8
    rax = t14;

    // 0x181179575: imul r9, r12
    r9 = v3825;

    // 0x181179579: add rax, r9
    rax = t15;

    // 0x18117957c: imul rdi, r12
    rdi = v3697;

    // 0x1811795ae: imul rdx, r15
    rdx = v3925;

    // 0x1811795d2: imul rdi, r13
    rdi = v3964;

    // 0x1811795fc: imul r8, r12
    r8 = v4003;

    // 0x181179621: add rdi, rbx
    rdi = t16;

    // 0x181179624: add rdi, rax
    rdi = t17;

    // 0x18117962e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3113;

    // 0x181179632: sub rdi, rbx
    rdi = v4069;

    // 0x181179635: imul rdi, r15
    rdi = v4090;

    // 0x181179639: add rdi, rbx
    rdi = v4098;

    // 0x181179649: sub rax, rdi
    rax = t18;

    // 0x181179656: add r8, rax
    r8 = t19;

    // 0x181179659: imul r8, r13
    r8 = v4129;

    // 0x18117966a: sub rax, rdi
    rax = t20;

    // 0x18117966d: add rdi, r8
    rdi = t21;

    // 0x181179670: sub rax, r8
    rax = t22;

    // 0x18117967d: add r8, rax
    r8 = t23;

    // 0x181179680: imul r8, r12
    r8 = v4176;

    // 0x181179688: add r8, rdi
    r8 = t24;

    // 0x181179699: sub r11, r10
    r11 = t25;

    // 0x1811796ad: add rax, r11
    rax = t26;

    // 0x1811796ba: add rdx, rax
    rdx = t27;

    // 0x1811796bd: mov rax, r15
    rax = v2851;

    // 0x1811796c0: imul rax, r11
    rax = v4220;

    // 0x1811796c4: mov rax, qword ptr [rax + r10]
    rax = v3532;

    // 0x1811796cf: imul rdx, r15
    rdx = v4258;

    // 0x1811796d3: add r10, rdx
    r10 = t28;

    // 0x1811796d6: sub r11, rdx
    r11 = t29;

    // 0x1811796f3: add rdx, r11
    rdx = t30;

    // 0x181179703: add rax, r11
    rax = t31;

    // 0x181179706: imul rdx, r13
    rdx = v4324;

    // 0x18117970a: add r10, rdx
    r10 = t32;

    // 0x18117970d: sub rax, rdx
    rax = t33;

    // 0x18117971a: add rdi, rax
    rdi = t34;

    // 0x181179727: mov rax, rbx
    rax = v4088;

    // 0x18117972a: xor rax, r9
    rax = v4379;

    // 0x181179731: mov rcx, rax
    rcx = v4390;

    // 0x181179738: mov r8, rax
    r8 = v4390;

    // 0x18117974f: mov r14, rbx
    r14 = v4088;

    // 0x181179752: mov r11, rbx
    r11 = v4088;

    // 0x181179755: xor r14, rax
    r14 = v4426;

    // 0x18117975c: mov rcx, r14
    rcx = v4439;

    // 0x181179763: mov rdx, r14
    rdx = v4439;

    // 0x181179785: mov rax, rbx
    rax = v4088;

    // 0x181179788: xor rax, rsi
    rax = v4490;

    // 0x18117978f: mov rcx, rax
    rcx = v4501;

    // 0x181179796: mov r9, rax
    r9 = v4501;

    // 0x1811797ce: mov r8, rbx
    r8 = v4088;

    // 0x1811797d1: xor r8, rsi
    r8 = v4567;

    // 0x1811797d8: mov rcx, r8
    rcx = v4578;

    // 0x1811797df: mov r9, r8
    r9 = v4578;

    // 0x181179800: imul rdi, r12
    rdi = v4371;

    // 0x181179818: mov rsi, rbx
    rsi = v4088;

    // 0x18117981b: xor rsi, rax
    rsi = v4654;

    // 0x181179822: mov rcx, rsi
    rcx = v4665;

    // 0x181179829: mov r8, rsi
    r8 = v4665;

    // 0x181179830: shr r8, cl
    r8 = v4680;

    // 0x181179859: mov r8, rax
    r8 = v4728;

    // 0x18117986a: mov rax, rbx
    rax = v4722;

    // 0x18117986d: xor rax, rdi
    rax = v4748;

    // 0x181179874: mov rcx, rax
    rcx = v4759;

    // 0x18117987b: mov rdx, rax
    rdx = v4759;

    // 0x181179892: mov r9, rbx
    r9 = v4722;

    // 0x181179895: xor r9, rsi
    r9 = v4795;

    // 0x18117989c: mov rcx, r9
    rcx = v4806;

    // 0x1811798a3: mov rax, r9
    rax = v4806;

    // 0x1811798c5: mov rdi, rbx
    rdi = v4722;

    // 0x1811798c8: xor rdi, rsi
    rdi = v4857;

    // 0x1811798cf: mov rcx, rdi
    rcx = v4868;

    // 0x1811798d6: mov r9, rdi
    r9 = v4868;

    // 0x181179908: mov r12, qword ptr [rbp - 0x48]
    r12 = v2818;

    // 0x181179920: sub rdi, r14
    rdi = v4959;

    // 0x181179923: imul rdi, rsi
    rdi = v4961;

    // 0x181179937: mov r9, rbx
    r9 = v4722;

    // 0x18117993a: xor r9, rsi
    r9 = v4982;

    // 0x181179941: mov rcx, r9
    rcx = v4993;

    // 0x181179948: mov r10, r9
    r10 = v4993;

    // 0x181179971: mov r8, rdx
    r8 = v5064;

    // 0x181179982: mov r9, rbx
    r9 = v4722;

    // 0x181179985: xor r9, rsi
    r9 = v5070;

    // 0x18117998c: mov rcx, r9
    rcx = v5081;

    // 0x181179993: mov r10, r9
    r10 = v5081;

    // 0x1811799ae: add rdi, r14
    rdi = v4969;

    // 0x1811799cb: mov rsi, r11
    rsi = v4430;

    // 0x1811799ce: xor rsi, rdx
    rsi = v5172;

    // 0x1811799d5: mov rcx, rsi
    rcx = v5183;

    // 0x1811799dc: mov rax, rsi
    rax = v5183;

    // 0x1811799ea: add r9, rdi
    r9 = v5146;

    // 0x1811799fe: mov rdi, r11
    rdi = v4430;

    // 0x181179a01: xor rdi, rsi
    rdi = v5235;

    // 0x181179a08: mov rcx, rdi
    rcx = v5246;

    // 0x181179a0f: mov rdx, rdi
    rdx = v5246;

    // 0x181179a2d: mov rdi, r11
    rdi = v4430;

    // 0x181179a30: xor rdi, rsi
    rdi = v5293;

    // 0x181179a37: mov rcx, rdi
    rcx = v5304;

    // 0x181179a3e: mov r10, rdi
    r10 = v5304;

    // 0x181179a6c: mov r8, r12
    r8 = v4937;

    // 0x181179a8a: imul rdi, rsi
    rdi = v5382;

    // 0x181179aa1: mov r10, r11
    r10 = v4430;

    // 0x181179aa4: mov r14, r11
    r14 = v4430;

    // 0x181179aa7: xor r10, rsi
    r10 = v5423;

    // 0x181179aae: mov rcx, r10
    rcx = v5436;

    // 0x181179ab5: mov r11, r10
    r11 = v5436;

    // 0x181179ae4: mov r12, rsi
    r12 = v5499;

    // 0x181179af5: mov rsi, r14
    rsi = v5427;

    // 0x181179af8: xor rsi, rdx
    rsi = v5519;

    // 0x181179aff: mov rcx, rsi
    rcx = v5530;

    // 0x181179b06: mov r10, rsi
    r10 = v5530;

    // 0x181179b37: mov rsi, rbx
    rsi = v4722;

    // 0x181179b3a: xor rsi, rdx
    rsi = v5603;

    // 0x181179b41: mov rcx, rsi
    rcx = v5614;

    // 0x181179b48: mov rax, rsi
    rax = v5614;

    // 0x181179b4f: shr rax, cl
    rax = v5629;

    // 0x181179b5f: mov r11, rbx
    r11 = v4722;

    // 0x181179b62: xor r11, r10
    r11 = v5650;

    // 0x181179b69: mov rcx, r11
    rcx = v5661;

    // 0x181179b70: mov rsi, r11
    rsi = v5661;

    // 0x181179b77: shr rsi, cl
    rsi = v5676;

    // 0x181179b92: mov r10, rbx
    r10 = v4722;

    // 0x181179b95: xor r10, rdx
    r10 = v5712;

    // 0x181179b9c: mov rcx, r10
    rcx = v5723;

    // 0x181179ba3: mov r11, r10
    r11 = v5723;

    // 0x181179bd8: mov r14, qword ptr [rbp - 0x10]
    r14 = v3210;

    // 0x181179bdf: lea rdx, [rdi + r15]
    rdx = v5403;

    // 0x181179bfb: imul rsi, r8
    rsi = v5815;

    // 0x181179c13: mov r8, rbx
    r8 = v4722;

    // 0x181179c16: xor r8, r11
    r8 = v5856;

    // 0x181179c1d: mov rcx, r8
    rcx = v5867;

    // 0x181179c24: mov r13, r8
    r13 = v5867;

    // 0x181179c56: mov r14, r8
    r14 = v5930;

    // 0x181179c63: mov r10, rbx
    r10 = v4722;

    // 0x181179c66: xor r10, r8
    r10 = v5939;

    // 0x181179c6d: mov rcx, r10
    rcx = v5950;

    // 0x181179c74: mov r11, r10
    r11 = v5950;

    // 0x181179c8e: sub r11, r15
    r11 = v6005;

    // 0x181179cb9: mov rdi, r14
    rdi = v5937;

    // 0x181179cbc: add rcx, rax
    rcx = v6057;

    // 0x181179cbf: mov rsi, rcx
    rsi = v6071;

    // 0x181179cc6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3059;

    // 0x181179ccd: mov rax, qword ptr [rbp - 0x18]
    rax = v3100;

    // 0x181179cd1: sub rcx, rax
    rcx = t35;

    // 0x181179cd4: mov r12, qword ptr [rbp - 0x68]
    r12 = v4728;

    // 0x181179cd8: mov rdx, r12
    rdx = v6104;

    // 0x181179cdf: sub rbx, rax
    rbx = t36;

    // 0x181179ce2: add rax, rdx
    rax = v6094;

    // 0x181179ce5: sub rbx, rdx
    rbx = v6112;

    // 0x181179ce8: sub rcx, rdx
    rcx = v6096;

    // 0x181179ceb: mov rdx, rbx
    rdx = v6128;

    // 0x181179cee: mov r10, qword ptr [rbp - 0x70]
    r10 = v4941;

    // 0x181179cf2: imul rdx, r10
    rdx = v6144;

    // 0x181179cf6: add rax, rdx
    rax = t37;

    // 0x181179cf9: sub rcx, rdx
    rcx = t38;

    // 0x181179cfc: sub rbx, rdx
    rbx = t39;

    // 0x181179cff: mov r11, qword ptr [rbp - 0x60]
    r11 = v5110;

    // 0x181179d03: mov rdx, r11
    rdx = v6176;

    // 0x181179d0a: add rax, rdx
    rax = v6152;

    // 0x181179d0d: sub rbx, rdx
    rbx = v6168;

    // 0x181179d10: sub rcx, rdx
    rcx = v6160;

    // 0x181179d13: mov rdx, rbx
    rdx = v6192;

    // 0x181179d16: mov r15, qword ptr [rbp - 0x40]
    r15 = v5390;

    // 0x181179d1a: imul rdx, r15
    rdx = v6208;

    // 0x181179d1e: add rax, rdx
    rax = t40;

    // 0x181179d21: sub rcx, rdx
    rcx = t41;

    // 0x181179d24: sub rbx, rdx
    rbx = t42;

    // 0x181179d27: mov rdx, rcx
    rdx = v6224;

    // 0x181179d2a: mov r14, qword ptr [rbp - 0x38]
    r14 = v5499;

    // 0x181179d32: add rax, rdx
    rax = v6216;

    // 0x181179d35: sub rbx, rdx
    rbx = v6232;

    // 0x181179d38: sub rcx, rdx
    rcx = v6224;

    // 0x181179d3b: mov r9, qword ptr [rbp - 0x20]
    r9 = v5823;

    // 0x181179d3f: imul rbx, r9
    rbx = v6256;

    // 0x181179d43: add rax, rbx
    rax = t43;

    // 0x181179d46: sub rcx, rbx
    rcx = t44;

    // 0x181179d49: mov rbx, rdi
    rbx = v6069;

    // 0x181179d54: add rcx, rax
    rcx = v6278;

    // 0x181179d57: mov r13, qword ptr [rbp - 0x30]
    r13 = v2673;

    // 0x181179d78: mov rdx, rax
    rdx = v6353;

    // 0x181179d89: mov rax, qword ptr [rbp - 0xb0]
    rax = v2933;

    // 0x181179d90: lea rsi, [rax + rcx]
    rsi = t45;

    // 0x181179d98: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2954;

    // 0x181179d9f: sub r8, rsi
    r8 = v6384;

    // 0x181179da2: lea rdi, [r8 + rcx]
    rdi = t46;

    // 0x181179da6: imul rdi, r10
    rdi = v6394;

    // 0x181179daa: sub rax, rsi
    rax = v6376;

    // 0x181179dad: sub rax, rdi
    rax = t47;

    // 0x181179db0: sub r8, rdi
    r8 = t48;

    // 0x181179db3: add rsi, rdx
    rsi = v6361;

    // 0x181179db6: add rsi, rdi
    rsi = t49;

    // 0x181179db9: lea rdi, [rax + rcx]
    rdi = t50;

    // 0x181179dc1: sub r8, rdi
    r8 = v6416;

    // 0x181179dc4: sub rax, rdi
    rax = v6408;

    // 0x181179dc7: add rsi, rdi
    rsi = v6432;

    // 0x181179dca: add r8, rcx
    r8 = t51;

    // 0x181179dcd: mov rdi, r8
    rdi = v6470;

    // 0x181179dd0: mov rdx, r15
    rdx = v6210;

    // 0x181179dd3: imul rdi, r15
    rdi = v6478;

    // 0x181179dd7: sub rax, rdi
    rax = t52;

    // 0x181179dda: sub r8, rdi
    r8 = t53;

    // 0x181179ddd: add rsi, rdi
    rsi = t54;

    // 0x181179de0: add rax, rcx
    rax = t55;

    // 0x181179de3: mov rdi, rax
    rdi = v6510;

    // 0x181179dea: sub r8, rdi
    r8 = v6494;

    // 0x181179ded: sub rax, rdi
    rax = v6510;

    // 0x181179df0: add rsi, rdi
    rsi = v6502;

    // 0x181179df3: imul r8, r9
    r8 = v6524;

    // 0x181179df7: sub rax, r8
    rax = t56;

    // 0x181179dfa: add rsi, r8
    rsi = t57;

    // 0x181179e01: add rsi, rax
    rsi = v6560;

    // 0x181179e12: mov rax, qword ptr [rbp - 0xc0]
    rax = v3014;

    // 0x181179e19: add rax, rcx
    rax = t58;

    // 0x181179e1c: mov r8, r12
    r8 = v6104;

    // 0x181179e23: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2993;

    // 0x181179e2a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3833;

    // 0x181179e2e: add rcx, rsi
    rcx = t59;

    // 0x181179e31: sub rcx, r8
    rcx = v6613;

    // 0x181179e3e: add r9, rcx
    r9 = t60;

    // 0x181179e41: imul r9, r10
    r9 = v6631;

    // 0x181179e45: mov r15, r10
    r15 = v6146;

    // 0x181179e48: lea rdi, [r8 + r9]
    rdi = v6639;

    // 0x181179e4c: sub rax, rdi
    rax = t61;

    // 0x181179e4f: mov r10, r11
    r10 = v6176;

    // 0x181179e52: mov r13, r11
    r13 = v6176;

    // 0x181179e59: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3716;

    // 0x181179e60: sub rcx, r8
    rcx = v6665;

    // 0x181179e63: sub rcx, r9
    rcx = t62;

    // 0x181179e66: sub rcx, r10
    rcx = v6681;

    // 0x181179e73: add r11, rcx
    r11 = t63;

    // 0x181179e76: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3789;

    // 0x181179e80: sub rcx, r8
    rcx = v6709;

    // 0x181179e83: sub rcx, r9
    rcx = t64;

    // 0x181179e86: mov rbx, rdx
    rbx = v6480;

    // 0x181179e89: imul r11, rdx
    r11 = v6699;

    // 0x181179e8d: sub rcx, r10
    rcx = v6725;

    // 0x181179e90: lea r9, [r10 + r11]
    r9 = v6735;

    // 0x181179e94: sub rcx, r11
    rcx = t65;

    // 0x181179e97: sub rax, r9
    rax = t66;

    // 0x181179e9a: mov r10, rax
    r10 = v6757;

    // 0x181179e9d: mov rdx, r14
    rdx = v6242;

    // 0x181179ea4: sub rcx, r10
    rcx = v6749;

    // 0x181179eb1: add r11, rcx
    r11 = t67;

    // 0x181179ec9: add rdi, r8
    rdi = t68;

    // 0x181179ecc: add rdi, r9
    rdi = t69;

    // 0x181179ecf: sub rax, r10
    rax = v6757;

    // 0x181179ed2: add rdi, r10
    rdi = v6817;

    // 0x181179ed5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5823;

    // 0x181179ed9: imul r11, rcx
    r11 = v6783;

    // 0x181179edd: sub rax, r11
    rax = t70;

    // 0x181179ee0: add rdi, r11
    rdi = t71;

    // 0x181179ee3: mov r14, qword ptr [rbp - 0x10]
    r14 = v6069;

    // 0x181179eeb: add rdi, rax
    rdi = v6855;

    // 0x181179eee: mov r9, qword ptr [rbp - 0x30]
    r9 = v2673;

    // 0x181179ef9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3074;

    // 0x181179f0a: add rax, rdi
    rax = t72;

    // 0x181179f0d: add rax, rsi
    rax = t73;

    // 0x181179f10: mov rsi, rcx
    rsi = v6841;

    // 0x181179f19: mov r11, r15
    r11 = v6643;

    // 0x181179f1c: or rsi, r12
    rsi = v6919;

    // 0x181179f1f: or rsi, rdx
    rsi = v6928;

    // 0x181179f22: or rsi, r14
    rsi = v6935;

    // 0x181179f25: mov rdx, r14
    rdx = v6863;

    // 0x181179f28: or rsi, r13
    rsi = v6942;

    // 0x181179f2b: imul rax, rsi
    rax = v6902;

    // 0x181179f2f: add rax, r8
    rax = t74;

    // 0x181179f43: mov r8, r12
    r8 = v6104;

    // 0x181179f58: mov r12, qword ptr [rbp - 0x100]
    r12 = v3087;

    // 0x181179f5f: mov rax, qword ptr [rbp - 0x108]
    rax = v3046;

    // 0x181179f66: sub r12, rax
    r12 = t75;

    // 0x181179f6d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4272;

    // 0x181179f74: sub rcx, rax
    rcx = t76;

    // 0x181179f77: lea r15, [r8 + rax]
    r15 = v6997;

    // 0x181179f7b: sub rcx, r8
    rcx = v7013;

    // 0x181179f7e: sub r12, r8
    r12 = v6999;

    // 0x181179f81: mov r8, rcx
    r8 = v7023;

    // 0x181179f84: imul r8, r11
    r8 = v7039;

    // 0x181179f88: add r15, r8
    r15 = t77;

    // 0x181179f8b: sub r12, r8
    r12 = t78;

    // 0x181179f8e: sub rcx, r8
    rcx = t79;

    // 0x181179f9b: add r14, r10
    r14 = v7069;

    // 0x181179f9e: imul r14, r11
    r14 = v7071;

    // 0x181179fac: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x181179fc0: or rbx, r13
    rbx = v6657;

    // 0x181179fdb: add r15, r13
    r15 = v7045;

    // 0x181179fde: sub rcx, r13
    rcx = v7061;

    // 0x181179fe1: sub r12, r13
    r12 = v7053;

    // 0x181179fe4: mov rax, rcx
    rax = v7155;

    // 0x181179fe7: mov r13, qword ptr [rbp - 0x40]
    r13 = v5390;

    // 0x181179feb: imul rax, r13
    rax = v7171;

    // 0x181179fef: add r15, rax
    r15 = t80;

    // 0x181179ff2: sub r12, rax
    r12 = t81;

    // 0x181179ff5: sub rcx, rax
    rcx = t82;

    // 0x181179ff8: mov rax, r12
    rax = v7187;

    // 0x181179ffb: mov r11, qword ptr [rbp - 0x38]
    r11 = v5499;

    // 0x18117a003: add r15, rax
    r15 = v7179;

    // 0x18117a006: sub rcx, rax
    rcx = v7195;

    // 0x18117a009: sub r12, rax
    r12 = v7187;

    // 0x18117a00c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7219;

    // 0x18117a011: add r15, rcx
    r15 = t83;

    // 0x18117a014: sub r12, rcx
    r12 = t84;

    // 0x18117a01b: add r12, r15
    r12 = v7239;

    // 0x18117a01e: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x18117a029: mov r15, qword ptr [rbp - 0x118]
    r15 = v2805;

    // 0x18117a03a: add r15, rcx
    r15 = t85;

    // 0x18117a03d: add r15, qword ptr [rbp - 0x110]
    r15 = t86;

    // 0x18117a044: imul r15, rsi
    r15 = v7292;

    // 0x18117a048: add r15, qword ptr [rbp - 0x18]
    r15 = t87;

    // 0x18117a053: mov r12, rax
    r12 = v7267;

    // 0x18117a056: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3738;

    // 0x18117a05d: sub rdx, qword ptr [rbp - 0xd0]
    rdx = t88;

    // 0x18117a06e: add rax, qword ptr [rbp - 0x50]
    rax = v7335;

    // 0x18117a072: add rax, rdx
    rax = t89;

    // 0x18117a079: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3435;

    // 0x18117a080: add rcx, rdx
    rcx = t90;

    // 0x18117a083: mov rsi, rdx
    rsi = v7327;

    // 0x18117a086: sub rcx, rbx
    rcx = v7359;

    // 0x18117a093: add rdx, rcx
    rdx = t91;

    // 0x18117a096: add r9, rsi
    r9 = t92;

    // 0x18117a099: imul rdx, r13
    rdx = v7379;

    // 0x18117a09d: sub r9, rbx
    r9 = v7387;

    // 0x18117a0a0: lea rsi, [rbx + rdx]
    rsi = v7395;

    // 0x18117a0a4: sub r9, rdx
    r9 = t93;

    // 0x18117a0a7: sub rax, rsi
    rax = t94;

    // 0x18117a0aa: mov rdx, rax
    rdx = v7417;

    // 0x18117a0b1: sub r9, rdx
    r9 = v7409;

    // 0x18117a0be: add rbx, r9
    rbx = t95;

    // 0x18117a0c1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4069;

    // 0x18117a0c8: add rcx, rsi
    rcx = t96;

    // 0x18117a0cb: sub rax, rdx
    rax = v7417;

    // 0x18117a0ce: add rcx, rdx
    rcx = v7451;

    // 0x18117a0d1: mov r9, qword ptr [rbp - 0x20]
    r9 = v5823;

    // 0x18117a0d5: imul rbx, r9
    rbx = v7441;

    // 0x18117a0d9: sub rax, rbx
    rax = t97;

    // 0x18117a0dc: add rcx, rbx
    rcx = t98;

    // 0x18117a0df: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6069;

    // 0x18117a0e7: add rcx, rax
    rcx = v7489;

    // 0x18117a0f2: sub r10, r8
    r10 = v7121;

    // 0x18117a102: imul rax, r13
    rax = v7532;

    // 0x18117a11a: sub r10, rdx
    r10 = v7544;

    // 0x18117a12a: imul rsi, r9
    rsi = v7576;

    // 0x18117a142: add rdi, qword ptr [rbp - 0xe8]
    rdi = v3072;

    // 0x18117a14c: add rdi, r8
    rdi = v7618;

    // 0x18117a152: add rdi, rdx
    rdi = v7634;

    // 0x18117a158: add rdi, r9
    rdi = v7650;

    // 0x18117a173: pop rbp
    rbp = v2057;

    // 0x1803d32ac: mov rsp, r12
    rsp = v7323;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6311;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6572;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6869;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6962;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7259;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7304;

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
    rax = v7503;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7726;

    // 0x18014a178: mov rax, rcx
    rax = v7724;

    // 0x18014a185: mov rsi, rcx
    rsi = v7724;

    // 0x18014a188: imul rsi, r11
    rsi = t99;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7832;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t100;

    // 0x18014a193: mov rcx, rsi
    rcx = v7832;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t101;

    // 0x18014a19a: shr rdx, cl
    rdx = t102;

    // 0x18014a19d: xor rdx, rsi
    rdx = t103;

    // 0x18014a1a0: imul rdx, r11
    rdx = t104;

    // 0x18014a1a4: xor rdx, rax
    rdx = t105;

    // 0x18014a1b1: imul rax, rdx
    rax = t106;

    // 0x18014a1bf: xor rcx, rax
    rcx = t107;

    // 0x18014a1d1: imul rdx, rax
    rdx = t108;

    // 0x18014a1df: xor rsi, rdx
    rsi = t109;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7887;

    // 0x18014a1ea: mov rax, r11
    rax = v7917;

    // 0x18014a1ed: mul r10
    rax = t110;
    rdx = t111;

    // 0x18014a1f0: div r8
    rax = t112;
    rdx = t113;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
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
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001feebf = t135;
    *(uint8_t*)0x7fff001feebe = t136;
    *(uint8_t*)0x7fff001feebd = t137;
    *(uint8_t*)0x7fff001feebc = t138;
    *(uint8_t*)0x7fff001feebb = t139;
    *(uint8_t*)0x7fff001feeba = t140;
    *(uint8_t*)0x7fff001feeb9 = t141;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t142;
    *(uint8_t*)0x7fff001feec6 = t143;
    *(uint8_t*)0x7fff001feec5 = t144;
    *(uint8_t*)0x7fff001feec4 = t145;
    *(uint8_t*)0x7fff001feec3 = t146;
    *(uint8_t*)0x7fff001feec2 = t147;
    *(uint8_t*)0x7fff001feec1 = t148;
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
    *(uint8_t*)0x7fff001feee7 = t149;
    *(uint8_t*)0x7fff001feee6 = t150;
    *(uint8_t*)0x7fff001feee5 = t151;
    *(uint8_t*)0x7fff001feee4 = t152;
    *(uint8_t*)0x7fff001feee3 = t153;
    *(uint8_t*)0x7fff001feee2 = t154;
    *(uint8_t*)0x7fff001feee1 = t155;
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
    *(uint8_t*)0x7fff001feeff = t156;
    *(uint8_t*)0x7fff001feefe = t157;
    *(uint8_t*)0x7fff001feefd = t158;
    *(uint8_t*)0x7fff001feefc = t159;
    *(uint8_t*)0x7fff001feefb = t160;
    *(uint8_t*)0x7fff001feefa = t161;
    *(uint8_t*)0x7fff001feef9 = t162;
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
    *(uint8_t*)0x7fff001fef0f = t163;
    *(uint8_t*)0x7fff001fef0e = t164;
    *(uint8_t*)0x7fff001fef0d = t165;
    *(uint8_t*)0x7fff001fef0c = t166;
    *(uint8_t*)0x7fff001fef0b = t167;
    *(uint8_t*)0x7fff001fef0a = t168;
    *(uint8_t*)0x7fff001fef09 = t169;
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
    *(uint8_t*)0x7fff001fef37 = t170;
    *(uint8_t*)0x7fff001fef36 = t171;
    *(uint8_t*)0x7fff001fef35 = t172;
    *(uint8_t*)0x7fff001fef34 = t173;
    *(uint8_t*)0x7fff001fef33 = t174;
    *(uint8_t*)0x7fff001fef32 = t175;
    *(uint8_t*)0x7fff001fef31 = t176;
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
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef7f = t184;
    *(uint8_t*)0x7fff001fef7e = t185;
    *(uint8_t*)0x7fff001fef7d = t186;
    *(uint8_t*)0x7fff001fef7c = t187;
    *(uint8_t*)0x7fff001fef7b = t188;
    *(uint8_t*)0x7fff001fef7a = t189;
    *(uint8_t*)0x7fff001fef79 = t190;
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
    *(uint8_t*)0x7fff001fefbf = t191;
    *(uint8_t*)0x7fff001fefbe = t192;
    *(uint8_t*)0x7fff001fefbd = t193;
    *(uint8_t*)0x7fff001fefbc = t194;
    *(uint8_t*)0x7fff001fefbb = t195;
    *(uint8_t*)0x7fff001fefba = t196;
    *(uint8_t*)0x7fff001fefb9 = t197;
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

    // 0x1803fed14: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021d96e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021d97f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xda;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0x70;
    *(uint8_t*)0x7fff001fefdc = 0xd1;
    *(uint8_t*)0x7fff001fefdb = 0x39;
    *(uint8_t*)0x7fff001fefda = 0x66;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811791cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811791df: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1811791eb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t198;
    *(uint8_t*)0x7fff001fed1e = t199;
    *(uint8_t*)0x7fff001fed1d = t200;
    *(uint8_t*)0x7fff001fed1c = t201;
    *(uint8_t*)0x7fff001fed1b = t202;
    *(uint8_t*)0x7fff001fed1a = t203;
    *(uint8_t*)0x7fff001fed19 = t204;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x181179204: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9f867aba1b62dce5;

    // 0x181179207: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181179218: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9f867aba1b62dce6;

    // 0x18117923a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x4b;
    *(uint8_t*)0x7fff001fed7e = 0x5e;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0x4d;
    *(uint8_t*)0x7fff001fed79 = 0xa5;
    *(uint64_t*)0x7fff001fed78 = v2869;

    // 0x181179250: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0xa1;
    *(uint8_t*)0x7fff001fed25 = 0x3d;
    *(uint8_t*)0x7fff001fed24 = 0x9d;
    *(uint8_t*)0x7fff001fed23 = 0x3d;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0x6a;
    *(uint64_t*)0x7fff001fed20 = v2901;

    // 0x181179257: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x181179263: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t205;
    *(uint8_t*)0x7fff001fed86 = t206;
    *(uint8_t*)0x7fff001fed85 = t207;
    *(uint8_t*)0x7fff001fed84 = t208;
    *(uint8_t*)0x7fff001fed83 = t209;
    *(uint8_t*)0x7fff001fed82 = t210;
    *(uint8_t*)0x7fff001fed81 = t211;
    *(uint64_t*)0x7fff001fed80 = v2933;

    // 0x181179275: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t212;
    *(uint8_t*)0x7fff001fed8e = t213;
    *(uint8_t*)0x7fff001fed8d = t214;
    *(uint8_t*)0x7fff001fed8c = t215;
    *(uint8_t*)0x7fff001fed8b = t216;
    *(uint8_t*)0x7fff001fed8a = t217;
    *(uint8_t*)0x7fff001fed89 = t218;
    *(uint64_t*)0x7fff001fed88 = v2954;

    // 0x181179289: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x26;
    *(uint8_t*)0x7fff001fed55 = 0xac;
    *(uint8_t*)0x7fff001fed54 = 0xc1;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x87;
    *(uint8_t*)0x7fff001fed51 = 0xd7;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x181179293: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x5d;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0xd3;
    *(uint8_t*)0x7fff001fed6c = 0x3f;
    *(uint8_t*)0x7fff001fed6b = 0x6a;
    *(uint8_t*)0x7fff001fed6a = 0x58;
    *(uint8_t*)0x7fff001fed69 = 0x38;
    *(uint64_t*)0x7fff001fed68 = v2993;

    // 0x1811792a5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t219;
    *(uint8_t*)0x7fff001fed76 = t220;
    *(uint8_t*)0x7fff001fed75 = t221;
    *(uint8_t*)0x7fff001fed74 = t222;
    *(uint8_t*)0x7fff001fed73 = t223;
    *(uint8_t*)0x7fff001fed72 = t224;
    *(uint8_t*)0x7fff001fed71 = t225;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x1811792b0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3033;

    // 0x1811792b9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t226;
    *(uint8_t*)0x7fff001fed2e = t227;
    *(uint8_t*)0x7fff001fed2d = t228;
    *(uint8_t*)0x7fff001fed2c = t229;
    *(uint8_t*)0x7fff001fed2b = t230;
    *(uint8_t*)0x7fff001fed2a = t231;
    *(uint8_t*)0x7fff001fed29 = t232;
    *(uint64_t*)0x7fff001fed28 = v3046;

    // 0x1811792c5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t233;
    *(uint8_t*)0x7fff001feda6 = t234;
    *(uint8_t*)0x7fff001feda5 = t235;
    *(uint8_t*)0x7fff001feda4 = t236;
    *(uint8_t*)0x7fff001feda3 = t237;
    *(uint8_t*)0x7fff001feda2 = t238;
    *(uint8_t*)0x7fff001feda1 = t239;
    *(uint64_t*)0x7fff001feda0 = v3059;

    // 0x1811792d9: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x1811792e8: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v3087;

    // 0x1811792f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t254;
    *(uint8_t*)0x7fff001fee1e = t255;
    *(uint8_t*)0x7fff001fee1d = t256;
    *(uint8_t*)0x7fff001fee1c = t257;
    *(uint8_t*)0x7fff001fee1b = t258;
    *(uint8_t*)0x7fff001fee1a = t259;
    *(uint8_t*)0x7fff001fee19 = t260;
    *(uint64_t*)0x7fff001fee18 = v3100;

    // 0x181179303: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3113;

    // 0x18117932b: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117934d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x89dea40a7e6e4c0;

    // 0x181179365: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181179398: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x845e02e21ec9b3c0;

    // 0x1811793fe: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3403;

    // 0x18117941c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x36;
    *(uint8_t*)0x7fff001fed3e = 0xad;
    *(uint8_t*)0x7fff001fed3d = 0x40;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0x75;
    *(uint8_t*)0x7fff001fed39 = 0xa6;
    *(uint64_t*)0x7fff001fed38 = v3435;

    // 0x181179475: mov qword ptr [rbx + r10], rax
    *(uint8_t*)0x7 = 0xc5;
    *(uint8_t*)0x6 = 0x48;
    *(uint8_t*)0x5 = 0x83;
    *(uint8_t*)0x4 = 0x42;
    *(uint8_t*)0x3 = 0x23;
    *(uint8_t*)0x2 = 0x77;
    *(uint8_t*)0x1 = 0x3c;
    *(uint64_t*)0x0 = v3532;

    // 0x18117947c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v3072;

    // 0x18117950b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6f;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xa;
    *(uint8_t*)0x7fff001fedb4 = 0x74;
    *(uint8_t*)0x7fff001fedb3 = 0x19;
    *(uint8_t*)0x7fff001fedb2 = 0x98;
    *(uint8_t*)0x7fff001fedb1 = 0x64;
    *(uint64_t*)0x7fff001fedb0 = v3716;

    // 0x181179519: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t261;
    *(uint8_t*)0x7fff001fed46 = t262;
    *(uint8_t*)0x7fff001fed45 = t263;
    *(uint8_t*)0x7fff001fed44 = t264;
    *(uint8_t*)0x7fff001fed43 = t265;
    *(uint8_t*)0x7fff001fed42 = t266;
    *(uint8_t*)0x7fff001fed41 = t267;
    *(uint64_t*)0x7fff001fed40 = v3738;

    // 0x181179544: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x16;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0x87;
    *(uint8_t*)0x7fff001fedac = 0x71;
    *(uint8_t*)0x7fff001fedab = 0xb;
    *(uint8_t*)0x7fff001fedaa = 0x9d;
    *(uint8_t*)0x7fff001feda9 = 0x9d;
    *(uint64_t*)0x7fff001feda8 = v3789;

    // 0x181179561: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t268;
    *(uint8_t*)0x7fff001fedbe = t269;
    *(uint8_t*)0x7fff001fedbd = t270;
    *(uint8_t*)0x7fff001fedbc = t271;
    *(uint8_t*)0x7fff001fedbb = t272;
    *(uint8_t*)0x7fff001fedba = t273;
    *(uint8_t*)0x7fff001fedb9 = t274;
    *(uint64_t*)0x7fff001fedb8 = v3833;

    // 0x181179580: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x180320baf = t275;
    *(uint8_t*)0x180320bae = t276;
    *(uint8_t*)0x180320bad = t277;
    *(uint8_t*)0x180320bac = t278;
    *(uint8_t*)0x180320bab = t279;
    *(uint8_t*)0x180320baa = t280;
    *(uint8_t*)0x180320ba9 = t281;
    *(uint64_t*)0x180320ba8 = v3874;

    // 0x181179610: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc0;
    *(uint8_t*)0x7fff001fed66 = 0x4e;
    *(uint8_t*)0x7fff001fed65 = 0x47;
    *(uint8_t*)0x7fff001fed64 = 0xf9;
    *(uint8_t*)0x7fff001fed63 = 0xf5;
    *(uint8_t*)0x7fff001fed62 = 0xa4;
    *(uint8_t*)0x7fff001fed61 = 0x33;
    *(uint64_t*)0x7fff001fed60 = v4041;

    // 0x181179627: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t282;
    *(uint8_t*)0x7fff001fed5e = t283;
    *(uint8_t*)0x7fff001fed5d = t284;
    *(uint8_t*)0x7fff001fed5c = t285;
    *(uint8_t*)0x7fff001fed5b = t286;
    *(uint8_t*)0x7fff001fed5a = t287;
    *(uint8_t*)0x7fff001fed59 = t288;
    *(uint64_t*)0x7fff001fed58 = v4069;

    // 0x181179684: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3210;

    // 0x181179695: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x180320bb7 = t289;
    *(uint8_t*)0x180320bb6 = t290;
    *(uint8_t*)0x180320bb5 = t291;
    *(uint8_t*)0x180320bb4 = t292;
    *(uint8_t*)0x180320bb3 = t293;
    *(uint8_t*)0x180320bb2 = t294;
    *(uint8_t*)0x180320bb1 = t295;
    *(uint64_t*)0x180320bb0 = v4199;

    // 0x1811796a6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xda;
    *(uint8_t*)0x7fff001fedee = 0x4;
    *(uint8_t*)0x7fff001feded = 0x70;
    *(uint8_t*)0x7fff001fedec = 0xd1;
    *(uint8_t*)0x7fff001fedeb = 0x39;
    *(uint8_t*)0x7fff001fedea = 0x66;
    *(uint8_t*)0x7fff001fede9 = 0x54;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x1811796c8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0x48;
    *(uint8_t*)0x7fff001fed9d = 0x83;
    *(uint8_t*)0x7fff001fed9c = 0x42;
    *(uint8_t*)0x7fff001fed9b = 0x23;
    *(uint8_t*)0x7fff001fed9a = 0x77;
    *(uint8_t*)0x7fff001fed99 = 0x3c;
    *(uint64_t*)0x7fff001fed98 = v4272;

    // 0x181179847: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe81443ddeda92338;

    // 0x18117985c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4728;

    // 0x181179912: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4941;

    // 0x18117996b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5b408c58fed2e451;

    // 0x1811799a0: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x181179a86: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5390;

    // 0x181179ad3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b8941390302aab9;

    // 0x181179ae7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5499;

    // 0x181179bf7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5823;

    // 0x181179c42: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe90c7badb4171fd3;

    // 0x181179cc2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0xe9;
    *(uint8_t*)0x7fff001fee0d = 0xc0;
    *(uint8_t*)0x7fff001fee0c = 0xc;
    *(uint8_t*)0x7fff001fee0b = 0xe1;
    *(uint8_t*)0x7fff001fee0a = 0x6d;
    *(uint8_t*)0x7fff001fee09 = 0xb7;
    *(uint64_t*)0x7fff001fee08 = v6071;

    // 0x181179d4c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6069;

    // 0x181179d5b: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0x6d;
    *(uint8_t*)0x7fff001fee41 = 0xb7;
    *(uint64_t*)0x7fff001fee40 = v6079;

    // 0x181179d5f: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t296;
    *(uint8_t*)0x7fff001fee7e = t297;
    *(uint8_t*)0x7fff001fee7d = t298;
    *(uint8_t*)0x7fff001fee7c = t299;
    *(uint8_t*)0x7fff001fee7b = t300;
    *(uint8_t*)0x7fff001fee7a = t301;
    *(uint8_t*)0x7fff001fee79 = t302;
    *(uint64_t*)0x7fff001fee78 = v6311;

    // 0x181179d7b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x91;
    *(uint8_t*)0x7fff001fee1e = 0x46;
    *(uint8_t*)0x7fff001fee1d = 0x78;
    *(uint8_t*)0x7fff001fee1c = 0x5e;
    *(uint8_t*)0x7fff001fee1b = 0xf1;
    *(uint8_t*)0x7fff001fee1a = 0x71;
    *(uint8_t*)0x7fff001fee19 = 0xe5;
    *(uint64_t*)0x7fff001fee18 = v6353;

    // 0x181179e04: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t303;
    *(uint8_t*)0x7fff001feebe = t304;
    *(uint8_t*)0x7fff001feebd = t305;
    *(uint8_t*)0x7fff001feebc = t306;
    *(uint8_t*)0x7fff001feebb = t307;
    *(uint8_t*)0x7fff001feeba = t308;
    *(uint8_t*)0x7fff001feeb9 = t309;
    *(uint64_t*)0x7fff001feeb8 = v6572;

    // 0x181179ef2: mov qword ptr [r9 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t310;
    *(uint8_t*)0x7fff001feec6 = t311;
    *(uint8_t*)0x7fff001feec5 = t312;
    *(uint8_t*)0x7fff001feec4 = t313;
    *(uint8_t*)0x7fff001feec3 = t314;
    *(uint8_t*)0x7fff001feec2 = t315;
    *(uint8_t*)0x7fff001feec1 = t316;
    *(uint64_t*)0x7fff001feec0 = v6869;

    // 0x181179f32: mov qword ptr [r9 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t317;
    *(uint8_t*)0x7fff001feee6 = t318;
    *(uint8_t*)0x7fff001feee5 = t319;
    *(uint8_t*)0x7fff001feee4 = t320;
    *(uint8_t*)0x7fff001feee3 = t321;
    *(uint8_t*)0x7fff001feee2 = t322;
    *(uint8_t*)0x7fff001feee1 = t323;
    *(uint64_t*)0x7fff001feee0 = v6962;

    // 0x18117a022: mov qword ptr [rax + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t324;
    *(uint8_t*)0x7fff001fef0e = t325;
    *(uint8_t*)0x7fff001fef0d = t326;
    *(uint8_t*)0x7fff001fef0c = t327;
    *(uint8_t*)0x7fff001fef0b = t328;
    *(uint8_t*)0x7fff001fef0a = t329;
    *(uint8_t*)0x7fff001fef09 = t330;
    *(uint64_t*)0x7fff001fef08 = v7259;

    // 0x18117a04c: mov qword ptr [rax + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t331;
    *(uint8_t*)0x7fff001fef36 = t332;
    *(uint8_t*)0x7fff001fef35 = t333;
    *(uint8_t*)0x7fff001fef34 = t334;
    *(uint8_t*)0x7fff001fef33 = t335;
    *(uint8_t*)0x7fff001fef32 = t336;
    *(uint8_t*)0x7fff001fef31 = t337;
    *(uint64_t*)0x7fff001fef30 = v7304;

    // 0x18117a0ea: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v7503;

    // 0x1803d32af: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1803d32b4;

    // 0x1803d32bc: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1803d32c1;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t345;
    *(uint8_t*)0x7fff001feff6 = t346;
    *(uint8_t*)0x7fff001feff5 = t347;
    *(uint8_t*)0x7fff001feff4 = t348;
    *(uint8_t*)0x7fff001feff3 = t349;
    *(uint8_t*)0x7fff001feff2 = t350;
    *(uint8_t*)0x7fff001feff1 = t351;
    *(uint64_t*)0x7fff001feff0 = v7752;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t352;
    *(uint8_t*)0x7fff001fefee = t353;
    *(uint8_t*)0x7fff001fefed = t354;
    *(uint8_t*)0x7fff001fefec = t355;
    *(uint8_t*)0x7fff001fefeb = t356;
    *(uint8_t*)0x7fff001fefea = t357;
    *(uint8_t*)0x7fff001fefe9 = t358;
    *(uint64_t*)0x7fff001fefe8 = v7710;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t359;
    *(uint8_t*)0x7fff001fefe6 = t360;
    *(uint8_t*)0x7fff001fefe5 = t361;
    *(uint8_t*)0x7fff001fefe4 = t362;
    *(uint8_t*)0x7fff001fefe3 = t363;
    *(uint8_t*)0x7fff001fefe2 = t364;
    *(uint8_t*)0x7fff001fefe1 = t365;
    *(uint64_t*)0x7fff001fefe0 = v7744;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7738;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t366;
```
