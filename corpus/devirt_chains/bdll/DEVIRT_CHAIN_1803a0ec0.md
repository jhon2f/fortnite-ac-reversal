# Devirtualized pseudocode — chain bdll_1803a0ec0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a0ec0` |
| seed | `0x693e73b1d52ac302` |
| insns_emulated | `1056` |
| expected_insns | `964` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 1034 |
| stmts after lifting | 1986 |
| constant-only writes before fold | 1208 |
| constant-only writes after fold  | 1208 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 601 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xf906d0130d7c1363
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2861)
    t2 = (v2976 - v2861)
    t3 = (v4329 - v4331)
    t4 = (v4331 - v4327)
    t5 = (v4369 - v4362)
    t6 = (v4387 + v4379)
    t7 = (v4397 + v4362)
    t8 = (v4411 - v4401)
    t9 = (v4426 + v4418)
   t10 = (v4442 - v4401)
   t11 = (v4449 - v4436)
   t12 = (v4465 + v4457)
   t13 = (v4401 + v4377)
   t14 = (v4475 + v4436)
   t15 = (v4944 ^ v4940)
   t16 = (v4946 * v4940)
   t17 = (v4957 >> 0x3c)
   t18 = (v4966 >> 0x20)
   t19 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t20 = (v4984 ^ v4982)
   t21 = (v4986 * v4982)
   t22 = (v4997 >> 0x3c)
   t23 = (v5006 >> 0x20)
   t24 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t25 = (v4975 ^ v4953)
   t26 = (v5022 * v4940)
   t27 = (v5015 ^ v4993)
   t28 = (v5033 * v4982)
   t29 = (v5040 ^ v5029)
   t30 = (v5051 ^ v5044)
   t31 = (v5062 ^ v5060)
   t32 = (v5064 * v5060)
   t33 = (v5075 >> 0x3c)
   t34 = (v5084 >> 0x20)
   t35 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
   t36 = (v5093 ^ v5071)
   t37 = (v5100 * v5060)
   t38 = (v5107 ^ v5029)
   t39 = (v5118 ^ v5111)
   t40 = (v5120 | v5053)
   t41 = concat(extract<63:8>(v5202), ((v5207 == 1) ? 0x1 : 0x0))
   t42 = (v5213 ^ v5211)
   t43 = (v5217 * v5211)
   t44 = (v5228 >> 0x3c)
   t45 = (v5237 >> 0x20)
   t46 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t47 = (v5246 ^ v5224)
   t48 = (v5253 * v5211)
   t49 = concat(0x0, (0x1 & ((v5207 == 1) ? 0x1 : 0x0)))
   t50 = (v5260 ^ v5029)
   t51 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5295)
   t53 = zext<?>(v5298)
   t54 = (v5321 ^ v5319)
   t55 = (v5323 * v5319)
   t56 = (v5334 >> 0x3c)
   t57 = (v5343 >> 0x20)
   t58 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t59 = (v5352 ^ v5330)
   t60 = (v5359 * v5319)
   t61 = (v5366 ^ v5029)
   t62 = (v5370 - v5377)
   t63 = (v5393 + v5385)
   t64 = (v5395 * v5306)
   t65 = (v5403 + v5377)
   t66 = (v5622 - v5407)
   t67 = (v5828 - v5407)
   t68 = (v5830 - v5645)
   t69 = (v5846 + v5838)
   t70 = (v6056 + v5407)
   t71 = (v6066 - v6058)
   t72 = (v6263 - v5407)
   t73 = (v6265 - v5645)
   t74 = (v6297 + v6289)
   t75 = (v6058 + v2792)
   t76 = (v6323 + v6315)
   t77 = (v6360 - v6400)
   t78 = (v6424 * v6426)
   t79 = (v6408 + v6428)
   t80 = (v6400 + v6428)
   t81 = (v6416 - v6428)
   t82 = -(v6440)
   t83 = (v6432 + v6468)
   t84 = (v6448 - v6468)
   t85 = (v6456 - v6468)
   t86 = concat(extract<63:8>(v6520), 0x1)
   t87 = concat(extract<63:8>(v6534), 0x9c)
   t88 = concat(extract<63:8>(v6520), 0x9d)
   t89 = concat(extract<63:8>(v6558), 0x0)
   t90 = concat(extract<63:8>(v6558), 0x9c)
   t91 = zext<?>(v6642)
   t92 = zext<?>(v6659)
   t93 = (v6667 - v6669)
   t94 = zext<?>(v6679)
   t95 = (v6687 * v6671)
   t96 = (v6696 + v6669)
   t97 = (v6719 - v6721)
   t98 = (v6723 + v6739)
   t99 = (v6741 - v6775)
  t100 = (v6791 * v6426)
  t101 = (v6801 - v6795)
  t102 = (v6825 - v6795)
  t103 = (v6795 + v6821)
  t104 = (v6833 - v6821)
  t105 = (v6793 - v6841)
  t106 = (v6979 - v6981)
  t107 = (v6983 - v7017)
  t108 = (v7041 * v7043)
  t109 = (v7025 + v7045)
  t110 = (v7017 + v7045)
  t111 = (v7033 - v7045)
  t112 = -(v7057)
  t113 = (v7049 + v7085)
  t114 = (v7065 - v7085)
  t115 = (v7073 - v7085)
  t116 = (v6960 | v7043)
  t117 = (v7209 * v7216)
  t118 = (v7201 - v7218)
  t119 = (v7230 + v7222)
  t120 = (v7244 - v7218)
  t121 = (v7218 + v7240)
  t122 = (v7246 - v7240)
  t123 = (v7270 - v7254)
  t124 = (v7280 + v7254)
  t125 = (v7458 * v7043)
  t126 = (v7448 - v7466)
  t127 = (v7478 + v7470)
  t128 = (v7470 - v7488)
  t129 = (v7500 + v7492)
  t130 = (v7522 + v7514)
  t131 = (v7544 + v7536)
  t132 = (v7566 + v7466)
  t133 = (v7574 + v7488)
  t134 = (v7614 + v7606)
  t135 = (v7616 + v6339)
  t136 = (v7780 * v7778)
  t137 = (v7786 >> 0x20)
  t138 = (v7795 >> 0x3c)
  t139 = (v7788 >> (zext<64>(extract<7:0>(v7797)) & 0x3f))
  t140 = (v7804 ^ v7782)
  t141 = (v7811 * v7778)
  t142 = (v7818 ^ v7776)
  t143 = (v7829 * v7822)
  t144 = (v7835 ^ v7831)
  t145 = (v7822 * v7852)
  t146 = (v7858 ^ v7854)
  t147 = (v7877 * v7774)
  t148 = extract<127:64>((zext<?>(v7877) * zext<?>(v7774)))
  t149 = extract<63:0>(bvudiv(concat(v7880, v7879), zext<?>(v7666)))
  t150 = extract<63:0>(bvurem(concat(v7880, v7879), zext<?>(v7666)))
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2247)
  t208 = extract<55:48>(v2247)
  t209 = extract<47:40>(v2247)
  t210 = extract<39:32>(v2247)
  t211 = extract<31:24>(v2247)
  t212 = extract<23:16>(v2247)
  t213 = extract<15:8>(v2247)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2805)
  t236 = extract<55:48>(v2805)
  t237 = extract<47:40>(v2805)
  t238 = extract<39:32>(v2805)
  t239 = extract<31:24>(v2805)
  t240 = extract<23:16>(v2805)
  t241 = extract<15:8>(v2805)
  t242 = extract<63:56>(v2831)
  t243 = extract<55:48>(v2831)
  t244 = extract<47:40>(v2831)
  t245 = extract<39:32>(v2831)
  t246 = extract<31:24>(v2831)
  t247 = extract<23:16>(v2831)
  t248 = extract<15:8>(v2831)
  t249 = extract<63:56>(v2844)
  t250 = extract<55:48>(v2844)
  t251 = extract<47:40>(v2844)
  t252 = extract<39:32>(v2844)
  t253 = extract<31:24>(v2844)
  t254 = extract<23:16>(v2844)
  t255 = extract<15:8>(v2844)
  t256 = extract<63:56>(v2978)
  t257 = extract<55:48>(v2978)
  t258 = extract<47:40>(v2978)
  t259 = extract<39:32>(v2978)
  t260 = extract<31:24>(v2978)
  t261 = extract<23:16>(v2978)
  t262 = extract<15:8>(v2978)
  t263 = extract<63:56>(v2991)
  t264 = extract<55:48>(v2991)
  t265 = extract<47:40>(v2991)
  t266 = extract<39:32>(v2991)
  t267 = extract<31:24>(v2991)
  t268 = extract<23:16>(v2991)
  t269 = extract<15:8>(v2991)
  t270 = extract<63:56>(v3017)
  t271 = extract<55:48>(v3017)
  t272 = extract<47:40>(v3017)
  t273 = extract<39:32>(v3017)
  t274 = extract<31:24>(v3017)
  t275 = extract<23:16>(v3017)
  t276 = extract<15:8>(v3017)
  t277 = extract<63:56>(v3043)
  t278 = extract<55:48>(v3043)
  t279 = extract<47:40>(v3043)
  t280 = extract<39:32>(v3043)
  t281 = extract<31:24>(v3043)
  t282 = extract<23:16>(v3043)
  t283 = extract<15:8>(v3043)
  t284 = (v5273 - v5280)
  t285 = (0x1 & ((v5207 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v5294)
  t287 = (extract<31:0>(v5292) & v5295)
  t288 = extract<63:56>(v5299)
  t289 = extract<55:48>(v5299)
  t290 = extract<47:40>(v5299)
  t291 = extract<39:32>(v5299)
  t292 = extract<31:24>(v5298)
  t293 = extract<23:16>(v5298)
  t294 = extract<15:8>(v5298)
  t295 = extract<63:56>(v6339)
  t296 = extract<55:48>(v6339)
  t297 = extract<47:40>(v6339)
  t298 = extract<39:32>(v6339)
  t299 = extract<31:24>(v6339)
  t300 = extract<23:16>(v6339)
  t301 = extract<15:8>(v6339)
  t302 = extract<63:56>(v6558)
  t303 = extract<55:48>(v6558)
  t304 = extract<47:40>(v6558)
  t305 = extract<39:32>(v6558)
  t306 = extract<31:24>(v6558)
  t307 = extract<23:16>(v6558)
  t308 = extract<15:8>(v6558)
  t309 = (0x9c & v5298)
  t310 = (0x9d & v6642)
  t311 = (v6659 & 0x1)
  t312 = extract<63:56>(v6700)
  t313 = extract<55:48>(v6700)
  t314 = extract<47:40>(v6700)
  t315 = extract<39:32>(v6700)
  t316 = extract<31:24>(v6700)
  t317 = extract<23:16>(v6700)
  t318 = extract<15:8>(v6700)
  t319 = extract<63:56>(v6937)
  t320 = extract<55:48>(v6937)
  t321 = extract<47:40>(v6937)
  t322 = extract<39:32>(v6937)
  t323 = extract<31:24>(v6937)
  t324 = extract<23:16>(v6937)
  t325 = extract<15:8>(v6937)
  t326 = extract<63:56>(v7171)
  t327 = extract<55:48>(v7171)
  t328 = extract<47:40>(v7171)
  t329 = extract<39:32>(v7171)
  t330 = extract<31:24>(v7171)
  t331 = extract<23:16>(v7171)
  t332 = extract<15:8>(v7171)
  t333 = extract<63:56>(v7346)
  t334 = extract<55:48>(v7346)
  t335 = extract<47:40>(v7346)
  t336 = extract<39:32>(v7346)
  t337 = extract<31:24>(v7346)
  t338 = extract<23:16>(v7346)
  t339 = extract<15:8>(v7346)
  t340 = extract<63:56>(v7702)
  t341 = extract<55:48>(v7702)
  t342 = extract<47:40>(v7702)
  t343 = extract<39:32>(v7702)
  t344 = extract<31:24>(v7702)
  t345 = extract<23:16>(v7702)
  t346 = extract<15:8>(v7702)
  t347 = extract<63:56>(v7660)
  t348 = extract<55:48>(v7660)
  t349 = extract<47:40>(v7660)
  t350 = extract<39:32>(v7660)
  t351 = extract<31:24>(v7660)
  t352 = extract<23:16>(v7660)
  t353 = extract<15:8>(v7660)
  t354 = extract<63:56>(v7694)
  t355 = extract<55:48>(v7694)
  t356 = extract<47:40>(v7694)
  t357 = extract<39:32>(v7694)
  t358 = extract<31:24>(v7694)
  t359 = extract<23:16>(v7694)
  t360 = extract<15:8>(v7694)
  t361 = (v7688 & v7837)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181141699: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813c78c1: mov rbp, rsp
    rbp = v2770;

    // 0x1813c78cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813c78d3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813c78df: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813c78e8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813c78f4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813c7903: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1813c790b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1813c791a: sub r8, rdi
    r8 = t1;

    // 0x1813c7954: mov r14, rdx
    r14 = v2921;

    // 0x1813c7978: imul r8, rax
    r8 = v2863;

    // 0x1813c797c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1813c7984: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1813c7990: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813c79ae: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813c79bd: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1813c79c9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1813c79e3: mov rdx, r11
    rdx = v3056;

    // 0x1813c79f0: mov r9, r11
    r9 = v3056;

    // 0x1813c7a05: or rax, r8
    rax = v3071;

    // 0x1813c7a08: mov rbx, rdi
    rbx = v2861;

    // 0x1813c7a0e: imul rbx, r14
    rbx = v3121;

    // 0x1813c7a2c: mov r14, r11
    r14 = v3056;

    // 0x1813c7a47: or rax, r14
    rax = v3165;

    // 0x1813c7a6d: add r15, rax
    r15 = v3268;

    // 0x1813c7a70: imul r15, r13
    r15 = v3276;

    // 0x1813c7aa7: add r8, r9
    r8 = v3344;

    // 0x1813c7adb: imul rdx, r13
    rdx = v3398;

    // 0x1813c7aff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2818;

    // 0x1813c7b1a: add rcx, r11
    rcx = v3465;

    // 0x1813c7b4f: imul rdx, r13
    rdx = v3528;

    // 0x1813c7b87: add rax, r8
    rax = v3585;

    // 0x1813c7b8a: mov r15, rdi
    r15 = v2861;

    // 0x1813c7b8d: sub rsi, rdi
    rsi = t2;

    // 0x1813c7b90: mov r12, qword ptr [rbp - 0x20]
    r12 = v2959;

    // 0x1813c7b94: imul rsi, r12
    rsi = v3607;

    // 0x1813c7bac: mov rcx, r15
    rcx = v3641;

    // 0x1813c7bbf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2921;

    // 0x1813c7bc3: imul rsi, rdi
    rsi = v3661;

    // 0x1813c7be7: imul rcx, r13
    rcx = v3702;

    // 0x1813c7c15: add rsi, rdx
    rsi = v3757;

    // 0x1813c7c35: mov r9, rcx
    r9 = v3779;

    // 0x1813c7c77: mov rax, rcx
    rax = v3818;

    // 0x1813c7c7a: imul rax, r13
    rax = v3875;

    // 0x1813c7c7e: mov rcx, rdx
    rcx = v3856;

    // 0x1813c7c9f: add rax, rcx
    rax = v3916;

    // 0x1813c7cda: imul rsi, rdi
    rsi = v3973;

    // 0x1813c7cfe: imul rcx, r13
    rcx = v4012;

    // 0x1813c7d25: mov r9, rbx
    r9 = v3445;

    // 0x1813c7d2f: add rsi, rdx
    rsi = v4069;

    // 0x1813c7d3f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3030;

    // 0x1813c7d43: mov rax, rbx
    rax = v4098;

    // 0x1813c7d49: mov rdx, rcx
    rdx = v4091;

    // 0x1813c7d67: imul r8, rdi
    r8 = v4125;

    // 0x1813c7daf: imul rcx, r13
    rcx = v4175;

    // 0x1813c7db7: mov rax, r11
    rax = v4202;

    // 0x1813c7dd7: add r8, rcx
    r8 = v4221;

    // 0x1813c7de5: add r8, rax
    r8 = v4283;

    // 0x1813c7df6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3043;

    // 0x1813c7dfa: mov rax, rcx
    rax = v4327;

    // 0x1813c7e04: sub rax, rdx
    rax = t3;

    // 0x1813c7e07: mov rsi, r12
    rsi = v3615;

    // 0x1813c7e0a: imul rax, r12
    rax = v4333;

    // 0x1813c7e0e: mov rax, qword ptr [rax + rdx]
    rax = v3597;

    // 0x1813c7e26: sub rdx, rcx
    rdx = t4;

    // 0x1813c7e29: mov r8, rcx
    r8 = v4327;

    // 0x1813c7e2c: sub rdx, rax
    rdx = t5;

    // 0x1813c7e39: add r12, rdx
    r12 = t6;

    // 0x1813c7e3c: imul r12, rdi
    r12 = v4389;

    // 0x1813c7e40: add r12, rax
    r12 = t7;

    // 0x1813c7e50: sub rax, r12
    rax = t8;

    // 0x1813c7e5d: add rcx, rax
    rcx = t9;

    // 0x1813c7e60: imul rcx, r13
    rcx = v4428;

    // 0x1813c7e71: sub rax, r12
    rax = t10;

    // 0x1813c7e74: sub rax, rcx
    rax = t11;

    // 0x1813c7e81: add rdx, rax
    rdx = t12;

    // 0x1813c7e84: add r12, r8
    r12 = t13;

    // 0x1813c7e87: add r12, rcx
    r12 = t14;

    // 0x1813c7e8e: add r12, rdx
    r12 = v4483;

    // 0x1813c7eae: imul rax, rsi
    rax = v4522;

    // 0x1813c7ebc: mov r13, rbx
    r13 = v4098;

    // 0x1813c7ebf: mov rdi, rbx
    rdi = v4098;

    // 0x1813c7ec2: xor rdi, rdx
    rdi = v4534;

    // 0x1813c7ec9: mov rcx, rdi
    rcx = v4547;

    // 0x1813c7ed0: mov rsi, rdi
    rsi = v4547;

    // 0x1813c7ef5: mov rdi, rbx
    rdi = v4098;

    // 0x1813c7ef8: xor rdi, rdx
    rdi = v4614;

    // 0x1813c7eff: mov rcx, rdi
    rcx = v4625;

    // 0x1813c7f06: mov rax, rdi
    rax = v4625;

    // 0x1813c7f24: mov r8, rbx
    r8 = v4098;

    // 0x1813c7f27: xor r8, rdi
    r8 = v4672;

    // 0x1813c7f2e: mov rcx, r8
    rcx = v4683;

    // 0x1813c7f35: mov r9, r8
    r9 = v4683;

    // 0x1813c7f74: mov rdi, r13
    rdi = v4536;

    // 0x1813c7f77: xor rdi, rax
    rdi = v4759;

    // 0x1813c7f7e: mov rcx, rdi
    rcx = v4770;

    // 0x1813c7f85: mov r9, rdi
    r9 = v4770;

    // 0x1813c7fb8: mov rdi, r13
    rdi = v4536;

    // 0x1813c7fbb: xor rdi, rax
    rdi = v4838;

    // 0x1813c7fc2: mov rcx, rdi
    rcx = v4849;

    // 0x1813c7fc9: mov r9, rdi
    r9 = v4849;

    // 0x1813c8009: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2978;

    // 0x1813c800d: mov r8, rdx
    r8 = v4942;

    // 0x1813c8010: xor r8, rax
    r8 = t15;

    // 0x1813c8013: imul r8, rax
    r8 = t16;

    // 0x1813c8017: mov rcx, r8
    rcx = v4953;

    // 0x1813c801a: shr rcx, 0x3c
    rcx = t17;

    // 0x1813c801e: mov rsi, r8
    rsi = v4953;

    // 0x1813c8021: shr rsi, 0x20
    rsi = t18;

    // 0x1813c8025: shr rsi, cl
    rsi = t19;

    // 0x1813c8032: mov r9, rdx
    r9 = v4942;

    // 0x1813c8035: xor r9, rdi
    r9 = t20;

    // 0x1813c8038: imul r9, rdi
    r9 = t21;

    // 0x1813c803c: mov rcx, r9
    rcx = v4993;

    // 0x1813c803f: shr rcx, 0x3c
    rcx = t22;

    // 0x1813c8043: mov r11, r9
    r11 = v4993;

    // 0x1813c8046: shr r11, 0x20
    r11 = t23;

    // 0x1813c804a: shr r11, cl
    r11 = t24;

    // 0x1813c804d: xor rsi, r8
    rsi = t25;

    // 0x1813c8050: imul rsi, rax
    rsi = t26;

    // 0x1813c8054: xor r11, r9
    r11 = t27;

    // 0x1813c8057: imul r11, rdi
    r11 = t28;

    // 0x1813c805b: xor r11, rsi
    r11 = t29;

    // 0x1813c8068: xor r9, r11
    r9 = t30;

    // 0x1813c8075: mov rdi, rdx
    rdi = v4942;

    // 0x1813c8078: xor rdi, rax
    rdi = t31;

    // 0x1813c807b: imul rdi, rax
    rdi = t32;

    // 0x1813c807f: mov rcx, rdi
    rcx = v5071;

    // 0x1813c8082: shr rcx, 0x3c
    rcx = t33;

    // 0x1813c8086: mov r8, rdi
    r8 = v5071;

    // 0x1813c8089: shr r8, 0x20
    r8 = t34;

    // 0x1813c808d: shr r8, cl
    r8 = t35;

    // 0x1813c8090: xor r8, rdi
    r8 = t36;

    // 0x1813c8093: imul r8, rax
    r8 = t37;

    // 0x1813c8097: xor r8, rsi
    r8 = t38;

    // 0x1813c80a4: xor rax, r8
    rax = t39;

    // 0x1813c80c1: mov r15, r10
    r15 = v2859;

    // 0x1813c80c4: mov r10, qword ptr [rbp - 0x10]
    r10 = v2921;

    // 0x1813c80d9: sub r8, rbx
    r8 = v5188;

    // 0x1813c80dc: imul r8, rcx
    r8 = v5190;

    // 0x1813c80e0: or rax, r9
    rax = t40;

    // 0x1813c80e3: sete al
    rax = t41;

    // 0x1813c80f0: mov r9, rdx
    r9 = v4942;

    // 0x1813c80f3: mov r14, rdx
    r14 = v4942;

    // 0x1813c80f6: xor r9, rdi
    r9 = t42;

    // 0x1813c80f9: imul r9, rdi
    r9 = t43;

    // 0x1813c80fd: mov rcx, r9
    rcx = v5224;

    // 0x1813c8100: shr rcx, 0x3c
    rcx = t44;

    // 0x1813c8104: mov r11, r9
    r11 = v5224;

    // 0x1813c8107: shr r11, 0x20
    r11 = t45;

    // 0x1813c810b: shr r11, cl
    r11 = t46;

    // 0x1813c810e: xor r11, r9
    r11 = t47;

    // 0x1813c8111: imul r11, rdi
    r11 = t48;

    // 0x1813c8115: mov rdi, r10
    rdi = v5168;

    // 0x1813c8118: and dil, al
    rdi = t49;

    // 0x1813c811b: xor r11, rsi
    r11 = t50;

    // 0x1813c8130: sete cl
    rcx = t51;

    // 0x1813c8133: movzx eax, dil
    rax = t52;

    // 0x1813c8137: and ecx, eax
    rcx = t53;

    // 0x1813c8139: mov rdx, rcx
    rdx = v5299;

    // 0x1813c814a: mov rdi, r14
    rdi = v5215;

    // 0x1813c814d: xor rdi, rax
    rdi = t54;

    // 0x1813c8150: imul rdi, rax
    rdi = t55;

    // 0x1813c8154: mov rcx, rdi
    rcx = v5330;

    // 0x1813c8157: shr rcx, 0x3c
    rcx = t56;

    // 0x1813c815b: mov r9, rdi
    r9 = v5330;

    // 0x1813c815e: shr r9, 0x20
    r9 = t57;

    // 0x1813c8162: shr r9, cl
    r9 = t58;

    // 0x1813c8165: xor r9, rdi
    r9 = t59;

    // 0x1813c8168: imul r9, rax
    r9 = t60;

    // 0x1813c816c: xor r9, rsi
    r9 = t61;

    // 0x1813c816f: add r8, rbx
    r8 = v5198;

    // 0x1813c8172: sub r9, r8
    r9 = t62;

    // 0x1813c817f: add r10, r9
    r10 = t63;

    // 0x1813c8182: imul r10, rdx
    r10 = t64;

    // 0x1813c8186: add r10, r8
    r10 = t65;

    // 0x1813c8193: mov rdi, r13
    rdi = v4536;

    // 0x1813c8196: xor rdi, rsi
    rdi = v5415;

    // 0x1813c819d: mov rcx, rdi
    rcx = v5426;

    // 0x1813c81a4: mov rdx, rdi
    rdx = v5426;

    // 0x1813c81b8: mov r9, r13
    r9 = v4536;

    // 0x1813c81bb: xor r9, r8
    r9 = v5455;

    // 0x1813c81c2: mov rcx, r9
    rcx = v5466;

    // 0x1813c81c9: mov rax, r9
    rax = v5466;

    // 0x1813c81d0: shr rax, cl
    rax = v5481;

    // 0x1813c81fb: mov rdi, r13
    rdi = v4536;

    // 0x1813c81fe: xor rdi, rdx
    rdi = v5533;

    // 0x1813c8205: mov rcx, rdi
    rcx = v5544;

    // 0x1813c820c: mov r8, rdi
    r8 = v5544;

    // 0x1813c8234: mov r9, qword ptr [rbp - 0x18]
    r9 = v2902;

    // 0x1813c8245: sub r11, r10
    r11 = t66;

    // 0x1813c824f: imul r11, rdx
    r11 = v5624;

    // 0x1813c8263: mov rdi, r13
    rdi = v4536;

    // 0x1813c8266: xor rdi, rsi
    rdi = v5658;

    // 0x1813c826d: mov rcx, rdi
    rcx = v5669;

    // 0x1813c8274: mov r8, rdi
    r8 = v5669;

    // 0x1813c82a6: mov rbx, rsi
    rbx = v5739;

    // 0x1813c82b7: mov rsi, r13
    rsi = v4536;

    // 0x1813c82ba: xor rsi, rdx
    rsi = v5759;

    // 0x1813c82c1: mov rcx, rsi
    rcx = v5770;

    // 0x1813c82c8: mov rdi, rsi
    rdi = v5770;

    // 0x1813c82e0: mov rax, rdi
    rax = v5810;

    // 0x1813c82e3: sub rax, r10
    rax = t67;

    // 0x1813c82e6: sub rax, r11
    rax = t68;

    // 0x1813c82f3: add r9, rax
    r9 = t69;

    // 0x1813c8300: mov rdx, r13
    rdx = v4536;

    // 0x1813c8303: xor rdx, rax
    rdx = v5856;

    // 0x1813c830a: mov rcx, rdx
    rcx = v5867;

    // 0x1813c8311: mov rsi, rdx
    rsi = v5867;

    // 0x1813c8328: mov r8, r13
    r8 = v4536;

    // 0x1813c832b: xor r8, rdi
    r8 = v5903;

    // 0x1813c8332: mov rcx, r8
    rcx = v5914;

    // 0x1813c8339: mov rdx, r8
    rdx = v5914;

    // 0x1813c835b: mov rdi, r13
    rdi = v4536;

    // 0x1813c835e: xor rdi, rax
    rdi = v5965;

    // 0x1813c8365: mov rcx, rdi
    rcx = v5976;

    // 0x1813c836c: mov r8, rdi
    r8 = v5976;

    // 0x1813c83a1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3319;

    // 0x1813c83ab: lea rdi, [r11 + r9]
    rdi = v5645;

    // 0x1813c83af: add rdi, r10
    rdi = t70;

    // 0x1813c83bc: sub r8, rdi
    r8 = t71;

    // 0x1813c83dd: mov r15, r13
    r15 = v4536;

    // 0x1813c83e0: xor r15, rax
    r15 = v6109;

    // 0x1813c83e7: mov rcx, r15
    rcx = v6120;

    // 0x1813c83ee: mov rdx, r15
    rdx = v6120;

    // 0x1813c842a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4584;

    // 0x1813c8445: mov rbx, r13
    rbx = v4536;

    // 0x1813c8448: xor rbx, r12
    rbx = v6205;

    // 0x1813c844f: mov rcx, rbx
    rcx = v6216;

    // 0x1813c8456: mov r13, rbx
    r13 = v6216;

    // 0x1813c846a: mov rcx, r13
    rcx = v6256;

    // 0x1813c846d: sub rcx, r10
    rcx = t72;

    // 0x1813c8470: sub rcx, r11
    rcx = t73;

    // 0x1813c8473: sub rcx, r9
    rcx = v6273;

    // 0x1813c8476: sub rcx, r8
    rcx = v6281;

    // 0x1813c8483: add rsi, rcx
    rsi = t74;

    // 0x1813c8486: add rdi, qword ptr [rbp - 0x60]
    rdi = t75;

    // 0x1813c848a: add rdi, r8
    rdi = v6307;

    // 0x1813c8497: add r10, rdi
    r10 = t76;

    // 0x1813c849e: mov r12, r15
    r12 = v6198;

    // 0x1813c84a1: add r10, rsi
    r10 = v6325;

    // 0x1813c84a8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2805;

    // 0x1813c84af: sub rdi, rdx
    rdi = v6358;

    // 0x1813c84b2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5129;

    // 0x1813c84b6: mov rsi, r15
    rsi = v6368;

    // 0x1813c84bd: mov r8, qword ptr [rbp - 0x48]
    r8 = v2978;

    // 0x1813c84c1: sub r8, rdx
    r8 = v6376;

    // 0x1813c84c4: sub r8, rsi
    r8 = v6378;

    // 0x1813c84c7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5170;

    // 0x1813c84cb: imul r8, rbx
    r8 = v6386;

    // 0x1813c84cf: add r8, rsi
    r8 = v6396;

    // 0x1813c84d2: add rdx, r8
    rdx = v6400;

    // 0x1813c84d5: sub rdi, r8
    rdi = t77;

    // 0x1813c84d8: mov rsi, rdi
    rsi = v6416;

    // 0x1813c84db: mov r9, qword ptr [rbp - 0x10]
    r9 = v5299;

    // 0x1813c84df: imul rsi, r9
    rsi = t78;

    // 0x1813c84e3: add rdx, rsi
    rdx = t79;

    // 0x1813c84e6: add r8, rsi
    r8 = t80;

    // 0x1813c84e9: sub rdi, rsi
    rdi = t81;

    // 0x1813c84ec: neg r8
    r8 = t82;

    // 0x1813c84ef: mov rsi, r8
    rsi = v6456;

    // 0x1813c84f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v5632;

    // 0x1813c84f6: imul rsi, r11
    rsi = v6464;

    // 0x1813c84fa: add rdx, rsi
    rdx = t83;

    // 0x1813c84fd: sub rdi, rsi
    rdi = t84;

    // 0x1813c8500: sub r8, rsi
    r8 = t85;

    // 0x1813c8503: mov rsi, rdi
    rsi = v6480;

    // 0x1813c8506: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5739;

    // 0x1813c850e: add rdx, rsi
    rdx = v6472;

    // 0x1813c8511: sub r8, rsi
    r8 = v6488;

    // 0x1813c8514: sub rdi, rsi
    rdi = v6480;

    // 0x1813c8517: mov r14, qword ptr [rbp - 0x68]
    r14 = v6076;

    // 0x1813c851f: add rdx, r8
    rdx = v6504;

    // 0x1813c8522: mov rsi, rdi
    rsi = v6520;

    // 0x1813c8525: sub rsi, r8
    rsi = v6542;

    // 0x1813c8528: mov r8, r12
    r8 = v6337;

    // 0x1813c852f: add rsi, rdx
    rsi = v6534;

    // 0x1813c8532: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1813c853f: mov dil, byte ptr [rbp - 2]
    rdi = t86;

    // 0x1813c8543: mov dl, byte ptr [rbp - 1]
    rdx = t87;

    // 0x1813c8546: or dil, dl
    rdi = t88;

    // 0x1813c8549: mov sil, byte ptr [rbp - 4]
    rsi = t89;

    // 0x1813c854d: or sil, dl
    rsi = t90;

    // 0x1813c8550: or dl, byte ptr [rbp - 3]
    rdx = t87;

    // 0x1813c855c: or edx, r9d
    rdx = t53;

    // 0x1813c8563: and esi, edx
    rsi = t91;

    // 0x1813c8565: or esi, ecx
    rsi = t91;

    // 0x1813c856b: and edx, esi
    rdx = t92;

    // 0x1813c856d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2831;

    // 0x1813c8574: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3017;

    // 0x1813c857b: sub rsi, rdi
    rsi = t93;

    // 0x1813c857e: and edx, 1
    rdx = t94;

    // 0x1813c8581: or edx, r8d
    rdx = t94;

    // 0x1813c8584: mov r10, r8
    r10 = v6552;

    // 0x1813c8587: imul rdx, rsi
    rdx = t95;

    // 0x1813c858b: add rdx, rdi
    rdx = t96;

    // 0x1813c8593: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2844;

    // 0x1813c859a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3779;

    // 0x1813c85a1: sub rdi, rdx
    rdi = t97;

    // 0x1813c85b1: add rdi, rdx
    rdi = t98;

    // 0x1813c85b4: mov rsi, r15
    rsi = v6368;

    // 0x1813c85bb: sub rax, rsi
    rax = v6731;

    // 0x1813c85c1: imul rax, rbx
    rax = v6763;

    // 0x1813c85c5: add rax, rsi
    rax = v6771;

    // 0x1813c85c8: sub rdi, rax
    rdi = t99;

    // 0x1813c85cb: mov rdx, rdi
    rdx = v6783;

    // 0x1813c85ce: mov rsi, rdi
    rsi = v6783;

    // 0x1813c85d1: imul rdx, r9
    rdx = t100;

    // 0x1813c85d5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3818;

    // 0x1813c85df: sub rdi, rdx
    rdi = t101;

    // 0x1813c85e2: imul rdi, r11
    rdi = v6809;

    // 0x1813c85e6: mov r8, rdi
    r8 = v6817;

    // 0x1813c85e9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3856;

    // 0x1813c85f3: sub rdi, rdx
    rdi = t102;

    // 0x1813c85f6: add rdx, r8
    rdx = t103;

    // 0x1813c85f9: sub rdi, r8
    rdi = t104;

    // 0x1813c8603: sub rsi, rdx
    rsi = t105;

    // 0x1813c8606: add rax, rdx
    rax = v6841;

    // 0x1813c8609: mov rdx, rsi
    rdx = v6865;

    // 0x1813c8610: sub rdi, rdx
    rdi = v6849;

    // 0x1813c8613: sub rsi, rdx
    rsi = v6865;

    // 0x1813c8616: add rax, rdx
    rax = v6873;

    // 0x1813c861d: sub rsi, rdi
    rsi = v6895;

    // 0x1813c8620: add rax, rdi
    rax = v6903;

    // 0x1813c8627: mov r9, r10
    r9 = v6694;

    // 0x1813c862a: add rax, rsi
    rax = v6923;

    // 0x1813c8635: mov rdx, rbx
    rdx = v6394;

    // 0x1813c8638: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5129;

    // 0x1813c863c: or rdx, rdi
    rdx = v6956;

    // 0x1813c865b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2991;

    // 0x1813c8662: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4347;

    // 0x1813c8669: sub r8, r11
    r8 = t106;

    // 0x1813c8670: mov r10, qword ptr [rbp - 0x100]
    r10 = v3004;

    // 0x1813c867a: sub r10, rdi
    r10 = v6997;

    // 0x1813c867d: imul r10, rbx
    r10 = v7005;

    // 0x1813c8681: add r10, rdi
    r10 = v7013;

    // 0x1813c8687: sub r8, r10
    r8 = t107;

    // 0x1813c868a: mov rdi, r8
    rdi = v7033;

    // 0x1813c868d: mov r12, qword ptr [rbp - 0x10]
    r12 = v5299;

    // 0x1813c8691: imul rdi, r12
    rdi = t108;

    // 0x1813c8695: add r11, rdi
    r11 = t109;

    // 0x1813c8698: add r10, rdi
    r10 = t110;

    // 0x1813c869b: sub r8, rdi
    r8 = t111;

    // 0x1813c869e: neg r10
    r10 = t112;

    // 0x1813c86a1: mov rdi, r10
    rdi = v7073;

    // 0x1813c86a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5632;

    // 0x1813c86a8: imul rdi, rcx
    rdi = v7081;

    // 0x1813c86ac: add r11, rdi
    r11 = t113;

    // 0x1813c86af: sub r8, rdi
    r8 = t114;

    // 0x1813c86b2: sub r10, rdi
    r10 = t115;

    // 0x1813c86b5: mov rdi, r8
    rdi = v7097;

    // 0x1813c86b8: mov r15, qword ptr [rbp - 0x18]
    r15 = v5739;

    // 0x1813c86c0: add r11, rdi
    r11 = v7089;

    // 0x1813c86c3: sub r10, rdi
    r10 = v7105;

    // 0x1813c86c6: sub r8, rdi
    r8 = v7097;

    // 0x1813c86c9: mov rbx, r14
    rbx = v6528;

    // 0x1813c86d0: add r11, r10
    r11 = v7121;

    // 0x1813c86d3: sub r8, r10
    r8 = v7137;

    // 0x1813c86da: add r8, r11
    r8 = v7151;

    // 0x1813c86dd: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1813c86fd: or rdx, r12
    rdx = t116;

    // 0x1813c8700: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4125;

    // 0x1813c8707: imul rdx, r10
    rdx = t117;

    // 0x1813c870b: sub rdi, rdx
    rdi = t118;

    // 0x1813c8718: add r8, rdi
    r8 = t119;

    // 0x1813c871b: imul r8, rcx
    r8 = v7232;

    // 0x1813c871f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4202;

    // 0x1813c8726: sub r11, rdx
    r11 = t120;

    // 0x1813c8729: add rdx, r8
    rdx = t121;

    // 0x1813c872c: sub r11, r8
    r11 = t122;

    // 0x1813c872f: mov rdi, r10
    rdi = v7216;

    // 0x1813c8732: sub rdi, rdx
    rdi = t123;

    // 0x1813c8735: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4256;

    // 0x1813c873c: add r8, rdx
    r8 = t124;

    // 0x1813c873f: mov rdx, rdi
    rdx = v7272;

    // 0x1813c8746: sub r11, rdx
    r11 = v7262;

    // 0x1813c8749: sub rdi, rdx
    rdi = v7272;

    // 0x1813c874c: add r8, rdx
    r8 = v7282;

    // 0x1813c8753: sub rdi, r11
    rdi = v7304;

    // 0x1813c8756: add r8, r11
    r8 = v7312;

    // 0x1813c8759: mov r10, r9
    r10 = v6935;

    // 0x1813c8760: add r8, rdi
    r8 = v7332;

    // 0x1813c8763: mov r9, r14
    r9 = v7179;

    // 0x1813c876d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5810;

    // 0x1813c8785: mov r8, rdi
    r8 = v7387;

    // 0x1813c8799: mov r14, r10
    r14 = v7340;

    // 0x1813c879c: add rdi, rdx
    rdi = v7399;

    // 0x1813c87a6: mov r13, r9
    r13 = v7354;

    // 0x1813c87b3: add rdx, rsi
    rdx = v7434;

    // 0x1813c87b6: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7436;

    // 0x1813c87cb: imul rdi, r12
    rdi = t125;

    // 0x1813c87cf: sub rsi, rdi
    rsi = t126;

    // 0x1813c87dc: add r8, rsi
    r8 = t127;

    // 0x1813c87df: imul r8, rcx
    r8 = v7480;

    // 0x1813c87e3: sub rsi, r8
    rsi = t128;

    // 0x1813c87f0: add r9, rsi
    r9 = t129;

    // 0x1813c87f7: sub rsi, r9
    rsi = v7492;

    // 0x1813c8804: add r10, rsi
    r10 = t130;

    // 0x1813c880b: sub rsi, r10
    rsi = v7514;

    // 0x1813c8818: add r11, rsi
    r11 = t131;

    // 0x1813c881f: add rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x1813c8826: add rax, rdi
    rax = t132;

    // 0x1813c8829: add rax, r8
    rax = t133;

    // 0x1813c882c: add rax, r9
    rax = v7582;

    // 0x1813c882f: add rax, r10
    rax = v7590;

    // 0x1813c8832: add rax, r11
    rax = v7598;

    // 0x1813c883f: add rdx, rax
    rdx = t134;

    // 0x1813c8842: add rdx, qword ptr [rbp - 0x30]
    rdx = t135;

    // 0x1813c8846: mov r12, r13
    r12 = v7432;

    // 0x1813c8850: pop rbp
    rbp = v2057;

    // 0x1803b6b07: mov rsp, r12
    rsp = v7632;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6558;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6700;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6937;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7171;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7346;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7676;

    // 0x18014a178: mov rax, rcx
    rax = v7674;

    // 0x18014a185: mov rsi, rcx
    rsi = v7674;

    // 0x18014a188: imul rsi, r11
    rsi = t136;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7782;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t137;

    // 0x18014a193: mov rcx, rsi
    rcx = v7782;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t138;

    // 0x18014a19a: shr rdx, cl
    rdx = t139;

    // 0x18014a19d: xor rdx, rsi
    rdx = t140;

    // 0x18014a1a0: imul rdx, r11
    rdx = t141;

    // 0x18014a1a4: xor rdx, rax
    rdx = t142;

    // 0x18014a1b1: imul rax, rdx
    rax = t143;

    // 0x18014a1bf: xor rcx, rax
    rcx = t144;

    // 0x18014a1d1: imul rdx, rax
    rdx = t145;

    // 0x18014a1df: xor rsi, rdx
    rsi = t146;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7837;

    // 0x18014a1ea: mov rax, r11
    rax = v7867;

    // 0x18014a1ed: mul r10
    rax = t147;
    rdx = t148;

    // 0x18014a1f0: div r8
    rax = t149;
    rdx = t150;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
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
    *(uint8_t*)0x7fff001fee7f = t158;
    *(uint8_t*)0x7fff001fee7e = t159;
    *(uint8_t*)0x7fff001fee7d = t160;
    *(uint8_t*)0x7fff001fee7c = t161;
    *(uint8_t*)0x7fff001fee7b = t162;
    *(uint8_t*)0x7fff001fee7a = t163;
    *(uint8_t*)0x7fff001fee79 = t164;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001feebf = t172;
    *(uint8_t*)0x7fff001feebe = t173;
    *(uint8_t*)0x7fff001feebd = t174;
    *(uint8_t*)0x7fff001feebc = t175;
    *(uint8_t*)0x7fff001feebb = t176;
    *(uint8_t*)0x7fff001feeba = t177;
    *(uint8_t*)0x7fff001feeb9 = t178;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t179;
    *(uint8_t*)0x7fff001feec6 = t180;
    *(uint8_t*)0x7fff001feec5 = t181;
    *(uint8_t*)0x7fff001feec4 = t182;
    *(uint8_t*)0x7fff001feec3 = t183;
    *(uint8_t*)0x7fff001feec2 = t184;
    *(uint8_t*)0x7fff001feec1 = t185;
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
    *(uint8_t*)0x7fff001feee7 = t186;
    *(uint8_t*)0x7fff001feee6 = t187;
    *(uint8_t*)0x7fff001feee5 = t188;
    *(uint8_t*)0x7fff001feee4 = t189;
    *(uint8_t*)0x7fff001feee3 = t190;
    *(uint8_t*)0x7fff001feee2 = t191;
    *(uint8_t*)0x7fff001feee1 = t192;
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
    *(uint8_t*)0x7fff001feeff = t193;
    *(uint8_t*)0x7fff001feefe = t194;
    *(uint8_t*)0x7fff001feefd = t195;
    *(uint8_t*)0x7fff001feefc = t196;
    *(uint8_t*)0x7fff001feefb = t197;
    *(uint8_t*)0x7fff001feefa = t198;
    *(uint8_t*)0x7fff001feef9 = t199;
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
    *(uint8_t*)0x7fff001fef0f = t200;
    *(uint8_t*)0x7fff001fef0e = t201;
    *(uint8_t*)0x7fff001fef0d = t202;
    *(uint8_t*)0x7fff001fef0c = t203;
    *(uint8_t*)0x7fff001fef0b = t204;
    *(uint8_t*)0x7fff001fef0a = t205;
    *(uint8_t*)0x7fff001fef09 = t206;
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
    *(uint8_t*)0x7fff001fef37 = t207;
    *(uint8_t*)0x7fff001fef36 = t208;
    *(uint8_t*)0x7fff001fef35 = t209;
    *(uint8_t*)0x7fff001fef34 = t210;
    *(uint8_t*)0x7fff001fef33 = t211;
    *(uint8_t*)0x7fff001fef32 = t212;
    *(uint8_t*)0x7fff001fef31 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef7f = t221;
    *(uint8_t*)0x7fff001fef7e = t222;
    *(uint8_t*)0x7fff001fef7d = t223;
    *(uint8_t*)0x7fff001fef7c = t224;
    *(uint8_t*)0x7fff001fef7b = t225;
    *(uint8_t*)0x7fff001fef7a = t226;
    *(uint8_t*)0x7fff001fef79 = t227;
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
    *(uint8_t*)0x7fff001fefbf = t228;
    *(uint8_t*)0x7fff001fefbe = t229;
    *(uint8_t*)0x7fff001fefbd = t230;
    *(uint8_t*)0x7fff001fefbc = t231;
    *(uint8_t*)0x7fff001fefbb = t232;
    *(uint8_t*)0x7fff001fefba = t233;
    *(uint8_t*)0x7fff001fefb9 = t234;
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

    // 0x1803a0ed7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811416aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811416bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813c78c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813c78cf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0xe4;
    *(uint8_t*)0x7fff001fedd5 = 0x8a;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0xf7;
    *(uint8_t*)0x7fff001fedd2 = 0x39;
    *(uint8_t*)0x7fff001fedd1 = 0x6e;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1813c78d8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t235;
    *(uint8_t*)0x7fff001fed5e = t236;
    *(uint8_t*)0x7fff001fed5d = t237;
    *(uint8_t*)0x7fff001fed5c = t238;
    *(uint8_t*)0x7fff001fed5b = t239;
    *(uint8_t*)0x7fff001fed5a = t240;
    *(uint8_t*)0x7fff001fed59 = t241;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1813c78e4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1813c78ed: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t242;
    *(uint8_t*)0x7fff001fed4e = t243;
    *(uint8_t*)0x7fff001fed4d = t244;
    *(uint8_t*)0x7fff001fed4c = t245;
    *(uint8_t*)0x7fff001fed4b = t246;
    *(uint8_t*)0x7fff001fed4a = t247;
    *(uint8_t*)0x7fff001fed49 = t248;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1813c78fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t249;
    *(uint8_t*)0x7fff001fed46 = t250;
    *(uint8_t*)0x7fff001fed45 = t251;
    *(uint8_t*)0x7fff001fed44 = t252;
    *(uint8_t*)0x7fff001fed43 = t253;
    *(uint8_t*)0x7fff001fed42 = t254;
    *(uint8_t*)0x7fff001fed41 = t255;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1813c7927: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49a59292d74f5ed;

    // 0x1813c792a: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1813c793b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49a59292d74f5ee;

    // 0x1813c794e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4ea7febee43df7f0;

    // 0x1813c7957: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x1813c7965: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4ea7febee43df7ef;

    // 0x1813c796b: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1813c7974: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x1813c798c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t256;
    *(uint8_t*)0x7fff001fedee = t257;
    *(uint8_t*)0x7fff001feded = t258;
    *(uint8_t*)0x7fff001fedec = t259;
    *(uint8_t*)0x7fff001fedeb = t260;
    *(uint8_t*)0x7fff001fedea = t261;
    *(uint8_t*)0x7fff001fede9 = t262;
    *(uint64_t*)0x7fff001fede8 = v2978;

    // 0x1813c7998: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t263;
    *(uint8_t*)0x7fff001fed3e = t264;
    *(uint8_t*)0x7fff001fed3d = t265;
    *(uint8_t*)0x7fff001fed3c = t266;
    *(uint8_t*)0x7fff001fed3b = t267;
    *(uint8_t*)0x7fff001fed3a = t268;
    *(uint8_t*)0x7fff001fed39 = t269;
    *(uint64_t*)0x7fff001fed38 = v2991;

    // 0x1813c79a7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3004;

    // 0x1813c79b6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t270;
    *(uint8_t*)0x7fff001fed56 = t271;
    *(uint8_t*)0x7fff001fed55 = t272;
    *(uint8_t*)0x7fff001fed54 = t273;
    *(uint8_t*)0x7fff001fed53 = t274;
    *(uint8_t*)0x7fff001fed52 = t275;
    *(uint8_t*)0x7fff001fed51 = t276;
    *(uint64_t*)0x7fff001fed50 = v3017;

    // 0x1813c79c5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3030;

    // 0x1813c79d1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x1813c79f7: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813c7a1b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1813c7a39: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1813c7a4e: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813c7a7e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe28463a6a4d63b89;

    // 0x1813c7a81: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1813c7a92: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe28463a6a4d63b8a;

    // 0x1813c7a99: cmp r8, rdx
    *(bytes<0>*)<sym> = v3071;

    // 0x1813c7b21: mov qword ptr [r8 + r9], rcx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0xd;
    *(uint64_t*)0x18 = v3477;

    // 0x1813c7b98: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x7 = 0xbf;
    *(uint8_t*)0x6 = 0x1e;
    *(uint8_t*)0x5 = 0xfe;
    *(uint8_t*)0x4 = 0xb;
    *(uint8_t*)0x3 = 0xc2;
    *(uint8_t*)0x2 = 0x4a;
    *(uint8_t*)0x1 = 0xcf;
    *(uint64_t*)0x0 = v3597;

    // 0x1813c7c38: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf9;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0x5c;
    *(uint8_t*)0x7fff001feda4 = 0x7f;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0x45;
    *(uint8_t*)0x7fff001feda1 = 0x8b;
    *(uint64_t*)0x7fff001feda0 = v3779;

    // 0x1813c7c4c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x17;
    *(uint8_t*)0x7fff001fed9e = 0xab;
    *(uint8_t*)0x7fff001fed9d = 0x89;
    *(uint8_t*)0x7fff001fed9c = 0x5d;
    *(uint8_t*)0x7fff001fed9b = 0xe0;
    *(uint8_t*)0x7fff001fed9a = 0xe7;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x1813c7c70: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x3d;
    *(uint8_t*)0x7fff001fed96 = 0xef;
    *(uint8_t*)0x7fff001fed95 = 0x11;
    *(uint8_t*)0x7fff001fed94 = 0xa8;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0x96;
    *(uint8_t*)0x7fff001fed91 = 0x27;
    *(uint64_t*)0x7fff001fed90 = v3856;

    // 0x1813c7c95: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xe8;
    *(uint8_t*)0x7fff001fed8e = 0x54;
    *(uint8_t*)0x7fff001fed8d = 0x76;
    *(uint8_t*)0x7fff001fed8c = 0xa3;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0x79;
    *(uint8_t*)0x7fff001fed89 = 0xbe;
    *(uint64_t*)0x7fff001fed88 = v3897;

    // 0x1813c7cac: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x180320bcf = 0x0;
    *(uint8_t*)0x180320bce = 0x0;
    *(uint8_t*)0x180320bcd = 0x0;
    *(uint8_t*)0x180320bcc = 0x0;
    *(uint8_t*)0x180320bcb = 0xf6;
    *(uint8_t*)0x180320bca = 0x61;
    *(uint8_t*)0x180320bc9 = 0x70;
    *(uint64_t*)0x180320bc8 = v3924;

    // 0x1813c7d4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xf4;
    *(uint8_t*)0x7fff001fed7e = 0x23;
    *(uint8_t*)0x7fff001fed7d = 0x8b;
    *(uint8_t*)0x7fff001fed7c = 0x62;
    *(uint8_t*)0x7fff001fed7b = 0x11;
    *(uint8_t*)0x7fff001fed7a = 0xf1;
    *(uint8_t*)0x7fff001fed79 = 0x9d;
    *(uint64_t*)0x7fff001fed78 = v4091;

    // 0x1813c7d60: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x29;
    *(uint8_t*)0x7fff001fed66 = 0xd2;
    *(uint8_t*)0x7fff001fed65 = 0xa7;
    *(uint8_t*)0x7fff001fed64 = 0x5e;
    *(uint8_t*)0x7fff001fed63 = 0xdc;
    *(uint8_t*)0x7fff001fed62 = 0x7e;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v4125;

    // 0x1813c7da8: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x4f;
    *(uint8_t*)0x7fff001fed6e = 0x77;
    *(uint8_t*)0x7fff001fed6d = 0x2f;
    *(uint8_t*)0x7fff001fed6c = 0xad;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xe5;
    *(uint8_t*)0x7fff001fed69 = 0x86;
    *(uint64_t*)0x7fff001fed68 = v4202;

    // 0x1813c7db3: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2902;

    // 0x1813c7dcd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xd6;
    *(uint8_t*)0x7fff001fed76 = 0x2d;
    *(uint8_t*)0x7fff001fed75 = 0x58;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0x23;
    *(uint8_t*)0x7fff001fed72 = 0x81;
    *(uint8_t*)0x7fff001fed71 = 0x8c;
    *(uint64_t*)0x7fff001fed70 = v4256;

    // 0x1813c7dda: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3319;

    // 0x1813c7df2: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x180320bd7 = 0x0;
    *(uint8_t*)0x180320bd6 = 0x0;
    *(uint8_t*)0x180320bd5 = 0x0;
    *(uint8_t*)0x180320bd4 = 0x0;
    *(uint8_t*)0x180320bd3 = 0x2d;
    *(uint8_t*)0x180320bd2 = 0xc4;
    *(uint8_t*)0x180320bd1 = 0x7c;
    *(uint64_t*)0x180320bd0 = v4306;

    // 0x1813c7e12: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xbf;
    *(uint8_t*)0x7fff001fed86 = 0x1e;
    *(uint8_t*)0x7fff001fed85 = 0xfe;
    *(uint8_t*)0x7fff001fed84 = 0xb;
    *(uint8_t*)0x7fff001fed83 = 0xc2;
    *(uint8_t*)0x7fff001fed82 = 0x4a;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v4347;

    // 0x1813c7ee0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4584;

    // 0x1813c7f63: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97bcb08dd2f5008b;

    // 0x1813c7fa5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5600d141cb27f44c;

    // 0x1813c7fd9: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1813c7ff3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x82687dabc7769731;

    // 0x1813c7ffc: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1813c80ad: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5129;

    // 0x1813c80bb: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9c;

    // 0x1813c80cb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5170;

    // 0x1813c8128: cmp r11, rax
    *(bytes<0>*)<sym> = t284;

    // 0x1813c8133: movzx eax, dil
    *(bytes<0>*)<sym> = t285;
    *(bytes<0>*)<sym> = t286;

    // 0x1813c8137: and ecx, eax
    *(bytes<0>*)<sym> = t287;

    // 0x1813c813c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
    *(uint64_t*)0x7fff001fee20 = v5299;

    // 0x1813c8230: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xa4;
    *(uint8_t*)0x7fff001fedb6 = 0x12;
    *(uint8_t*)0x7fff001fedb5 = 0x7b;
    *(uint8_t*)0x7fff001fedb4 = 0xd8;
    *(uint8_t*)0x7fff001fedb3 = 0x2b;
    *(uint8_t*)0x7fff001fedb2 = 0x7a;
    *(uint8_t*)0x7fff001fedb1 = 0xe4;
    *(uint64_t*)0x7fff001fedb0 = v5166;

    // 0x1813c824b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5632;

    // 0x1813c8295: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2107f72d66dca009;

    // 0x1813c82a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5739;

    // 0x1813c82dc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x38;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0xb4;
    *(uint8_t*)0x7fff001fedc3 = 0x1a;
    *(uint8_t*)0x7fff001fedc2 = 0xde;
    *(uint8_t*)0x7fff001fedc1 = 0x26;
    *(uint64_t*)0x7fff001fedc0 = v5810;

    // 0x1813c83c2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6076;

    // 0x1813c840f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x896552d0c3bf9ddb;

    // 0x1813c84a4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t295;
    *(uint8_t*)0x7fff001fee06 = t296;
    *(uint8_t*)0x7fff001fee05 = t297;
    *(uint8_t*)0x7fff001fee04 = t298;
    *(uint8_t*)0x7fff001fee03 = t299;
    *(uint8_t*)0x7fff001fee02 = t300;
    *(uint8_t*)0x7fff001fee01 = t301;
    *(uint64_t*)0x7fff001fee00 = v6339;

    // 0x1813c8536: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t295;
    *(uint8_t*)0x7fff001fee46 = t296;
    *(uint8_t*)0x7fff001fee45 = t297;
    *(uint8_t*)0x7fff001fee44 = t298;
    *(uint8_t*)0x7fff001fee43 = t299;
    *(uint8_t*)0x7fff001fee42 = t300;
    *(uint8_t*)0x7fff001fee41 = t301;
    *(uint64_t*)0x7fff001fee40 = v6339;

    // 0x1813c853a: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
    *(uint64_t*)0x7fff001fee78 = v6558;

    // 0x1813c8563: and esi, edx
    *(bytes<0>*)<sym> = t309;

    // 0x1813c856b: and edx, esi
    *(bytes<0>*)<sym> = t310;

    // 0x1813c857e: and edx, 1
    *(bytes<0>*)<sym> = t311;

    // 0x1813c858e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t312;
    *(uint8_t*)0x7fff001feebe = t313;
    *(uint8_t*)0x7fff001feebd = t314;
    *(uint8_t*)0x7fff001feebc = t315;
    *(uint8_t*)0x7fff001feebb = t316;
    *(uint8_t*)0x7fff001feeba = t317;
    *(uint8_t*)0x7fff001feeb9 = t318;
    *(uint64_t*)0x7fff001feeb8 = v6700;

    // 0x1813c862d: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t319;
    *(uint8_t*)0x7fff001feec6 = t320;
    *(uint8_t*)0x7fff001feec5 = t321;
    *(uint8_t*)0x7fff001feec4 = t322;
    *(uint8_t*)0x7fff001feec3 = t323;
    *(uint8_t*)0x7fff001feec2 = t324;
    *(uint8_t*)0x7fff001feec1 = t325;
    *(uint64_t*)0x7fff001feec0 = v6937;

    // 0x1813c86e1: mov qword ptr [r14 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t326;
    *(uint8_t*)0x7fff001fef0e = t327;
    *(uint8_t*)0x7fff001fef0d = t328;
    *(uint8_t*)0x7fff001fef0c = t329;
    *(uint8_t*)0x7fff001fef0b = t330;
    *(uint8_t*)0x7fff001fef0a = t331;
    *(uint8_t*)0x7fff001fef09 = t332;
    *(uint64_t*)0x7fff001fef08 = v7171;

    // 0x1813c8766: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
    *(uint64_t*)0x7fff001fefb0 = v7346;

    // 0x1813c879f: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x2b;
    *(uint8_t*)0x7fff001fefde = 0xb;
    *(uint8_t*)0x7fff001fefdd = 0xcd;
    *(uint8_t*)0x7fff001fefdc = 0xee;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x63;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v7413;

    // 0x1803b6b0a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6b0f;

    // 0x1803b6b17: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x1803b6b1c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t340;
    *(uint8_t*)0x7fff001feff6 = t341;
    *(uint8_t*)0x7fff001feff5 = t342;
    *(uint8_t*)0x7fff001feff4 = t343;
    *(uint8_t*)0x7fff001feff3 = t344;
    *(uint8_t*)0x7fff001feff2 = t345;
    *(uint8_t*)0x7fff001feff1 = t346;
    *(uint64_t*)0x7fff001feff0 = v7702;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t347;
    *(uint8_t*)0x7fff001fefee = t348;
    *(uint8_t*)0x7fff001fefed = t349;
    *(uint8_t*)0x7fff001fefec = t350;
    *(uint8_t*)0x7fff001fefeb = t351;
    *(uint8_t*)0x7fff001fefea = t352;
    *(uint8_t*)0x7fff001fefe9 = t353;
    *(uint64_t*)0x7fff001fefe8 = v7660;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t354;
    *(uint8_t*)0x7fff001fefe6 = t355;
    *(uint8_t*)0x7fff001fefe5 = t356;
    *(uint8_t*)0x7fff001fefe4 = t357;
    *(uint8_t*)0x7fff001fefe3 = t358;
    *(uint8_t*)0x7fff001fefe2 = t359;
    *(uint8_t*)0x7fff001fefe1 = t360;
    *(uint64_t*)0x7fff001fefe0 = v7694;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7688;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t361;
```
