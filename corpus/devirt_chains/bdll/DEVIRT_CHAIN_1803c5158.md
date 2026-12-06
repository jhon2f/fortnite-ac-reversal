# Devirtualized pseudocode — chain bdll_1803c5158

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5158` |
| seed | `0xf072356fcc9d43a5` |
| insns_emulated | `4000` |
| expected_insns | `970` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1730` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 909 |
| raw mem_writes | 7154 |
| stmts after lifting | 8063 |
| constant-only writes before fold | 7268 |
| constant-only writes after fold  | 7268 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6655 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1732
```

## CSE common sub-expressions

```
    t1 = (v4926 ^ v4922)
    t2 = (v4928 * v4922)
    t3 = (v4939 >> 0x3c)
    t4 = (v4948 >> 0x20)
    t5 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
    t6 = (v4957 ^ v4935)
    t7 = (v4972 * v4922)
    t8 = (v4985 ^ v4983)
    t9 = (v4987 * v4983)
   t10 = (v4998 >> 0x3c)
   t11 = (v5007 >> 0x20)
   t12 = (v5009 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
   t13 = (v5016 ^ v4994)
   t14 = (v5023 * v4983)
   t15 = (v5030 ^ v4979)
   t16 = (v5041 ^ v5034)
   t17 = (v5052 ^ v5050)
   t18 = (v5054 * v5050)
   t19 = (v5065 >> 0x3c)
   t20 = (v5074 >> 0x20)
   t21 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t22 = (v5083 ^ v5061)
   t23 = (v5090 * v5050)
   t24 = (v5097 ^ v4979)
   t25 = (v5110 ^ v5108)
   t26 = (v5112 * v5108)
   t27 = (v5123 >> 0x3c)
   t28 = (v5132 >> 0x20)
   t29 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
   t30 = (v5148 ^ v5101)
   t31 = (v5150 | v5043)
   t32 = (v5141 ^ v5119)
   t33 = (v5164 * v5108)
   t34 = (v5171 ^ v4979)
   t35 = (v5182 ^ v5175)
   t36 = (v5184 | v5157)
   t37 = concat(0x0, ((v5249 == 0) ? 0x1 : 0x0))
   t38 = zext<?>(v5253)
   t39 = (v5375 ^ v5373)
   t40 = (v5377 * v5373)
   t41 = (v5388 >> 0x3c)
   t42 = (v5397 >> 0x20)
   t43 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t44 = (v5406 ^ v5384)
   t45 = (v5423 * v5373)
   t46 = (v5436 ^ v5434)
   t47 = (v5438 * v5434)
   t48 = (v5449 >> 0x3c)
   t49 = (v5458 >> 0x20)
   t50 = (v5460 >> (zext<64>(extract<7:0>(v5451)) & 0x3f))
   t51 = (v5467 ^ v5445)
   t52 = (v5474 * v5434)
   t53 = (v5430 ^ v5481)
   t54 = (v5492 ^ v5485)
   t55 = (v5503 ^ v5501)
   t56 = (v5505 * v5501)
   t57 = (v5516 >> 0x3c)
   t58 = (v5525 >> 0x20)
   t59 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t60 = (v5534 ^ v5512)
   t61 = (v5541 * v5501)
   t62 = (v5548 ^ v5481)
   t63 = (v5561 ^ v5559)
   t64 = (v5563 * v5559)
   t65 = (v5574 >> 0x3c)
   t66 = (v5583 >> 0x20)
   t67 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t68 = (v5599 ^ v5552)
   t69 = (v5601 | v5494)
   t70 = (v5592 ^ v5570)
   t71 = (v5615 * v5559)
   t72 = (v5622 ^ v5481)
   t73 = (v5633 ^ v5626)
   t74 = (v5635 | v5608)
   t75 = concat(0x0, ((v5710 == 1) ? 0x1 : 0x0))
   t76 = (v4924 ^ v5737)
   t77 = (v5739 * v5737)
   t78 = (v5750 >> 0x3c)
   t79 = (v5759 >> 0x20)
   t80 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t81 = (v5768 ^ v5746)
   t82 = (v5775 * v5737)
   t83 = (v5782 ^ v5481)
   t84 = (v5786 - v4964)
   t85 = (v5825 + v5817)
   t86 = (v5900 * v5894)
   t87 = (v6027 * v5894)
   t88 = (v5982 + v6039)
   t89 = (v6191 - v6193)
   t90 = extract<63:56>(v2059)
   t91 = extract<55:48>(v2059)
   t92 = extract<47:40>(v2059)
   t93 = extract<39:32>(v2059)
   t94 = extract<31:24>(v2059)
   t95 = extract<23:16>(v2059)
   t96 = extract<15:8>(v2059)
   t97 = extract<63:56>(v2050)
   t98 = extract<55:48>(v2050)
   t99 = extract<47:40>(v2050)
  t100 = extract<39:32>(v2050)
  t101 = extract<31:24>(v2050)
  t102 = extract<23:16>(v2050)
  t103 = extract<15:8>(v2050)
  t104 = extract<63:56>(v2056)
  t105 = extract<55:48>(v2056)
  t106 = extract<47:40>(v2056)
  t107 = extract<39:32>(v2056)
  t108 = extract<31:24>(v2056)
  t109 = extract<23:16>(v2056)
  t110 = extract<15:8>(v2056)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2049)
  t119 = extract<55:48>(v2049)
  t120 = extract<47:40>(v2049)
  t121 = extract<39:32>(v2049)
  t122 = extract<31:24>(v2049)
  t123 = extract<23:16>(v2049)
  t124 = extract<15:8>(v2049)
  t125 = extract<63:56>(v2055)
  t126 = extract<55:48>(v2055)
  t127 = extract<47:40>(v2055)
  t128 = extract<39:32>(v2055)
  t129 = extract<31:24>(v2055)
  t130 = extract<23:16>(v2055)
  t131 = extract<15:8>(v2055)
  t132 = extract<63:56>(v2054)
  t133 = extract<55:48>(v2054)
  t134 = extract<47:40>(v2054)
  t135 = extract<39:32>(v2054)
  t136 = extract<31:24>(v2054)
  t137 = extract<23:16>(v2054)
  t138 = extract<15:8>(v2054)
  t139 = extract<63:56>(v2051)
  t140 = extract<55:48>(v2051)
  t141 = extract<47:40>(v2051)
  t142 = extract<39:32>(v2051)
  t143 = extract<31:24>(v2051)
  t144 = extract<23:16>(v2051)
  t145 = extract<15:8>(v2051)
  t146 = extract<63:56>(v2247)
  t147 = extract<55:48>(v2247)
  t148 = extract<47:40>(v2247)
  t149 = extract<39:32>(v2247)
  t150 = extract<31:24>(v2247)
  t151 = extract<23:16>(v2247)
  t152 = extract<15:8>(v2247)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2053)
  t161 = extract<55:48>(v2053)
  t162 = extract<47:40>(v2053)
  t163 = extract<39:32>(v2053)
  t164 = extract<31:24>(v2053)
  t165 = extract<23:16>(v2053)
  t166 = extract<15:8>(v2053)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v3492)
  t175 = extract<55:48>(v3492)
  t176 = extract<47:40>(v3492)
  t177 = extract<39:32>(v3492)
  t178 = extract<31:24>(v3492)
  t179 = extract<23:16>(v3492)
  t180 = extract<15:8>(v3492)
  t181 = extract<63:56>(v3505)
  t182 = extract<55:48>(v3505)
  t183 = extract<47:40>(v3505)
  t184 = extract<39:32>(v3505)
  t185 = extract<31:24>(v3505)
  t186 = extract<23:16>(v3505)
  t187 = extract<15:8>(v3505)
  t188 = extract<63:56>(v3531)
  t189 = extract<55:48>(v3531)
  t190 = extract<47:40>(v3531)
  t191 = extract<39:32>(v3531)
  t192 = extract<31:24>(v3531)
  t193 = extract<23:16>(v3531)
  t194 = extract<15:8>(v3531)
  t195 = extract<63:56>(v3544)
  t196 = extract<55:48>(v3544)
  t197 = extract<47:40>(v3544)
  t198 = extract<39:32>(v3544)
  t199 = extract<31:24>(v3544)
  t200 = extract<23:16>(v3544)
  t201 = extract<15:8>(v3544)
  t202 = extract<63:56>(v3570)
  t203 = extract<55:48>(v3570)
  t204 = extract<47:40>(v3570)
  t205 = extract<39:32>(v3570)
  t206 = extract<31:24>(v3570)
  t207 = extract<23:16>(v3570)
  t208 = extract<15:8>(v3570)
  t209 = extract<63:56>(v3583)
  t210 = extract<55:48>(v3583)
  t211 = extract<47:40>(v3583)
  t212 = extract<39:32>(v3583)
  t213 = extract<31:24>(v3583)
  t214 = extract<23:16>(v3583)
  t215 = extract<15:8>(v3583)
  t216 = extract<63:56>(v3596)
  t217 = extract<55:48>(v3596)
  t218 = extract<47:40>(v3596)
  t219 = extract<39:32>(v3596)
  t220 = extract<31:24>(v3596)
  t221 = extract<23:16>(v3596)
  t222 = extract<15:8>(v3596)
  t223 = extract<63:56>(v3622)
  t224 = extract<55:48>(v3622)
  t225 = extract<47:40>(v3622)
  t226 = extract<39:32>(v3622)
  t227 = extract<31:24>(v3622)
  t228 = extract<23:16>(v3622)
  t229 = extract<15:8>(v3622)
  t230 = extract<63:56>(v3635)
  t231 = extract<55:48>(v3635)
  t232 = extract<47:40>(v3635)
  t233 = extract<39:32>(v3635)
  t234 = extract<31:24>(v3635)
  t235 = extract<23:16>(v3635)
  t236 = extract<15:8>(v3635)
  t237 = (extract<31:0>(v5251) & 0x1)
  t238 = extract<63:56>(v6008)
  t239 = extract<55:48>(v6008)
  t240 = extract<47:40>(v6008)
  t241 = extract<39:32>(v6008)
  t242 = extract<31:24>(v6008)
  t243 = extract<23:16>(v6008)
  t244 = extract<15:8>(v6008)
  t245 = extract<63:56>(v6047)
  t246 = extract<55:48>(v6047)
  t247 = extract<47:40>(v6047)
  t248 = extract<39:32>(v6047)
  t249 = extract<31:24>(v6047)
  t250 = extract<23:16>(v6047)
  t251 = extract<15:8>(v6047)
  t252 = extract<63:56>(v6100)
  t253 = extract<55:48>(v6100)
  t254 = extract<47:40>(v6100)
  t255 = extract<39:32>(v6100)
  t256 = extract<31:24>(v6100)
  t257 = extract<23:16>(v6100)
  t258 = extract<15:8>(v6100)
  t259 = extract<63:56>(v6131)
  t260 = extract<55:48>(v6131)
  t261 = extract<47:40>(v6131)
  t262 = extract<39:32>(v6131)
  t263 = extract<31:24>(v6131)
  t264 = extract<23:16>(v6131)
  t265 = extract<15:8>(v6131)
  t266 = extract<63:56>(v6227)
  t267 = extract<55:48>(v6227)
  t268 = extract<47:40>(v6227)
  t269 = extract<39:32>(v6227)
  t270 = extract<31:24>(v6227)
  t271 = extract<23:16>(v6227)
  t272 = extract<15:8>(v6227)
  t273 = extract<63:56>(v6307)
  t274 = extract<55:48>(v6307)
  t275 = extract<47:40>(v6307)
  t276 = extract<39:32>(v6307)
  t277 = extract<31:24>(v6307)
  t278 = extract<23:16>(v6307)
  t279 = extract<15:8>(v6307)
  t280 = extract<63:56>(v6917)
  t281 = extract<55:48>(v6917)
  t282 = extract<47:40>(v6917)
  t283 = extract<39:32>(v6917)
  t284 = extract<31:24>(v6917)
  t285 = extract<23:16>(v6917)
  t286 = extract<15:8>(v6917)
  t287 = extract<63:56>(v6930)
  t288 = extract<55:48>(v6930)
  t289 = extract<47:40>(v6930)
  t290 = extract<39:32>(v6930)
  t291 = extract<31:24>(v6930)
  t292 = extract<23:16>(v6930)
  t293 = extract<15:8>(v6930)
  t294 = extract<63:56>(v6943)
  t295 = extract<55:48>(v6943)
  t296 = extract<47:40>(v6943)
  t297 = extract<39:32>(v6943)
  t298 = extract<31:24>(v6943)
  t299 = extract<23:16>(v6943)
  t300 = extract<15:8>(v6943)
  t301 = extract<63:56>(v6956)
  t302 = extract<55:48>(v6956)
  t303 = extract<47:40>(v6956)
  t304 = extract<39:32>(v6956)
  t305 = extract<31:24>(v6956)
  t306 = extract<23:16>(v6956)
  t307 = extract<15:8>(v6956)
  t308 = extract<63:56>(v6982)
  t309 = extract<55:48>(v6982)
  t310 = extract<47:40>(v6982)
  t311 = extract<39:32>(v6982)
  t312 = extract<31:24>(v6982)
  t313 = extract<23:16>(v6982)
  t314 = extract<15:8>(v6982)
  t315 = extract<63:56>(v6283)
  t316 = extract<55:48>(v6283)
  t317 = extract<47:40>(v6283)
  t318 = extract<39:32>(v6283)
  t319 = extract<31:24>(v6283)
  t320 = extract<23:16>(v6283)
  t321 = extract<15:8>(v6283)
  t322 = extract<63:56>(v7006)
  t323 = extract<55:48>(v7006)
  t324 = extract<47:40>(v7006)
  t325 = extract<39:32>(v7006)
  t326 = extract<31:24>(v7006)
  t327 = extract<23:16>(v7006)
  t328 = extract<15:8>(v7006)
  t329 = extract<63:56>(v6642)
  t330 = extract<55:48>(v6642)
  t331 = extract<47:40>(v6642)
  t332 = extract<39:32>(v6642)
  t333 = extract<31:24>(v6642)
  t334 = extract<23:16>(v6642)
  t335 = extract<15:8>(v6642)
  t336 = extract<63:56>(v7426)
  t337 = extract<55:48>(v7426)
  t338 = extract<47:40>(v7426)
  t339 = extract<39:32>(v7426)
  t340 = extract<31:24>(v7426)
  t341 = extract<23:16>(v7426)
  t342 = extract<15:8>(v7426)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181131e3e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816f53d1: mov rbp, rsp
    rbp = v2783;

    // 0x1816f53db: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1816f5402: mov rdx, rcx
    rdx = v2833;

    // 0x1816f5405: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1816f5417: mov rax, rcx
    rax = v2841;

    // 0x1816f541a: mov rdi, rcx
    rdi = v2841;

    // 0x1816f542d: imul rcx, rdx
    rcx = v2863;

    // 0x1816f5444: mov rax, rdi
    rax = v2851;

    // 0x1816f545b: imul rcx, rdx
    rcx = v2923;

    // 0x1816f547a: mov rax, rdi
    rax = v2851;

    // 0x1816f548d: mov rax, r13
    rax = v2994;

    // 0x1816f5490: imul rax, rdx
    rax = v3002;

    // 0x1816f54f9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1816f551c: mov rdx, rdi
    rdx = v3151;

    // 0x1816f551f: xor rdx, r12
    rdx = v3164;

    // 0x1816f5526: mov rcx, rdx
    rcx = v3175;

    // 0x1816f552d: mov rax, rdx
    rax = v3175;

    // 0x1816f5544: mov rdx, rdi
    rdx = v3151;

    // 0x1816f5547: xor rdx, r9
    rdx = v3211;

    // 0x1816f554e: mov rcx, rdx
    rcx = v3222;

    // 0x1816f5555: mov rsi, rdx
    rsi = v3222;

    // 0x1816f556d: mov r9, rsi
    r9 = v3262;

    // 0x1816f558e: mov rdx, rdi
    rdx = v3151;

    // 0x1816f5591: mov rsi, rdi
    rsi = v3151;

    // 0x1816f5598: xor rdx, rax
    rdx = v3294;

    // 0x1816f559f: mov rcx, rdx
    rcx = v3318;

    // 0x1816f55a6: mov rdi, rdx
    rdi = v3318;

    // 0x1816f55da: mov rdx, rsi
    rdx = v3298;

    // 0x1816f55dd: xor rdx, rax
    rdx = v3395;

    // 0x1816f55e4: mov rcx, rdx
    rcx = v3406;

    // 0x1816f55eb: mov rdi, rdx
    rdi = v3406;

    // 0x1816f5612: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1816f5619: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1816f5623: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x1816f562e: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x1816f5636: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1816f5641: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1816f5649: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x1816f5665: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x1816f5673: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x1816f5681: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x1816f569d: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x1816f56ab: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x1816f56b9: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1816f56ea: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3004;

    // 0x1816f5702: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3119;

    // 0x1816f5709: imul rdx, rax
    rdx = v3724;

    // 0x1816f5710: mov r15, qword ptr [rbp - 0x10]
    r15 = v3066;

    // 0x1816f5740: mov r14, qword ptr [rbp - 0x20]
    r14 = v2837;

    // 0x1816f574a: sub r13, rcx
    r13 = v3778;

    // 0x1816f574d: add r10, rcx
    r10 = v3796;

    // 0x1816f5754: mov r8, rsi
    r8 = v3761;

    // 0x1816f575b: add r10, r13
    r10 = v3812;

    // 0x1816f578d: mov r13, r11
    r13 = v2805;

    // 0x1816f57ad: mov r9, qword ptr [rbp - 0x30]
    r9 = v3090;

    // 0x1816f57c1: imul rdi, rax
    rdi = v3919;

    // 0x1816f57c5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2835;

    // 0x1816f57c9: imul rcx, rbx
    rcx = v3890;

    // 0x1816f57e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2851;

    // 0x1816f57ee: sub rdx, rax
    rdx = v3977;

    // 0x1816f57f1: mov rsi, rdx
    rsi = v3985;

    // 0x1816f5804: add rcx, rax
    rcx = v4005;

    // 0x1816f580b: add rcx, rdx
    rcx = v4013;

    // 0x1816f5826: mov rdx, rcx
    rdx = v4035;

    // 0x1816f5829: mov r11, rcx
    r11 = v4035;

    // 0x1816f582c: xor rdx, rax
    rdx = v4037;

    // 0x1816f5833: mov rcx, rdx
    rcx = v4050;

    // 0x1816f583a: mov rsi, rdx
    rsi = v4050;

    // 0x1816f584b: mov r10, rsi
    r10 = v4086;

    // 0x1816f5858: mov rsi, r11
    rsi = v4041;

    // 0x1816f585b: xor rsi, rdx
    rsi = v4092;

    // 0x1816f5862: mov rcx, rsi
    rcx = v4103;

    // 0x1816f5869: mov rax, rsi
    rax = v4103;

    // 0x1816f587d: mov r8, r11
    r8 = v4041;

    // 0x1816f5880: xor r8, rdi
    r8 = v4132;

    // 0x1816f5887: mov rcx, r8
    rcx = v4143;

    // 0x1816f588e: mov r9, r8
    r9 = v4143;

    // 0x1816f58e4: mov rdi, r11
    rdi = v4041;

    // 0x1816f58e7: xor rdi, rdx
    rdi = v4258;

    // 0x1816f58ee: mov rcx, rdi
    rcx = v4280;

    // 0x1816f58f5: mov r9, rdi
    r9 = v4280;

    // 0x1816f5934: mov rdi, r11
    rdi = v4041;

    // 0x1816f5937: xor rdi, rsi
    rdi = v4372;

    // 0x1816f593e: mov rcx, rdi
    rcx = v4383;

    // 0x1816f5945: mov r9, rdi
    r9 = v4383;

    // 0x1816f5979: mov r11, rax
    r11 = v4464;

    // 0x1816f598a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3138;

    // 0x1816f5991: mov rax, r10
    rax = v4486;

    // 0x1816f5994: xor rax, rsi
    rax = v4484;

    // 0x1816f599b: mov rcx, rax
    rcx = v4497;

    // 0x1816f59a2: mov rdx, rax
    rdx = v4497;

    // 0x1816f59b9: mov r9, r10
    r9 = v4486;

    // 0x1816f59bc: xor r9, rdi
    r9 = v4533;

    // 0x1816f59c3: mov rcx, r9
    rcx = v4544;

    // 0x1816f59ca: mov rax, r9
    rax = v4544;

    // 0x1816f59ec: mov rdi, r10
    rdi = v4486;

    // 0x1816f59ef: xor rdi, rsi
    rdi = v4595;

    // 0x1816f59f6: mov rcx, rdi
    rcx = v4606;

    // 0x1816f59fd: mov r9, rdi
    r9 = v4606;

    // 0x1816f5a2f: mov r11, rbx
    r11 = v3931;

    // 0x1816f5a3f: sub rdx, r8
    rdx = v4684;

    // 0x1816f5a49: imul rdx, rdi
    rdx = v4686;

    // 0x1816f5a5d: mov rdi, r10
    rdi = v4486;

    // 0x1816f5a60: xor rdi, rsi
    rdi = v4720;

    // 0x1816f5a67: mov rcx, rdi
    rcx = v4731;

    // 0x1816f5a6e: mov r9, rdi
    r9 = v4731;

    // 0x1816f5aa0: mov r9, rsi
    r9 = v4801;

    // 0x1816f5ab1: mov rdi, r10
    rdi = v4486;

    // 0x1816f5ab4: xor rdi, rsi
    rdi = v4821;

    // 0x1816f5abb: mov rcx, rdi
    rcx = v4832;

    // 0x1816f5ac2: mov r10, rdi
    r10 = v4832;

    // 0x1816f5add: add rdx, r8
    rdx = v4707;

    // 0x1816f5ae0: mov rcx, r10
    rcx = v4872;

    // 0x1816f5b01: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3492;

    // 0x1816f5b08: mov r8, r12
    r8 = v4924;

    // 0x1816f5b0b: xor r8, rdi
    r8 = t1;

    // 0x1816f5b0e: imul r8, rdi
    r8 = t2;

    // 0x1816f5b12: mov rcx, r8
    rcx = v4935;

    // 0x1816f5b15: shr rcx, 0x3c
    rcx = t3;

    // 0x1816f5b19: mov rsi, r8
    rsi = v4935;

    // 0x1816f5b1c: shr rsi, 0x20
    rsi = t4;

    // 0x1816f5b20: shr rsi, cl
    rsi = t5;

    // 0x1816f5b23: add rax, rdx
    rax = v4890;

    // 0x1816f5b26: xor rsi, r8
    rsi = t6;

    // 0x1816f5b29: imul rsi, rdi
    rsi = t7;

    // 0x1816f5b37: mov rdi, r12
    rdi = v4924;

    // 0x1816f5b3a: xor rdi, rdx
    rdi = t8;

    // 0x1816f5b3d: imul rdi, rdx
    rdi = t9;

    // 0x1816f5b41: mov rcx, rdi
    rcx = v4994;

    // 0x1816f5b44: shr rcx, 0x3c
    rcx = t10;

    // 0x1816f5b48: mov r8, rdi
    r8 = v4994;

    // 0x1816f5b4b: shr r8, 0x20
    r8 = t11;

    // 0x1816f5b4f: shr r8, cl
    r8 = t12;

    // 0x1816f5b52: xor r8, rdi
    r8 = t13;

    // 0x1816f5b55: imul r8, rdx
    r8 = t14;

    // 0x1816f5b59: xor r8, rsi
    r8 = t15;

    // 0x1816f5b66: xor rdx, r8
    rdx = t16;

    // 0x1816f5b73: mov r9, r12
    r9 = v4924;

    // 0x1816f5b76: xor r9, r8
    r9 = t17;

    // 0x1816f5b79: imul r9, r8
    r9 = t18;

    // 0x1816f5b7d: mov rcx, r9
    rcx = v5061;

    // 0x1816f5b80: shr rcx, 0x3c
    rcx = t19;

    // 0x1816f5b84: mov rdi, r9
    rdi = v5061;

    // 0x1816f5b87: shr rdi, 0x20
    rdi = t20;

    // 0x1816f5b8b: shr rdi, cl
    rdi = t21;

    // 0x1816f5b8e: xor rdi, r9
    rdi = t22;

    // 0x1816f5b91: imul rdi, r8
    rdi = t23;

    // 0x1816f5b95: xor rdi, rsi
    rdi = t24;

    // 0x1816f5ba2: mov r9, r12
    r9 = v4924;

    // 0x1816f5ba5: xor r9, r8
    r9 = t25;

    // 0x1816f5ba8: imul r9, r8
    r9 = t26;

    // 0x1816f5bac: mov rcx, r9
    rcx = v5119;

    // 0x1816f5baf: shr rcx, 0x3c
    rcx = t27;

    // 0x1816f5bb3: mov r10, r9
    r10 = v5119;

    // 0x1816f5bb6: shr r10, 0x20
    r10 = t28;

    // 0x1816f5bba: shr r10, cl
    r10 = t29;

    // 0x1816f5bc7: xor rcx, rdi
    rcx = t30;

    // 0x1816f5bca: or rcx, rdx
    rcx = t31;

    // 0x1816f5bcd: xor r10, r9
    r10 = t32;

    // 0x1816f5bd0: imul r10, r8
    r10 = t33;

    // 0x1816f5bd4: xor r10, rsi
    r10 = t34;

    // 0x1816f5be1: xor rdx, r10
    rdx = t35;

    // 0x1816f5be4: mov r14, r15
    r14 = v3738;

    // 0x1816f5c0e: or rdx, rcx
    rdx = t36;

    // 0x1816f5c11: setne sil
    rsi = t37;

    // 0x1816f5c15: and esi, dword ptr [rbp - 4]
    rsi = t38;

    // 0x1816f5c26: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3151;

    // 0x1816f5c2a: xor rdi, rdx
    rdi = v5268;

    // 0x1816f5c31: mov rcx, rdi
    rcx = v5279;

    // 0x1816f5c38: mov r10, rdi
    r10 = v5279;

    // 0x1816f5c58: mov rdx, r10
    rdx = v5337;

    // 0x1816f5c5e: sub rdx, r8
    rdx = v5357;

    // 0x1816f5c6b: mov r9, r12
    r9 = v4924;

    // 0x1816f5c6e: xor r9, rdi
    r9 = t39;

    // 0x1816f5c71: imul r9, rdi
    r9 = t40;

    // 0x1816f5c75: mov rcx, r9
    rcx = v5384;

    // 0x1816f5c78: shr rcx, 0x3c
    rcx = t41;

    // 0x1816f5c7c: mov r10, r9
    r10 = v5384;

    // 0x1816f5c7f: shr r10, 0x20
    r10 = t42;

    // 0x1816f5c83: shr r10, cl
    r10 = t43;

    // 0x1816f5c93: xor r10, r9
    r10 = t44;

    // 0x1816f5c96: imul r10, rdi
    r10 = t45;

    // 0x1816f5ca4: mov r9, r12
    r9 = v4924;

    // 0x1816f5ca7: xor r9, rdx
    r9 = t46;

    // 0x1816f5caa: imul r9, rdx
    r9 = t47;

    // 0x1816f5cae: mov rcx, r9
    rcx = v5445;

    // 0x1816f5cb1: shr rcx, 0x3c
    rcx = t48;

    // 0x1816f5cb5: mov rdi, r9
    rdi = v5445;

    // 0x1816f5cb8: shr rdi, 0x20
    rdi = t49;

    // 0x1816f5cbc: shr rdi, cl
    rdi = t50;

    // 0x1816f5cbf: xor rdi, r9
    rdi = t51;

    // 0x1816f5cc2: imul rdi, rdx
    rdi = t52;

    // 0x1816f5cc6: xor r10, rdi
    r10 = t53;

    // 0x1816f5cd3: xor rdx, r10
    rdx = t54;

    // 0x1816f5ce0: mov r11, r12
    r11 = v4924;

    // 0x1816f5ce3: xor r11, r9
    r11 = t55;

    // 0x1816f5ce6: imul r11, r9
    r11 = t56;

    // 0x1816f5cea: mov rcx, r11
    rcx = v5512;

    // 0x1816f5ced: shr rcx, 0x3c
    rcx = t57;

    // 0x1816f5cf1: mov r10, r11
    r10 = v5512;

    // 0x1816f5cf4: shr r10, 0x20
    r10 = t58;

    // 0x1816f5cf8: shr r10, cl
    r10 = t59;

    // 0x1816f5cfb: xor r10, r11
    r10 = t60;

    // 0x1816f5cfe: imul r10, r9
    r10 = t61;

    // 0x1816f5d02: xor r10, rdi
    r10 = t62;

    // 0x1816f5d0f: mov r11, r12
    r11 = v4924;

    // 0x1816f5d12: xor r11, r9
    r11 = t63;

    // 0x1816f5d15: imul r11, r9
    r11 = t64;

    // 0x1816f5d19: mov rcx, r11
    rcx = v5570;

    // 0x1816f5d1c: shr rcx, 0x3c
    rcx = t65;

    // 0x1816f5d20: mov rbx, r11
    rbx = v5570;

    // 0x1816f5d23: shr rbx, 0x20
    rbx = t66;

    // 0x1816f5d27: shr rbx, cl
    rbx = t67;

    // 0x1816f5d34: xor rcx, r10
    rcx = t68;

    // 0x1816f5d37: or rcx, rdx
    rcx = t69;

    // 0x1816f5d3a: xor rbx, r11
    rbx = t70;

    // 0x1816f5d3d: imul rbx, r9
    rbx = t71;

    // 0x1816f5d41: xor rbx, rdi
    rbx = t72;

    // 0x1816f5d4e: xor r9, rbx
    r9 = t73;

    // 0x1816f5d55: mov rdx, r13
    rdx = v3878;

    // 0x1816f5d5b: mov r10, qword ptr [rbp - 0x50]
    r10 = v3761;

    // 0x1816f5d70: add rdx, rax
    rdx = v4964;

    // 0x1816f5d87: or r9, rcx
    r9 = t74;

    // 0x1816f5d8a: sete r15b
    r15 = t75;

    // 0x1816f5d9b: mov r13, qword ptr [rbp - 0x70]
    r13 = v3765;

    // 0x1816f5da3: add r14, r12
    r14 = v4924;

    // 0x1816f5db0: xor r12, r10
    r12 = t76;

    // 0x1816f5db3: imul r12, r10
    r12 = t77;

    // 0x1816f5db7: mov rcx, r12
    rcx = v5746;

    // 0x1816f5dba: shr rcx, 0x3c
    rcx = t78;

    // 0x1816f5dbe: mov rbx, r12
    rbx = v5746;

    // 0x1816f5dc1: shr rbx, 0x20
    rbx = t79;

    // 0x1816f5dc5: shr rbx, cl
    rbx = t80;

    // 0x1816f5dc8: xor rbx, r12
    rbx = t81;

    // 0x1816f5dcb: imul rbx, r10
    rbx = t82;

    // 0x1816f5dcf: xor rbx, rdi
    rbx = t83;

    // 0x1816f5dd2: sub rbx, rax
    rbx = t84;

    // 0x1816f5dd5: sub rbx, r8
    rbx = v5793;

    // 0x1816f5dd8: sub rbx, rsi
    rbx = v5801;

    // 0x1816f5ddb: sub rbx, r11
    rbx = v5809;

    // 0x1816f5de8: add rax, rbx
    rax = t85;

    // 0x1816f5df2: add rdx, r11
    rdx = v5835;

    // 0x1816f5e06: add rcx, rax
    rcx = v5853;

    // 0x1816f5e1b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4464;

    // 0x1816f5e1f: mov rcx, rsi
    rcx = v5890;

    // 0x1816f5e22: mov r8, qword ptr [rbp - 0x78]
    r8 = v3505;

    // 0x1816f5e34: imul rdx, r8
    rdx = t86;

    // 0x1816f5e46: add rdi, rdx
    rdi = v5902;

    // 0x1816f5e49: mov r10, rdi
    r10 = v5912;

    // 0x1816f5e4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5220;

    // 0x1816f5e50: or rdi, qword ptr [rbp - 0x40]
    rdi = v4694;

    // 0x1816f5e54: mov rdx, rdi
    rdx = v5924;

    // 0x1816f5e57: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5661;

    // 0x1816f5e5e: or rdx, rbx
    rdx = v5931;

    // 0x1816f5e61: mov r11, qword ptr [rbp - 0x10]
    r11 = v5308;

    // 0x1816f5e65: or r11, r15
    r11 = v5714;

    // 0x1816f5e6c: mov r9, qword ptr [rbp - 0x18]
    r9 = v4801;

    // 0x1816f5e70: or rdx, r9
    rdx = v5935;

    // 0x1816f5e73: or rdx, r11
    rdx = v5964;

    // 0x1816f5e76: imul r10, rdx
    r10 = v5920;

    // 0x1816f5e7a: mov r11, r10
    r11 = v5978;

    // 0x1816f5e7d: mov r10, qword ptr [rbp - 0x58]
    r10 = v4447;

    // 0x1816f5e84: or rdx, rsi
    rdx = v5971;

    // 0x1816f5e87: mov r12, rsi
    r12 = v5890;

    // 0x1816f5e8a: imul r14, rdx
    r14 = v5729;

    // 0x1816f5e8e: mov rsi, rdx
    rsi = v5993;

    // 0x1816f5e91: add r14, rax
    r14 = v6002;

    // 0x1816f5ea2: imul rax, r8
    rax = t87;

    // 0x1816f5eb4: add rdx, rax
    rdx = v6029;

    // 0x1816f5eb7: add r11, rdx
    r11 = t88;

    // 0x1816f5ebe: mov rax, qword ptr [rbp - 0xe0]
    rax = v4343;

    // 0x1816f5ec9: mov rcx, r10
    rcx = v5986;

    // 0x1816f5ed9: imul rax, rcx
    rax = v6084;

    // 0x1816f5eea: imul rdx, qword ptr [rbp - 0x80]
    rdx = v3531;

    // 0x1816f5efd: imul rax, rcx
    rax = v6115;

    // 0x1816f5f0e: imul rcx, qword ptr [rbp - 0x88]
    rcx = v3544;

    // 0x1816f5f27: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4041;

    // 0x1816f5f2f: add rdx, qword ptr [rbp - 0x90]
    rdx = v3557;

    // 0x1816f5f48: add rdx, rax
    rdx = v6164;

    // 0x1816f5f4f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3648;

    // 0x1816f5f56: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3570;

    // 0x1816f5f5d: sub rax, rcx
    rax = t89;

    // 0x1816f5f60: or r15, rbx
    r15 = v5933;

    // 0x1816f5f63: mov r14, rbx
    r14 = v5933;

    // 0x1816f5f71: add rax, rcx
    rax = v6193;

    // 0x1816f5f85: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3663;

    // 0x1816f5f9e: add r10, qword ptr [rbp - 0x100]
    r10 = v3583;

    // 0x1816f5fa9: imul r10, rsi
    r10 = v6260;

    // 0x1816f5fad: add r10, rax
    r10 = v6279;

    // 0x1816f5fba: imul rax, rsi
    rax = v6291;

    // 0x1816f5fcb: imul rcx, qword ptr [rbp - 0x98]
    rcx = v3596;

    // 0x1816f5fe7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3609;

    // 0x1816f5ff2: or rdi, r9
    rdi = v5924;

    // 0x1816f5ff5: or rdi, r12
    rdi = v6337;

    // 0x1816f5ff8: mov r13, r12
    r13 = v6000;

    // 0x1816f5ffb: imul rdi, rbx
    rdi = v6331;

    // 0x1816f6009: mov rsi, rdi
    rsi = v6353;

    // 0x1816f601d: mov r8, qword ptr [rbp - 0x48]
    r8 = v3151;

    // 0x1816f6021: mov r9, r8
    r9 = v6375;

    // 0x1816f6024: xor r9, r12
    r9 = v6373;

    // 0x1816f602b: mov rcx, r9
    rcx = v6386;

    // 0x1816f6032: mov rdx, r9
    rdx = v6386;

    // 0x1816f6049: xor r8, r9
    r8 = v6422;

    // 0x1816f6050: mov rcx, r8
    rcx = v6431;

    // 0x1816f6057: mov rax, r8
    rax = v6431;

    // 0x1816f60b0: mov rax, rbx
    rax = v6331;

    // 0x1816f60c2: add rsi, rcx
    rsi = v6365;

    // 0x1816f60c5: sub rax, rcx
    rax = v6541;

    // 0x1816f60cc: add rax, rsi
    rax = v6553;

    // 0x1816f60e3: or r8, qword ptr [rbp - 0x118]
    r8 = v3036;

    // 0x1816f60ea: or r8, r14
    r8 = v6605;

    // 0x1816f60ed: or r8, qword ptr [rbp - 0x50]
    r8 = v6612;

    // 0x1816f60f1: mov rax, qword ptr [rbp - 0x110]
    rax = v3622;

    // 0x1816f60f8: mov r14, qword ptr [rbp - 0x108]
    r14 = v3847;

    // 0x1816f60ff: sub rax, r14
    rax = v6626;

    // 0x1816f6102: imul r8, rax
    r8 = v6630;

    // 0x1816f6106: add r8, r14
    r8 = v6638;

    // 0x1816f6117: mov rbx, rax
    rbx = v6652;

    // 0x1816f611a: mov rax, r14
    rax = v6628;

    // 0x1816f6130: mov r11, qword ptr [rbp - 0x30]
    r11 = v4041;

    // 0x1816f6158: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3138;

    // 0x1816f615f: add r12, r14
    r12 = v6662;

    // 0x1816f6162: mov r15, r13
    r15 = v6351;

    // 0x1816f6169: mov r13, r12
    r13 = v6732;

    // 0x1816f616c: add rbx, r15
    rbx = v6742;

    // 0x1816f6188: mov rax, rdx
    rax = v6803;

    // 0x1816f618f: or r9, rax
    r9 = v6813;

    // 0x1816f61b0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1816f61b7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5865;

    // 0x1816f61be: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6008;

    // 0x1816f61c6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6047;

    // 0x1816f61ce: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6100;

    // 0x1816f61d6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6131;

    // 0x1816f61e4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6172;

    // 0x1816f61ef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6227;

    // 0x1816f6204: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6307;

    // 0x1816f6212: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6573;

    // 0x1816f623e: add rdx, rax
    rdx = v7068;

    // 0x1816f6241: sub r14, r15
    r14 = v6662;

    // 0x1816f6244: add rdx, r14
    rdx = v7083;

    // 0x1816f6247: mov r9, qword ptr [rbp - 0x40]
    r9 = v4694;

    // 0x1816f624f: add r15, rdx
    r15 = v7101;

    // 0x1816f6252: sub r13, r15
    r13 = v6746;

    // 0x1816f6255: add r14, r11
    r14 = v6668;

    // 0x1816f6269: mov r15, qword ptr [rbp - 0x20]
    r15 = v4464;

    // 0x1816f6271: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4872;

    // 0x1816f6278: sub rsi, rax
    rsi = v7145;

    // 0x1816f6288: mov r10, qword ptr [rbp - 0x18]
    r10 = v4801;

    // 0x1816f6290: add rcx, rax
    rcx = v7141;

    // 0x1816f629d: sub rsi, rcx
    rsi = v7179;

    // 0x1816f62a0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5220;

    // 0x1816f62a8: mov rax, qword ptr [rbp - 0x60]
    rax = v5337;

    // 0x1816f62ac: sub rax, rcx
    rax = v7195;

    // 0x1816f62af: sub rax, rsi
    rax = v7197;

    // 0x1816f62b2: mov rdi, rax
    rdi = v7205;

    // 0x1816f62c2: mov rdi, r15
    rdi = v7139;

    // 0x1816f62dd: add r8, r15
    r8 = v7233;

    // 0x1816f62e0: imul r8, r9
    r8 = v7235;

    // 0x1816f62e4: mov r11, r13
    r11 = v7113;

    // 0x1816f62eb: sub r14, r11
    r14 = v7121;

    // 0x1816f62ee: sub r14, rdx
    r14 = v7253;

    // 0x1816f62f5: or r10, rbx
    r10 = v7189;

    // 0x1816f62f8: mov r9, r10
    r9 = v7273;

    // 0x1816f6313: mov r9, qword ptr [rbp - 0x10]
    r9 = v5308;

    // 0x1816f631b: sub r15, r10
    r15 = v7288;

    // 0x1816f632f: mov r12, qword ptr [rbp - 0x90]
    r12 = v6203;

    // 0x1816f6336: or r9, r12
    r9 = v7336;

    // 0x1816f6339: sub r13, r11
    r13 = v7113;

    // 0x1816f633c: sub r13, r14
    r13 = v7345;

    // 0x1816f6343: add rdx, qword ptr [rbp - 0x48]
    rdx = v6748;

    // 0x1816f6347: add rdx, r11
    rdx = v7249;

    // 0x1816f634a: add rdx, r14
    rdx = v7269;

    // 0x1816f634d: add rdx, r13
    rdx = v7361;

    // 0x1816f6350: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x1816f6368: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7410;

    // 0x1816f637a: imul r9, qword ptr [rbp - 0x120]
    r9 = v3635;

    // 0x1816f6389: add rcx, qword ptr [rbp - 0xc8]
    rcx = v3479;

    // 0x1816f6390: add rcx, rsi
    rcx = v7441;

    // 0x1816f63a0: add rdx, rax
    rdx = v7459;

    // 0x1816f63aa: add rdi, qword ptr [rbp - 0x128]
    rdi = v3518;

    // 0x1816f63b1: sub r15, rbx
    r15 = v7314;

    // 0x1816f63c8: add r8, r10
    r8 = v7516;

    // 0x1816f63cb: add r8, rbx
    r8 = v7524;

    // 0x1816f63ce: add r8, rax
    r8 = v7532;

    // 0x1816f63e2: mov r12, r11
    r12 = v7397;

    // 0x1816f63ec: pop rbp
    rbp = v2057;

    // 0x18039890b: mov rsp, r12
    rsp = v7566;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6917;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6930;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6943;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6956;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6969;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6982;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6283;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7006;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7019;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6642;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7389;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7426;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039891b: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t90;
    *(uint8_t*)0x7fff001fee4e = t91;
    *(uint8_t*)0x7fff001fee4d = t92;
    *(uint8_t*)0x7fff001fee4c = t93;
    *(uint8_t*)0x7fff001fee4b = t94;
    *(uint8_t*)0x7fff001fee4a = t95;
    *(uint8_t*)0x7fff001fee49 = t96;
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
    *(uint8_t*)0x7fff001fee7f = t97;
    *(uint8_t*)0x7fff001fee7e = t98;
    *(uint8_t*)0x7fff001fee7d = t99;
    *(uint8_t*)0x7fff001fee7c = t100;
    *(uint8_t*)0x7fff001fee7b = t101;
    *(uint8_t*)0x7fff001fee7a = t102;
    *(uint8_t*)0x7fff001fee79 = t103;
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
    *(uint8_t*)0x7fff001fee27 = t104;
    *(uint8_t*)0x7fff001fee26 = t105;
    *(uint8_t*)0x7fff001fee25 = t106;
    *(uint8_t*)0x7fff001fee24 = t107;
    *(uint8_t*)0x7fff001fee23 = t108;
    *(uint8_t*)0x7fff001fee22 = t109;
    *(uint8_t*)0x7fff001fee21 = t110;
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
    *(uint8_t*)0x7fff001feebf = t111;
    *(uint8_t*)0x7fff001feebe = t112;
    *(uint8_t*)0x7fff001feebd = t113;
    *(uint8_t*)0x7fff001feebc = t114;
    *(uint8_t*)0x7fff001feebb = t115;
    *(uint8_t*)0x7fff001feeba = t116;
    *(uint8_t*)0x7fff001feeb9 = t117;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t118;
    *(uint8_t*)0x7fff001feec6 = t119;
    *(uint8_t*)0x7fff001feec5 = t120;
    *(uint8_t*)0x7fff001feec4 = t121;
    *(uint8_t*)0x7fff001feec3 = t122;
    *(uint8_t*)0x7fff001feec2 = t123;
    *(uint8_t*)0x7fff001feec1 = t124;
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
    *(uint8_t*)0x7fff001feee7 = t125;
    *(uint8_t*)0x7fff001feee6 = t126;
    *(uint8_t*)0x7fff001feee5 = t127;
    *(uint8_t*)0x7fff001feee4 = t128;
    *(uint8_t*)0x7fff001feee3 = t129;
    *(uint8_t*)0x7fff001feee2 = t130;
    *(uint8_t*)0x7fff001feee1 = t131;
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
    *(uint8_t*)0x7fff001feeff = t132;
    *(uint8_t*)0x7fff001feefe = t133;
    *(uint8_t*)0x7fff001feefd = t134;
    *(uint8_t*)0x7fff001feefc = t135;
    *(uint8_t*)0x7fff001feefb = t136;
    *(uint8_t*)0x7fff001feefa = t137;
    *(uint8_t*)0x7fff001feef9 = t138;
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
    *(uint8_t*)0x7fff001fef0f = t139;
    *(uint8_t*)0x7fff001fef0e = t140;
    *(uint8_t*)0x7fff001fef0d = t141;
    *(uint8_t*)0x7fff001fef0c = t142;
    *(uint8_t*)0x7fff001fef0b = t143;
    *(uint8_t*)0x7fff001fef0a = t144;
    *(uint8_t*)0x7fff001fef09 = t145;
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
    *(uint8_t*)0x7fff001fef37 = t146;
    *(uint8_t*)0x7fff001fef36 = t147;
    *(uint8_t*)0x7fff001fef35 = t148;
    *(uint8_t*)0x7fff001fef34 = t149;
    *(uint8_t*)0x7fff001fef33 = t150;
    *(uint8_t*)0x7fff001fef32 = t151;
    *(uint8_t*)0x7fff001fef31 = t152;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t153;
    *(uint8_t*)0x7fff001fef66 = t154;
    *(uint8_t*)0x7fff001fef65 = t155;
    *(uint8_t*)0x7fff001fef64 = t156;
    *(uint8_t*)0x7fff001fef63 = t157;
    *(uint8_t*)0x7fff001fef62 = t158;
    *(uint8_t*)0x7fff001fef61 = t159;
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
    *(uint8_t*)0x7fff001fef7f = t160;
    *(uint8_t*)0x7fff001fef7e = t161;
    *(uint8_t*)0x7fff001fef7d = t162;
    *(uint8_t*)0x7fff001fef7c = t163;
    *(uint8_t*)0x7fff001fef7b = t164;
    *(uint8_t*)0x7fff001fef7a = t165;
    *(uint8_t*)0x7fff001fef79 = t166;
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
    *(uint8_t*)0x7fff001fefbf = t167;
    *(uint8_t*)0x7fff001fefbe = t168;
    *(uint8_t*)0x7fff001fefbd = t169;
    *(uint8_t*)0x7fff001fefbc = t170;
    *(uint8_t*)0x7fff001fefbb = t171;
    *(uint8_t*)0x7fff001fefba = t172;
    *(uint8_t*)0x7fff001fefb9 = t173;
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

    // 0x1803c516f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181131e4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181131e5d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181131e72: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x3d;
    *(uint8_t*)0x7fff001fefe6 = 0xde;
    *(uint8_t*)0x7fff001fefe5 = 0x63;
    *(uint8_t*)0x7fff001fefe4 = 0xee;
    *(uint8_t*)0x7fff001fefe3 = 0xf5;
    *(uint8_t*)0x7fff001fefe2 = 0xbf;
    *(uint8_t*)0x7fff001fefe1 = 0x19;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816f53d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816f53fc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1214f491527d3d54;

    // 0x1816f5447: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x1816f545f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2835;

    // 0x1816f5466: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x1816f5494: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3004;

    // 0x1816f54a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcd19ab16c25f6527;

    // 0x1816f54aa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3036;

    // 0x1816f54bd: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcd19ab16c25f6528;

    // 0x1816f54c3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3066;

    // 0x1816f54de: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3090;

    // 0x1816f54f2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3119;

    // 0x1816f5501: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3138;

    // 0x1816f550b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1816f557d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f5594: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3151;

    // 0x1816f55ba: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3273;

    // 0x1816f55ca: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f55f8: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x1816f560f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f561c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0x5e;
    *(uint8_t*)0x7fff001fed6d = 0xc6;
    *(uint8_t*)0x7fff001fed6c = 0xf3;
    *(uint8_t*)0x7fff001fed6b = 0x54;
    *(uint8_t*)0x7fff001fed6a = 0xa5;
    *(uint8_t*)0x7fff001fed69 = 0xdd;
    *(uint64_t*)0x7fff001fed68 = v3479;

    // 0x1816f5627: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t174;
    *(uint8_t*)0x7fff001fed5e = t175;
    *(uint8_t*)0x7fff001fed5d = t176;
    *(uint8_t*)0x7fff001fed5c = t177;
    *(uint8_t*)0x7fff001fed5b = t178;
    *(uint8_t*)0x7fff001fed5a = t179;
    *(uint8_t*)0x7fff001fed59 = t180;
    *(uint64_t*)0x7fff001fed58 = v3492;

    // 0x1816f5632: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t181;
    *(uint8_t*)0x7fff001fedbe = t182;
    *(uint8_t*)0x7fff001fedbd = t183;
    *(uint8_t*)0x7fff001fedbc = t184;
    *(uint8_t*)0x7fff001fedbb = t185;
    *(uint8_t*)0x7fff001fedba = t186;
    *(uint8_t*)0x7fff001fedb9 = t187;
    *(uint64_t*)0x7fff001fedb8 = v3505;

    // 0x1816f563a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3518;

    // 0x1816f5645: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t188;
    *(uint8_t*)0x7fff001fedb6 = t189;
    *(uint8_t*)0x7fff001fedb5 = t190;
    *(uint8_t*)0x7fff001fedb4 = t191;
    *(uint8_t*)0x7fff001fedb3 = t192;
    *(uint8_t*)0x7fff001fedb2 = t193;
    *(uint8_t*)0x7fff001fedb1 = t194;
    *(uint64_t*)0x7fff001fedb0 = v3531;

    // 0x1816f5650: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t195;
    *(uint8_t*)0x7fff001fedae = t196;
    *(uint8_t*)0x7fff001fedad = t197;
    *(uint8_t*)0x7fff001fedac = t198;
    *(uint8_t*)0x7fff001fedab = t199;
    *(uint8_t*)0x7fff001fedaa = t200;
    *(uint8_t*)0x7fff001feda9 = t201;
    *(uint64_t*)0x7fff001feda8 = v3544;

    // 0x1816f565e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3557;

    // 0x1816f566c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t202;
    *(uint8_t*)0x7fff001fed46 = t203;
    *(uint8_t*)0x7fff001fed45 = t204;
    *(uint8_t*)0x7fff001fed44 = t205;
    *(uint8_t*)0x7fff001fed43 = t206;
    *(uint8_t*)0x7fff001fed42 = t207;
    *(uint8_t*)0x7fff001fed41 = t208;
    *(uint64_t*)0x7fff001fed40 = v3570;

    // 0x1816f567a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t209;
    *(uint8_t*)0x7fff001fed36 = t210;
    *(uint8_t*)0x7fff001fed35 = t211;
    *(uint8_t*)0x7fff001fed34 = t212;
    *(uint8_t*)0x7fff001fed33 = t213;
    *(uint8_t*)0x7fff001fed32 = t214;
    *(uint8_t*)0x7fff001fed31 = t215;
    *(uint64_t*)0x7fff001fed30 = v3583;

    // 0x1816f5688: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t216;
    *(uint8_t*)0x7fff001fed9e = t217;
    *(uint8_t*)0x7fff001fed9d = t218;
    *(uint8_t*)0x7fff001fed9c = t219;
    *(uint8_t*)0x7fff001fed9b = t220;
    *(uint8_t*)0x7fff001fed9a = t221;
    *(uint8_t*)0x7fff001fed99 = t222;
    *(uint64_t*)0x7fff001fed98 = v3596;

    // 0x1816f5696: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3609;

    // 0x1816f56a4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t223;
    *(uint8_t*)0x7fff001fed26 = t224;
    *(uint8_t*)0x7fff001fed25 = t225;
    *(uint8_t*)0x7fff001fed24 = t226;
    *(uint8_t*)0x7fff001fed23 = t227;
    *(uint8_t*)0x7fff001fed22 = t228;
    *(uint8_t*)0x7fff001fed21 = t229;
    *(uint64_t*)0x7fff001fed20 = v3622;

    // 0x1816f56b2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t230;
    *(uint8_t*)0x7fff001fed16 = t231;
    *(uint8_t*)0x7fff001fed15 = t232;
    *(uint8_t*)0x7fff001fed14 = t233;
    *(uint8_t*)0x7fff001fed13 = t234;
    *(uint8_t*)0x7fff001fed12 = t235;
    *(uint8_t*)0x7fff001fed11 = t236;
    *(uint64_t*)0x7fff001fed10 = v3635;

    // 0x1816f56c0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3648;

    // 0x1816f56d5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3663;

    // 0x1816f56e4: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1816f5724: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x63b84436aa220a46;

    // 0x1816f5739: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3765;

    // 0x1816f5757: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3761;

    // 0x1816f576c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3847;

    // 0x1816f58a9: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x86;
    *(uint8_t*)0x7fff001fed96 = 0x8c;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0xf8;
    *(uint8_t*)0x7fff001fed93 = 0xee;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0xc6;
    *(uint64_t*)0x7fff001fed90 = v4194;

    // 0x1816f58d2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4245;

    // 0x1816f58e0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4041;

    // 0x1816f591b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4343;

    // 0x1816f5965: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9123d1a0b4ba8bf;

    // 0x1816f596b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4447;

    // 0x1816f597c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4464;

    // 0x1816f5a45: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4694;

    // 0x1816f5a8f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9bd17481740a5d0d;

    // 0x1816f5aa3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4801;

    // 0x1816f5ad6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x9;
    *(uint8_t*)0x7fff001fed4e = 0x6c;
    *(uint8_t*)0x7fff001fed4d = 0x2b;
    *(uint8_t*)0x7fff001fed4c = 0xd9;
    *(uint8_t*)0x7fff001fed4b = 0xe9;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0xc4;
    *(uint64_t*)0x7fff001fed48 = v4872;

    // 0x1816f5c04: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5220;

    // 0x1816f5c15: and esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t237;

    // 0x1816f5c45: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5308;

    // 0x1816f5c54: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xde;
    *(uint8_t*)0x7fff001fedd6 = 0xee;
    *(uint8_t*)0x7fff001fedd5 = 0xc4;
    *(uint8_t*)0x7fff001fedd4 = 0xb0;
    *(uint8_t*)0x7fff001fedd3 = 0x7;
    *(uint8_t*)0x7fff001fedd2 = 0xd7;
    *(uint8_t*)0x7fff001fedd1 = 0xe6;
    *(uint64_t*)0x7fff001fedd0 = v5337;

    // 0x1816f5d58: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0xd7;

    // 0x1816f5d65: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5661;

    // 0x1816f5e09: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x10;
    *(uint8_t*)0x7fff001fee0e = 0xb1;
    *(uint8_t*)0x7fff001fee0d = 0x61;
    *(uint8_t*)0x7fff001fee0c = 0xd3;
    *(uint8_t*)0x7fff001fee0b = 0xf2;
    *(uint8_t*)0x7fff001fee0a = 0xbc;
    *(uint8_t*)0x7fff001fee09 = 0x94;
    *(uint64_t*)0x7fff001fee08 = v5865;

    // 0x1816f5e68: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5944;

    // 0x1816f5e94: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t238;
    *(uint8_t*)0x7fff001fedde = t239;
    *(uint8_t*)0x7fff001feddd = t240;
    *(uint8_t*)0x7fff001feddc = t241;
    *(uint8_t*)0x7fff001feddb = t242;
    *(uint8_t*)0x7fff001fedda = t243;
    *(uint8_t*)0x7fff001fedd9 = t244;
    *(uint64_t*)0x7fff001fedd8 = v6008;

    // 0x1816f5eba: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t245;
    *(uint8_t*)0x7fff001fedbe = t246;
    *(uint8_t*)0x7fff001fedbd = t247;
    *(uint8_t*)0x7fff001fedbc = t248;
    *(uint8_t*)0x7fff001fedbb = t249;
    *(uint8_t*)0x7fff001fedba = t250;
    *(uint8_t*)0x7fff001fedb9 = t251;
    *(uint64_t*)0x7fff001fedb8 = v6047;

    // 0x1816f5eef: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t252;
    *(uint8_t*)0x7fff001fedb6 = t253;
    *(uint8_t*)0x7fff001fedb5 = t254;
    *(uint8_t*)0x7fff001fedb4 = t255;
    *(uint8_t*)0x7fff001fedb3 = t256;
    *(uint8_t*)0x7fff001fedb2 = t257;
    *(uint8_t*)0x7fff001fedb1 = t258;
    *(uint64_t*)0x7fff001fedb0 = v6100;

    // 0x1816f5f16: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t259;
    *(uint8_t*)0x7fff001fedae = t260;
    *(uint8_t*)0x7fff001fedad = t261;
    *(uint8_t*)0x7fff001fedac = t262;
    *(uint8_t*)0x7fff001fedab = t263;
    *(uint8_t*)0x7fff001fedaa = t264;
    *(uint8_t*)0x7fff001feda9 = t265;
    *(uint64_t*)0x7fff001feda8 = v6131;

    // 0x1816f5f4b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6172;

    // 0x1816f5f6a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6203;

    // 0x1816f5f74: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t266;
    *(uint8_t*)0x7fff001fed8e = t267;
    *(uint8_t*)0x7fff001fed8d = t268;
    *(uint8_t*)0x7fff001fed8c = t269;
    *(uint8_t*)0x7fff001fed8b = t270;
    *(uint8_t*)0x7fff001fed8a = t271;
    *(uint8_t*)0x7fff001fed89 = t272;
    *(uint64_t*)0x7fff001fed88 = v6227;

    // 0x1816f5fa5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6006;

    // 0x1816f5fd3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t273;
    *(uint8_t*)0x7fff001fed9e = t274;
    *(uint8_t*)0x7fff001fed9d = t275;
    *(uint8_t*)0x7fff001fed9c = t276;
    *(uint8_t*)0x7fff001fed9b = t277;
    *(uint8_t*)0x7fff001fed9a = t278;
    *(uint8_t*)0x7fff001fed99 = t279;
    *(uint64_t*)0x7fff001fed98 = v6307;

    // 0x1816f60cf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v6573;

    // 0x1816f616f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6748;

    // 0x1816f6175: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1816f617d: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1816f619c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f61ae: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f61bb: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x10;
    *(uint8_t*)0x7fff001fee46 = 0xb1;
    *(uint8_t*)0x7fff001fee45 = 0x61;
    *(uint8_t*)0x7fff001fee44 = 0xd3;
    *(uint8_t*)0x7fff001fee43 = 0xf2;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v6904;

    // 0x1816f61c2: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v6917;

    // 0x1816f61ca: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t287;
    *(uint8_t*)0x7fff001fee7e = t288;
    *(uint8_t*)0x7fff001fee7d = t289;
    *(uint8_t*)0x7fff001fee7c = t290;
    *(uint8_t*)0x7fff001fee7b = t291;
    *(uint8_t*)0x7fff001fee7a = t292;
    *(uint8_t*)0x7fff001fee79 = t293;
    *(uint64_t*)0x7fff001fee78 = v6930;

    // 0x1816f61d2: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t294;
    *(uint8_t*)0x7fff001feebe = t295;
    *(uint8_t*)0x7fff001feebd = t296;
    *(uint8_t*)0x7fff001feebc = t297;
    *(uint8_t*)0x7fff001feebb = t298;
    *(uint8_t*)0x7fff001feeba = t299;
    *(uint8_t*)0x7fff001feeb9 = t300;
    *(uint64_t*)0x7fff001feeb8 = v6943;

    // 0x1816f61dd: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t301;
    *(uint8_t*)0x7fff001feec6 = t302;
    *(uint8_t*)0x7fff001feec5 = t303;
    *(uint8_t*)0x7fff001feec4 = t304;
    *(uint8_t*)0x7fff001feec3 = t305;
    *(uint8_t*)0x7fff001feec2 = t306;
    *(uint8_t*)0x7fff001feec1 = t307;
    *(uint64_t*)0x7fff001feec0 = v6956;

    // 0x1816f61e8: mov qword ptr [rcx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6969;

    // 0x1816f61f6: mov qword ptr [rcx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t308;
    *(uint8_t*)0x7fff001feee6 = t309;
    *(uint8_t*)0x7fff001feee5 = t310;
    *(uint8_t*)0x7fff001feee4 = t311;
    *(uint8_t*)0x7fff001feee3 = t312;
    *(uint8_t*)0x7fff001feee2 = t313;
    *(uint8_t*)0x7fff001feee1 = t314;
    *(uint64_t*)0x7fff001feee0 = v6982;

    // 0x1816f61fd: mov qword ptr [rcx + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t315;
    *(uint8_t*)0x7fff001feefe = t316;
    *(uint8_t*)0x7fff001feefd = t317;
    *(uint8_t*)0x7fff001feefc = t318;
    *(uint8_t*)0x7fff001feefb = t319;
    *(uint8_t*)0x7fff001feefa = t320;
    *(uint8_t*)0x7fff001feef9 = t321;
    *(uint64_t*)0x7fff001feef8 = v6283;

    // 0x1816f620b: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t322;
    *(uint8_t*)0x7fff001fef0e = t323;
    *(uint8_t*)0x7fff001fef0d = t324;
    *(uint8_t*)0x7fff001fef0c = t325;
    *(uint8_t*)0x7fff001fef0b = t326;
    *(uint8_t*)0x7fff001fef0a = t327;
    *(uint8_t*)0x7fff001fef09 = t328;
    *(uint64_t*)0x7fff001fef08 = v7006;

    // 0x1816f6219: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7019;

    // 0x1816f6220: mov qword ptr [rcx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t329;
    *(uint8_t*)0x7fff001fef7e = t330;
    *(uint8_t*)0x7fff001fef7d = t331;
    *(uint8_t*)0x7fff001fef7c = t332;
    *(uint8_t*)0x7fff001fef7b = t333;
    *(uint8_t*)0x7fff001fef7a = t334;
    *(uint8_t*)0x7fff001fef79 = t335;
    *(uint64_t*)0x7fff001fef78 = v6642;

    // 0x1816f6357: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7389;

    // 0x1816f6382: mov qword ptr [r11 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t336;
    *(uint8_t*)0x7fff001fefbe = t337;
    *(uint8_t*)0x7fff001fefbd = t338;
    *(uint8_t*)0x7fff001fefbc = t339;
    *(uint8_t*)0x7fff001fefbb = t340;
    *(uint8_t*)0x7fff001fefba = t341;
    *(uint8_t*)0x7fff001fefb9 = t342;
    *(uint64_t*)0x7fff001fefb8 = v7426;

    // 0x1816f63a3: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9b;
    *(uint8_t*)0x7fff001fefde = 0xd9;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0xc4;
    *(uint8_t*)0x7fff001fefdb = 0x73;
    *(uint8_t*)0x7fff001fefda = 0xa8;
    *(uint8_t*)0x7fff001fefd9 = 0x5a;
    *(uint64_t*)0x7fff001fefd8 = v7467;

    // 0x18039890e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x180398913;

    // 0x18039891b: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x18039891d;

    // 0x1730: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
