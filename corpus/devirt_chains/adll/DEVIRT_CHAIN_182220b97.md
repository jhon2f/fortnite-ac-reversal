# Devirtualized pseudocode — chain adll_182220b97

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182220b97` |
| seed | `0x798dae51515fe799` |
| insns_emulated | `1134` |
| expected_insns | `1043` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 1477 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1584 |
| constant-only writes after fold  | 1584 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xea5516fad85d7df
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v2980 + v2961)
    t3 = (v3040 + v3021)
    t4 = (v3082 + v3063)
    t5 = (v3103 + v2926)
    t6 = (v3678 - v2820)
    t7 = (v4275 - v2820)
    t8 = (v4287 + v4277)
    t9 = (v4302 + v4294)
   t10 = (v4331 + v4277)
   t11 = (v2820 + v4359)
   t12 = (v4338 - v4359)
   t13 = (v4432 + v4382)
   t14 = (v6045 + v6043)
   t15 = (v6090 - v6073)
   t16 = (v6310 + v6308)
   t17 = (v6358 - v6343)
   t18 = (v6366 + v6308)
   t19 = (v6455 + v6308)
   t20 = (v6503 - v6484)
   t21 = (v6505 + v6513)
   t22 = (v6536 + v6513)
   t23 = (v6580 - v6565)
   t24 = (v6588 + v6513)
   t25 = (v6668 - v6662)
   t26 = (v6780 - v6754)
   t27 = (v6897 - v6895)
   t28 = (v6933 - v6925)
   t29 = (v6925 + v6943)
   t30 = (v6899 - v6966)
   t31 = (v7145 - v6565)
   t32 = (v7216 - v6947)
   t33 = (v7242 - v7238)
   t34 = (v7226 - v7238)
   t35 = (v3137 + v6615)
   t36 = (v7578 + v7535)
   t37 = (v7716 + v2792)
   t38 = (v7726 + v7740)
   t39 = (v7767 + v7740)
   t40 = (v7777 + v6565)
   t41 = (v7797 - v7813)
   t42 = (v7805 + v7813)
   t43 = (v7894 - v7910)
   t44 = (v7953 + v7238)
   t45 = (v7971 + v7989)
   t46 = (v7981 - v7989)
   t47 = extract<63:0>(bvudiv(0x80de652a0ea5516fad85d7df, zext<?>(v8346)))
   t48 = extract<63:0>(bvurem(0x80de652a0ea5516fad85d7df, zext<?>(v8346)))
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2055)
   t57 = extract<55:48>(v2055)
   t58 = extract<47:40>(v2055)
   t59 = extract<39:32>(v2055)
   t60 = extract<31:24>(v2055)
   t61 = extract<23:16>(v2055)
   t62 = extract<15:8>(v2055)
   t63 = extract<63:56>(v2049)
   t64 = extract<55:48>(v2049)
   t65 = extract<47:40>(v2049)
   t66 = extract<39:32>(v2049)
   t67 = extract<31:24>(v2049)
   t68 = extract<23:16>(v2049)
   t69 = extract<15:8>(v2049)
   t70 = extract<63:56>(v2053)
   t71 = extract<55:48>(v2053)
   t72 = extract<47:40>(v2053)
   t73 = extract<39:32>(v2053)
   t74 = extract<31:24>(v2053)
   t75 = extract<23:16>(v2053)
   t76 = extract<15:8>(v2053)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2059)
   t92 = extract<55:48>(v2059)
   t93 = extract<47:40>(v2059)
   t94 = extract<39:32>(v2059)
   t95 = extract<31:24>(v2059)
   t96 = extract<23:16>(v2059)
   t97 = extract<15:8>(v2059)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2057)
  t106 = extract<55:48>(v2057)
  t107 = extract<47:40>(v2057)
  t108 = extract<39:32>(v2057)
  t109 = extract<31:24>(v2057)
  t110 = extract<23:16>(v2057)
  t111 = extract<15:8>(v2057)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2792)
  t127 = extract<55:48>(v2792)
  t128 = extract<47:40>(v2792)
  t129 = extract<39:32>(v2792)
  t130 = extract<31:24>(v2792)
  t131 = extract<23:16>(v2792)
  t132 = extract<15:8>(v2792)
  t133 = extract<63:56>(v2982)
  t134 = extract<55:48>(v2982)
  t135 = extract<47:40>(v2982)
  t136 = extract<39:32>(v2982)
  t137 = extract<31:24>(v2982)
  t138 = extract<23:16>(v2982)
  t139 = extract<15:8>(v2982)
  t140 = extract<63:56>(v3042)
  t141 = extract<55:48>(v3042)
  t142 = extract<47:40>(v3042)
  t143 = extract<39:32>(v3042)
  t144 = extract<31:24>(v3042)
  t145 = extract<23:16>(v3042)
  t146 = extract<15:8>(v3042)
  t147 = extract<63:56>(v3084)
  t148 = extract<55:48>(v3084)
  t149 = extract<47:40>(v3084)
  t150 = extract<39:32>(v3084)
  t151 = extract<31:24>(v3084)
  t152 = extract<23:16>(v3084)
  t153 = extract<15:8>(v3084)
  t154 = extract<63:56>(v3105)
  t155 = extract<55:48>(v3105)
  t156 = extract<47:40>(v3105)
  t157 = extract<39:32>(v3105)
  t158 = extract<31:24>(v3105)
  t159 = extract<23:16>(v3105)
  t160 = extract<15:8>(v3105)
  t161 = extract<63:56>(v3137)
  t162 = extract<55:48>(v3137)
  t163 = extract<47:40>(v3137)
  t164 = extract<39:32>(v3137)
  t165 = extract<31:24>(v3137)
  t166 = extract<23:16>(v3137)
  t167 = extract<15:8>(v3137)
  t168 = extract<63:56>(v3163)
  t169 = extract<55:48>(v3163)
  t170 = extract<47:40>(v3163)
  t171 = extract<39:32>(v3163)
  t172 = extract<31:24>(v3163)
  t173 = extract<23:16>(v3163)
  t174 = extract<15:8>(v3163)
  t175 = extract<63:56>(v3176)
  t176 = extract<55:48>(v3176)
  t177 = extract<47:40>(v3176)
  t178 = extract<39:32>(v3176)
  t179 = extract<31:24>(v3176)
  t180 = extract<23:16>(v3176)
  t181 = extract<15:8>(v3176)
  t182 = extract<63:56>(v3189)
  t183 = extract<55:48>(v3189)
  t184 = extract<47:40>(v3189)
  t185 = extract<39:32>(v3189)
  t186 = extract<31:24>(v3189)
  t187 = extract<23:16>(v3189)
  t188 = extract<15:8>(v3189)
  t189 = extract<63:56>(v3202)
  t190 = extract<55:48>(v3202)
  t191 = extract<47:40>(v3202)
  t192 = extract<39:32>(v3202)
  t193 = extract<31:24>(v3202)
  t194 = extract<23:16>(v3202)
  t195 = extract<15:8>(v3202)
  t196 = extract<63:56>(v4363)
  t197 = extract<55:48>(v4363)
  t198 = extract<47:40>(v4363)
  t199 = extract<39:32>(v4363)
  t200 = extract<31:24>(v4363)
  t201 = extract<23:16>(v4363)
  t202 = extract<15:8>(v4363)
  t203 = extract<63:56>(v4640)
  t204 = extract<55:48>(v4640)
  t205 = extract<47:40>(v4640)
  t206 = extract<39:32>(v4640)
  t207 = extract<31:24>(v4640)
  t208 = extract<23:16>(v4640)
  t209 = extract<15:8>(v4640)
  t210 = extract<63:56>(v6073)
  t211 = extract<55:48>(v6073)
  t212 = extract<47:40>(v6073)
  t213 = extract<39:32>(v6073)
  t214 = extract<31:24>(v6073)
  t215 = extract<23:16>(v6073)
  t216 = extract<15:8>(v6073)
  t217 = extract<63:56>(v6463)
  t218 = extract<55:48>(v6463)
  t219 = extract<47:40>(v6463)
  t220 = extract<39:32>(v6463)
  t221 = extract<31:24>(v6463)
  t222 = extract<23:16>(v6463)
  t223 = extract<15:8>(v6463)
  t224 = extract<63:56>(v6484)
  t225 = extract<55:48>(v6484)
  t226 = extract<47:40>(v6484)
  t227 = extract<39:32>(v6484)
  t228 = extract<31:24>(v6484)
  t229 = extract<23:16>(v6484)
  t230 = extract<15:8>(v6484)
  t231 = extract<63:56>(v6544)
  t232 = extract<55:48>(v6544)
  t233 = extract<47:40>(v6544)
  t234 = extract<39:32>(v6544)
  t235 = extract<31:24>(v6544)
  t236 = extract<23:16>(v6544)
  t237 = extract<15:8>(v6544)
  t238 = extract<63:56>(v6565)
  t239 = extract<55:48>(v6565)
  t240 = extract<47:40>(v6565)
  t241 = extract<39:32>(v6565)
  t242 = extract<31:24>(v6565)
  t243 = extract<23:16>(v6565)
  t244 = extract<15:8>(v6565)
  t245 = extract<63:56>(v6596)
  t246 = extract<55:48>(v6596)
  t247 = extract<47:40>(v6596)
  t248 = extract<39:32>(v6596)
  t249 = extract<31:24>(v6596)
  t250 = extract<23:16>(v6596)
  t251 = extract<15:8>(v6596)
  t252 = extract<63:56>((v3137 + v6615))
  t253 = extract<55:48>((v3137 + v6615))
  t254 = extract<47:40>((v3137 + v6615))
  t255 = extract<39:32>((v3137 + v6615))
  t256 = extract<31:24>((v3137 + v6615))
  t257 = extract<23:16>((v3137 + v6615))
  t258 = extract<15:8>((v3137 + v6615))
  t259 = extract<63:56>(v6788)
  t260 = extract<55:48>(v6788)
  t261 = extract<47:40>(v6788)
  t262 = extract<39:32>(v6788)
  t263 = extract<31:24>(v6788)
  t264 = extract<23:16>(v6788)
  t265 = extract<15:8>(v6788)
  t266 = extract<63:56>(v6947)
  t267 = extract<55:48>(v6947)
  t268 = extract<47:40>(v6947)
  t269 = extract<39:32>(v6947)
  t270 = extract<31:24>(v6947)
  t271 = extract<23:16>(v6947)
  t272 = extract<15:8>(v6947)
  t273 = extract<63:56>(v7163)
  t274 = extract<55:48>(v7163)
  t275 = extract<47:40>(v7163)
  t276 = extract<39:32>(v7163)
  t277 = extract<31:24>(v7163)
  t278 = extract<23:16>(v7163)
  t279 = extract<15:8>(v7163)
  t280 = extract<63:56>(v7238)
  t281 = extract<55:48>(v7238)
  t282 = extract<47:40>(v7238)
  t283 = extract<39:32>(v7238)
  t284 = extract<31:24>(v7238)
  t285 = extract<23:16>(v7238)
  t286 = extract<15:8>(v7238)
  t287 = extract<63:56>(v7261)
  t288 = extract<55:48>(v7261)
  t289 = extract<47:40>(v7261)
  t290 = extract<39:32>(v7261)
  t291 = extract<31:24>(v7261)
  t292 = extract<23:16>(v7261)
  t293 = extract<15:8>(v7261)
  t294 = extract<63:56>(v7311)
  t295 = extract<55:48>(v7311)
  t296 = extract<47:40>(v7311)
  t297 = extract<39:32>(v7311)
  t298 = extract<31:24>(v7311)
  t299 = extract<23:16>(v7311)
  t300 = extract<15:8>(v7311)
  t301 = extract<63:56>(v7582)
  t302 = extract<55:48>(v7582)
  t303 = extract<47:40>(v7582)
  t304 = extract<39:32>(v7582)
  t305 = extract<31:24>(v7582)
  t306 = extract<23:16>(v7582)
  t307 = extract<15:8>(v7582)
  t308 = extract<63:56>(v7748)
  t309 = extract<55:48>(v7748)
  t310 = extract<47:40>(v7748)
  t311 = extract<39:32>(v7748)
  t312 = extract<31:24>(v7748)
  t313 = extract<23:16>(v7748)
  t314 = extract<15:8>(v7748)
  t315 = extract<63:56>(v7835)
  t316 = extract<55:48>(v7835)
  t317 = extract<47:40>(v7835)
  t318 = extract<39:32>(v7835)
  t319 = extract<31:24>(v7835)
  t320 = extract<23:16>(v7835)
  t321 = extract<15:8>(v7835)
  t322 = extract<63:56>(v8011)
  t323 = extract<55:48>(v8011)
  t324 = extract<47:40>(v8011)
  t325 = extract<39:32>(v8011)
  t326 = extract<31:24>(v8011)
  t327 = extract<23:16>(v8011)
  t328 = extract<15:8>(v8011)
  t329 = extract<63:56>(v8372)
  t330 = extract<55:48>(v8372)
  t331 = extract<47:40>(v8372)
  t332 = extract<39:32>(v8372)
  t333 = extract<31:24>(v8372)
  t334 = extract<23:16>(v8372)
  t335 = extract<15:8>(v8372)
  t336 = extract<63:56>(v8362)
  t337 = extract<55:48>(v8362)
  t338 = extract<47:40>(v8362)
  t339 = extract<39:32>(v8362)
  t340 = extract<31:24>(v8362)
  t341 = extract<23:16>(v8362)
  t342 = extract<15:8>(v8362)
  t343 = extract<63:56>(v8328)
  t344 = extract<55:48>(v8328)
  t345 = extract<47:40>(v8328)
  t346 = extract<39:32>(v8328)
  t347 = extract<31:24>(v8328)
  t348 = extract<23:16>(v8328)
  t349 = extract<15:8>(v8328)
  t350 = (v8384 & v8503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182243d15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180057031: mov rbp, rsp
    rbp = v2770;

    // 0x18005703b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x180057047: mov r8, qword ptr [r12 + 0x148]
    r8 = v2484;

    // 0x180057056: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180057065: sub rcx, rbx
    rcx = t1;

    // 0x18005708e: imul rcx, rdx
    rcx = v2822;

    // 0x1800570a9: mov rsi, r8
    rsi = v2887;

    // 0x1800570c3: mov rsi, rax
    rsi = v2918;

    // 0x1800570e1: mov rdi, r8
    rdi = v2887;

    // 0x1800570eb: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1800570f0: add rax, rdi
    rax = t2;

    // 0x180057112: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x180057117: add rax, r8
    rax = t3;

    // 0x180057132: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x18005713a: add rdi, rax
    rdi = t4;

    // 0x180057141: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x180057149: add rax, rsi
    rax = t5;

    // 0x180057153: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18005715e: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x180057173: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18005717f: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x180057188: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x180057197: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x1800571a6: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1800571b2: mov r15, qword ptr [r12 + 0x190]
    r15 = v2652;

    // 0x1800571d1: mov r10, r14
    r10 = v3230;

    // 0x1800571ec: or rdi, r10
    rdi = v3247;

    // 0x1800571ef: mov r8, r14
    r8 = v3230;

    // 0x180057216: add rcx, rdi
    rcx = v3352;

    // 0x180057219: imul rcx, rdx
    rcx = v3360;

    // 0x18005723c: mov r10, r14
    r10 = v3230;

    // 0x180057257: or rsi, r10
    rsi = v3402;

    // 0x18005725a: mov r8, r14
    r8 = v3230;

    // 0x180057280: add rdi, rsi
    rdi = v3507;

    // 0x1800572bd: imul r10, rax
    r10 = v3551;

    // 0x180057309: imul rdi, rax
    rdi = v3648;

    // 0x180057310: mov rcx, r13
    rcx = v3137;

    // 0x180057313: sub rcx, rbx
    rcx = t6;

    // 0x180057316: imul rcx, rdx
    rcx = v3680;

    // 0x18005732b: mov rdi, r15
    rdi = v3228;

    // 0x180057351: imul rcx, rdx
    rcx = v3732;

    // 0x1800573a4: imul r8, rax
    r8 = v3840;

    // 0x1800573bb: imul rdi, rax
    rdi = v3771;

    // 0x180057410: imul rdi, rsi
    rdi = v3952;

    // 0x180057434: imul r10, rdx
    r10 = v3991;

    // 0x180057465: imul r11, rax
    r11 = v4030;

    // 0x180057479: mov r12, qword ptr [rbp - 0x10]
    r12 = v3215;

    // 0x18005747d: sub r8, r12
    r8 = v4079;

    // 0x18005748d: imul r10, rdx
    r10 = v4098;

    // 0x1800574a5: sub r8, r12
    r8 = v4112;

    // 0x1800574b8: add r10, r12
    r10 = v4106;

    // 0x1800574bb: imul r11, rax
    r11 = v4148;

    // 0x1800574bf: mov r12, rax
    r12 = v3389;

    // 0x1800574e7: mov r8, rbx
    r8 = v2820;

    // 0x1800574ff: imul r10, rcx
    r10 = v4231;

    // 0x18005751b: mov rax, qword ptr [rbp - 0x20]
    rax = v3176;

    // 0x18005751f: sub rax, rbx
    rax = t7;

    // 0x18005752f: add rcx, rax
    rcx = t8;

    // 0x18005753c: add r8, rcx
    r8 = t9;

    // 0x180057543: mov rcx, rdx
    rcx = v2861;

    // 0x180057546: imul rcx, rax
    rcx = v4277;

    // 0x180057557: add rdi, rax
    rdi = t10;

    // 0x18005755a: mov rax, qword ptr [rcx + rbx]
    rax = v3670;

    // 0x180057562: imul r8, rdx
    r8 = v4304;

    // 0x180057566: add rbx, r8
    rbx = t11;

    // 0x18005756d: sub rdi, r8
    rdi = t12;

    // 0x18005757a: mov r11, qword ptr [rbp - 8]
    r11 = v3150;

    // 0x18005757e: mov r8, r11
    r8 = v4392;

    // 0x180057588: mov rcx, r8
    rcx = v4403;

    // 0x18005758f: mov r10, r8
    r10 = v4403;

    // 0x1800575a3: add rdx, rdi
    rdx = t13;

    // 0x1800575ad: mov r13, r10
    r13 = v4449;

    // 0x1800575ba: mov r8, r11
    r8 = v4392;

    // 0x1800575bd: mov rbx, r11
    rbx = v4392;

    // 0x1800575c7: mov rcx, r8
    rcx = v4468;

    // 0x1800575ce: mov rdi, r8
    rdi = v4468;

    // 0x1800575e9: mov rcx, r11
    rcx = v4506;

    // 0x1800575f0: mov r15, r11
    r15 = v4506;

    // 0x180057622: mov r8, rbx
    r8 = v4459;

    // 0x18005762c: mov rcx, r8
    rcx = v4584;

    // 0x180057633: mov r11, r8
    r11 = v4584;

    // 0x180057654: imul rdx, r12
    rdx = v4434;

    // 0x180057687: mov r11, rbx
    r11 = v4459;

    // 0x180057691: mov rcx, r11
    rcx = v4710;

    // 0x180057698: mov r15, r11
    r15 = v4710;

    // 0x1800576c4: mov rdx, rcx
    rdx = v4771;

    // 0x1800576d5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3215;

    // 0x1800576d9: mov r10, rbx
    r10 = v4793;

    // 0x1800576dc: xor r10, r8
    r10 = v4791;

    // 0x1800576e3: mov rcx, r10
    rcx = v4804;

    // 0x1800576ea: mov rdi, r10
    rdi = v4804;

    // 0x180057701: mov r15, rbx
    r15 = v4793;

    // 0x180057704: xor r15, r11
    r15 = v4840;

    // 0x18005770b: mov rcx, r15
    rcx = v4851;

    // 0x180057712: mov r10, r15
    r10 = v4851;

    // 0x180057734: mov r11, rbx
    r11 = v4793;

    // 0x180057737: xor r11, r8
    r11 = v4902;

    // 0x18005773e: mov rcx, r11
    rcx = v4913;

    // 0x180057745: mov r15, r11
    r15 = v4913;

    // 0x18005777a: mov r12, r9
    r12 = v2818;

    // 0x18005778a: sub r8, rax
    r8 = v4993;

    // 0x180057798: imul r8, r9
    r8 = v4995;

    // 0x1800577ad: mov r15, rbx
    r15 = v4793;

    // 0x1800577b0: xor r15, r11
    r15 = v5029;

    // 0x1800577b7: mov rcx, r15
    rcx = v5040;

    // 0x1800577be: mov r13, r15
    r13 = v5040;

    // 0x1800577e8: mov r9, rsi
    r9 = v5111;

    // 0x1800577f5: mov r11, rbx
    r11 = v4793;

    // 0x1800577f8: xor r11, rsi
    r11 = v5115;

    // 0x1800577ff: mov rcx, r11
    rcx = v5126;

    // 0x180057806: mov r15, r11
    r15 = v5126;

    // 0x180057828: add r8, rax
    r8 = v5016;

    // 0x18005783f: add rax, r8
    rax = v5193;

    // 0x180057842: mov r9, rax
    r9 = v5223;

    // 0x18005784f: mov r8, r14
    r8 = v3230;

    // 0x180057852: xor r8, rdi
    r8 = v5233;

    // 0x180057859: mov rcx, r8
    rcx = v5244;

    // 0x180057860: mov rsi, r8
    rsi = v5244;

    // 0x180057877: mov r11, r14
    r11 = v3230;

    // 0x18005787a: xor r11, r10
    r11 = v5280;

    // 0x180057881: mov rcx, r11
    rcx = v5291;

    // 0x180057888: mov r8, r11
    r8 = v5291;

    // 0x1800578aa: mov r10, r14
    r10 = v3230;

    // 0x1800578ad: xor r10, rdi
    r10 = v5342;

    // 0x1800578b4: mov rcx, r10
    rcx = v5353;

    // 0x1800578bb: mov r11, r10
    r11 = v5353;

    // 0x1800578f0: mov rax, qword ptr [rbp - 0x48]
    rax = v2861;

    // 0x18005790f: imul r8, rdx
    r8 = v5442;

    // 0x180057913: mov r15, r8
    r15 = v5463;

    // 0x18005792a: mov r10, r14
    r10 = v3230;

    // 0x18005792d: xor r10, rdx
    r10 = v5485;

    // 0x180057934: mov rcx, r10
    rcx = v5496;

    // 0x18005793b: mov r11, r10
    r11 = v5496;

    // 0x18005796a: mov r8, rdx
    r8 = v5559;

    // 0x18005797e: xor r14, rdx
    r14 = v5579;

    // 0x180057985: mov rcx, r14
    rcx = v5588;

    // 0x18005798c: mov rdi, r14
    rdi = v5588;

    // 0x1800579a7: mov rcx, rdi
    rcx = v5628;

    // 0x1800579b4: mov r13, r15
    r13 = v5467;

    // 0x1800579d2: mov rax, rbx
    rax = v4793;

    // 0x1800579d5: mov r10, rbx
    r10 = v4793;

    // 0x1800579d8: xor r10, rdi
    r10 = v5698;

    // 0x1800579df: mov rcx, r10
    rcx = v5711;

    // 0x1800579e6: mov rsi, r10
    rsi = v5711;

    // 0x1800579fa: mov r15, rbx
    r15 = v4793;

    // 0x1800579fd: xor r15, r14
    r15 = v5740;

    // 0x180057a04: mov rcx, r15
    rcx = v5751;

    // 0x180057a0b: mov r11, r15
    r11 = v5751;

    // 0x180057a3d: mov rdi, rbx
    rdi = v4793;

    // 0x180057a40: xor rdi, rsi
    rdi = v5818;

    // 0x180057a47: mov rcx, rdi
    rcx = v5829;

    // 0x180057a4e: mov r14, rdi
    r14 = v5829;

    // 0x180057a76: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3389;

    // 0x180057a7d: lea rsi, [rdx + r13]
    rsi = v5675;

    // 0x180057a9c: imul rdi, r14
    rdi = v5912;

    // 0x180057ab4: mov r15, rax
    r15 = v5700;

    // 0x180057ab7: mov r12, rax
    r12 = v5700;

    // 0x180057aba: xor r15, r14
    r15 = v5953;

    // 0x180057ac1: mov rcx, r15
    rcx = v5966;

    // 0x180057ac8: mov r13, r15
    r13 = v5966;

    // 0x180057af2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3042;

    // 0x180057b00: add r14, rcx
    r14 = t14;

    // 0x180057b03: mov r8, qword ptr [rbp - 0x68]
    r8 = v4771;

    // 0x180057b0b: mov rax, qword ptr [rbp - 0x28]
    rax = v3084;

    // 0x180057b0f: sub rax, r14
    rax = v6061;

    // 0x180057b12: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5003;

    // 0x180057b19: imul rax, r9
    rax = v6063;

    // 0x180057b21: mov r13, qword ptr [rbp - 0x30]
    r13 = v3021;

    // 0x180057b25: sub r13, r14
    r13 = v6088;

    // 0x180057b28: sub r13, rax
    r13 = t15;

    // 0x180057b2b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4363;

    // 0x180057b2f: mov rax, qword ptr [rbp - 0x50]
    rax = v4640;

    // 0x180057b33: add r13, qword ptr [rax + rcx]
    r13 = v6098;

    // 0x180057b41: xor r12, rbx
    r12 = v6118;

    // 0x180057b48: mov rcx, r12
    rcx = v6127;

    // 0x180057b4f: mov r15, r12
    r15 = v6127;

    // 0x180057b5d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6030;

    // 0x180057b81: sub r15, rdx
    r15 = v6215;

    // 0x180057baf: add rcx, rax
    rcx = v6267;

    // 0x180057bb6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2961;

    // 0x180057bc8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2982;

    // 0x180057bcc: lea rsi, [rcx + rax]
    rsi = t16;

    // 0x180057bd0: mov rdi, r8
    rdi = v6055;

    // 0x180057bdb: sub rdx, rsi
    rdx = v6300;

    // 0x180057be2: mov r8, r9
    r8 = v6071;

    // 0x180057be5: imul r10, r9
    r10 = v6339;

    // 0x180057bed: sub rcx, rsi
    rcx = v6310;

    // 0x180057bf0: sub rcx, r10
    rcx = t17;

    // 0x180057bf3: lea r9, [rcx + rax]
    r9 = t18;

    // 0x180057bf7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5157;

    // 0x180057c0c: sub rdx, r9
    rdx = v6393;

    // 0x180057c16: mov r10, rdx
    r10 = v6409;

    // 0x180057c19: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5450;

    // 0x180057c28: sub rcx, r9
    rcx = v6366;

    // 0x180057c2b: sub rcx, r10
    rcx = v6447;

    // 0x180057c2e: add rcx, rax
    rcx = t19;

    // 0x180057c35: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6073;

    // 0x180057c39: add rcx, r14
    rcx = v6482;

    // 0x180057c40: mov rax, qword ptr [rbp - 0x40]
    rax = v3042;

    // 0x180057c44: sub rax, rcx
    rax = t20;

    // 0x180057c51: lea r9, [rax + rcx]
    r9 = t21;

    // 0x180057c55: mov r10, rsi
    r10 = v6376;

    // 0x180057c63: mov rdx, r13
    rdx = v6110;

    // 0x180057c66: sub rdx, r9
    rdx = v6534;

    // 0x180057c69: add rdx, rcx
    rdx = t22;

    // 0x180057c70: mov rsi, rdx
    rsi = v6544;

    // 0x180057c73: imul rsi, r15
    rsi = v6563;

    // 0x180057c7b: sub rax, r9
    rax = v6505;

    // 0x180057c7e: sub rax, rsi
    rax = t23;

    // 0x180057c81: add rax, rcx
    rax = t24;

    // 0x180057c88: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2918;

    // 0x180057c96: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3105;

    // 0x180057c9d: mov r9, rsi
    r9 = v6634;

    // 0x180057ca4: sub rcx, r9
    rcx = v6615;

    // 0x180057ca7: add rcx, qword ptr [rbp - 0x90]
    rcx = v6642;

    // 0x180057cae: imul rcx, r8
    rcx = v6650;

    // 0x180057cb2: lea rax, [r9 + rcx]
    rax = v6658;

    // 0x180057cb6: mov r8, r9
    r8 = v6638;

    // 0x180057cb9: mov r9, rcx
    r9 = v6658;

    // 0x180057cbc: mov rcx, rsi
    rcx = v6634;

    // 0x180057cbf: sub rcx, rax
    rcx = t25;

    // 0x180057cc2: mov rsi, r10
    rsi = v6517;

    // 0x180057cc9: mov r10, rcx
    r10 = v6670;

    // 0x180057ccc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2897;

    // 0x180057cd3: mov rax, qword ptr [rbp - 0x98]
    rax = v3781;

    // 0x180057cdd: sub rax, r8
    rax = v6690;

    // 0x180057ce7: sub rax, rsi
    rax = v6698;

    // 0x180057d01: imul rbx, r15
    rbx = v6746;

    // 0x180057d13: sub r10, rsi
    r10 = v6684;

    // 0x180057d16: sub r10, rbx
    r10 = t26;

    // 0x180057d20: mov rax, qword ptr [rbp - 0x88]
    rax = v3812;

    // 0x180057d2a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5559;

    // 0x180057d3c: sub rax, r8
    rax = v6809;

    // 0x180057d3f: sub rax, rsi
    rax = v6834;

    // 0x180057d45: sub rax, r10
    rax = v6850;

    // 0x180057d5c: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3189;

    // 0x180057d63: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3202;

    // 0x180057d6a: sub rsi, rbx
    rsi = t27;

    // 0x180057d77: mov rax, rdi
    rax = v6314;

    // 0x180057d90: add rbx, rax
    rbx = v6895;

    // 0x180057d93: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3163;

    // 0x180057d9a: sub rdi, rbx
    rdi = t28;

    // 0x180057d9d: imul rdi, qword ptr [rbp - 0xc0]
    rdi = v6935;

    // 0x180057da5: add rbx, rdi
    rbx = t29;

    // 0x180057daf: add rdi, rax
    rdi = v6943;

    // 0x180057db2: sub rsi, rdi
    rsi = t30;

    // 0x180057db5: mov rcx, rsi
    rcx = v6974;

    // 0x180057dc2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4984;

    // 0x180057dc9: mov rax, qword ptr [rbp - 0x10]
    rax = v3215;

    // 0x180057df6: mov r10, rdx
    r10 = v6817;

    // 0x180057df9: or r9, rdx
    r9 = v6817;

    // 0x180057e00: mov rax, qword ptr [rbp - 0xa0]
    rax = v4112;

    // 0x180057e0a: sub rax, r9
    rax = v7061;

    // 0x180057e1a: mov r14, qword ptr [rbp - 0x60]
    r14 = v6463;

    // 0x180057e22: mov rax, qword ptr [rbp - 0x38]
    rax = v6409;

    // 0x180057e26: sub rax, qword ptr [rbp - 0x50]
    rax = v7093;

    // 0x180057e2a: sub rax, r14
    rax = v7095;

    // 0x180057e2d: mov r11, qword ptr [rbp - 0x148]
    r11 = v5920;

    // 0x180057e3c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6596;

    // 0x180057e4b: mov rax, qword ptr [rbp - 0x30]
    rax = v6544;

    // 0x180057e4f: sub rax, qword ptr [rbp - 0x48]
    rax = t31;

    // 0x180057e53: sub rax, rdx
    rax = v7147;

    // 0x180057e56: imul rax, r11
    rax = v7155;

    // 0x180057e5e: mov rax, qword ptr [rbp - 8]
    rax = v6876;

    // 0x180057e62: imul rax, r11
    rax = v7178;

    // 0x180057e6a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5157;

    // 0x180057e71: mov rsi, rdi
    rsi = v7195;

    // 0x180057e74: mov rax, rcx
    rax = v6982;

    // 0x180057e7f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4346;

    // 0x180057e83: sub rcx, rbx
    rcx = t32;

    // 0x180057e86: sub rcx, rsi
    rcx = v7218;

    // 0x180057e89: mov rdx, rcx
    rdx = v7226;

    // 0x180057e8c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5450;

    // 0x180057e93: imul rdx, rbx
    rdx = v7234;

    // 0x180057e97: sub rax, rsi
    rax = v7199;

    // 0x180057ea1: sub rax, rdx
    rax = t33;

    // 0x180057eb6: sub rcx, rdx
    rcx = t34;

    // 0x180057eb9: sub rcx, rax
    rcx = v7295;

    // 0x180057ebc: imul rcx, r11
    rcx = v7303;

    // 0x180057ec4: imul r8, r11
    r8 = v7079;

    // 0x180057ed6: add rcx, r13
    rcx = v7341;

    // 0x180057ed9: mov rax, qword ptr [rbp - 0xc0]
    rax = v5003;

    // 0x180057ee0: imul rcx, rax
    rcx = v7343;

    // 0x180057f03: sub r13, rcx
    r13 = v7368;

    // 0x180057f13: imul rcx, rbx
    rcx = v7411;

    // 0x180057f39: sub r13, rcx
    r13 = v7434;

    // 0x180057f49: imul rcx, r11
    rcx = v7477;

    // 0x180057f54: mov rcx, r11
    rcx = v7111;

    // 0x180057f5d: or rcx, rdi
    rcx = v7509;

    // 0x180057f6a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v2805;

    // 0x180057f7b: mov r8, qword ptr [rbp - 0x170]
    r8 = v2673;

    // 0x180057f82: mov rax, qword ptr [rbp - 0x58]
    rax = v6279;

    // 0x180057f89: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6160;

    // 0x180057f8d: or rcx, rbx
    rcx = v7516;

    // 0x180057f90: or rcx, r10
    rcx = v7560;

    // 0x180057f93: mov r11, r10
    r11 = v7046;

    // 0x180057f96: mov rax, qword ptr [rbp - 0xf8]
    rax = t35;

    // 0x180057f9d: imul rax, rcx
    rax = v7576;

    // 0x180057fa1: add rax, rsi
    rax = t36;

    // 0x180057fa8: mov rax, qword ptr [rbp - 0x180]
    rax = v2941;

    // 0x180057fb2: mov r10, rdx
    r10 = v7525;

    // 0x180057fb5: add rax, qword ptr [rbp - 0x78]
    rax = v7603;

    // 0x180057fbd: add rax, qword ptr [rbp - 0x140]
    rax = v7621;

    // 0x180057fc4: add rax, qword ptr [rbp - 0x50]
    rax = v7629;

    // 0x180057fc8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6463;

    // 0x180057fcc: sub rdi, r14
    rdi = v7645;

    // 0x180057fcf: add rax, r14
    rax = v7637;

    // 0x180057fd2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7113;

    // 0x180057fd6: sub rdi, rdx
    rdi = v7647;

    // 0x180057fd9: mov r14, rdi
    r14 = v7665;

    // 0x180057fdc: add rax, rdx
    rax = v7655;

    // 0x180057ff0: add rdi, r14
    rdi = v7685;

    // 0x180057ff7: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3063;

    // 0x180057ffe: add rdi, qword ptr [rbp - 0x1a0]
    rdi = t37;

    // 0x180058005: imul rdi, rcx
    rdi = v7718;

    // 0x18005801d: add rdi, rax
    rdi = t38;

    // 0x180058024: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6484;

    // 0x180058028: add rcx, rax
    rcx = t39;

    // 0x18005802b: add rcx, qword ptr [rbp - 0x138]
    rcx = v7769;

    // 0x180058032: add rcx, qword ptr [rbp - 0x48]
    rcx = t40;

    // 0x180058036: mov rax, qword ptr [rbp - 0x40]
    rax = v6596;

    // 0x18005803a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7130;

    // 0x180058041: sub rax, rdx
    rax = v7793;

    // 0x180058044: add rcx, rdx
    rcx = v7785;

    // 0x180058047: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7163;

    // 0x18005804b: sub rax, rdx
    rax = t41;

    // 0x18005804e: add rcx, rdx
    rcx = t42;

    // 0x180058055: add rcx, rax
    rcx = v7823;

    // 0x180058058: mov rdx, r8
    rdx = v7543;

    // 0x18005805f: mov r8, qword ptr [rbp - 0x128]
    r8 = v6664;

    // 0x180058066: add r8, rsi
    r8 = v7535;

    // 0x180058070: add r8, qword ptr [rbp - 0x90]
    r8 = v6680;

    // 0x180058077: add r8, qword ptr [rbp - 0x98]
    r8 = v6754;

    // 0x18005807e: mov rax, qword ptr [rbp - 0xd0]
    rax = v6788;

    // 0x180058085: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6819;

    // 0x18005808c: sub rax, rcx
    rax = v7890;

    // 0x18005808f: add r8, rcx
    r8 = v7882;

    // 0x180058092: mov rcx, qword ptr [rbp - 8]
    rcx = v7180;

    // 0x180058096: sub rax, rcx
    rax = t43;

    // 0x1800580a0: add r8, rax
    r8 = v7920;

    // 0x1800580aa: mov rax, qword ptr [rbp - 0xe0]
    rax = v6947;

    // 0x1800580b1: add rax, qword ptr [rbp - 0x68]
    rax = v7951;

    // 0x1800580b5: add rax, qword ptr [rbp - 0x120]
    rax = t44;

    // 0x1800580bc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v7280;

    // 0x1800580c3: add rax, rdi
    rax = v7961;

    // 0x1800580c6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7261;

    // 0x1800580cd: sub rcx, rdi
    rcx = v7979;

    // 0x1800580d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7311;

    // 0x1800580d4: add rax, rdi
    rax = t45;

    // 0x1800580d7: sub rcx, rdi
    rcx = t46;

    // 0x1800580de: add rcx, rax
    rcx = v7991;

    // 0x1800580e8: sub r15, r9
    r15 = v7018;

    // 0x1800580eb: add r9, qword ptr [rbp - 0xb0]
    r9 = v6988;

    // 0x1800580f2: mov rax, qword ptr [rbp - 0x80]
    rax = v7326;

    // 0x18005810d: add rax, r15
    rax = v8066;

    // 0x180058117: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4655;

    // 0x18005811e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5628;

    // 0x180058139: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6189;

    // 0x180058143: sub rcx, rax
    rcx = v8125;

    // 0x180058146: mov r8, rcx
    r8 = v8133;

    // 0x18005815d: add rsi, rax
    rsi = v8153;

    // 0x180058171: add rax, rcx
    rax = v8171;

    // 0x18005817b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7485;

    // 0x180058196: add r12, qword ptr [rbp - 0x168]
    r12 = v3228;

    // 0x1800581a1: add r12, qword ptr [rbp - 0xb8]
    r12 = v8234;

    // 0x1800581af: add r12, qword ptr [rbp - 0x88]
    r12 = v8250;

    // 0x1800581b9: add r12, rax
    r12 = v8266;

    // 0x1800581cd: mov r12, rdx
    r12 = v7843;

    // 0x1800581d7: pop rbp
    rbp = v2057;

    // 0x182220257: mov rsp, r12
    rsp = v8300;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7582;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7697;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7748;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7835;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7932;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8011;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8078;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8382;

    // 0x18005c632: mov rsi, rdx
    rsi = v8336;

    // 0x18005c639: mov rax, rsi
    rax = v8448;

    // 0x18005c640: mov rcx, rsi
    rcx = v8448;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v8503;

    // 0x18005c697: mov rax, r11
    rax = v8533;

    // 0x18005c69d: div r8
    rax = t47;
    rdx = t48;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t56;
    *(uint8_t*)0x7fff001fee6e = t57;
    *(uint8_t*)0x7fff001fee6d = t58;
    *(uint8_t*)0x7fff001fee6c = t59;
    *(uint8_t*)0x7fff001fee6b = t60;
    *(uint8_t*)0x7fff001fee6a = t61;
    *(uint8_t*)0x7fff001fee69 = t62;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t63;
    *(uint8_t*)0x7fff001fee76 = t64;
    *(uint8_t*)0x7fff001fee75 = t65;
    *(uint8_t*)0x7fff001fee74 = t66;
    *(uint8_t*)0x7fff001fee73 = t67;
    *(uint8_t*)0x7fff001fee72 = t68;
    *(uint8_t*)0x7fff001fee71 = t69;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t70;
    *(uint8_t*)0x7fff001fee7e = t71;
    *(uint8_t*)0x7fff001fee7d = t72;
    *(uint8_t*)0x7fff001fee7c = t73;
    *(uint8_t*)0x7fff001fee7b = t74;
    *(uint8_t*)0x7fff001fee7a = t75;
    *(uint8_t*)0x7fff001fee79 = t76;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t77;
    *(uint8_t*)0x7fff001fee96 = t78;
    *(uint8_t*)0x7fff001fee95 = t79;
    *(uint8_t*)0x7fff001fee94 = t80;
    *(uint8_t*)0x7fff001fee93 = t81;
    *(uint8_t*)0x7fff001fee92 = t82;
    *(uint8_t*)0x7fff001fee91 = t83;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t84;
    *(uint8_t*)0x7fff001feeae = t85;
    *(uint8_t*)0x7fff001feead = t86;
    *(uint8_t*)0x7fff001feeac = t87;
    *(uint8_t*)0x7fff001feeab = t88;
    *(uint8_t*)0x7fff001feeaa = t89;
    *(uint8_t*)0x7fff001feea9 = t90;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t91;
    *(uint8_t*)0x7fff001fef1e = t92;
    *(uint8_t*)0x7fff001fef1d = t93;
    *(uint8_t*)0x7fff001fef1c = t94;
    *(uint8_t*)0x7fff001fef1b = t95;
    *(uint8_t*)0x7fff001fef1a = t96;
    *(uint8_t*)0x7fff001fef19 = t97;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t98;
    *(uint8_t*)0x7fff001fef5e = t99;
    *(uint8_t*)0x7fff001fef5d = t100;
    *(uint8_t*)0x7fff001fef5c = t101;
    *(uint8_t*)0x7fff001fef5b = t102;
    *(uint8_t*)0x7fff001fef5a = t103;
    *(uint8_t*)0x7fff001fef59 = t104;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t105;
    *(uint8_t*)0x7fff001fef76 = t106;
    *(uint8_t*)0x7fff001fef75 = t107;
    *(uint8_t*)0x7fff001fef74 = t108;
    *(uint8_t*)0x7fff001fef73 = t109;
    *(uint8_t*)0x7fff001fef72 = t110;
    *(uint8_t*)0x7fff001fef71 = t111;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t112;
    *(uint8_t*)0x7fff001fefa6 = t113;
    *(uint8_t*)0x7fff001fefa5 = t114;
    *(uint8_t*)0x7fff001fefa4 = t115;
    *(uint8_t*)0x7fff001fefa3 = t116;
    *(uint8_t*)0x7fff001fefa2 = t117;
    *(uint8_t*)0x7fff001fefa1 = t118;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t119;
    *(uint8_t*)0x7fff001fefae = t120;
    *(uint8_t*)0x7fff001fefad = t121;
    *(uint8_t*)0x7fff001fefac = t122;
    *(uint8_t*)0x7fff001fefab = t123;
    *(uint8_t*)0x7fff001fefaa = t124;
    *(uint8_t*)0x7fff001fefa9 = t125;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182220bae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182243d26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182243d37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180057030: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180057040: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t126;
    *(uint8_t*)0x7fff001fec96 = t127;
    *(uint8_t*)0x7fff001fec95 = t128;
    *(uint8_t*)0x7fff001fec94 = t129;
    *(uint8_t*)0x7fff001fec93 = t130;
    *(uint8_t*)0x7fff001fec92 = t131;
    *(uint8_t*)0x7fff001fec91 = t132;
    *(uint64_t*)0x7fff001fec90 = v2792;

    // 0x18005704f: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v2805;

    // 0x180057072: cmp r9, rax
    *(bytes<0>*)<sym> = 0x46f90ef88485f97f;

    // 0x180057088: cmp r9, rax
    *(bytes<0>*)<sym> = 0x46f90ef88485f980;

    // 0x18005709f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x5;
    *(uint8_t*)0x7fff001fecae = 0xf4;
    *(uint8_t*)0x7fff001fecad = 0xd3;
    *(uint8_t*)0x7fff001fecac = 0x4;
    *(uint8_t*)0x7fff001fecab = 0x85;
    *(uint8_t*)0x7fff001fecaa = 0x3f;
    *(uint8_t*)0x7fff001feca9 = 0x86;
    *(uint64_t*)0x7fff001feca8 = v2869;

    // 0x1800570af: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2897;

    // 0x1800570c6: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2918;

    // 0x1800570da: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x98;
    *(uint8_t*)0x7fff001fecb6 = 0xea;
    *(uint8_t*)0x7fff001fecb5 = 0xad;
    *(uint8_t*)0x7fff001fecb4 = 0x39;
    *(uint8_t*)0x7fff001fecb3 = 0x3;
    *(uint8_t*)0x7fff001fecb2 = 0x65;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v2941;

    // 0x1800570e7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x1800570f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t133;
    *(uint8_t*)0x7fff001fedd6 = t134;
    *(uint8_t*)0x7fff001fedd5 = t135;
    *(uint8_t*)0x7fff001fedd4 = t136;
    *(uint8_t*)0x7fff001fedd3 = t137;
    *(uint8_t*)0x7fff001fedd2 = t138;
    *(uint8_t*)0x7fff001fedd1 = t139;
    *(uint64_t*)0x7fff001fedd0 = v2982;

    // 0x180057104: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xe4;
    *(uint8_t*)0x7fff001fec9e = 0xb1;
    *(uint8_t*)0x7fff001fec9d = 0xfb;
    *(uint8_t*)0x7fff001fec9c = 0x57;
    *(uint8_t*)0x7fff001fec9b = 0x56;
    *(uint8_t*)0x7fff001fec9a = 0xbc;
    *(uint8_t*)0x7fff001fec99 = 0x4f;
    *(uint64_t*)0x7fff001fec98 = v3003;

    // 0x18005710e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3021;

    // 0x18005711a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t140;
    *(uint8_t*)0x7fff001fedf6 = t141;
    *(uint8_t*)0x7fff001fedf5 = t142;
    *(uint8_t*)0x7fff001fedf4 = t143;
    *(uint8_t*)0x7fff001fedf3 = t144;
    *(uint8_t*)0x7fff001fedf2 = t145;
    *(uint8_t*)0x7fff001fedf1 = t146;
    *(uint64_t*)0x7fff001fedf0 = v3042;

    // 0x18005712b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xa2;
    *(uint8_t*)0x7fff001fecbe = 0x3a;
    *(uint8_t*)0x7fff001fecbd = 0x5b;
    *(uint8_t*)0x7fff001fecbc = 0x9d;
    *(uint8_t*)0x7fff001fecbb = 0x9c;
    *(uint8_t*)0x7fff001fecba = 0x2e;
    *(uint8_t*)0x7fff001fecb9 = 0xbd;
    *(uint64_t*)0x7fff001fecb8 = v3063;

    // 0x18005713d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t147;
    *(uint8_t*)0x7fff001fee0e = t148;
    *(uint8_t*)0x7fff001fee0d = t149;
    *(uint8_t*)0x7fff001fee0c = t150;
    *(uint8_t*)0x7fff001fee0b = t151;
    *(uint8_t*)0x7fff001fee0a = t152;
    *(uint8_t*)0x7fff001fee09 = t153;
    *(uint64_t*)0x7fff001fee08 = v3084;

    // 0x18005714c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t154;
    *(uint8_t*)0x7fff001fed66 = t155;
    *(uint8_t*)0x7fff001fed65 = t156;
    *(uint8_t*)0x7fff001fed64 = t157;
    *(uint8_t*)0x7fff001fed63 = t158;
    *(uint8_t*)0x7fff001fed62 = t159;
    *(uint8_t*)0x7fff001fed61 = t160;
    *(uint64_t*)0x7fff001fed60 = v3105;

    // 0x180057157: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0xa9;
    *(uint8_t*)0x7fff001fed35 = 0x90;
    *(uint8_t*)0x7fff001fed34 = 0x34;
    *(uint8_t*)0x7fff001fed33 = 0xc7;
    *(uint8_t*)0x7fff001fed32 = 0x54;
    *(uint8_t*)0x7fff001fed31 = 0x67;
    *(uint64_t*)0x7fff001fed30 = v3124;

    // 0x180057163: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t161;
    *(uint8_t*)0x7fff001fed3e = t162;
    *(uint8_t*)0x7fff001fed3d = t163;
    *(uint8_t*)0x7fff001fed3c = t164;
    *(uint8_t*)0x7fff001fed3b = t165;
    *(uint8_t*)0x7fff001fed3a = t166;
    *(uint8_t*)0x7fff001fed39 = t167;
    *(uint64_t*)0x7fff001fed38 = v3137;

    // 0x18005716f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3150;

    // 0x180057178: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t168;
    *(uint8_t*)0x7fff001fed86 = t169;
    *(uint8_t*)0x7fff001fed85 = t170;
    *(uint8_t*)0x7fff001fed84 = t171;
    *(uint8_t*)0x7fff001fed83 = t172;
    *(uint8_t*)0x7fff001fed82 = t173;
    *(uint8_t*)0x7fff001fed81 = t174;
    *(uint64_t*)0x7fff001fed80 = v3163;

    // 0x180057184: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t175;
    *(uint8_t*)0x7fff001fee16 = t176;
    *(uint8_t*)0x7fff001fee15 = t177;
    *(uint8_t*)0x7fff001fee14 = t178;
    *(uint8_t*)0x7fff001fee13 = t179;
    *(uint8_t*)0x7fff001fee12 = t180;
    *(uint8_t*)0x7fff001fee11 = t181;
    *(uint64_t*)0x7fff001fee10 = v3176;

    // 0x180057190: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t182;
    *(uint8_t*)0x7fff001fed56 = t183;
    *(uint8_t*)0x7fff001fed55 = t184;
    *(uint8_t*)0x7fff001fed54 = t185;
    *(uint8_t*)0x7fff001fed53 = t186;
    *(uint8_t*)0x7fff001fed52 = t187;
    *(uint8_t*)0x7fff001fed51 = t188;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x18005719f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t189;
    *(uint8_t*)0x7fff001fed5e = t190;
    *(uint8_t*)0x7fff001fed5d = t191;
    *(uint8_t*)0x7fff001fed5c = t192;
    *(uint8_t*)0x7fff001fed5b = t193;
    *(uint8_t*)0x7fff001fed5a = t194;
    *(uint8_t*)0x7fff001fed59 = t195;
    *(uint64_t*)0x7fff001fed58 = v3202;

    // 0x1800571ae: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3215;

    // 0x1800571de: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1800571f6: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180057229: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x2c6eb0a01dfaae74;

    // 0x180057249: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180057261: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800572ce: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3581;

    // 0x18005731a: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7 = 0xdf;
    *(uint8_t*)0x6 = 0xaf;
    *(uint8_t*)0x5 = 0x15;
    *(uint8_t*)0x4 = 0x77;
    *(uint8_t*)0x3 = 0x64;
    *(uint8_t*)0x2 = 0xbb;
    *(uint8_t*)0x1 = 0x4;
    *(uint64_t*)0x0 = v3670;

    // 0x180057372: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3781;

    // 0x180057379: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x18005738d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3812;

    // 0x1800573bf: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x1821d3697 = 0x0;
    *(uint8_t*)0x1821d3696 = 0x0;
    *(uint8_t*)0x1821d3695 = 0x0;
    *(uint8_t*)0x1821d3694 = 0x0;
    *(uint8_t*)0x1821d3693 = 0xec;
    *(uint8_t*)0x1821d3692 = 0xd9;
    *(uint8_t*)0x1821d3691 = 0x98;
    *(uint64_t*)0x1821d3690 = v3862;

    // 0x1800573da: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5e2e7a99a7f04fa5;

    // 0x1800573ec: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5e2e7a99a7f04fa6;

    // 0x180057458: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xbd;
    *(uint64_t*)0x7fff001fecc8 = v3228;

    // 0x18005749e: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4112;

    // 0x1800574c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3389;

    // 0x1800574d3: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x1821d369f = 0x0;
    *(uint8_t*)0x1821d369e = 0x0;
    *(uint8_t*)0x1821d369d = 0x0;
    *(uint8_t*)0x1821d369c = 0x0;
    *(uint8_t*)0x1821d369b = 0xd6;
    *(uint8_t*)0x1821d369a = 0xe2;
    *(uint8_t*)0x1821d3699 = 0xa5;
    *(uint64_t*)0x1821d3698 = v4181;

    // 0x180057514: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4262;

    // 0x18005753f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2861;

    // 0x18005755e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4346;

    // 0x180057569: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t196;
    *(uint8_t*)0x7fff001fedde = t197;
    *(uint8_t*)0x7fff001feddd = t198;
    *(uint8_t*)0x7fff001feddc = t199;
    *(uint8_t*)0x7fff001feddb = t200;
    *(uint8_t*)0x7fff001fedda = t201;
    *(uint8_t*)0x7fff001fedd9 = t202;
    *(uint64_t*)0x7fff001fedd8 = v4363;

    // 0x180057658: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t203;
    *(uint8_t*)0x7fff001fede6 = t204;
    *(uint8_t*)0x7fff001fede5 = t205;
    *(uint8_t*)0x7fff001fede4 = t206;
    *(uint8_t*)0x7fff001fede3 = t207;
    *(uint8_t*)0x7fff001fede2 = t208;
    *(uint8_t*)0x7fff001fede1 = t209;
    *(uint64_t*)0x7fff001fede0 = v4640;

    // 0x18005765f: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x30;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x20;
    *(uint8_t*)0x7fff001fecd4 = 0x33;
    *(uint8_t*)0x7fff001fecd3 = 0x88;
    *(uint8_t*)0x7fff001fecd2 = 0x36;
    *(uint8_t*)0x7fff001fecd1 = 0x37;
    *(uint64_t*)0x7fff001fecd0 = v4655;

    // 0x1800576b6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf15cf4fc1c40de76;

    // 0x1800576c7: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4771;

    // 0x180057791: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5003;

    // 0x1800577e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9d72584d8cf70e93;

    // 0x180057817: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5157;

    // 0x1800578ec: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v4984;

    // 0x180057908: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5450;

    // 0x180057959: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2987be26b9e5afc7;

    // 0x18005796d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5559;

    // 0x1800579a0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xbd;
    *(uint8_t*)0x7fff001fecde = 0x29;
    *(uint8_t*)0x7fff001fecdd = 0xa8;
    *(uint8_t*)0x7fff001fecdc = 0xa7;
    *(uint8_t*)0x7fff001fecdb = 0x68;
    *(uint8_t*)0x7fff001fecda = 0x23;
    *(uint8_t*)0x7fff001fecd9 = 0xef;
    *(uint64_t*)0x7fff001fecd8 = v5628;

    // 0x1800579ad: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5231;

    // 0x1800579b7: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v5467;

    // 0x180057a95: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5920;

    // 0x180057ae8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49c35746eaab477d;

    // 0x180057aee: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6030;

    // 0x180057b1d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t210;
    *(uint8_t*)0x7fff001fee0e = t211;
    *(uint8_t*)0x7fff001fee0d = t212;
    *(uint8_t*)0x7fff001fee0c = t213;
    *(uint8_t*)0x7fff001fee0b = t214;
    *(uint8_t*)0x7fff001fee0a = t215;
    *(uint8_t*)0x7fff001fee09 = t216;
    *(uint64_t*)0x7fff001fee08 = v6073;

    // 0x180057b64: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6160;

    // 0x180057b72: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xe1;
    *(uint8_t*)0x7fff001fece6 = 0xd1;
    *(uint8_t*)0x7fff001fece5 = 0x94;
    *(uint8_t*)0x7fff001fece4 = 0xca;
    *(uint8_t*)0x7fff001fece3 = 0xa9;
    *(uint8_t*)0x7fff001fece2 = 0x50;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v6189;

    // 0x180057bb2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xa1;
    *(uint8_t*)0x7fff001fedde = 0x53;
    *(uint8_t*)0x7fff001feddd = 0xb;
    *(uint8_t*)0x7fff001feddc = 0xb5;
    *(uint8_t*)0x7fff001feddb = 0x8f;
    *(uint8_t*)0x7fff001fedda = 0x3c;
    *(uint8_t*)0x7fff001fedd9 = 0x72;
    *(uint64_t*)0x7fff001fedd8 = v6279;

    // 0x180057bd7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6316;

    // 0x180057be9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x61;
    *(uint8_t*)0x7fff001fedc6 = 0xcc;
    *(uint8_t*)0x7fff001fedc5 = 0xb3;
    *(uint8_t*)0x7fff001fedc4 = 0x65;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0x4e;
    *(uint8_t*)0x7fff001fedc1 = 0x66;
    *(uint64_t*)0x7fff001fedc0 = v6343;

    // 0x180057c02: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6378;

    // 0x180057c12: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6409;

    // 0x180057c24: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6432;

    // 0x180057c31: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t217;
    *(uint8_t*)0x7fff001fedd6 = t218;
    *(uint8_t*)0x7fff001fedd5 = t219;
    *(uint8_t*)0x7fff001fedd4 = t220;
    *(uint8_t*)0x7fff001fedd3 = t221;
    *(uint8_t*)0x7fff001fedd2 = t222;
    *(uint8_t*)0x7fff001fedd1 = t223;
    *(uint64_t*)0x7fff001fedd0 = v6463;

    // 0x180057c3c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v6484;

    // 0x180057c5c: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6519;

    // 0x180057c6c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t231;
    *(uint8_t*)0x7fff001fee06 = t232;
    *(uint8_t*)0x7fff001fee05 = t233;
    *(uint8_t*)0x7fff001fee04 = t234;
    *(uint8_t*)0x7fff001fee03 = t235;
    *(uint8_t*)0x7fff001fee02 = t236;
    *(uint8_t*)0x7fff001fee01 = t237;
    *(uint64_t*)0x7fff001fee00 = v6544;

    // 0x180057c77: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t238;
    *(uint8_t*)0x7fff001fedee = t239;
    *(uint8_t*)0x7fff001feded = t240;
    *(uint8_t*)0x7fff001fedec = t241;
    *(uint8_t*)0x7fff001fedeb = t242;
    *(uint8_t*)0x7fff001fedea = t243;
    *(uint8_t*)0x7fff001fede9 = t244;
    *(uint64_t*)0x7fff001fede8 = v6565;

    // 0x180057c84: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t245;
    *(uint8_t*)0x7fff001fedf6 = t246;
    *(uint8_t*)0x7fff001fedf5 = t247;
    *(uint8_t*)0x7fff001fedf4 = t248;
    *(uint8_t*)0x7fff001fedf3 = t249;
    *(uint8_t*)0x7fff001fedf2 = t250;
    *(uint8_t*)0x7fff001fedf1 = t251;
    *(uint64_t*)0x7fff001fedf0 = v6596;

    // 0x180057c8f: add qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t252;
    *(uint8_t*)0x7fff001fed3e = t253;
    *(uint8_t*)0x7fff001fed3d = t254;
    *(uint8_t*)0x7fff001fed3c = t255;
    *(uint8_t*)0x7fff001fed3b = t256;
    *(uint8_t*)0x7fff001fed3a = t257;
    *(uint8_t*)0x7fff001fed39 = t258;
    *(uint64_t*)0x7fff001fed38 = t35;

    // 0x180057ce0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6664;

    // 0x180057cea: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0xb4;
    *(uint8_t*)0x7fff001fed6d = 0xab;
    *(uint8_t*)0x7fff001fed6c = 0x9c;
    *(uint8_t*)0x7fff001fed6b = 0x9b;
    *(uint8_t*)0x7fff001fed6a = 0x29;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v6666;

    // 0x180057d05: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x44;
    *(uint8_t*)0x7fff001fed9e = 0x74;
    *(uint8_t*)0x7fff001fed9d = 0x94;
    *(uint8_t*)0x7fff001fed9c = 0x8f;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0xc1;
    *(uint8_t*)0x7fff001fed99 = 0xc1;
    *(uint64_t*)0x7fff001fed98 = v6754;

    // 0x180057d0c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6680;

    // 0x180057d19: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t259;
    *(uint8_t*)0x7fff001fed66 = t260;
    *(uint8_t*)0x7fff001fed65 = t261;
    *(uint8_t*)0x7fff001fed64 = t262;
    *(uint8_t*)0x7fff001fed63 = t263;
    *(uint8_t*)0x7fff001fed62 = t264;
    *(uint8_t*)0x7fff001fed61 = t265;
    *(uint64_t*)0x7fff001fed60 = v6788;

    // 0x180057d35: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6819;

    // 0x180057d58: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6876;

    // 0x180057da8: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v6947;

    // 0x180057dd0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0x63;
    *(uint8_t*)0x7fff001fed84 = 0xa7;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0x35;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint64_t*)0x7fff001fed80 = v6988;

    // 0x180057e38: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7113;

    // 0x180057e44: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7130;

    // 0x180057e5a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t273;
    *(uint8_t*)0x7fff001fee06 = t274;
    *(uint8_t*)0x7fff001fee05 = t275;
    *(uint8_t*)0x7fff001fee04 = t276;
    *(uint8_t*)0x7fff001fee03 = t277;
    *(uint8_t*)0x7fff001fee02 = t278;
    *(uint8_t*)0x7fff001fee01 = t279;
    *(uint64_t*)0x7fff001fee00 = v7163;

    // 0x180057e66: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xbb;
    *(uint8_t*)0x7fff001fee2e = 0x8b;
    *(uint8_t*)0x7fff001fee2d = 0x6b;
    *(uint8_t*)0x7fff001fee2c = 0x71;
    *(uint8_t*)0x7fff001fee2b = 0x89;
    *(uint8_t*)0x7fff001fee2a = 0x17;
    *(uint8_t*)0x7fff001fee29 = 0xd7;
    *(uint64_t*)0x7fff001fee28 = v7180;

    // 0x180057e7b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7201;

    // 0x180057e9a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t280;
    *(uint8_t*)0x7fff001fed16 = t281;
    *(uint8_t*)0x7fff001fed15 = t282;
    *(uint8_t*)0x7fff001fed14 = t283;
    *(uint8_t*)0x7fff001fed13 = t284;
    *(uint8_t*)0x7fff001fed12 = t285;
    *(uint8_t*)0x7fff001fed11 = t286;
    *(uint64_t*)0x7fff001fed10 = v7238;

    // 0x180057ea4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v7261;

    // 0x180057eaf: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7280;

    // 0x180057ec0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t294;
    *(uint8_t*)0x7fff001fee16 = t295;
    *(uint8_t*)0x7fff001fee15 = t296;
    *(uint8_t*)0x7fff001fee14 = t297;
    *(uint8_t*)0x7fff001fee13 = t298;
    *(uint8_t*)0x7fff001fee12 = t299;
    *(uint8_t*)0x7fff001fee11 = t300;
    *(uint64_t*)0x7fff001fee10 = v7311;

    // 0x180057ec8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x3b;
    *(uint8_t*)0x7fff001fedb6 = 0xf4;
    *(uint8_t*)0x7fff001fedb5 = 0x93;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xd0;
    *(uint8_t*)0x7fff001fedb2 = 0xd4;
    *(uint8_t*)0x7fff001fedb1 = 0xa8;
    *(uint64_t*)0x7fff001fedb0 = v7326;

    // 0x180057ee4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xf4;
    *(uint8_t*)0x7fff001fee26 = 0xb4;
    *(uint8_t*)0x7fff001fee25 = 0x3c;
    *(uint8_t*)0x7fff001fee24 = 0x9;
    *(uint8_t*)0x7fff001fee23 = 0xe0;
    *(uint8_t*)0x7fff001fee22 = 0x2e;
    *(uint8_t*)0x7fff001fee21 = 0xbf;
    *(uint64_t*)0x7fff001fee20 = v7353;

    // 0x180057efc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7386;

    // 0x180057f17: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xda;
    *(uint8_t*)0x7fff001fed96 = 0xaf;
    *(uint8_t*)0x7fff001fed95 = 0x36;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0x41;
    *(uint8_t*)0x7fff001fed92 = 0x50;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v7419;

    // 0x180057f32: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7452;

    // 0x180057f4d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x93;
    *(uint8_t*)0x7fff001fed2e = 0x54;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0xc2;
    *(uint8_t*)0x7fff001fed2b = 0x2c;
    *(uint8_t*)0x7fff001fed2a = 0x58;
    *(uint8_t*)0x7fff001fed29 = 0x2d;
    *(uint64_t*)0x7fff001fed28 = v7485;

    // 0x180057f86: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0xb5;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0x72;
    *(uint64_t*)0x7fff001fee40 = v7545;

    // 0x180057fa4: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
    *(uint64_t*)0x7fff001fee48 = v7582;

    // 0x180057ff3: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7697;

    // 0x180058020: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t308;
    *(uint8_t*)0x7fff001fee96 = t309;
    *(uint8_t*)0x7fff001fee95 = t310;
    *(uint8_t*)0x7fff001fee94 = t311;
    *(uint8_t*)0x7fff001fee93 = t312;
    *(uint8_t*)0x7fff001fee92 = t313;
    *(uint8_t*)0x7fff001fee91 = t314;
    *(uint64_t*)0x7fff001fee90 = v7748;

    // 0x18005805b: mov qword ptr [r8 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t315;
    *(uint8_t*)0x7fff001feeae = t316;
    *(uint8_t*)0x7fff001feead = t317;
    *(uint8_t*)0x7fff001feeac = t318;
    *(uint8_t*)0x7fff001feeab = t319;
    *(uint8_t*)0x7fff001feeaa = t320;
    *(uint8_t*)0x7fff001feea9 = t321;
    *(uint64_t*)0x7fff001feea8 = v7835;

    // 0x1800580a3: mov qword ptr [rdx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xec;
    *(uint8_t*)0x7fff001fefa2 = 0xd9;
    *(uint8_t*)0x7fff001fefa1 = 0x98;
    *(uint64_t*)0x7fff001fefa0 = v7932;

    // 0x1800580e1: mov qword ptr [rdx + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t322;
    *(uint8_t*)0x7fff001fefae = t323;
    *(uint8_t*)0x7fff001fefad = t324;
    *(uint8_t*)0x7fff001fefac = t325;
    *(uint8_t*)0x7fff001fefab = t326;
    *(uint8_t*)0x7fff001fefaa = t327;
    *(uint8_t*)0x7fff001fefa9 = t328;
    *(uint64_t*)0x7fff001fefa8 = v8011;

    // 0x180058110: mov qword ptr [rdx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xd6;
    *(uint8_t*)0x7fff001fefca = 0xe2;
    *(uint8_t*)0x7fff001fefc9 = 0xa5;
    *(uint64_t*)0x7fff001fefc8 = v8078;

    // 0x180058174: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0xc8;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0x67;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0xa;
    *(uint8_t*)0x7fff001fefd9 = 0x2c;
    *(uint64_t*)0x7fff001fefd8 = v8183;

    // 0x18222025a: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x18222025f;

    // 0x182220267: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x18222026c;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t329;
    *(uint8_t*)0x7fff001feff6 = t330;
    *(uint8_t*)0x7fff001feff5 = t331;
    *(uint8_t*)0x7fff001feff4 = t332;
    *(uint8_t*)0x7fff001feff3 = t333;
    *(uint8_t*)0x7fff001feff2 = t334;
    *(uint8_t*)0x7fff001feff1 = t335;
    *(uint64_t*)0x7fff001feff0 = v8372;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t336;
    *(uint8_t*)0x7fff001fefee = t337;
    *(uint8_t*)0x7fff001fefed = t338;
    *(uint8_t*)0x7fff001fefec = t339;
    *(uint8_t*)0x7fff001fefeb = t340;
    *(uint8_t*)0x7fff001fefea = t341;
    *(uint8_t*)0x7fff001fefe9 = t342;
    *(uint64_t*)0x7fff001fefe8 = v8362;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t343;
    *(uint8_t*)0x7fff001fefe6 = t344;
    *(uint8_t*)0x7fff001fefe5 = t345;
    *(uint8_t*)0x7fff001fefe4 = t346;
    *(uint8_t*)0x7fff001fefe3 = t347;
    *(uint8_t*)0x7fff001fefe2 = t348;
    *(uint8_t*)0x7fff001fefe1 = t349;
    *(uint64_t*)0x7fff001fefe0 = v8328;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8384;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t350;
```
