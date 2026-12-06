# Devirtualized pseudocode — chain driver_14043ddbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ddbd` |
| seed | `0x1f1df7668bc235d0` |
| insns_emulated | `4000` |
| expected_insns | `790` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1898` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 748 |
| raw mem_writes | 7373 |
| stmts after lifting | 8121 |
| constant-only writes before fold | 7392 |
| constant-only writes after fold  | 7392 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6807 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x189a
```

## CSE common sub-expressions

```
    t1 = (v2884 - v2906)
    t2 = (v2908 + v2899)
    t3 = (v2924 + v2916)
    t4 = (v3351 ^ v3349)
    t5 = (v3353 * v3349)
    t6 = (v3364 >> 0x3c)
    t7 = (v3373 >> 0x20)
    t8 = (v3375 >> (zext<64>(extract<7:0>(v3366)) & 0x3f))
    t9 = (v3382 ^ v3360)
   t10 = (v3396 * v3349)
   t11 = (v3409 ^ v3407)
   t12 = (v3411 * v3407)
   t13 = (v3422 >> 0x3c)
   t14 = (v3431 >> 0x20)
   t15 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
   t16 = (v3440 ^ v3418)
   t17 = (v3447 * v3407)
   t18 = (v3454 ^ v3403)
   t19 = (v3467 ^ v3465)
   t20 = (v3480 * v3465)
   t21 = (v3491 >> 0x3c)
   t22 = (v3500 >> 0x20)
   t23 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t24 = (v3516 ^ v3458)
   t25 = (v3509 ^ v3487)
   t26 = (v3525 * v3465)
   t27 = (v3532 ^ v3403)
   t28 = (v3554 ^ v3536)
   t29 = (v3556 | v3518)
   t30 = concat(extract<63:8>(v3563), ((v3568 == 1) ? 0x1 : 0x0))
   t31 = (v3574 ^ v3572)
   t32 = (v3576 * v3572)
   t33 = (v3587 >> 0x3c)
   t34 = (v3596 >> 0x20)
   t35 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t36 = (v3605 ^ v3583)
   t37 = (v3612 * v3572)
   t38 = concat(extract<63:8>(v3563), 0x0)
   t39 = (v3619 ^ v3403)
   t40 = concat(0x0, ((v3645 == 1) ? 0x1 : 0x0))
   t41 = (v3675 ^ v3673)
   t42 = (v3679 * v3673)
   t43 = (v3690 >> 0x3c)
   t44 = (v3701 >> 0x20)
   t45 = (v3703 >> (zext<64>(extract<7:0>(v3692)) & 0x3f))
   t46 = (v3671 ^ v3717)
   t47 = (v3719 * v3717)
   t48 = (v3730 >> 0x3c)
   t49 = (v3739 >> 0x20)
   t50 = (v3741 >> (zext<64>(extract<7:0>(v3732)) & 0x3f))
   t51 = (v3710 ^ v3686)
   t52 = (v3755 * v3673)
   t53 = (v3748 ^ v3726)
   t54 = (v3766 * v3717)
   t55 = (v3773 ^ v3762)
   t56 = (v3784 ^ v3777)
   t57 = (v3806 ^ v3793)
   t58 = (v3808 * v3793)
   t59 = (v3819 >> 0x3c)
   t60 = (v3828 >> 0x20)
   t61 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t62 = (v3837 ^ v3815)
   t63 = (v3844 * v3793)
   t64 = (v3851 ^ v3762)
   t65 = (v3862 ^ v3855)
   t66 = (v3864 | v3786)
   t67 = concat(extract<63:8>(v3786), ((v3887 == 1) ? 0x1 : 0x0))
   t68 = (v3893 ^ v3891)
   t69 = (v3895 * v3891)
   t70 = (v3906 >> 0x3c)
   t71 = (v3915 >> 0x20)
   t72 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
   t73 = (v3924 ^ v3902)
   t74 = (v3931 * v3891)
   t75 = concat(extract<63:8>(v3786), 0x0)
   t76 = (v3938 ^ v3762)
   t77 = concat(0x0, ((v3964 == 1) ? 0x1 : 0x0))
   t78 = (v4328 - v4224)
   t79 = (v4321 + v4330)
   t80 = (v4346 + v4338)
   t81 = (v4370 - v4362)
   t82 = (v4386 + v4330)
   t83 = (v4417 + v4409)
   t84 = (v5038 ^ v5036)
   t85 = (v5040 * v5036)
   t86 = (v5051 >> 0x3c)
   t87 = (v5060 >> 0x20)
   t88 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
   t89 = (v5069 ^ v5047)
   t90 = (v5076 * v5036)
   t91 = (v5083 ^ v3403)
   t92 = (v5148 + v5140)
   t93 = (v5166 ^ v5164)
   t94 = (v5168 * v5164)
   t95 = (v5179 >> 0x3c)
   t96 = (v5188 >> 0x20)
   t97 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t98 = (v5197 ^ v5175)
   t99 = (v5212 * v5164)
  t100 = (v5219 ^ v3762)
  t101 = (v5262 + v5254)
  t102 = (v5457 + v2884)
  t103 = (v4194 - v4209)
  t104 = (v5522 + v5472)
  t105 = (v5543 - v4209)
  t106 = (v5646 - v5648)
  t107 = (v5665 + v5648)
  t108 = -(v5736)
  t109 = (v5793 - v5785)
  t110 = (v5803 + v5795)
  t111 = (v5815 + v5823)
  t112 = (v5872 * v5846)
  t113 = -(v5878)
  t114 = (v6087 + v6070)
  t115 = (v6173 - v5464)
  t116 = (v6183 + v6175)
  t117 = (v6195 + v5524)
  t118 = (v6218 - v6070)
  t119 = (v6228 + v6070)
  t120 = (v5223 + v6293)
  t121 = (v6451 - v6443)
  t122 = (v6461 + v6443)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2058)
  t145 = extract<55:48>(v2058)
  t146 = extract<47:40>(v2058)
  t147 = extract<39:32>(v2058)
  t148 = extract<31:24>(v2058)
  t149 = extract<23:16>(v2058)
  t150 = extract<15:8>(v2058)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2051)
  t159 = extract<55:48>(v2051)
  t160 = extract<47:40>(v2051)
  t161 = extract<39:32>(v2051)
  t162 = extract<31:24>(v2051)
  t163 = extract<23:16>(v2051)
  t164 = extract<15:8>(v2051)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2057)
  t180 = extract<55:48>(v2057)
  t181 = extract<47:40>(v2057)
  t182 = extract<39:32>(v2057)
  t183 = extract<31:24>(v2057)
  t184 = extract<23:16>(v2057)
  t185 = extract<15:8>(v2057)
  t186 = extract<63:56>(v2403)
  t187 = extract<55:48>(v2403)
  t188 = extract<47:40>(v2403)
  t189 = extract<39:32>(v2403)
  t190 = extract<31:24>(v2403)
  t191 = extract<23:16>(v2403)
  t192 = extract<15:8>(v2403)
  t193 = extract<63:56>(v2059)
  t194 = extract<55:48>(v2059)
  t195 = extract<47:40>(v2059)
  t196 = extract<39:32>(v2059)
  t197 = extract<31:24>(v2059)
  t198 = extract<23:16>(v2059)
  t199 = extract<15:8>(v2059)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v2884)
  t208 = extract<55:48>(v2884)
  t209 = extract<47:40>(v2884)
  t210 = extract<39:32>(v2884)
  t211 = extract<31:24>(v2884)
  t212 = extract<23:16>(v2884)
  t213 = extract<15:8>(v2884)
  t214 = extract<63:56>(v3347)
  t215 = extract<55:48>(v3347)
  t216 = extract<47:40>(v3347)
  t217 = extract<39:32>(v3347)
  t218 = extract<31:24>(v3347)
  t219 = extract<23:16>(v3347)
  t220 = extract<15:8>(v3347)
  t221 = extract<63:56>(v3403)
  t222 = extract<55:48>(v3403)
  t223 = extract<47:40>(v3403)
  t224 = extract<39:32>(v3403)
  t225 = extract<31:24>(v3403)
  t226 = extract<23:16>(v3403)
  t227 = extract<15:8>(v3403)
  t228 = (v3630 - v3637)
  t229 = extract<63:56>(v3677)
  t230 = extract<55:48>(v3677)
  t231 = extract<47:40>(v3677)
  t232 = extract<39:32>(v3677)
  t233 = extract<31:24>(v3677)
  t234 = extract<23:16>(v3677)
  t235 = extract<15:8>(v3677)
  t236 = (v3949 - v3956)
  t237 = extract<63:56>(v4166)
  t238 = extract<55:48>(v4166)
  t239 = extract<47:40>(v4166)
  t240 = extract<39:32>(v4166)
  t241 = extract<31:24>(v4166)
  t242 = extract<23:16>(v4166)
  t243 = extract<15:8>(v4166)
  t244 = extract<63:56>(v4196)
  t245 = extract<55:48>(v4196)
  t246 = extract<47:40>(v4196)
  t247 = extract<39:32>(v4196)
  t248 = extract<31:24>(v4196)
  t249 = extract<23:16>(v4196)
  t250 = extract<15:8>(v4196)
  t251 = extract<63:56>(v4211)
  t252 = extract<55:48>(v4211)
  t253 = extract<47:40>(v4211)
  t254 = extract<39:32>(v4211)
  t255 = extract<31:24>(v4211)
  t256 = extract<23:16>(v4211)
  t257 = extract<15:8>(v4211)
  t258 = extract<63:56>(v4224)
  t259 = extract<55:48>(v4224)
  t260 = extract<47:40>(v4224)
  t261 = extract<39:32>(v4224)
  t262 = extract<31:24>(v4224)
  t263 = extract<23:16>(v4224)
  t264 = extract<15:8>(v4224)
  t265 = extract<63:56>(v4252)
  t266 = extract<55:48>(v4252)
  t267 = extract<47:40>(v4252)
  t268 = extract<39:32>(v4252)
  t269 = extract<31:24>(v4252)
  t270 = extract<23:16>(v4252)
  t271 = extract<15:8>(v4252)
  t272 = extract<63:56>(v4265)
  t273 = extract<55:48>(v4265)
  t274 = extract<47:40>(v4265)
  t275 = extract<39:32>(v4265)
  t276 = extract<31:24>(v4265)
  t277 = extract<23:16>(v4265)
  t278 = extract<15:8>(v4265)
  t279 = extract<63:56>(v5464)
  t280 = extract<55:48>(v5464)
  t281 = extract<47:40>(v5464)
  t282 = extract<39:32>(v5464)
  t283 = extract<31:24>(v5464)
  t284 = extract<23:16>(v5464)
  t285 = extract<15:8>(v5464)
  t286 = extract<63:56>(v5524)
  t287 = extract<55:48>(v5524)
  t288 = extract<47:40>(v5524)
  t289 = extract<39:32>(v5524)
  t290 = extract<31:24>(v5524)
  t291 = extract<23:16>(v5524)
  t292 = extract<15:8>(v5524)
  t293 = extract<63:56>(v5682)
  t294 = extract<55:48>(v5682)
  t295 = extract<47:40>(v5682)
  t296 = extract<39:32>(v5682)
  t297 = extract<31:24>(v5682)
  t298 = extract<23:16>(v5682)
  t299 = extract<15:8>(v5682)
  t300 = extract<63:56>(v5757)
  t301 = extract<55:48>(v5757)
  t302 = extract<47:40>(v5757)
  t303 = extract<39:32>(v5757)
  t304 = extract<31:24>(v5757)
  t305 = extract<23:16>(v5757)
  t306 = extract<15:8>(v5757)
  t307 = extract<63:56>(v5827)
  t308 = extract<55:48>(v5827)
  t309 = extract<47:40>(v5827)
  t310 = extract<39:32>(v5827)
  t311 = extract<31:24>(v5827)
  t312 = extract<23:16>(v5827)
  t313 = extract<15:8>(v5827)
  t314 = extract<63:56>(v6139)
  t315 = extract<55:48>(v6139)
  t316 = extract<47:40>(v6139)
  t317 = extract<39:32>(v6139)
  t318 = extract<31:24>(v6139)
  t319 = extract<23:16>(v6139)
  t320 = extract<15:8>(v6139)
  t321 = extract<63:56>(v6158)
  t322 = extract<55:48>(v6158)
  t323 = extract<47:40>(v6158)
  t324 = extract<39:32>(v6158)
  t325 = extract<31:24>(v6158)
  t326 = extract<23:16>(v6158)
  t327 = extract<15:8>(v6158)
  t328 = extract<63:56>(v6199)
  t329 = extract<55:48>(v6199)
  t330 = extract<47:40>(v6199)
  t331 = extract<39:32>(v6199)
  t332 = extract<31:24>(v6199)
  t333 = extract<23:16>(v6199)
  t334 = extract<15:8>(v6199)
  t335 = extract<63:56>(v6232)
  t336 = extract<55:48>(v6232)
  t337 = extract<47:40>(v6232)
  t338 = extract<39:32>(v6232)
  t339 = extract<31:24>(v6232)
  t340 = extract<23:16>(v6232)
  t341 = extract<15:8>(v6232)
  t342 = extract<63:56>(v6475)
  t343 = extract<55:48>(v6475)
  t344 = extract<47:40>(v6475)
  t345 = extract<39:32>(v6475)
  t346 = extract<31:24>(v6475)
  t347 = extract<23:16>(v6475)
  t348 = extract<15:8>(v6475)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419732c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140894f08: mov rbp, rsp
    rbp = v2796;

    // 0x140894f12: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140894f1a: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x140894f4a: mov rdi, rcx
    rdi = v2869;

    // 0x140894f51: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140894f71: sub rcx, r15
    rcx = t1;

    // 0x140894f74: add rcx, rax
    rcx = t2;

    // 0x140894f81: add rax, rcx
    rax = t3;

    // 0x140894fb4: mov rbx, rax
    rbx = v2996;

    // 0x140894fdb: mov rax, rsi
    rax = v2818;

    // 0x140894fde: xor rsi, rdx
    rsi = v3041;

    // 0x140894fe5: mov rcx, rsi
    rcx = v3052;

    // 0x140894fec: mov rdi, rsi
    rdi = v3052;

    // 0x140894ffd: mov r8, rdi
    r8 = v3088;

    // 0x14089500a: mov rsi, rax
    rsi = v3043;

    // 0x14089500d: mov r9, rax
    r9 = v3043;

    // 0x140895010: xor rsi, rdx
    rsi = v3094;

    // 0x140895017: mov rcx, rsi
    rcx = v3107;

    // 0x14089501e: mov rdi, rsi
    rdi = v3107;

    // 0x14089502f: mov rax, r8
    rax = v3092;

    // 0x14089504c: mov rdi, r9
    rdi = v3098;

    // 0x140895053: xor rdi, rdx
    rdi = v3165;

    // 0x14089505a: mov rcx, rdi
    rcx = v3187;

    // 0x140895061: mov r8, rdi
    r8 = v3187;

    // 0x140895088: or rcx, rsi
    rcx = v3158;

    // 0x140895098: mov rdi, r9
    rdi = v3098;

    // 0x14089509b: xor rdi, rsi
    rdi = v3270;

    // 0x1408950a2: mov rcx, rdi
    rcx = v3281;

    // 0x1408950a9: mov r8, rdi
    r8 = v3281;

    // 0x1408950d1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1408950e3: mov rdi, rax
    rdi = v3347;

    // 0x1408950e6: xor rdi, rsi
    rdi = t4;

    // 0x1408950e9: imul rdi, rsi
    rdi = t5;

    // 0x1408950ed: mov rcx, rdi
    rcx = v3360;

    // 0x1408950f0: shr rcx, 0x3c
    rcx = t6;

    // 0x1408950f4: mov r8, rdi
    r8 = v3360;

    // 0x1408950f7: shr r8, 0x20
    r8 = t7;

    // 0x1408950fb: shr r8, cl
    r8 = t8;

    // 0x140895101: xor r8, rdi
    r8 = t9;

    // 0x140895104: imul r8, rsi
    r8 = t10;

    // 0x140895112: mov rdi, rax
    rdi = v3347;

    // 0x140895115: xor rdi, rsi
    rdi = t11;

    // 0x140895118: imul rdi, rsi
    rdi = t12;

    // 0x14089511c: mov rcx, rdi
    rcx = v3418;

    // 0x14089511f: shr rcx, 0x3c
    rcx = t13;

    // 0x140895123: mov rdx, rdi
    rdx = v3418;

    // 0x140895126: shr rdx, 0x20
    rdx = t14;

    // 0x14089512a: shr rdx, cl
    rdx = t15;

    // 0x14089512d: xor rdx, rdi
    rdx = t16;

    // 0x140895130: imul rdx, rsi
    rdx = t17;

    // 0x140895134: xor rdx, r8
    rdx = t18;

    // 0x140895141: mov rdi, rax
    rdi = v3347;

    // 0x14089514b: xor rdi, rsi
    rdi = t19;

    // 0x14089514e: imul rdi, rsi
    rdi = t20;

    // 0x140895152: mov rcx, rdi
    rcx = v3487;

    // 0x140895155: shr rcx, 0x3c
    rcx = t21;

    // 0x140895159: mov r10, rdi
    r10 = v3487;

    // 0x14089515c: shr r10, 0x20
    r10 = t22;

    // 0x140895160: shr r10, cl
    r10 = t23;

    // 0x14089516d: xor rcx, rdx
    rcx = t24;

    // 0x140895170: xor r10, rdi
    r10 = t25;

    // 0x140895173: imul r10, rsi
    r10 = t26;

    // 0x140895177: xor r10, r8
    r10 = t27;

    // 0x14089518b: xor rdx, r10
    rdx = t28;

    // 0x14089518e: or rdx, rcx
    rdx = t29;

    // 0x140895191: sete dl
    rdx = t30;

    // 0x14089519e: mov rdi, rax
    rdi = v3347;

    // 0x1408951a1: xor rdi, rsi
    rdi = t31;

    // 0x1408951a4: imul rdi, rsi
    rdi = t32;

    // 0x1408951a8: mov rcx, rdi
    rcx = v3583;

    // 0x1408951ab: shr rcx, 0x3c
    rcx = t33;

    // 0x1408951af: mov r10, rdi
    r10 = v3583;

    // 0x1408951b2: shr r10, 0x20
    r10 = t34;

    // 0x1408951b6: shr r10, cl
    r10 = t35;

    // 0x1408951b9: xor r10, rdi
    r10 = t36;

    // 0x1408951bc: imul r10, rsi
    r10 = t37;

    // 0x1408951c0: and dl, bl
    rdx = t38;

    // 0x1408951c2: xor r10, r8
    r10 = t39;

    // 0x1408951d7: sete bl
    rbx = t40;

    // 0x1408951e3: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1408951f5: mov rdi, rax
    rdi = v3671;

    // 0x1408951f8: mov rsi, rax
    rsi = v3671;

    // 0x1408951fb: xor rdi, rdx
    rdi = t41;

    // 0x1408951fe: imul rdi, rdx
    rdi = t42;

    // 0x140895202: mov rcx, rdi
    rcx = v3686;

    // 0x140895205: shr rcx, 0x3c
    rcx = t43;

    // 0x140895209: mov r13, r12
    r13 = v2673;

    // 0x14089520c: mov r12, rdi
    r12 = v3686;

    // 0x14089520f: shr r12, 0x20
    r12 = t44;

    // 0x140895213: shr r12, cl
    r12 = t45;

    // 0x140895220: xor rax, r10
    rax = t46;

    // 0x140895223: imul rax, r10
    rax = t47;

    // 0x140895227: mov rcx, rax
    rcx = v3726;

    // 0x14089522a: shr rcx, 0x3c
    rcx = t48;

    // 0x14089522e: mov r14, rax
    r14 = v3726;

    // 0x140895231: shr r14, 0x20
    r14 = t49;

    // 0x140895235: shr r14, cl
    r14 = t50;

    // 0x140895238: xor r12, rdi
    r12 = t51;

    // 0x14089523b: imul r12, rdx
    r12 = t52;

    // 0x14089523f: xor r14, rax
    r14 = t53;

    // 0x140895242: imul r14, r10
    r14 = t54;

    // 0x140895246: xor r14, r12
    r14 = t55;

    // 0x140895253: xor rax, r14
    rax = t56;

    // 0x140895267: mov rdi, rsi
    rdi = v3677;

    // 0x14089526a: xor rdi, rdx
    rdi = t57;

    // 0x14089526d: imul rdi, rdx
    rdi = t58;

    // 0x140895271: mov rcx, rdi
    rcx = v3815;

    // 0x140895274: shr rcx, 0x3c
    rcx = t59;

    // 0x140895278: mov r10, rdi
    r10 = v3815;

    // 0x14089527b: shr r10, 0x20
    r10 = t60;

    // 0x14089527f: shr r10, cl
    r10 = t61;

    // 0x140895282: xor r10, rdi
    r10 = t62;

    // 0x140895285: imul r10, rdx
    r10 = t63;

    // 0x140895289: xor r10, r12
    r10 = t64;

    // 0x140895296: xor rcx, r10
    rcx = t65;

    // 0x140895299: mov r8, qword ptr [rbp - 0x10]
    r8 = v3028;

    // 0x1408952a3: or rcx, rax
    rcx = t66;

    // 0x1408952a6: sete al
    rax = t67;

    // 0x1408952b3: mov r10, rsi
    r10 = v3677;

    // 0x1408952b6: xor r10, rdi
    r10 = t68;

    // 0x1408952b9: imul r10, rdi
    r10 = t69;

    // 0x1408952bd: mov rcx, r10
    rcx = v3902;

    // 0x1408952c0: shr rcx, 0x3c
    rcx = t70;

    // 0x1408952c4: mov r14, r10
    r14 = v3902;

    // 0x1408952c7: shr r14, 0x20
    r14 = t71;

    // 0x1408952cb: shr r14, cl
    r14 = t72;

    // 0x1408952ce: xor r14, r10
    r14 = t73;

    // 0x1408952d1: imul r14, rdi
    r14 = t74;

    // 0x1408952d5: and al, r8b
    rax = t75;

    // 0x1408952d8: xor r14, r12
    r14 = t76;

    // 0x1408952ed: sete cl
    rcx = t77;

    // 0x1408952f5: mov rsi, rcx
    rsi = v3972;

    // 0x1408952ff: mov r8, r11
    r8 = v2820;

    // 0x140895307: mov rdi, qword ptr [rbp - 8]
    rdi = v2869;

    // 0x14089531e: or rsi, rdx
    rsi = v4027;

    // 0x140895332: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2966;

    // 0x140895336: or rdx, rax
    rdx = v4078;

    // 0x140895340: or rdx, rax
    rdx = v4080;

    // 0x140895343: or rdx, rdi
    rdx = v4100;

    // 0x140895346: or rdx, rsi
    rdx = v4107;

    // 0x140895349: or rdx, rbx
    rdx = v4114;

    // 0x14089535a: imul rax, rdx
    rax = v4139;

    // 0x140895372: imul rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x140895381: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140895389: mov rbx, qword ptr [r13 + 8]
    rbx = v2048;

    // 0x14089538d: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x14089539c: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x1408953a7: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x1408953b5: mov rdi, qword ptr [r13 + 0xa8]
    rdi = v2315;

    // 0x1408953bc: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1408953c7: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1408953d5: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1408953e3: mov rax, qword ptr [r13 + 0x198]
    rax = v2729;

    // 0x1408953f1: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x1408953ff: mov rax, qword ptr [rbp - 0x18]
    rax = v3098;

    // 0x140895403: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2934;

    // 0x140895418: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2884;

    // 0x14089541c: sub rdx, rcx
    rdx = t78;

    // 0x14089541f: add rax, rdx
    rax = t79;

    // 0x14089542c: add r14, rax
    r14 = t80;

    // 0x14089542f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2996;

    // 0x140895437: add rcx, r14
    rcx = v4224;

    // 0x14089543a: mov r11, r15
    r11 = v2906;

    // 0x14089543d: sub r11, rcx
    r11 = t81;

    // 0x140895452: add rax, rdx
    rax = t82;

    // 0x140895455: sub rax, r11
    rax = v4393;

    // 0x140895458: sub rax, r14
    rax = v4401;

    // 0x140895465: add rdx, rax
    rdx = t83;

    // 0x140895468: add r11, rcx
    r11 = v4362;

    // 0x14089546b: mov r13, qword ptr [rbp - 8]
    r13 = v2869;

    // 0x1408954be: imul r9, r15
    r9 = v4507;

    // 0x1408954cc: mov r15, rsi
    r15 = v4356;

    // 0x1408954cf: sub rcx, rdx
    rcx = v4527;

    // 0x1408954e2: add rax, rdx
    rax = v4559;

    // 0x1408954e5: mov rsi, r13
    rsi = v4435;

    // 0x1408954ec: add rax, r9
    rax = v4567;

    // 0x1408954fc: mov r13, r8
    r13 = v3992;

    // 0x140895507: sub rcx, r14
    rcx = v4600;

    // 0x14089551b: add rdx, r14
    rdx = v4441;

    // 0x140895536: mov rdx, r10
    rdx = v4209;

    // 0x140895540: mov rcx, rdx
    rcx = v4673;

    // 0x140895547: mov rsi, rdx
    rsi = v4673;

    // 0x140895554: mov rdi, rsi
    rdi = v4702;

    // 0x140895561: mov rsi, r10
    rsi = v4209;

    // 0x14089556b: mov rcx, rsi
    rcx = v4722;

    // 0x140895572: mov r9, rsi
    r9 = v4722;

    // 0x140895591: mov rdx, r10
    rdx = v4209;

    // 0x14089559b: mov rcx, rdx
    rcx = v4777;

    // 0x1408955a2: mov rsi, rdx
    rsi = v4777;

    // 0x1408955cd: mov rsi, r10
    rsi = v4209;

    // 0x1408955d7: mov rcx, rsi
    rcx = v4844;

    // 0x1408955de: mov r11, rsi
    r11 = v4844;

    // 0x140895625: mov rdi, r10
    rdi = v4209;

    // 0x14089562f: mov rcx, rdi
    rcx = v4955;

    // 0x140895636: mov rsi, rdi
    rsi = v4955;

    // 0x140895661: mov rdi, rcx
    rdi = v5016;

    // 0x140895672: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3347;

    // 0x140895679: xor rdx, rax
    rdx = t84;

    // 0x14089567c: imul rdx, rax
    rdx = t85;

    // 0x140895680: mov rcx, rdx
    rcx = v5047;

    // 0x140895683: shr rcx, 0x3c
    rcx = t86;

    // 0x140895687: mov rsi, rdx
    rsi = v5047;

    // 0x14089568a: shr rsi, 0x20
    rsi = t87;

    // 0x14089568e: shr rsi, cl
    rsi = t88;

    // 0x140895691: xor rsi, rdx
    rsi = t89;

    // 0x140895694: imul rsi, rax
    rsi = t90;

    // 0x140895698: xor rsi, qword ptr [rbp - 0xb0]
    rsi = t91;

    // 0x1408956a3: mov rcx, r15
    rcx = v4539;

    // 0x1408956b7: sub rax, r11
    rax = v5118;

    // 0x1408956be: add rax, r11
    rax = v5094;

    // 0x1408956c1: sub rsi, rax
    rsi = v5087;

    // 0x1408956ce: add r11, rsi
    r11 = t92;

    // 0x1408956d1: mov r8, qword ptr [rbp - 0x58]
    r8 = v3653;

    // 0x1408956e3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3677;

    // 0x1408956ea: xor rsi, rdx
    rsi = t93;

    // 0x1408956ed: imul rsi, rdx
    rsi = t94;

    // 0x1408956f1: mov rcx, rsi
    rcx = v5175;

    // 0x1408956f4: shr rcx, 0x3c
    rcx = t95;

    // 0x1408956f8: mov r14, rsi
    r14 = v5175;

    // 0x1408956fb: shr r14, 0x20
    r14 = t96;

    // 0x1408956ff: shr r14, cl
    r14 = t97;

    // 0x140895702: add r11, rax
    r11 = v5132;

    // 0x140895705: xor r14, rsi
    r14 = t98;

    // 0x140895708: imul r14, rdx
    r14 = t99;

    // 0x14089570c: xor r14, r12
    r14 = t100;

    // 0x140895719: sub rax, r11
    rax = v5230;

    // 0x140895721: mov rcx, r14
    rcx = v5223;

    // 0x140895724: sub rcx, r11
    rcx = v5244;

    // 0x140895727: sub rcx, rax
    rcx = v5246;

    // 0x140895734: add rdx, rcx
    rdx = t101;

    // 0x140895741: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3098;

    // 0x140895745: xor rsi, rdi
    rsi = v5272;

    // 0x14089574c: mov rcx, rsi
    rcx = v5283;

    // 0x140895753: mov r15, rsi
    r15 = v5283;

    // 0x140895774: add rdi, r11
    rdi = v5204;

    // 0x140895777: mov rcx, r15
    rcx = v5323;

    // 0x14089577a: sub rcx, r11
    rcx = v5344;

    // 0x14089577d: sub rcx, rax
    rcx = v5346;

    // 0x140895780: sub rcx, rdx
    rcx = v5354;

    // 0x14089578d: sub rax, rdi
    rax = v5370;

    // 0x140895790: mov r9, qword ptr [rbp - 0x60]
    r9 = v4087;

    // 0x140895798: sub rcx, rax
    rcx = v5362;

    // 0x1408957a8: add rdi, qword ptr [rbp - 0x78]
    rdi = v4181;

    // 0x1408957ac: add rdi, rax
    rdi = v5404;

    // 0x1408957bc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4009;

    // 0x1408957c4: add rsi, rdx
    rsi = v5422;

    // 0x1408957d8: add rax, qword ptr [rbp - 0x20]
    rax = t102;

    // 0x1408957dc: mov rdx, rax
    rdx = v5464;

    // 0x1408957e3: sub rbx, r10
    rbx = t103;

    // 0x1408957e6: mov rax, qword ptr [rbp - 8]
    rax = v5016;

    // 0x1408957ea: mov r12, qword ptr [rbp - 0x28]
    r12 = v5100;

    // 0x1408957ee: or rax, r12
    rax = v5495;

    // 0x1408957f1: or rax, r8
    rax = v5158;

    // 0x1408957f4: or rax, qword ptr [rbp - 0x70]
    rax = v4040;

    // 0x140895806: add rcx, rdx
    rcx = t104;

    // 0x14089580d: mov rdx, rcx
    rdx = v5524;

    // 0x140895810: sub rdx, r10
    rdx = t105;

    // 0x140895813: sub rdx, rax
    rdx = v5545;

    // 0x140895816: sub rbx, rax
    rbx = v5485;

    // 0x140895819: add rax, r10
    rax = v4209;

    // 0x14089581c: mov rcx, r9
    rcx = v5380;

    // 0x140895823: add rax, rdx
    rax = v5569;

    // 0x140895826: sub rbx, rdx
    rbx = v5561;

    // 0x140895829: mov rdx, rdi
    rdx = v5430;

    // 0x140895830: add rbx, rax
    rbx = v5583;

    // 0x140895833: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3699;

    // 0x140895841: mov rax, qword ptr [rbp - 0x50]
    rax = v2839;

    // 0x140895845: or rax, qword ptr [rbp - 0xc8]
    rax = v5637;

    // 0x14089584c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4196;

    // 0x140895853: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4224;

    // 0x14089585a: sub rdi, r9
    rdi = t106;

    // 0x14089585d: or rax, rdx
    rax = v5639;

    // 0x140895860: imul rdi, rax
    rdi = v5650;

    // 0x140895864: mov rsi, rax
    rsi = v5658;

    // 0x14089586b: add rdi, r9
    rdi = t107;

    // 0x140895872: mov r9, qword ptr [rbp - 0x30]
    r9 = v4441;

    // 0x140895876: sub r10, r9
    r10 = v4209;

    // 0x140895879: imul r10, qword ptr [rbp - 0x40]
    r10 = v5703;

    // 0x14089587e: add r10, r9
    r10 = v5711;

    // 0x140895885: mov rax, r9
    rax = v5701;

    // 0x140895888: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4211;

    // 0x14089588f: sub rax, rdi
    rax = t108;

    // 0x140895892: or rdx, rcx
    rdx = v5577;

    // 0x140895899: add rdx, rdi
    rdx = v5736;

    // 0x1408958b1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4252;

    // 0x1408958b8: sub rcx, rax
    rcx = t109;

    // 0x1408958c5: add rdx, rcx
    rdx = t110;

    // 0x1408958d5: imul rdx, rsi
    rdx = v5805;

    // 0x1408958d9: add rdi, rdx
    rdi = t111;

    // 0x1408958e3: mov rax, qword ptr [rbp - 0xd8]
    rax = v4265;

    // 0x14089590a: add rcx, rax
    rcx = v5846;

    // 0x140895917: imul rdi, rax
    rdi = t112;

    // 0x14089591b: mov r12, rax
    r12 = v5846;

    // 0x14089591e: add rdi, rdx
    rdi = v5874;

    // 0x140895925: add rcx, rdi
    rcx = v5864;

    // 0x140895928: sub rdx, rdi
    rdx = v5860;

    // 0x140895935: mov r10, r9
    r10 = v5701;

    // 0x14089593b: add r10, r10
    r10 = v5912;

    // 0x14089593e: add rdi, r9
    rdi = v5908;

    // 0x140895941: mov rsi, rdi
    rsi = v5927;

    // 0x140895944: sub rdi, r10
    rdi = v5927;

    // 0x140895957: mov r8, qword ptr [rbp - 0x70]
    r8 = v4040;

    // 0x14089595f: add rcx, r8
    rcx = v5892;

    // 0x140895962: mov r10, r9
    r10 = v5701;

    // 0x140895974: mov rbx, rsi
    rbx = v5947;

    // 0x1408959a1: mov rax, rdx
    rax = v5900;

    // 0x1408959a4: sub rax, r12
    rax = t113;

    // 0x1408959a7: sub rax, r8
    rax = v6079;

    // 0x1408959aa: sub rdx, r8
    rdx = v5900;

    // 0x1408959ad: add rax, r10
    rax = t114;

    // 0x1408959b0: mov r13, qword ptr [rbp - 0x60]
    r13 = v4087;

    // 0x1408959b8: add rcx, rax
    rcx = v5967;

    // 0x1408959bb: sub rdx, rax
    rdx = v6095;

    // 0x1408959be: mov r9, qword ptr [rbp - 0x68]
    r9 = v4009;

    // 0x1408959c6: add rdx, rcx
    rdx = v6117;

    // 0x1408959d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v4166;

    // 0x1408959de: mov r12, r11
    r12 = v5613;

    // 0x1408959e1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3347;

    // 0x1408959e8: sub rcx, qword ptr [rbp - 0x38]
    rcx = t115;

    // 0x1408959f6: add rax, rcx
    rax = t116;

    // 0x1408959f9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5658;

    // 0x1408959fd: imul rax, rcx
    rax = v6185;

    // 0x140895a01: add rax, qword ptr [rbp - 0x20]
    rax = t117;

    // 0x140895a0c: mov rax, qword ptr [rbp - 0x90]
    rax = v3677;

    // 0x140895a13: sub rax, r10
    rax = t118;

    // 0x140895a16: imul rax, rcx
    rax = v6220;

    // 0x140895a1a: add rax, r10
    rax = t119;

    // 0x140895a2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4900;

    // 0x140895a35: mov r8, qword ptr [rbp - 0x28]
    r8 = v5100;

    // 0x140895a3d: add rax, rcx
    rax = v6253;

    // 0x140895a4d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4027;

    // 0x140895a55: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4181;

    // 0x140895a5c: add rax, rcx
    rax = v6295;

    // 0x140895a5f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4278;

    // 0x140895a76: mov r10, qword ptr [rbp - 0x88]
    r10 = v3972;

    // 0x140895a81: mov rdx, rax
    rdx = v6303;

    // 0x140895a87: sub rdx, rcx
    rdx = v6339;

    // 0x140895a97: add rcx, rax
    rcx = v6303;

    // 0x140895aa7: mov r11, r9
    r11 = v6133;

    // 0x140895aae: add rax, rsi
    rax = v6375;

    // 0x140895ac3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4291;

    // 0x140895ad1: add rax, rcx
    rax = v6410;

    // 0x140895adc: add r14, rdi
    r14 = t120;

    // 0x140895ae9: sub rax, r14
    rax = t121;

    // 0x140895af6: add rcx, r14
    rcx = t122;

    // 0x140895afd: add rcx, rax
    rcx = v6463;

    // 0x140895b2a: mov rcx, qword ptr [rbp - 8]
    rcx = v5016;

    // 0x140895b4a: add rdx, rsi
    rdx = v6537;

    // 0x140895b51: sub rsi, rdx
    rsi = v6533;

    // 0x140895b5e: add rdi, rsi
    rdi = v6559;

    // 0x140895b66: sub rsi, rdi
    rsi = v6551;

    // 0x140895b73: add r8, rsi
    r8 = v6581;

    // 0x140895b7a: sub rsi, r8
    rsi = v6573;

    // 0x140895b87: add rcx, rsi
    rcx = v6603;

    // 0x140895b8e: sub rsi, rcx
    rsi = v6595;

    // 0x140895b9b: add r9, rsi
    r9 = v6625;

    // 0x140895ba2: sub rsi, r9
    rsi = v6617;

    // 0x140895baf: add r10, rsi
    r10 = v6647;

    // 0x140895bb6: add rax, qword ptr [rbp - 0x48]
    rax = v4239;

    // 0x140895bba: add rax, rdx
    rax = v6661;

    // 0x140895bbd: add rax, rdi
    rax = v6669;

    // 0x140895bc0: add rax, r8
    rax = v6677;

    // 0x140895bc3: add rax, rcx
    rax = v6685;

    // 0x140895bc6: add rax, r9
    rax = v6693;

    // 0x140895bc9: add rax, r10
    rax = v6701;

    // 0x140895be4: pop rbp
    rbp = v2057;

    // 0x140466418: mov rsp, r12
    rsp = v6171;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5605;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5682;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5715;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5757;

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
    r9 = v5827;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6139;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6158;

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
    rdi = v6199;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6232;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140466428: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t123;
    *(uint8_t*)0x7fff001fee4e = t124;
    *(uint8_t*)0x7fff001fee4d = t125;
    *(uint8_t*)0x7fff001fee4c = t126;
    *(uint8_t*)0x7fff001fee4b = t127;
    *(uint8_t*)0x7fff001fee4a = t128;
    *(uint8_t*)0x7fff001fee49 = t129;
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
    *(uint8_t*)0x7fff001fee77 = t130;
    *(uint8_t*)0x7fff001fee76 = t131;
    *(uint8_t*)0x7fff001fee75 = t132;
    *(uint8_t*)0x7fff001fee74 = t133;
    *(uint8_t*)0x7fff001fee73 = t134;
    *(uint8_t*)0x7fff001fee72 = t135;
    *(uint8_t*)0x7fff001fee71 = t136;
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
    *(uint8_t*)0x7fff001fee97 = t137;
    *(uint8_t*)0x7fff001fee96 = t138;
    *(uint8_t*)0x7fff001fee95 = t139;
    *(uint8_t*)0x7fff001fee94 = t140;
    *(uint8_t*)0x7fff001fee93 = t141;
    *(uint8_t*)0x7fff001fee92 = t142;
    *(uint8_t*)0x7fff001fee91 = t143;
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
    *(uint8_t*)0x7fff001feecf = t144;
    *(uint8_t*)0x7fff001feece = t145;
    *(uint8_t*)0x7fff001feecd = t146;
    *(uint8_t*)0x7fff001feecc = t147;
    *(uint8_t*)0x7fff001feecb = t148;
    *(uint8_t*)0x7fff001feeca = t149;
    *(uint8_t*)0x7fff001feec9 = t150;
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
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001fef2f = t158;
    *(uint8_t*)0x7fff001fef2e = t159;
    *(uint8_t*)0x7fff001fef2d = t160;
    *(uint8_t*)0x7fff001fef2c = t161;
    *(uint8_t*)0x7fff001fef2b = t162;
    *(uint8_t*)0x7fff001fef2a = t163;
    *(uint8_t*)0x7fff001fef29 = t164;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t165;
    *(uint8_t*)0x7fff001fef3e = t166;
    *(uint8_t*)0x7fff001fef3d = t167;
    *(uint8_t*)0x7fff001fef3c = t168;
    *(uint8_t*)0x7fff001fef3b = t169;
    *(uint8_t*)0x7fff001fef3a = t170;
    *(uint8_t*)0x7fff001fef39 = t171;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t172;
    *(uint8_t*)0x7fff001fef46 = t173;
    *(uint8_t*)0x7fff001fef45 = t174;
    *(uint8_t*)0x7fff001fef44 = t175;
    *(uint8_t*)0x7fff001fef43 = t176;
    *(uint8_t*)0x7fff001fef42 = t177;
    *(uint8_t*)0x7fff001fef41 = t178;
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
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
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
    *(uint8_t*)0x7fff001fef97 = t186;
    *(uint8_t*)0x7fff001fef96 = t187;
    *(uint8_t*)0x7fff001fef95 = t188;
    *(uint8_t*)0x7fff001fef94 = t189;
    *(uint8_t*)0x7fff001fef93 = t190;
    *(uint8_t*)0x7fff001fef92 = t191;
    *(uint8_t*)0x7fff001fef91 = t192;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t193;
    *(uint8_t*)0x7fff001fef9e = t194;
    *(uint8_t*)0x7fff001fef9d = t195;
    *(uint8_t*)0x7fff001fef9c = t196;
    *(uint8_t*)0x7fff001fef9b = t197;
    *(uint8_t*)0x7fff001fef9a = t198;
    *(uint8_t*)0x7fff001fef99 = t199;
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
    *(uint8_t*)0x7fff001fefb7 = t200;
    *(uint8_t*)0x7fff001fefb6 = t201;
    *(uint8_t*)0x7fff001fefb5 = t202;
    *(uint8_t*)0x7fff001fefb4 = t203;
    *(uint8_t*)0x7fff001fefb3 = t204;
    *(uint8_t*)0x7fff001fefb2 = t205;
    *(uint8_t*)0x7fff001fefb1 = t206;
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

    // 0x14043ddd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419732d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419732df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1419732f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141973306: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140894f07: push rbp
    *(uint8_t*)0x7fff001fee37 = t179;
    *(uint8_t*)0x7fff001fee36 = t180;
    *(uint8_t*)0x7fff001fee35 = t181;
    *(uint8_t*)0x7fff001fee34 = t182;
    *(uint8_t*)0x7fff001fee33 = t183;
    *(uint8_t*)0x7fff001fee32 = t184;
    *(uint8_t*)0x7fff001fee31 = t185;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140894f2e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x53a488b30f149393;

    // 0x140894f34: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2839;

    // 0x140894f44: cmp r11, rax
    *(bytes<0>*)<sym> = 0x53a488b30f149394;

    // 0x140894f4d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2869;

    // 0x140894f59: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t207;
    *(uint8_t*)0x7fff001fee16 = t208;
    *(uint8_t*)0x7fff001fee15 = t209;
    *(uint8_t*)0x7fff001fee14 = t210;
    *(uint8_t*)0x7fff001fee13 = t211;
    *(uint8_t*)0x7fff001fee12 = t212;
    *(uint8_t*)0x7fff001fee11 = t213;
    *(uint64_t*)0x7fff001fee10 = v2884;

    // 0x140894f88: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2934;

    // 0x140894f98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbfeb4399889549ef;

    // 0x140894f9e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2966;

    // 0x140894fae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbfeb4399889549f0;

    // 0x140894fb7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2996;

    // 0x140894fc7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x94cd5384ac229ff0;

    // 0x140894fcd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3028;

    // 0x14089504f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3098;

    // 0x140895075: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3147;

    // 0x1408950ca: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140895144: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t214;
    *(uint8_t*)0x7fff001fed9e = t215;
    *(uint8_t*)0x7fff001fed9d = t216;
    *(uint8_t*)0x7fff001fed9c = t217;
    *(uint8_t*)0x7fff001fed9b = t218;
    *(uint8_t*)0x7fff001fed9a = t219;
    *(uint8_t*)0x7fff001fed99 = t220;
    *(uint64_t*)0x7fff001fed98 = v3347;

    // 0x14089517a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t221;
    *(uint8_t*)0x7fff001fed86 = t222;
    *(uint8_t*)0x7fff001fed85 = t223;
    *(uint8_t*)0x7fff001fed84 = t224;
    *(uint8_t*)0x7fff001fed83 = t225;
    *(uint8_t*)0x7fff001fed82 = t226;
    *(uint8_t*)0x7fff001fed81 = t227;
    *(uint64_t*)0x7fff001fed80 = v3403;

    // 0x1408951cf: cmp r10, rcx
    *(bytes<0>*)<sym> = t228;

    // 0x1408951df: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3653;

    // 0x140895260: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t229;
    *(uint8_t*)0x7fff001feda6 = t230;
    *(uint8_t*)0x7fff001feda5 = t231;
    *(uint8_t*)0x7fff001feda4 = t232;
    *(uint8_t*)0x7fff001feda3 = t233;
    *(uint8_t*)0x7fff001feda2 = t234;
    *(uint8_t*)0x7fff001feda1 = t235;
    *(uint64_t*)0x7fff001feda0 = v3677;

    // 0x1408952e5: cmp r14, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x1408952f8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3972;

    // 0x140895313: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4009;

    // 0x14089531a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4027;

    // 0x140895321: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4040;

    // 0x14089532b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4060;

    // 0x14089533c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4087;

    // 0x14089534c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4121;

    // 0x14089536b: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3699;

    // 0x14089537a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t237;
    *(uint8_t*)0x7fff001fed56 = t238;
    *(uint8_t*)0x7fff001fed55 = t239;
    *(uint8_t*)0x7fff001fed54 = t240;
    *(uint8_t*)0x7fff001fed53 = t241;
    *(uint8_t*)0x7fff001fed52 = t242;
    *(uint8_t*)0x7fff001fed51 = t243;
    *(uint64_t*)0x7fff001fed50 = v4166;

    // 0x140895385: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xc0;
    *(uint8_t*)0x7fff001fedbe = 0xd2;
    *(uint8_t*)0x7fff001fedbd = 0x11;
    *(uint8_t*)0x7fff001fedbc = 0xdf;
    *(uint8_t*)0x7fff001fedbb = 0x5f;
    *(uint8_t*)0x7fff001fedba = 0x87;
    *(uint8_t*)0x7fff001fedb9 = 0xb1;
    *(uint64_t*)0x7fff001fedb8 = v4181;

    // 0x140895391: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t244;
    *(uint8_t*)0x7fff001fed7e = t245;
    *(uint8_t*)0x7fff001fed7d = t246;
    *(uint8_t*)0x7fff001fed7c = t247;
    *(uint8_t*)0x7fff001fed7b = t248;
    *(uint8_t*)0x7fff001fed7a = t249;
    *(uint8_t*)0x7fff001fed79 = t250;
    *(uint64_t*)0x7fff001fed78 = v4196;

    // 0x1408953a0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t251;
    *(uint8_t*)0x7fff001fed76 = t252;
    *(uint8_t*)0x7fff001fed75 = t253;
    *(uint8_t*)0x7fff001fed74 = t254;
    *(uint8_t*)0x7fff001fed73 = t255;
    *(uint8_t*)0x7fff001fed72 = t256;
    *(uint8_t*)0x7fff001fed71 = t257;
    *(uint64_t*)0x7fff001fed70 = v4211;

    // 0x1408953ae: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t258;
    *(uint8_t*)0x7fff001fed8e = t259;
    *(uint8_t*)0x7fff001fed8d = t260;
    *(uint8_t*)0x7fff001fed8c = t261;
    *(uint8_t*)0x7fff001fed8b = t262;
    *(uint8_t*)0x7fff001fed8a = t263;
    *(uint8_t*)0x7fff001fed89 = t264;
    *(uint64_t*)0x7fff001fed88 = v4224;

    // 0x1408953c3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v4239;

    // 0x1408953ce: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t265;
    *(uint8_t*)0x7fff001fed66 = t266;
    *(uint8_t*)0x7fff001fed65 = t267;
    *(uint8_t*)0x7fff001fed64 = t268;
    *(uint8_t*)0x7fff001fed63 = t269;
    *(uint8_t*)0x7fff001fed62 = t270;
    *(uint8_t*)0x7fff001fed61 = t271;
    *(uint64_t*)0x7fff001fed60 = v4252;

    // 0x1408953dc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t272;
    *(uint8_t*)0x7fff001fed5e = t273;
    *(uint8_t*)0x7fff001fed5d = t274;
    *(uint8_t*)0x7fff001fed5c = t275;
    *(uint8_t*)0x7fff001fed5b = t276;
    *(uint8_t*)0x7fff001fed5a = t277;
    *(uint8_t*)0x7fff001fed59 = t278;
    *(uint64_t*)0x7fff001fed58 = v4265;

    // 0x1408953ea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x75;
    *(uint8_t*)0x7fff001fed4e = 0xc7;
    *(uint8_t*)0x7fff001fed4d = 0x98;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0x38;
    *(uint8_t*)0x7fff001fed4a = 0xdf;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v4278;

    // 0x1408953f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa9;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0x2d;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0xc0;
    *(uint8_t*)0x7fff001fed42 = 0xc7;
    *(uint8_t*)0x7fff001fed41 = 0xda;
    *(uint64_t*)0x7fff001fed40 = v4291;

    // 0x140895407: mov qword ptr [rdx + r15], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4304;

    // 0x140895503: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4441;

    // 0x140895528: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4641;

    // 0x140895602: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x6a;
    *(uint8_t*)0x7fff001fee26 = 0x7d;
    *(uint8_t*)0x7fff001fee25 = 0xe4;
    *(uint8_t*)0x7fff001fee24 = 0xc8;
    *(uint8_t*)0x7fff001fee23 = 0x1b;
    *(uint8_t*)0x7fff001fee22 = 0x9e;
    *(uint8_t*)0x7fff001fee21 = 0xd4;
    *(uint64_t*)0x7fff001fee20 = v4900;

    // 0x140895654: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdd338c6bdbc9e0ab;

    // 0x140895664: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5016;

    // 0x1408956a9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5100;

    // 0x1408957c7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xce;
    *(uint8_t*)0x7fff001fee1e = 0x4d;
    *(uint8_t*)0x7fff001fee1d = 0xe;
    *(uint8_t*)0x7fff001fee1c = 0x5d;
    *(uint8_t*)0x7fff001fee1b = 0x89;
    *(uint8_t*)0x7fff001fee1a = 0xcc;
    *(uint8_t*)0x7fff001fee19 = 0x44;
    *(uint64_t*)0x7fff001fee18 = v5436;

    // 0x1408957df: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t279;
    *(uint8_t*)0x7fff001fedfe = t280;
    *(uint8_t*)0x7fff001fedfd = t281;
    *(uint8_t*)0x7fff001fedfc = t282;
    *(uint8_t*)0x7fff001fedfb = t283;
    *(uint8_t*)0x7fff001fedfa = t284;
    *(uint8_t*)0x7fff001fedf9 = t285;
    *(uint64_t*)0x7fff001fedf8 = v5464;

    // 0x140895809: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v5524;

    // 0x14089583a: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0xe;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0xcc;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v5436;

    // 0x14089583d: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v5605;

    // 0x140895867: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5658;

    // 0x14089586e: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v5682;

    // 0x140895881: mov qword ptr [r11 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5715;

    // 0x14089589c: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v5757;

    // 0x1408958dc: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v5827;

    // 0x14089597d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140895986: cmp ebx, 0x1bb3ecf5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408959c9: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v6139;

    // 0x1408959d7: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
    *(uint64_t*)0x7fff001fef40 = v6158;

    // 0x140895a05: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
    *(uint64_t*)0x7fff001fef98 = v6199;

    // 0x140895a1d: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
    *(uint64_t*)0x7fff001fefb0 = v6232;

    // 0x140895ab1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0xb8;
    *(uint8_t*)0x7fff001fefdd = 0xa7;
    *(uint8_t*)0x7fff001fefdc = 0xe5;
    *(uint8_t*)0x7fff001fefdb = 0x60;
    *(uint8_t*)0x7fff001fefda = 0xd8;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v6389;

    // 0x140895ad4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa9;
    *(uint8_t*)0x7fff001fefe6 = 0xd1;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x10;
    *(uint8_t*)0x7fff001fefe3 = 0xc0;
    *(uint8_t*)0x7fff001fefe2 = 0xc7;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v6424;

    // 0x140895b00: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t342;
    *(uint8_t*)0x7fff001fefee = t343;
    *(uint8_t*)0x7fff001fefed = t344;
    *(uint8_t*)0x7fff001fefec = t345;
    *(uint8_t*)0x7fff001fefeb = t346;
    *(uint8_t*)0x7fff001fefea = t347;
    *(uint8_t*)0x7fff001fefe9 = t348;
    *(uint64_t*)0x7fff001fefe8 = v6475;

    // 0x140895b18: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xbc;
    *(uint8_t*)0x7fff001feff6 = 0x1;
    *(uint8_t*)0x7fff001feff5 = 0x29;
    *(uint8_t*)0x7fff001feff4 = 0x47;
    *(uint8_t*)0x7fff001feff3 = 0x28;
    *(uint8_t*)0x7fff001feff2 = 0xc5;
    *(uint8_t*)0x7fff001feff1 = 0xd0;
    *(uint64_t*)0x7fff001feff0 = v6504;

    // 0x14046641b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x140466420;

    // 0x140466428: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x14046642c;

    // 0x1898: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
