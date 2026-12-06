# Devirtualized pseudocode — chain bdll_1803eb5cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb5cf` |
| seed | `0x3066ac42918f4615` |
| insns_emulated | `1161` |
| expected_insns | `1069` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 1162 |
| stmts after lifting | 2209 |
| constant-only writes before fold | 1415 |
| constant-only writes after fold  | 1415 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x4c7c2f6db5e44054
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2824 + v2864)
    t3 = (v2887 - v2877)
    t4 = (v2897 + v2889)
    t5 = (v2920 + v2877)
    t6 = (v2934 * v2792)
    t7 = (v2936 + v2053)
    t8 = (v2807 - v2805)
    t9 = (v2970 - v2961)
   t10 = (v2978 + v2986)
   t11 = (v3085 - v2998)
   t12 = (v3087 - v2961)
   t13 = (v3095 + v2986)
   t14 = (v2988 - v2998)
   t15 = (v3298 + v2998)
   t16 = (v3290 - v3111)
   t17 = (v3306 + v3111)
   t18 = (v3322 + v3330)
   t19 = concat(extract<63:8>(v2247), 0x1)
   t20 = (v3735 - v2885)
   t21 = (v4299 - v4297)
   t22 = (v4309 - v4290)
   t23 = (v4311 + v4319)
   t24 = (v4337 - v4331)
   t25 = (v4339 - v4290)
   t26 = (v4347 + v4319)
   t27 = (v4321 - v4331)
   t28 = (v4371 + v4331)
   t29 = (v4363 - v4387)
   t30 = (v4379 + v4387)
   t31 = (v4399 + v4407)
   t32 = (v4642 + v4301)
   t33 = (v4649 - v4633)
   t34 = (v4665 + v4657)
   t35 = (v4633 + v4675)
   t36 = (v4335 - v4679)
   t37 = (v4689 + v4681)
   t38 = (v4701 + v4301)
   t39 = (v4708 - v4633)
   t40 = (v4716 - v4675)
   t41 = (v4724 - v4732)
   t42 = (v4744 + v4736)
   t43 = (v4679 + v2968)
   t44 = (v4754 + v4732)
   t45 = (v4762 + v4781)
   t46 = -(v6752)
   t47 = (v6768 - v6752)
   t48 = (v6770 - v6764)
   t49 = (v6786 + v6764)
   t50 = (v6752 + v6790)
   t51 = (v6754 - v6790)
   t52 = -(v6790)
   t53 = (v6828 + v6852)
   t54 = (v6844 - v6852)
   t55 = (v6910 * v6912)
   t56 = (v6912 * v6926)
   t57 = (v6932 + v6968)
   t58 = (v6958 - v6968)
   t59 = (v6950 - v6968)
   t60 = (v7013 + v7037)
   t61 = (v7029 - v7037)
   t62 = (v7093 * v7095)
   t63 = (v7127 * v7095)
   t64 = (v7095 * v7107)
   t65 = (v7145 + v7137)
   t66 = -(v7155)
   t67 = (v7159 + v7133)
   t68 = (v7137 + v3949)
   t69 = (v7115 + v7155)
   t70 = (v7177 - v7155)
   t71 = (v7185 - v7155)
   t72 = (v7193 + v7217)
   t73 = (v7167 - v7217)
   t74 = (v7209 - v7217)
   t75 = (v7259 + v7251)
   t76 = (v7269 + v7285)
   t77 = (v7277 - v7285)
   t78 = (v7424 * v7426)
   t79 = (v7458 * v7426)
   t80 = (v7472 + v7464)
   t81 = (v7464 + v2864)
   t82 = (v7426 * v7438)
   t83 = -(v7610)
   t84 = (v7614 + v7490)
   t85 = (v7482 - v7610)
   t86 = (v7610 + v7640)
   t87 = (v7622 - v7640)
   t88 = (v7446 + v7644)
   t89 = (v7474 - v7644)
   t90 = (v7678 + v7704)
   t91 = (v7694 - v7704)
   t92 = (v8355 * v8353)
   t93 = (v8361 >> 0x20)
   t94 = (v8370 >> 0x3c)
   t95 = (v8363 >> (zext<64>(extract<7:0>(v8372)) & 0x3f))
   t96 = (v8379 ^ v8357)
   t97 = (v8386 * v8353)
   t98 = (v8393 ^ v8351)
   t99 = (v8404 * v8397)
  t100 = (v8410 ^ v8406)
  t101 = (v8397 * v8427)
  t102 = (v8433 ^ v8429)
  t103 = (v8452 * v8349)
  t104 = extract<127:64>((zext<?>(v8452) * zext<?>(v8349)))
  t105 = extract<63:0>(bvudiv(concat(v8455, v8454), zext<?>(v8241)))
  t106 = extract<63:0>(bvurem(concat(v8455, v8454), zext<?>(v8241)))
  t107 = extract<63:56>(v2059)
  t108 = extract<55:48>(v2059)
  t109 = extract<47:40>(v2059)
  t110 = extract<39:32>(v2059)
  t111 = extract<31:24>(v2059)
  t112 = extract<23:16>(v2059)
  t113 = extract<15:8>(v2059)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2056)
  t122 = extract<55:48>(v2056)
  t123 = extract<47:40>(v2056)
  t124 = extract<39:32>(v2056)
  t125 = extract<31:24>(v2056)
  t126 = extract<23:16>(v2056)
  t127 = extract<15:8>(v2056)
  t128 = extract<63:56>(v2048)
  t129 = extract<55:48>(v2048)
  t130 = extract<47:40>(v2048)
  t131 = extract<39:32>(v2048)
  t132 = extract<31:24>(v2048)
  t133 = extract<23:16>(v2048)
  t134 = extract<15:8>(v2048)
  t135 = extract<63:56>(v2049)
  t136 = extract<55:48>(v2049)
  t137 = extract<47:40>(v2049)
  t138 = extract<39:32>(v2049)
  t139 = extract<31:24>(v2049)
  t140 = extract<23:16>(v2049)
  t141 = extract<15:8>(v2049)
  t142 = extract<63:56>(v2055)
  t143 = extract<55:48>(v2055)
  t144 = extract<47:40>(v2055)
  t145 = extract<39:32>(v2055)
  t146 = extract<31:24>(v2055)
  t147 = extract<23:16>(v2055)
  t148 = extract<15:8>(v2055)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2051)
  t157 = extract<55:48>(v2051)
  t158 = extract<47:40>(v2051)
  t159 = extract<39:32>(v2051)
  t160 = extract<31:24>(v2051)
  t161 = extract<23:16>(v2051)
  t162 = extract<15:8>(v2051)
  t163 = extract<63:56>(v2247)
  t164 = extract<55:48>(v2247)
  t165 = extract<47:40>(v2247)
  t166 = extract<39:32>(v2247)
  t167 = extract<31:24>(v2247)
  t168 = extract<23:16>(v2247)
  t169 = extract<15:8>(v2247)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2057)
  t185 = extract<55:48>(v2057)
  t186 = extract<47:40>(v2057)
  t187 = extract<39:32>(v2057)
  t188 = extract<31:24>(v2057)
  t189 = extract<23:16>(v2057)
  t190 = extract<15:8>(v2057)
  t191 = extract<63:56>(v2792)
  t192 = extract<55:48>(v2792)
  t193 = extract<47:40>(v2792)
  t194 = extract<39:32>(v2792)
  t195 = extract<31:24>(v2792)
  t196 = extract<23:16>(v2792)
  t197 = extract<15:8>(v2792)
  t198 = extract<63:56>(v2807)
  t199 = extract<55:48>(v2807)
  t200 = extract<47:40>(v2807)
  t201 = extract<39:32>(v2807)
  t202 = extract<31:24>(v2807)
  t203 = extract<23:16>(v2807)
  t204 = extract<15:8>(v2807)
  t205 = extract<63:56>(v2864)
  t206 = extract<55:48>(v2864)
  t207 = extract<47:40>(v2864)
  t208 = extract<39:32>(v2864)
  t209 = extract<31:24>(v2864)
  t210 = extract<23:16>(v2864)
  t211 = extract<15:8>(v2864)
  t212 = extract<63:56>(v2940)
  t213 = extract<55:48>(v2940)
  t214 = extract<47:40>(v2940)
  t215 = extract<39:32>(v2940)
  t216 = extract<31:24>(v2940)
  t217 = extract<23:16>(v2940)
  t218 = extract<15:8>(v2940)
  t219 = extract<63:56>(v3160)
  t220 = extract<55:48>(v3160)
  t221 = extract<47:40>(v3160)
  t222 = extract<39:32>(v3160)
  t223 = extract<31:24>(v3160)
  t224 = extract<23:16>(v3160)
  t225 = extract<15:8>(v3160)
  t226 = extract<63:56>(v3186)
  t227 = extract<55:48>(v3186)
  t228 = extract<47:40>(v3186)
  t229 = extract<39:32>(v3186)
  t230 = extract<31:24>(v3186)
  t231 = extract<23:16>(v3186)
  t232 = extract<15:8>(v3186)
  t233 = extract<63:56>(v3212)
  t234 = extract<55:48>(v3212)
  t235 = extract<47:40>(v3212)
  t236 = extract<39:32>(v3212)
  t237 = extract<31:24>(v3212)
  t238 = extract<23:16>(v3212)
  t239 = extract<15:8>(v3212)
  t240 = extract<63:56>(v3225)
  t241 = extract<55:48>(v3225)
  t242 = extract<47:40>(v3225)
  t243 = extract<39:32>(v3225)
  t244 = extract<31:24>(v3225)
  t245 = extract<23:16>(v3225)
  t246 = extract<15:8>(v3225)
  t247 = extract<63:56>(v3238)
  t248 = extract<55:48>(v3238)
  t249 = extract<47:40>(v3238)
  t250 = extract<39:32>(v3238)
  t251 = extract<31:24>(v3238)
  t252 = extract<23:16>(v3238)
  t253 = extract<15:8>(v3238)
  t254 = extract<63:56>(v3264)
  t255 = extract<55:48>(v3264)
  t256 = extract<47:40>(v3264)
  t257 = extract<39:32>(v3264)
  t258 = extract<31:24>(v3264)
  t259 = extract<23:16>(v3264)
  t260 = extract<15:8>(v3264)
  t261 = extract<63:56>(v6876)
  t262 = extract<55:48>(v6876)
  t263 = extract<47:40>(v6876)
  t264 = extract<39:32>(v6876)
  t265 = extract<31:24>(v6876)
  t266 = extract<23:16>(v6876)
  t267 = extract<15:8>(v6876)
  t268 = extract<63:56>(v7072)
  t269 = extract<55:48>(v7072)
  t270 = extract<47:40>(v7072)
  t271 = extract<39:32>(v7072)
  t272 = extract<31:24>(v7072)
  t273 = extract<23:16>(v7072)
  t274 = extract<15:8>(v7072)
  t275 = extract<63:56>(v7309)
  t276 = extract<55:48>(v7309)
  t277 = extract<47:40>(v7309)
  t278 = extract<39:32>(v7309)
  t279 = extract<31:24>(v7309)
  t280 = extract<23:16>(v7309)
  t281 = extract<15:8>(v7309)
  t282 = extract<63:56>(v7403)
  t283 = extract<55:48>(v7403)
  t284 = extract<47:40>(v7403)
  t285 = extract<39:32>(v7403)
  t286 = extract<31:24>(v7403)
  t287 = extract<23:16>(v7403)
  t288 = extract<15:8>(v7403)
  t289 = extract<63:56>(v7730)
  t290 = extract<55:48>(v7730)
  t291 = extract<47:40>(v7730)
  t292 = extract<39:32>(v7730)
  t293 = extract<31:24>(v7730)
  t294 = extract<23:16>(v7730)
  t295 = extract<15:8>(v7730)
  t296 = extract<63:56>(v7767)
  t297 = extract<55:48>(v7767)
  t298 = extract<47:40>(v7767)
  t299 = extract<39:32>(v7767)
  t300 = extract<31:24>(v7767)
  t301 = extract<23:16>(v7767)
  t302 = extract<15:8>(v7767)
  t303 = extract<63:56>(v8277)
  t304 = extract<55:48>(v8277)
  t305 = extract<47:40>(v8277)
  t306 = extract<39:32>(v8277)
  t307 = extract<31:24>(v8277)
  t308 = extract<23:16>(v8277)
  t309 = extract<15:8>(v8277)
  t310 = extract<63:56>(v8235)
  t311 = extract<55:48>(v8235)
  t312 = extract<47:40>(v8235)
  t313 = extract<39:32>(v8235)
  t314 = extract<31:24>(v8235)
  t315 = extract<23:16>(v8235)
  t316 = extract<15:8>(v8235)
  t317 = extract<63:56>(v8269)
  t318 = extract<55:48>(v8269)
  t319 = extract<47:40>(v8269)
  t320 = extract<39:32>(v8269)
  t321 = extract<31:24>(v8269)
  t322 = extract<23:16>(v8269)
  t323 = extract<15:8>(v8269)
  t324 = (v8263 & v8412)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800d726c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a5833b: mov rbp, rsp
    rbp = v2770;

    // 0x180a58345: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180a58351: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180a58359: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180a58368: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180a5838a: setb bl
    rbx = t1;

    // 0x180a5839f: mov rcx, rax
    rcx = v2860;

    // 0x180a583a2: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a583b1: add rdx, rax
    rdx = t2;

    // 0x180a583bb: mov rsi, r15
    rsi = v2885;

    // 0x180a583be: sub rsi, rdx
    rsi = t3;

    // 0x180a583cb: add r13, rsi
    r13 = t4;

    // 0x180a583ce: mov rsi, rcx
    rsi = v2862;

    // 0x180a583d5: imul r13, rcx
    r13 = v2899;

    // 0x180a583d9: add r13, rdx
    r13 = t5;

    // 0x180a583ea: imul rcx, rdi
    rcx = t6;

    // 0x180a583ee: add rcx, qword ptr [r12 + 0x138]
    rcx = t7;

    // 0x180a5840a: mov rdi, r10
    rdi = v2805;

    // 0x180a5840d: sub r8, r10
    r8 = t8;

    // 0x180a58410: sub r8, rdx
    r8 = t9;

    // 0x180a5841d: add r8, r11
    r8 = t10;

    // 0x180a58420: mov r14, r8
    r14 = v2988;

    // 0x180a58423: imul r14, rsi
    r14 = v2996;

    // 0x180a58451: mov rsi, r15
    rsi = v2885;

    // 0x180a5845f: mov rcx, r12
    rcx = v2673;

    // 0x180a58462: mov r12, rsi
    r12 = v3053;

    // 0x180a58465: sub r12, r14
    r12 = t11;

    // 0x180a58468: sub r12, rdx
    r12 = t12;

    // 0x180a5846b: add r12, r11
    r12 = t13;

    // 0x180a5846e: imul r12, rax
    r12 = v3103;

    // 0x180a58485: mov rax, rcx
    rax = v3083;

    // 0x180a5848c: mov rcx, qword ptr [rcx]
    rcx = v2710;

    // 0x180a58493: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180a5849e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180a584a6: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180a584bf: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180a584ca: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180a584d8: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180a584e6: mov r11, qword ptr [rax + 0x170]
    r11 = v2411;

    // 0x180a584f1: mov rax, qword ptr [rax + 0x178]
    rax = v2057;

    // 0x180a5850a: sub r8, r14
    r8 = t14;

    // 0x180a58510: add rdx, r14
    rdx = t15;

    // 0x180a58513: sub r8, r12
    r8 = t16;

    // 0x180a58516: add rdx, r12
    rdx = t17;

    // 0x180a58519: imul r8, rsi
    r8 = v3314;

    // 0x180a5851d: add rdx, r8
    rdx = t18;

    // 0x180a58541: mov r14, rax
    r14 = v3344;

    // 0x180a5855c: or r8, r14
    r8 = v3361;

    // 0x180a5855f: mov r14, rax
    r14 = v3344;

    // 0x180a58562: mov rdi, rax
    rdi = v3344;

    // 0x180a5858a: or rdx, rcx
    rdx = v3463;

    // 0x180a5858d: mov r11, qword ptr [rbp - 8]
    r11 = v3038;

    // 0x180a58591: or bl, r11b
    rbx = t19;

    // 0x180a58594: mov r8, r15
    r8 = v2885;

    // 0x180a5859d: imul r8, rbx
    r8 = v3497;

    // 0x180a585af: mov r12, rax
    r12 = v3344;

    // 0x180a585c9: or r13, r12
    r13 = v3522;

    // 0x180a585cc: mov r12, rdi
    r12 = v3425;

    // 0x180a585ea: or r14, r12
    r14 = v3611;

    // 0x180a58621: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3173;

    // 0x180a58635: mov r13, rsi
    r13 = v3132;

    // 0x180a58638: imul r8, rsi
    r8 = v3678;

    // 0x180a5863f: imul r14, rsi
    r14 = v3642;

    // 0x180a58647: mov rax, qword ptr [rbp - 0x68]
    rax = v3212;

    // 0x180a5864b: sub rax, r15
    rax = t20;

    // 0x180a5864e: mov r12, qword ptr [rbp - 0x10]
    r12 = v2862;

    // 0x180a58655: or r10, rsi
    r10 = v3132;

    // 0x180a58658: imul r10, rax
    r10 = v3737;

    // 0x180a58693: imul rdx, rsi
    rdx = v3793;

    // 0x180a586ab: mov rax, r15
    rax = v2885;

    // 0x180a586c1: imul rcx, rbx
    rcx = v3863;

    // 0x180a586eb: imul r8, rsi
    r8 = v3902;

    // 0x180a58737: imul r8, rsi
    r8 = v3977;

    // 0x180a5874c: mov r8, rdi
    r8 = v3686;

    // 0x180a58789: imul rdx, r12
    rdx = v4060;

    // 0x180a587a6: imul rcx, r11
    rcx = v4099;

    // 0x180a587ca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3251;

    // 0x180a587de: imul r10, r11
    r10 = v4183;

    // 0x180a587e2: mov rdi, r11
    rdi = v3486;

    // 0x180a58816: imul rbx, rsi
    rbx = v4224;

    // 0x180a5881d: add r10, rbx
    r10 = v4253;

    // 0x180a58820: imul r8, rsi
    r8 = v4154;

    // 0x180a58835: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2968;

    // 0x180a58839: mov r14, qword ptr [rbp - 0x30]
    r14 = v3264;

    // 0x180a5883d: sub r14, rbx
    r14 = t21;

    // 0x180a58840: mov r8, r14
    r8 = v4301;

    // 0x180a58843: sub r8, rdx
    r8 = t22;

    // 0x180a58850: add r8, rax
    r8 = t23;

    // 0x180a58853: mov rcx, r8
    rcx = v4321;

    // 0x180a58856: imul rcx, r12
    rcx = v4329;

    // 0x180a5885a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3053;

    // 0x180a5885e: mov r10, r11
    r10 = v4335;

    // 0x180a58861: sub r10, rcx
    r10 = t24;

    // 0x180a58864: sub r10, rdx
    r10 = t25;

    // 0x180a58867: add r10, rax
    r10 = t26;

    // 0x180a5886a: sub r8, rcx
    r8 = t27;

    // 0x180a58870: add rdx, rcx
    rdx = t28;

    // 0x180a58873: imul r10, rdi
    r10 = v4355;

    // 0x180a58877: sub r8, r10
    r8 = t29;

    // 0x180a5887a: add rdx, r10
    rdx = t30;

    // 0x180a5887d: imul r8, rsi
    r8 = v4391;

    // 0x180a58881: add rdx, r8
    rdx = t31;

    // 0x180a5888e: mov rdx, qword ptr [rax + rdx]
    rdx = v3815;

    // 0x180a588a0: mov rcx, rdx
    rcx = v4421;

    // 0x180a588a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3344;

    // 0x180a588aa: lea r8, [rdx + rbx]
    r8 = v4421;

    // 0x180a588b1: lea r10, [rdx + rbx]
    r10 = v4421;

    // 0x180a588bc: mov rax, rdx
    rax = v4421;

    // 0x180a588e0: mov rax, r15
    rax = v4544;

    // 0x180a588e3: imul rax, r12
    rax = v4552;

    // 0x180a58912: imul r8, rdi
    r8 = v4593;

    // 0x180a58936: add rax, r14
    rax = t32;

    // 0x180a58939: sub rax, rdx
    rax = t33;

    // 0x180a58946: add rcx, rax
    rcx = t34;

    // 0x180a58949: imul rcx, r12
    rcx = v4667;

    // 0x180a5894d: lea rbx, [rdx + rcx]
    rbx = t35;

    // 0x180a58951: sub r11, rbx
    r11 = t36;

    // 0x180a5895e: add rax, r11
    rax = t37;

    // 0x180a5896e: add rsi, r14
    rsi = t38;

    // 0x180a58971: sub rsi, rdx
    rsi = t39;

    // 0x180a58974: sub rsi, rcx
    rsi = t40;

    // 0x180a58977: imul rax, rdi
    rax = v4691;

    // 0x180a5897b: sub rsi, rax
    rsi = t41;

    // 0x180a58988: add rcx, rsi
    rcx = t42;

    // 0x180a5898b: add rbx, qword ptr [rbp - 0x18]
    rbx = t43;

    // 0x180a5898f: add rbx, rax
    rbx = t44;

    // 0x180a58996: imul rcx, r13
    rcx = v4746;

    // 0x180a5899a: add rbx, rcx
    rbx = t45;

    // 0x180a589a7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3251;

    // 0x180a589ab: mov rax, rdi
    rax = v4795;

    // 0x180a589ae: xor rax, rdx
    rax = v4793;

    // 0x180a589b5: mov rcx, rax
    rcx = v4806;

    // 0x180a589bc: mov rsi, rax
    rsi = v4806;

    // 0x180a589c9: mov r14, rsi
    r14 = v4835;

    // 0x180a589d6: mov rsi, rdi
    rsi = v4795;

    // 0x180a589d9: mov r8, rdi
    r8 = v4795;

    // 0x180a589dc: xor rsi, rax
    rsi = v4844;

    // 0x180a589e3: mov rcx, rsi
    rcx = v4857;

    // 0x180a589ea: mov rdi, rsi
    rdi = v4857;

    // 0x180a58a09: mov rdx, r8
    rdx = v4848;

    // 0x180a58a0c: mov r11, r8
    r11 = v4848;

    // 0x180a58a0f: xor rdx, rax
    rdx = v4901;

    // 0x180a58a16: mov rcx, rdx
    rcx = v4914;

    // 0x180a58a1d: mov rsi, rdx
    rsi = v4914;

    // 0x180a58a48: mov rdx, r11
    rdx = v4905;

    // 0x180a58a4b: xor rdx, rax
    rdx = v4970;

    // 0x180a58a52: mov rcx, rdx
    rcx = v4981;

    // 0x180a58a59: mov rsi, rdx
    rsi = v4981;

    // 0x180a58a7a: imul r15, r13
    r15 = v4623;

    // 0x180a58aa7: mov r8, r11
    r8 = v4905;

    // 0x180a58aaa: xor r8, rax
    r8 = v5085;

    // 0x180a58ab1: mov rcx, r8
    rcx = v5096;

    // 0x180a58ab8: mov r14, r8
    r14 = v5096;

    // 0x180a58af5: mov rbx, rax
    rbx = v5163;

    // 0x180a58b09: mov rax, r8
    rax = v5157;

    // 0x180a58b0c: xor rax, rdx
    rax = v5183;

    // 0x180a58b13: mov rcx, rax
    rcx = v5194;

    // 0x180a58b1a: mov rdi, rax
    rdi = v5194;

    // 0x180a58b31: mov r10, r8
    r10 = v5157;

    // 0x180a58b34: mov r14, r8
    r14 = v5157;

    // 0x180a58b37: xor r10, rax
    r10 = v5230;

    // 0x180a58b3e: mov rcx, r10
    rcx = v5243;

    // 0x180a58b45: mov r8, r10
    r8 = v5243;

    // 0x180a58b67: mov rdx, r14
    rdx = v5234;

    // 0x180a58b6a: xor rdx, rax
    rdx = v5294;

    // 0x180a58b71: mov rcx, rdx
    rcx = v5305;

    // 0x180a58b78: mov r10, rdx
    r10 = v5305;

    // 0x180a58baa: mov r15, qword ptr [rbp - 0x10]
    r15 = v2862;

    // 0x180a58bbe: sub rdx, rsi
    rdx = v5385;

    // 0x180a58bcc: imul rdx, r8
    rdx = v5387;

    // 0x180a58be0: mov r10, r14
    r10 = v5234;

    // 0x180a58bea: xor r10, r8
    r10 = v5421;

    // 0x180a58bf1: mov rcx, r10
    rcx = v5443;

    // 0x180a58bf8: mov rbx, r10
    rbx = v5443;

    // 0x180a58bff: shr rbx, cl
    rbx = v5458;

    // 0x180a58c29: mov rbx, rcx
    rbx = v5513;

    // 0x180a58c3d: mov r8, r14
    r8 = v5234;

    // 0x180a58c40: xor r8, rax
    r8 = v5533;

    // 0x180a58c47: mov rcx, r8
    rcx = v5544;

    // 0x180a58c4e: mov r10, r8
    r10 = v5544;

    // 0x180a58c62: add rdx, rsi
    rdx = v5408;

    // 0x180a58c79: add r15, rdx
    r15 = v5591;

    // 0x180a58c86: mov rdx, r11
    rdx = v5153;

    // 0x180a58c89: xor rdx, rax
    rdx = v5629;

    // 0x180a58c90: mov rcx, rdx
    rcx = v5640;

    // 0x180a58c97: mov rdi, rdx
    rdi = v5640;

    // 0x180a58cab: mov r10, r11
    r10 = v5153;

    // 0x180a58cae: xor r10, r8
    r10 = v5669;

    // 0x180a58cb5: mov rcx, r10
    rcx = v5680;

    // 0x180a58cbc: mov rbx, r10
    rbx = v5680;

    // 0x180a58cee: mov r8, r11
    r8 = v5153;

    // 0x180a58cf1: xor r8, rdx
    r8 = v5747;

    // 0x180a58cf8: mov rcx, r8
    rcx = v5758;

    // 0x180a58cff: mov r10, r8
    r10 = v5758;

    // 0x180a58d20: mov rsi, qword ptr [rbp - 8]
    rsi = v3038;

    // 0x180a58d44: imul r8, rdx
    r8 = v5838;

    // 0x180a58d58: mov r10, r11
    r10 = v5153;

    // 0x180a58d5b: mov r14, r11
    r14 = v5153;

    // 0x180a58d62: xor r10, rax
    r10 = v5872;

    // 0x180a58d69: mov rcx, r10
    rcx = v5896;

    // 0x180a58d70: mov rbx, r10
    rbx = v5896;

    // 0x180a58d99: mov r11, rcx
    r11 = v5967;

    // 0x180a58da6: mov rbx, r14
    rbx = v5876;

    // 0x180a58da9: xor rbx, r10
    rbx = v5971;

    // 0x180a58db0: mov rcx, rbx
    rcx = v5982;

    // 0x180a58db7: mov rax, rbx
    rax = v5982;

    // 0x180a58de1: mov r12, qword ptr [rbp - 0x38]
    r12 = v3344;

    // 0x180a58de5: mov rbx, r12
    rbx = v6056;

    // 0x180a58de8: xor rbx, r10
    rbx = v6054;

    // 0x180a58def: mov rcx, rbx
    rcx = v6067;

    // 0x180a58df6: mov rdx, rbx
    rdx = v6067;

    // 0x180a58e1e: mov r10, r12
    r10 = v6056;

    // 0x180a58e21: xor r10, rax
    r10 = v6117;

    // 0x180a58e28: mov rcx, r10
    rcx = v6128;

    // 0x180a58e2f: mov rbx, r10
    rbx = v6128;

    // 0x180a58e5a: mov rdx, r12
    rdx = v6056;

    // 0x180a58e5d: xor rdx, rax
    rdx = v6184;

    // 0x180a58e64: mov rcx, rdx
    rcx = v6195;

    // 0x180a58e6b: mov r14, rdx
    r14 = v6195;

    // 0x180a58e93: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3706;

    // 0x180a58e9a: lea rax, [r8 + rdi]
    rax = v5859;

    // 0x180a58eb6: imul rdx, r9
    rdx = v6278;

    // 0x180a58ecb: mov r14, r12
    r14 = v6056;

    // 0x180a58ece: xor r12, r9
    r12 = v6312;

    // 0x180a58ed5: mov rcx, r12
    rcx = v6323;

    // 0x180a58edc: mov r13, r12
    r13 = v6323;

    // 0x180a58f0f: mov r12, rsi
    r12 = v6393;

    // 0x180a58f1c: xor r14, r9
    r14 = v6402;

    // 0x180a58f23: mov rcx, r14
    rcx = v6411;

    // 0x180a58f2a: mov rsi, r14
    rsi = v6411;

    // 0x180a58f45: mov rcx, rsi
    rcx = v6451;

    // 0x180a58f4e: sub rcx, rdi
    rcx = v6479;

    // 0x180a58f79: mov r9, r12
    r9 = v6400;

    // 0x180a58f7c: add rcx, rsi
    rcx = v6531;

    // 0x180a58f7f: mov r8, rcx
    r8 = v6545;

    // 0x180a58f89: mov rax, qword ptr [rbp - 0xa8]
    rax = v5395;

    // 0x180a58f90: mov rcx, rax
    rcx = v6566;

    // 0x180a58f93: mov r13, qword ptr [rbp - 0x10]
    r13 = v5846;

    // 0x180a58f9a: mov r15, qword ptr [rbp - 0x98]
    r15 = v5513;

    // 0x180a58fa1: mov rdx, r15
    rdx = v6579;

    // 0x180a58fa4: or rdx, rcx
    rdx = v6572;

    // 0x180a58fae: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6286;

    // 0x180a58fb5: or rcx, r12
    rcx = v6603;

    // 0x180a58fb8: or rcx, r15
    rcx = v6610;

    // 0x180a58fc5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5163;

    // 0x180a58fda: add rdx, r12
    rdx = v6632;

    // 0x180a58fdd: imul rdx, rax
    rdx = v6634;

    // 0x180a59000: or r15, rax
    r15 = v6566;

    // 0x180a59003: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3199;

    // 0x180a59007: mov rax, qword ptr [rbp - 0xc0]
    rax = v5234;

    // 0x180a5900e: sub rdx, rax
    rdx = v6697;

    // 0x180a59011: mov r10, r11
    r10 = v6013;

    // 0x180a59014: or rcx, r11
    rcx = v6617;

    // 0x180a5901f: add rdx, rax
    rdx = v6699;

    // 0x180a59026: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3160;

    // 0x180a5902d: sub rax, rdx
    rax = t46;

    // 0x180a59030: mov rcx, r15
    rcx = v6690;

    // 0x180a59033: imul rcx, rax
    rcx = v6754;

    // 0x180a59037: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3225;

    // 0x180a5903e: sub rsi, rdx
    rsi = t47;

    // 0x180a59041: sub rsi, rcx
    rsi = t48;

    // 0x180a59044: imul rsi, r13
    rsi = v6778;

    // 0x180a59048: add rsi, rcx
    rsi = t49;

    // 0x180a5904b: add rdx, rsi
    rdx = t50;

    // 0x180a5904e: sub rax, rsi
    rax = t51;

    // 0x180a59051: neg rsi
    rsi = t52;

    // 0x180a59054: mov rcx, rsi
    rcx = v6814;

    // 0x180a5905b: add rdx, rcx
    rdx = v6798;

    // 0x180a5905e: sub rax, rcx
    rax = v6806;

    // 0x180a59061: sub rsi, rcx
    rsi = v6814;

    // 0x180a59064: imul rax, rbx
    rax = v6836;

    // 0x180a59068: add rdx, rax
    rdx = t53;

    // 0x180a5906b: sub rsi, rax
    rsi = t54;

    // 0x180a59072: add rsi, rdx
    rsi = v6856;

    // 0x180a59075: mov r14, qword ptr [rbp - 0x70]
    r14 = v3083;

    // 0x180a5908e: mov r8, qword ptr [rbp - 0x100]
    r8 = v2792;

    // 0x180a59095: imul rcx, r8
    rcx = t55;

    // 0x180a59099: mov rdx, rdi
    rdx = v6626;

    // 0x180a590a0: mov rsi, rdx
    rsi = v6920;

    // 0x180a590b1: add rsi, rcx
    rsi = v6914;

    // 0x180a590b8: imul r8, r11
    r8 = t56;

    // 0x180a590bc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2940;

    // 0x180a590c3: add rcx, rdx
    rcx = v6948;

    // 0x180a590c6: add r8, rdx
    r8 = v6944;

    // 0x180a590c9: mov rax, qword ptr [rbp - 0xa0]
    rax = v6583;

    // 0x180a590d0: imul rax, rcx
    rax = v6950;

    // 0x180a590d4: add rsi, rax
    rsi = t57;

    // 0x180a590d7: sub r8, rax
    r8 = t58;

    // 0x180a590da: sub rcx, rax
    rcx = t59;

    // 0x180a590dd: mov rax, r8
    rax = v6980;

    // 0x180a590e8: add rsi, rax
    rsi = v6972;

    // 0x180a590eb: sub rcx, rax
    rcx = v6988;

    // 0x180a590ee: sub r8, rax
    r8 = v6980;

    // 0x180a590f1: imul rcx, rbx
    rcx = v7021;

    // 0x180a590f5: add rsi, rcx
    rsi = t60;

    // 0x180a590f8: sub r8, rcx
    r8 = t61;

    // 0x180a59103: add r8, rsi
    r8 = v7041;

    // 0x180a59118: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3186;

    // 0x180a5911f: imul rsi, r11
    rsi = t62;

    // 0x180a59123: mov rax, rdi
    rax = v6626;

    // 0x180a59134: mov rcx, rax
    rcx = v7103;

    // 0x180a5913b: add rcx, rsi
    rcx = v7097;

    // 0x180a59146: imul rdx, r11
    rdx = t63;

    // 0x180a5914a: imul r11, r8
    r11 = t64;

    // 0x180a5914e: add rdx, rax
    rdx = v7129;

    // 0x180a59151: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3987;

    // 0x180a59158: add r8, rdx
    r8 = t65;

    // 0x180a5915b: imul r8, r15
    r8 = v7147;

    // 0x180a5915f: sub rax, r8
    rax = t66;

    // 0x180a59162: add rax, r11
    rax = t67;

    // 0x180a59165: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5153;

    // 0x180a59169: add rsi, rdx
    rsi = v7137;

    // 0x180a5916c: add rdx, qword ptr [rbp - 0xe0]
    rdx = t68;

    // 0x180a59173: add rcx, r8
    rcx = t69;

    // 0x180a59176: sub rsi, r8
    rsi = t70;

    // 0x180a59179: sub rdx, r8
    rdx = t71;

    // 0x180a5917c: imul rsi, r13
    rsi = v7201;

    // 0x180a59180: add rcx, rsi
    rcx = t72;

    // 0x180a59183: sub rax, rsi
    rax = t73;

    // 0x180a59186: sub rdx, rsi
    rdx = t74;

    // 0x180a59189: mov rsi, rax
    rsi = v7229;

    // 0x180a59190: sub rdx, rsi
    rdx = v7237;

    // 0x180a5919d: add r8, rdx
    r8 = t75;

    // 0x180a591a0: add rcx, rsi
    rcx = v7221;

    // 0x180a591a3: sub rax, rsi
    rax = v7229;

    // 0x180a591a6: imul r8, rbx
    r8 = v7261;

    // 0x180a591aa: add rcx, r8
    rcx = t76;

    // 0x180a591ad: sub rax, r8
    rax = t77;

    // 0x180a591b4: add rax, rcx
    rax = v7289;

    // 0x180a591be: mov rax, qword ptr [rbp - 0x60]
    rax = v6733;

    // 0x180a591d7: mov r10, qword ptr [rbp - 0x38]
    r10 = v3344;

    // 0x180a591df: mov rdx, rdi
    rdx = v6626;

    // 0x180a591f8: add r8, rcx
    r8 = v7347;

    // 0x180a591ff: add r10, qword ptr [rbp - 0x68]
    r10 = v3212;

    // 0x180a59207: add rdx, r10
    rdx = v7377;

    // 0x180a5920a: mov r9, qword ptr [rbp - 8]
    r9 = v6711;

    // 0x180a5920e: imul rdx, r9
    rdx = v7389;

    // 0x180a59212: add rdx, r8
    rdx = v7399;

    // 0x180a5922a: mov r13, qword ptr [rbp - 0x110]
    r13 = v3238;

    // 0x180a59231: imul rdx, r13
    rdx = t78;

    // 0x180a59235: mov r8, rdi
    r8 = v6626;

    // 0x180a59246: mov rcx, r8
    rcx = v7434;

    // 0x180a5924d: add rcx, rdx
    rcx = v7428;

    // 0x180a59258: imul rax, r13
    rax = t79;

    // 0x180a5925c: add rax, r8
    rax = v7460;

    // 0x180a5925f: mov r14, qword ptr [rbp - 0x30]
    r14 = v4421;

    // 0x180a59263: add r14, rax
    r14 = t80;

    // 0x180a59266: add rax, qword ptr [rbp - 0x118]
    rax = t81;

    // 0x180a5926d: imul r13, rsi
    r13 = t82;

    // 0x180a59286: mov rdx, rdi
    rdx = v6626;

    // 0x180a59289: or r9, rdi
    r9 = v7397;

    // 0x180a592b0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5153;

    // 0x180a592d5: add rdx, rsi
    rdx = v7558;

    // 0x180a592d8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4234;

    // 0x180a592dc: add rsi, rdx
    rsi = v7585;

    // 0x180a592df: imul rsi, r15
    rsi = v7587;

    // 0x180a592e7: imul r15, r14
    r15 = v7474;

    // 0x180a592eb: sub r8, r15
    r8 = t83;

    // 0x180a592ee: add r8, r13
    r8 = t84;

    // 0x180a592f1: sub rax, r15
    rax = t85;

    // 0x180a592f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5846;

    // 0x180a592f8: imul rax, rsi
    rax = v7630;

    // 0x180a592fc: lea r10, [r15 + rax]
    r10 = t86;

    // 0x180a59300: sub r8, rax
    r8 = t87;

    // 0x180a59303: add rcx, r10
    rcx = t88;

    // 0x180a59306: sub r14, r10
    r14 = t89;

    // 0x180a59309: mov rax, r8
    rax = v7646;

    // 0x180a5930c: mov r10, qword ptr [rbp - 0x80]
    r10 = v6709;

    // 0x180a59314: add rcx, rax
    rcx = v7654;

    // 0x180a59317: sub r14, rax
    r14 = v7662;

    // 0x180a5931a: sub r8, rax
    r8 = v7646;

    // 0x180a5931d: mov r13, qword ptr [rbp - 0x28]
    r13 = v6286;

    // 0x180a59321: imul r14, r13
    r14 = v7686;

    // 0x180a59325: add rcx, r14
    rcx = t90;

    // 0x180a59328: sub r8, r14
    r8 = t91;

    // 0x180a5932b: mov r14, qword ptr [rbp - 0x78]
    r14 = v6543;

    // 0x180a59333: add r8, rcx
    r8 = v7708;

    // 0x180a59336: mov r15, qword ptr [rbp - 0x70]
    r15 = v3083;

    // 0x180a5934b: imul rax, qword ptr [rbp - 8]
    rax = v7751;

    // 0x180a5935d: imul rcx, qword ptr [rbp - 0x120]
    rcx = v2807;

    // 0x180a5936c: add rdi, r9
    rdi = v7548;

    // 0x180a5936f: sub r12, qword ptr [rbp - 0x20]
    r12 = v6657;

    // 0x180a59380: imul rax, rsi
    rax = v7800;

    // 0x180a59394: mov rcx, r10
    rcx = v7672;

    // 0x180a5939b: or rcx, rsi
    rcx = v7638;

    // 0x180a593af: mov r10, qword ptr [rbp - 0x48]
    r10 = v3251;

    // 0x180a593b3: add r10, rdx
    r10 = v7577;

    // 0x180a593b6: add r9, rdx
    r9 = v7845;

    // 0x180a593b9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7595;

    // 0x180a593bd: add rdi, rdx
    rdi = v7870;

    // 0x180a593c6: imul rcx, r10
    rcx = v7880;

    // 0x180a593e0: imul rdx, r13
    rdx = v7910;

    // 0x180a593e4: add rdi, rdx
    rdi = v7934;

    // 0x180a593ee: add r10, rdi
    r10 = v7938;

    // 0x180a593f8: mov r9, qword ptr [rbp - 0x40]
    r9 = v3147;

    // 0x180a593fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6451;

    // 0x180a59406: sub rcx, rbx
    rcx = v7981;

    // 0x180a59409: mov rdx, rcx
    rdx = v7989;

    // 0x180a59423: add rdx, rbx
    rdx = v8009;

    // 0x180a5942a: add rdx, rcx
    rdx = v8011;

    // 0x180a5946a: sub r12, r8
    r12 = v7812;

    // 0x180a5947a: imul rcx, r13
    rcx = v8099;

    // 0x180a59492: add r11, qword ptr [rbp - 0x58]
    r11 = v3173;

    // 0x180a5949d: add r11, qword ptr [rbp - 0x20]
    r11 = v8141;

    // 0x180a594a4: add r11, r8
    r11 = v8157;

    // 0x180a594aa: add r11, rdx
    r11 = v8173;

    // 0x180a594c1: mov r12, r15
    r12 = v7738;

    // 0x180a594cb: pop rbp
    rbp = v2057;

    // 0x180391d35: mov rsp, r12
    rsp = v8207;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6876;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7072;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7309;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7328;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7403;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7730;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7767;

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
    rax = v7958;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8251;

    // 0x18014a178: mov rax, rcx
    rax = v8249;

    // 0x18014a185: mov rsi, rcx
    rsi = v8249;

    // 0x18014a188: imul rsi, r11
    rsi = t92;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8357;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t93;

    // 0x18014a193: mov rcx, rsi
    rcx = v8357;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t94;

    // 0x18014a19a: shr rdx, cl
    rdx = t95;

    // 0x18014a19d: xor rdx, rsi
    rdx = t96;

    // 0x18014a1a0: imul rdx, r11
    rdx = t97;

    // 0x18014a1a4: xor rdx, rax
    rdx = t98;

    // 0x18014a1b1: imul rax, rdx
    rax = t99;

    // 0x18014a1bf: xor rcx, rax
    rcx = t100;

    // 0x18014a1d1: imul rdx, rax
    rdx = t101;

    // 0x18014a1df: xor rsi, rdx
    rsi = t102;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8412;

    // 0x18014a1ea: mov rax, r11
    rax = v8442;

    // 0x18014a1ed: mul r10
    rax = t103;
    rdx = t104;

    // 0x18014a1f0: div r8
    rax = t105;
    rdx = t106;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee7f = t114;
    *(uint8_t*)0x7fff001fee7e = t115;
    *(uint8_t*)0x7fff001fee7d = t116;
    *(uint8_t*)0x7fff001fee7c = t117;
    *(uint8_t*)0x7fff001fee7b = t118;
    *(uint8_t*)0x7fff001fee7a = t119;
    *(uint8_t*)0x7fff001fee79 = t120;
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
    *(uint8_t*)0x7fff001fee27 = t121;
    *(uint8_t*)0x7fff001fee26 = t122;
    *(uint8_t*)0x7fff001fee25 = t123;
    *(uint8_t*)0x7fff001fee24 = t124;
    *(uint8_t*)0x7fff001fee23 = t125;
    *(uint8_t*)0x7fff001fee22 = t126;
    *(uint8_t*)0x7fff001fee21 = t127;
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
    *(uint8_t*)0x7fff001feebf = t128;
    *(uint8_t*)0x7fff001feebe = t129;
    *(uint8_t*)0x7fff001feebd = t130;
    *(uint8_t*)0x7fff001feebc = t131;
    *(uint8_t*)0x7fff001feebb = t132;
    *(uint8_t*)0x7fff001feeba = t133;
    *(uint8_t*)0x7fff001feeb9 = t134;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t135;
    *(uint8_t*)0x7fff001feec6 = t136;
    *(uint8_t*)0x7fff001feec5 = t137;
    *(uint8_t*)0x7fff001feec4 = t138;
    *(uint8_t*)0x7fff001feec3 = t139;
    *(uint8_t*)0x7fff001feec2 = t140;
    *(uint8_t*)0x7fff001feec1 = t141;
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
    *(uint8_t*)0x7fff001feee7 = t142;
    *(uint8_t*)0x7fff001feee6 = t143;
    *(uint8_t*)0x7fff001feee5 = t144;
    *(uint8_t*)0x7fff001feee4 = t145;
    *(uint8_t*)0x7fff001feee3 = t146;
    *(uint8_t*)0x7fff001feee2 = t147;
    *(uint8_t*)0x7fff001feee1 = t148;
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
    *(uint8_t*)0x7fff001feeff = t149;
    *(uint8_t*)0x7fff001feefe = t150;
    *(uint8_t*)0x7fff001feefd = t151;
    *(uint8_t*)0x7fff001feefc = t152;
    *(uint8_t*)0x7fff001feefb = t153;
    *(uint8_t*)0x7fff001feefa = t154;
    *(uint8_t*)0x7fff001feef9 = t155;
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
    *(uint8_t*)0x7fff001fef0f = t156;
    *(uint8_t*)0x7fff001fef0e = t157;
    *(uint8_t*)0x7fff001fef0d = t158;
    *(uint8_t*)0x7fff001fef0c = t159;
    *(uint8_t*)0x7fff001fef0b = t160;
    *(uint8_t*)0x7fff001fef0a = t161;
    *(uint8_t*)0x7fff001fef09 = t162;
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
    *(uint8_t*)0x7fff001fef37 = t163;
    *(uint8_t*)0x7fff001fef36 = t164;
    *(uint8_t*)0x7fff001fef35 = t165;
    *(uint8_t*)0x7fff001fef34 = t166;
    *(uint8_t*)0x7fff001fef33 = t167;
    *(uint8_t*)0x7fff001fef32 = t168;
    *(uint8_t*)0x7fff001fef31 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef7f = t177;
    *(uint8_t*)0x7fff001fef7e = t178;
    *(uint8_t*)0x7fff001fef7d = t179;
    *(uint8_t*)0x7fff001fef7c = t180;
    *(uint8_t*)0x7fff001fef7b = t181;
    *(uint8_t*)0x7fff001fef7a = t182;
    *(uint8_t*)0x7fff001fef79 = t183;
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
    *(uint8_t*)0x7fff001fefbf = t184;
    *(uint8_t*)0x7fff001fefbe = t185;
    *(uint8_t*)0x7fff001fefbd = t186;
    *(uint8_t*)0x7fff001fefbc = t187;
    *(uint8_t*)0x7fff001fefbb = t188;
    *(uint8_t*)0x7fff001fefba = t189;
    *(uint8_t*)0x7fff001fefb9 = t190;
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

    // 0x1803eb5e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800d727d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800d728e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a5833a: push rbp
    *(uint8_t*)0x7fff001fee37 = t184;
    *(uint8_t*)0x7fff001fee36 = t185;
    *(uint8_t*)0x7fff001fee35 = t186;
    *(uint8_t*)0x7fff001fee34 = t187;
    *(uint8_t*)0x7fff001fee33 = t188;
    *(uint8_t*)0x7fff001fee32 = t189;
    *(uint8_t*)0x7fff001fee31 = t190;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a5834a: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t191;
    *(uint8_t*)0x7fff001fed36 = t192;
    *(uint8_t*)0x7fff001fed35 = t193;
    *(uint8_t*)0x7fff001fed34 = t194;
    *(uint8_t*)0x7fff001fed33 = t195;
    *(uint8_t*)0x7fff001fed32 = t196;
    *(uint8_t*)0x7fff001fed31 = t197;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180a58361: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t198;
    *(uint8_t*)0x7fff001fed16 = t199;
    *(uint8_t*)0x7fff001fed15 = t200;
    *(uint8_t*)0x7fff001fed14 = t201;
    *(uint8_t*)0x7fff001fed13 = t202;
    *(uint8_t*)0x7fff001fed12 = t203;
    *(uint8_t*)0x7fff001fed11 = t204;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x180a58387: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc2c34bbfd3f301a7;

    // 0x180a58399: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xc2c34bbfd3f301a8;

    // 0x180a583aa: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t205;
    *(uint8_t*)0x7fff001fed1e = t206;
    *(uint8_t*)0x7fff001fed1d = t207;
    *(uint8_t*)0x7fff001fed1c = t208;
    *(uint8_t*)0x7fff001fed1b = t209;
    *(uint8_t*)0x7fff001fed1a = t210;
    *(uint8_t*)0x7fff001fed19 = t211;
    *(uint64_t*)0x7fff001fed18 = v2864;

    // 0x180a583d1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2862;

    // 0x180a583f6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t212;
    *(uint8_t*)0x7fff001fed2e = t213;
    *(uint8_t*)0x7fff001fed2d = t214;
    *(uint8_t*)0x7fff001fed2c = t215;
    *(uint8_t*)0x7fff001fed2b = t216;
    *(uint8_t*)0x7fff001fed2a = t217;
    *(uint8_t*)0x7fff001fed29 = t218;
    *(uint64_t*)0x7fff001fed28 = v2940;

    // 0x180a58434: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x9cfbfd4ad8f66a5b;

    // 0x180a58447: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x9cfbfd4ad8f66a5c;

    // 0x180a5844d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3038;

    // 0x180a58457: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3053;

    // 0x180a5845b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x180a5847e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x140f0b08b801a860;

    // 0x180a58488: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x180a5848f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x8b;
    *(uint8_t*)0x7fff001fedf6 = 0xa5;
    *(uint8_t*)0x7fff001fedf5 = 0x9a;
    *(uint8_t*)0x7fff001fedf4 = 0x3a;
    *(uint8_t*)0x7fff001fedf3 = 0x79;
    *(uint8_t*)0x7fff001fedf2 = 0x1c;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v3147;

    // 0x180a58497: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t219;
    *(uint8_t*)0x7fff001fed46 = t220;
    *(uint8_t*)0x7fff001fed45 = t221;
    *(uint8_t*)0x7fff001fed44 = t222;
    *(uint8_t*)0x7fff001fed43 = t223;
    *(uint8_t*)0x7fff001fed42 = t224;
    *(uint8_t*)0x7fff001fed41 = t225;
    *(uint64_t*)0x7fff001fed40 = v3160;

    // 0x180a584a2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v3173;

    // 0x180a584ad: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t226;
    *(uint8_t*)0x7fff001fed3e = t227;
    *(uint8_t*)0x7fff001fed3d = t228;
    *(uint8_t*)0x7fff001fed3c = t229;
    *(uint8_t*)0x7fff001fed3b = t230;
    *(uint8_t*)0x7fff001fed3a = t231;
    *(uint8_t*)0x7fff001fed39 = t232;
    *(uint64_t*)0x7fff001fed38 = v3186;

    // 0x180a584bb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3199;

    // 0x180a584c6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t233;
    *(uint8_t*)0x7fff001fedce = t234;
    *(uint8_t*)0x7fff001fedcd = t235;
    *(uint8_t*)0x7fff001fedcc = t236;
    *(uint8_t*)0x7fff001fedcb = t237;
    *(uint8_t*)0x7fff001fedca = t238;
    *(uint8_t*)0x7fff001fedc9 = t239;
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x180a584d1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t240;
    *(uint8_t*)0x7fff001fed4e = t241;
    *(uint8_t*)0x7fff001fed4d = t242;
    *(uint8_t*)0x7fff001fed4c = t243;
    *(uint8_t*)0x7fff001fed4b = t244;
    *(uint8_t*)0x7fff001fed4a = t245;
    *(uint8_t*)0x7fff001fed49 = t246;
    *(uint64_t*)0x7fff001fed48 = v3225;

    // 0x180a584df: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t247;
    *(uint8_t*)0x7fff001fed26 = t248;
    *(uint8_t*)0x7fff001fed25 = t249;
    *(uint8_t*)0x7fff001fed24 = t250;
    *(uint8_t*)0x7fff001fed23 = t251;
    *(uint8_t*)0x7fff001fed22 = t252;
    *(uint8_t*)0x7fff001fed21 = t253;
    *(uint64_t*)0x7fff001fed20 = v3238;

    // 0x180a584ed: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3251;

    // 0x180a584f8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t254;
    *(uint8_t*)0x7fff001fee06 = t255;
    *(uint8_t*)0x7fff001fee05 = t256;
    *(uint8_t*)0x7fff001fee04 = t257;
    *(uint8_t*)0x7fff001fee03 = t258;
    *(uint8_t*)0x7fff001fee02 = t259;
    *(uint8_t*)0x7fff001fee01 = t260;
    *(uint64_t*)0x7fff001fee00 = v3264;

    // 0x180a58506: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3251;

    // 0x180a5854e: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180a58565: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3344;

    // 0x180a5856d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a585bb: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180a585d3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a58643: mov qword ptr [r14 + rax], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3712;

    // 0x180a5869a: mov qword ptr [r10 + r15], rcx
    *(uint8_t*)0x7 = 0xba;
    *(uint8_t*)0x6 = 0xf0;
    *(uint8_t*)0x5 = 0x98;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0xd8;
    *(uint8_t*)0x2 = 0x7b;
    *(uint8_t*)0x1 = 0x1b;
    *(uint64_t*)0x0 = v3815;

    // 0x180a5870c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe2;
    *(uint8_t*)0x7fff001fed56 = 0x10;
    *(uint8_t*)0x7fff001fed55 = 0xe6;
    *(uint8_t*)0x7fff001fed54 = 0x5b;
    *(uint8_t*)0x7fff001fed53 = 0x10;
    *(uint8_t*)0x7fff001fed52 = 0x41;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v3949;

    // 0x180a58730: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6e;
    *(uint8_t*)0x7fff001fed5e = 0x8d;
    *(uint8_t*)0x7fff001fed5d = 0x4b;
    *(uint8_t*)0x7fff001fed5c = 0xfc;
    *(uint8_t*)0x7fff001fed5b = 0x56;
    *(uint8_t*)0x7fff001fed5a = 0x4a;
    *(uint8_t*)0x7fff001fed59 = 0x28;
    *(uint64_t*)0x7fff001fed58 = v3987;

    // 0x180a58748: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x180320a1f = 0x0;
    *(uint8_t*)0x180320a1e = 0x0;
    *(uint8_t*)0x180320a1d = 0x0;
    *(uint8_t*)0x180320a1c = 0x0;
    *(uint8_t*)0x180320a1b = 0xff;
    *(uint8_t*)0x180320a1a = 0x4;
    *(uint8_t*)0x180320a19 = 0xc5;
    *(uint64_t*)0x180320a18 = v4010;

    // 0x180a58812: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4234;

    // 0x180a58824: mov qword ptr [r8 + rdx], r10
    *(uint8_t*)0x180320a27 = 0x0;
    *(uint8_t*)0x180320a26 = 0x0;
    *(uint8_t*)0x180320a25 = 0x0;
    *(uint8_t*)0x180320a24 = 0x0;
    *(uint8_t*)0x180320a23 = 0x6e;
    *(uint8_t*)0x180320a22 = 0xde;
    *(uint8_t*)0x180320a21 = 0x25;
    *(uint64_t*)0x180320a20 = v4265;

    // 0x180a58892: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xba;
    *(uint8_t*)0x7fff001fee06 = 0xf0;
    *(uint8_t*)0x7fff001fee05 = 0x98;
    *(uint8_t*)0x7fff001fee04 = 0x9c;
    *(uint8_t*)0x7fff001fee03 = 0xd8;
    *(uint8_t*)0x7fff001fee02 = 0x7b;
    *(uint8_t*)0x7fff001fee01 = 0x1b;
    *(uint64_t*)0x7fff001fee00 = v4421;

    // 0x180a588cb: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a588d1: cmp r10, r8
    *(bytes<0>*)<sym> = 0x18;

    // 0x180a58992: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3706;

    // 0x180a58a81: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0xda;
    *(uint8_t*)0x7fff001fed65 = 0x2f;
    *(uint8_t*)0x7fff001fed64 = 0x28;
    *(uint8_t*)0x7fff001fed63 = 0xcc;
    *(uint8_t*)0x7fff001fed62 = 0xd5;
    *(uint8_t*)0x7fff001fed61 = 0x6e;
    *(uint64_t*)0x7fff001fed60 = v5041;

    // 0x180a58ad6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa158299955bf4275;

    // 0x180a58af8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5163;

    // 0x180a58bc5: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5395;

    // 0x180a58be3: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5234;

    // 0x180a58c19: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1a497de91f9aafba;

    // 0x180a58c2c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5513;

    // 0x180a58d29: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf5;
    *(uint8_t*)0x7fff001fed7e = 0xc1;
    *(uint8_t*)0x7fff001fed7d = 0xc8;
    *(uint8_t*)0x7fff001fed7c = 0xb9;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0x8c;
    *(uint8_t*)0x7fff001fed79 = 0x27;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x180a58d40: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x180a58d5e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5153;

    // 0x180a58d93: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1f0d56bac7a38cf4;

    // 0x180a58eb2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6286;

    // 0x180a58efd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1ff81c0481bfbe4e;

    // 0x180a58f3e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7d;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0xd1;
    *(uint8_t*)0x7fff001fed84 = 0x69;
    *(uint8_t*)0x7fff001fed83 = 0x5d;
    *(uint8_t*)0x7fff001fed82 = 0x7c;
    *(uint8_t*)0x7fff001fed81 = 0x3c;
    *(uint64_t*)0x7fff001fed80 = v6451;

    // 0x180a58f82: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xaa;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0xb5;
    *(uint8_t*)0x7fff001fedac = 0x58;
    *(uint8_t*)0x7fff001fedab = 0x99;
    *(uint8_t*)0x7fff001fedaa = 0xdd;
    *(uint8_t*)0x7fff001feda9 = 0x33;
    *(uint64_t*)0x7fff001feda8 = v6545;

    // 0x180a58fa7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6583;

    // 0x180a58fe1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0x49;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0x69;
    *(uint8_t*)0x7fff001feda3 = 0x98;
    *(uint8_t*)0x7fff001feda2 = 0xa8;
    *(uint8_t*)0x7fff001feda1 = 0xd;
    *(uint64_t*)0x7fff001feda0 = v6642;

    // 0x180a58ffc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6675;

    // 0x180a59017: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6711;

    // 0x180a59022: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6733;

    // 0x180a59079: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = 0xaa;
    *(uint8_t*)0x7fff001fee46 = 0x6b;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x99;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x33;
    *(uint64_t*)0x7fff001fee40 = v6553;

    // 0x180a5907c: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
    *(uint64_t*)0x7fff001fee78 = v6876;

    // 0x180a590e4: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6709;

    // 0x180a590fb: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6543;

    // 0x180a59106: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v7072;

    // 0x180a591b7: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
    *(uint64_t*)0x7fff001feec0 = v7309;

    // 0x180a591c2: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7328;

    // 0x180a59215: mov qword ptr [r14 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t282;
    *(uint8_t*)0x7fff001feee6 = t283;
    *(uint8_t*)0x7fff001feee5 = t284;
    *(uint8_t*)0x7fff001feee4 = t285;
    *(uint8_t*)0x7fff001feee3 = t286;
    *(uint8_t*)0x7fff001feee2 = t287;
    *(uint8_t*)0x7fff001feee1 = t288;
    *(uint64_t*)0x7fff001feee0 = v7403;

    // 0x180a5928c: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7514;

    // 0x180a592e3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xb0;
    *(uint8_t*)0x7fff001fede6 = 0x75;
    *(uint8_t*)0x7fff001fede5 = 0x13;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0x84;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0x9f;
    *(uint64_t*)0x7fff001fede0 = v7595;

    // 0x180a5933a: mov qword ptr [r15 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t289;
    *(uint8_t*)0x7fff001fef0e = t290;
    *(uint8_t*)0x7fff001fef0d = t291;
    *(uint8_t*)0x7fff001fef0c = t292;
    *(uint8_t*)0x7fff001fef0b = t293;
    *(uint8_t*)0x7fff001fef0a = t294;
    *(uint8_t*)0x7fff001fef09 = t295;
    *(uint64_t*)0x7fff001fef08 = v7730;

    // 0x180a59365: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t296;
    *(uint8_t*)0x7fff001fef36 = t297;
    *(uint8_t*)0x7fff001fef35 = t298;
    *(uint8_t*)0x7fff001fef34 = t299;
    *(uint8_t*)0x7fff001fef33 = t300;
    *(uint8_t*)0x7fff001fef32 = t301;
    *(uint8_t*)0x7fff001fef31 = t302;
    *(uint64_t*)0x7fff001fef30 = v7767;

    // 0x180a593f1: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7958;

    // 0x180a5942d: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x1b;
    *(uint8_t*)0x7fff001fefde = 0xc3;
    *(uint8_t*)0x7fff001fefdd = 0xcd;
    *(uint8_t*)0x7fff001fefdc = 0x89;
    *(uint8_t*)0x7fff001fefdb = 0x4d;
    *(uint8_t*)0x7fff001fefda = 0x3d;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v8023;

    // 0x180a5943e: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8042;

    // 0x180a5944f: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8055;

    // 0x180a59463: mov qword ptr [r15 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8070;

    // 0x180391d38: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x180391d3d;

    // 0x180391d45: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x180391d4a;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t303;
    *(uint8_t*)0x7fff001feff6 = t304;
    *(uint8_t*)0x7fff001feff5 = t305;
    *(uint8_t*)0x7fff001feff4 = t306;
    *(uint8_t*)0x7fff001feff3 = t307;
    *(uint8_t*)0x7fff001feff2 = t308;
    *(uint8_t*)0x7fff001feff1 = t309;
    *(uint64_t*)0x7fff001feff0 = v8277;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t310;
    *(uint8_t*)0x7fff001fefee = t311;
    *(uint8_t*)0x7fff001fefed = t312;
    *(uint8_t*)0x7fff001fefec = t313;
    *(uint8_t*)0x7fff001fefeb = t314;
    *(uint8_t*)0x7fff001fefea = t315;
    *(uint8_t*)0x7fff001fefe9 = t316;
    *(uint64_t*)0x7fff001fefe8 = v8235;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t317;
    *(uint8_t*)0x7fff001fefe6 = t318;
    *(uint8_t*)0x7fff001fefe5 = t319;
    *(uint8_t*)0x7fff001fefe4 = t320;
    *(uint8_t*)0x7fff001fefe3 = t321;
    *(uint8_t*)0x7fff001fefe2 = t322;
    *(uint8_t*)0x7fff001fefe1 = t323;
    *(uint64_t*)0x7fff001fefe0 = v8269;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8263;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t324;
```
