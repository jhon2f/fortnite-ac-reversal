# Devirtualized pseudocode — chain bdll_1803912ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803912ba` |
| seed | `0x937d162981b37a2d` |
| insns_emulated | `10000` |
| expected_insns | `1209` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4432` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1140 |
| raw mem_writes | 18606 |
| stmts after lifting | 19746 |
| constant-only writes before fold | 18950 |
| constant-only writes after fold  | 18950 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 18264 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4434
```

## CSE common sub-expressions

```
    t1 = (v2939 - v2864)
    t2 = (v2960 - v2870)
    t3 = (v2970 + v2962)
    t4 = (v2870 + v2864)
    t5 = (v2997 + v2993)
    t6 = (v3439 - v2864)
    t7 = concat(extract<63:8>(v2053), 0x0)
    t8 = (v3473 + v3863)
    t9 = (v3473 + v2941)
   t10 = (v3871 - v3867)
   t11 = (v3421 + v2864)
   t12 = (v3887 + v3867)
   t13 = (v3895 + v3903)
   t14 = (v4702 - v4644)
   t15 = (v4704 + v4693)
   t16 = (v4712 - v4666)
   t17 = (v4728 + v4720)
   t18 = (v4782 + v4774)
   t19 = (v4796 + v4774)
   t20 = (v4798 - v4792)
   t21 = (v4774 - v4700)
   t22 = (v4828 - v4814)
   t23 = (v4765 + v4700)
   t24 = (v4844 + v4814)
   t25 = (v4836 - v4860)
   t26 = (v4852 + v4860)
   t27 = (v4872 + v4880)
   t28 = (v4818 - v4652)
   t29 = (v4912 + v4905)
   t30 = (v4928 + v4920)
   t31 = (v5907 ^ v5903)
   t32 = (v5909 * v5903)
   t33 = (v5920 >> 0x3c)
   t34 = (v5929 >> 0x20)
   t35 = (v5931 >> (zext<64>(extract<7:0>(v5922)) & 0x3f))
   t36 = (v5947 ^ v5945)
   t37 = (v5949 * v5945)
   t38 = (v5960 >> 0x3c)
   t39 = (v5969 >> 0x20)
   t40 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
   t41 = (v5938 ^ v5916)
   t42 = (v5985 * v5903)
   t43 = (v5978 ^ v5956)
   t44 = (v5996 * v5945)
   t45 = (v6003 ^ v5992)
   t46 = (v6014 ^ v6007)
   t47 = (v6025 ^ v6023)
   t48 = (v6027 * v6023)
   t49 = (v6038 >> 0x3c)
   t50 = (v6047 >> 0x20)
   t51 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t52 = (v6056 ^ v6034)
   t53 = (v6063 * v6023)
   t54 = (v6070 ^ v5992)
   t55 = (v6081 ^ v6074)
   t56 = (v6092 ^ v6090)
   t57 = (v6094 * v6090)
   t58 = (v6105 >> 0x3c)
   t59 = (v6114 >> 0x20)
   t60 = (v6116 >> (zext<64>(extract<7:0>(v6107)) & 0x3f))
   t61 = (v6083 | v6016)
   t62 = (v6123 ^ v6101)
   t63 = (v6137 * v6090)
   t64 = (v6144 ^ v5992)
   t65 = (v6155 ^ v6148)
   t66 = (v6157 | v6130)
   t67 = concat(0x0, ((v6206 == 1) ? 0x1 : 0x0))
   t68 = (v5905 ^ v6212)
   t69 = (v6214 * v6212)
   t70 = (v6225 >> 0x3c)
   t71 = (v6234 >> 0x20)
   t72 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
   t73 = zext<?>(v6250)
   t74 = (v6243 ^ v6221)
   t75 = (v6258 * v6212)
   t76 = (v6265 ^ v5992)
   t77 = (v6269 + v5853)
   t78 = (v6284 - v6177)
   t79 = (v6300 + v6292)
   t80 = (v6302 * v6251)
   t81 = (v6352 + v6360)
   t82 = (v7134 * v7136)
   t83 = (v7156 - v7152)
   t84 = -(v7152)
   t85 = (v7174 + v7221)
   t86 = (v7184 - v7221)
   t87 = (v7241 | v6181)
   t88 = (v7233 * v7243)
   t89 = (v7250 + v7225)
   t90 = (v7607 - v7600)
   t91 = (v7600 + v7624)
   t92 = (v7630 - v7624)
   t93 = (v7646 * v7243)
   t94 = (v7654 + v7638)
   t95 = (v7892 + v7884)
   t96 = (v7884 + v3065)
   t97 = (v7910 + v7918)
   t98 = (v7902 - v7918)
   t99 = (v7930 * v7243)
  t100 = (v7958 + v7922)
  t101 = (v8050 - v8046)
  t102 = (v8074 + v8066)
  t103 = (v8076 * v7243)
  t104 = (v8084 + v8058)
  t105 = (v8127 - v8125)
  t106 = (v8155 * v8129)
  t107 = (v8162 + v8125)
  t108 = (v8323 - v8321)
  t109 = (v8325 + v7951)
  t110 = (v8341 + v8333)
  t111 = (v8396 - v8392)
  t112 = (v8370 + v8398)
  t113 = (v8428 + v8420)
  t114 = (v8392 + v8380)
  t115 = (v8454 + v8446)
  t116 = (v8844 * v6251)
  t117 = (v8890 + v8852)
  t118 = (v8898 + v6375)
  t119 = (v8916 + v8914)
  t120 = extract<63:56>(v2059)
  t121 = extract<55:48>(v2059)
  t122 = extract<47:40>(v2059)
  t123 = extract<39:32>(v2059)
  t124 = extract<31:24>(v2059)
  t125 = extract<23:16>(v2059)
  t126 = extract<15:8>(v2059)
  t127 = extract<63:56>(v2050)
  t128 = extract<55:48>(v2050)
  t129 = extract<47:40>(v2050)
  t130 = extract<39:32>(v2050)
  t131 = extract<31:24>(v2050)
  t132 = extract<23:16>(v2050)
  t133 = extract<15:8>(v2050)
  t134 = extract<63:56>(v2056)
  t135 = extract<55:48>(v2056)
  t136 = extract<47:40>(v2056)
  t137 = extract<39:32>(v2056)
  t138 = extract<31:24>(v2056)
  t139 = extract<23:16>(v2056)
  t140 = extract<15:8>(v2056)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v2055)
  t156 = extract<55:48>(v2055)
  t157 = extract<47:40>(v2055)
  t158 = extract<39:32>(v2055)
  t159 = extract<31:24>(v2055)
  t160 = extract<23:16>(v2055)
  t161 = extract<15:8>(v2055)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2247)
  t177 = extract<55:48>(v2247)
  t178 = extract<47:40>(v2247)
  t179 = extract<39:32>(v2247)
  t180 = extract<31:24>(v2247)
  t181 = extract<23:16>(v2247)
  t182 = extract<15:8>(v2247)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2838)
  t205 = extract<55:48>(v2838)
  t206 = extract<47:40>(v2838)
  t207 = extract<39:32>(v2838)
  t208 = extract<31:24>(v2838)
  t209 = extract<23:16>(v2838)
  t210 = extract<15:8>(v2838)
  t211 = extract<63:56>(v2941)
  t212 = extract<55:48>(v2941)
  t213 = extract<47:40>(v2941)
  t214 = extract<39:32>(v2941)
  t215 = extract<31:24>(v2941)
  t216 = extract<23:16>(v2941)
  t217 = extract<15:8>(v2941)
  t218 = extract<63:56>(v2980)
  t219 = extract<55:48>(v2980)
  t220 = extract<47:40>(v2980)
  t221 = extract<39:32>(v2980)
  t222 = extract<31:24>(v2980)
  t223 = extract<23:16>(v2980)
  t224 = extract<15:8>(v2980)
  t225 = extract<63:56>(v3013)
  t226 = extract<55:48>(v3013)
  t227 = extract<47:40>(v3013)
  t228 = extract<39:32>(v3013)
  t229 = extract<31:24>(v3013)
  t230 = extract<23:16>(v3013)
  t231 = extract<15:8>(v3013)
  t232 = extract<63:56>(v3026)
  t233 = extract<55:48>(v3026)
  t234 = extract<47:40>(v3026)
  t235 = extract<39:32>(v3026)
  t236 = extract<31:24>(v3026)
  t237 = extract<23:16>(v3026)
  t238 = extract<15:8>(v3026)
  t239 = extract<63:56>(v3052)
  t240 = extract<55:48>(v3052)
  t241 = extract<47:40>(v3052)
  t242 = extract<39:32>(v3052)
  t243 = extract<31:24>(v3052)
  t244 = extract<23:16>(v3052)
  t245 = extract<15:8>(v3052)
  t246 = extract<63:56>(v3065)
  t247 = extract<55:48>(v3065)
  t248 = extract<47:40>(v3065)
  t249 = extract<39:32>(v3065)
  t250 = extract<31:24>(v3065)
  t251 = extract<23:16>(v3065)
  t252 = extract<15:8>(v3065)
  t253 = extract<63:56>(v3091)
  t254 = extract<55:48>(v3091)
  t255 = extract<47:40>(v3091)
  t256 = extract<39:32>(v3091)
  t257 = extract<31:24>(v3091)
  t258 = extract<23:16>(v3091)
  t259 = extract<15:8>(v3091)
  t260 = extract<63:56>(v3441)
  t261 = extract<55:48>(v3441)
  t262 = extract<47:40>(v3441)
  t263 = extract<39:32>(v3441)
  t264 = extract<31:24>(v3441)
  t265 = extract<23:16>(v3441)
  t266 = extract<15:8>(v3441)
  t267 = extract<63:56>(v2864)
  t268 = extract<55:48>(v2864)
  t269 = extract<47:40>(v2864)
  t270 = extract<39:32>(v2864)
  t271 = extract<31:24>(v2864)
  t272 = extract<23:16>(v2864)
  t273 = extract<15:8>(v2864)
  t274 = extract<63:56>(v4884)
  t275 = extract<55:48>(v4884)
  t276 = extract<47:40>(v4884)
  t277 = extract<39:32>(v4884)
  t278 = extract<31:24>(v4884)
  t279 = extract<23:16>(v4884)
  t280 = extract<15:8>(v4884)
  t281 = extract<63:56>(v5179)
  t282 = extract<55:48>(v5179)
  t283 = extract<47:40>(v5179)
  t284 = extract<39:32>(v5179)
  t285 = extract<31:24>(v5179)
  t286 = extract<23:16>(v5179)
  t287 = extract<15:8>(v5179)
  t288 = (extract<31:0>(v6210) & 0x1)
  t289 = extract<63:56>(v6251)
  t290 = extract<55:48>(v6251)
  t291 = extract<47:40>(v6251)
  t292 = extract<39:32>(v6251)
  t293 = extract<31:24>(v6250)
  t294 = extract<23:16>(v6250)
  t295 = extract<15:8>(v6250)
  t296 = extract<63:56>(v6375)
  t297 = extract<55:48>(v6375)
  t298 = extract<47:40>(v6375)
  t299 = extract<39:32>(v6375)
  t300 = extract<31:24>(v6375)
  t301 = extract<23:16>(v6375)
  t302 = extract<15:8>(v6375)
  t303 = extract<63:56>(v7749)
  t304 = extract<55:48>(v7749)
  t305 = extract<47:40>(v7749)
  t306 = extract<39:32>(v7749)
  t307 = extract<31:24>(v7749)
  t308 = extract<23:16>(v7749)
  t309 = extract<15:8>(v7749)
  t310 = extract<63:56>(v7254)
  t311 = extract<55:48>(v7254)
  t312 = extract<47:40>(v7254)
  t313 = extract<39:32>(v7254)
  t314 = extract<31:24>(v7254)
  t315 = extract<23:16>(v7254)
  t316 = extract<15:8>(v7254)
  t317 = extract<63:56>(v7666)
  t318 = extract<55:48>(v7666)
  t319 = extract<47:40>(v7666)
  t320 = extract<39:32>(v7666)
  t321 = extract<31:24>(v7666)
  t322 = extract<23:16>(v7666)
  t323 = extract<15:8>(v7666)
  t324 = extract<63:56>(v7995)
  t325 = extract<55:48>(v7995)
  t326 = extract<47:40>(v7995)
  t327 = extract<39:32>(v7995)
  t328 = extract<31:24>(v7995)
  t329 = extract<23:16>(v7995)
  t330 = extract<15:8>(v7995)
  t331 = extract<63:56>(v8088)
  t332 = extract<55:48>(v8088)
  t333 = extract<47:40>(v8088)
  t334 = extract<39:32>(v8088)
  t335 = extract<31:24>(v8088)
  t336 = extract<23:16>(v8088)
  t337 = extract<15:8>(v8088)
  t338 = extract<63:56>(v8166)
  t339 = extract<55:48>(v8166)
  t340 = extract<47:40>(v8166)
  t341 = extract<39:32>(v8166)
  t342 = extract<31:24>(v8166)
  t343 = extract<23:16>(v8166)
  t344 = extract<15:8>(v8166)
  t345 = extract<63:56>(v8468)
  t346 = extract<55:48>(v8468)
  t347 = extract<47:40>(v8468)
  t348 = extract<31:24>(v8468)
  t349 = extract<23:16>(v8468)
  t350 = extract<15:8>(v8468)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180923ccc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806b1de6: mov rbp, rsp
    rbp = v2803;

    // 0x1806b1df0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806b1dfb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806b1e04: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806b1e10: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x1806b1e18: mov r14, qword ptr [r12 + 0x1ac]
    r14 = v2764;

    // 0x1806b1e58: mov rsi, rdx
    rsi = v2924;

    // 0x1806b1e66: sub rdx, r15
    rdx = t1;

    // 0x1806b1e6d: mov rcx, rdx
    rcx = v2941;

    // 0x1806b1e70: sub rcx, rax
    rcx = t2;

    // 0x1806b1e7d: add rdx, rcx
    rdx = t3;

    // 0x1806b1e80: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1806b1e8c: imul rdx, rsi
    rdx = v2972;

    // 0x1806b1e90: add rax, r15
    rax = t4;

    // 0x1806b1e93: add rax, rdx
    rax = t5;

    // 0x1806b1e96: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1806b1ea5: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1806b1eb1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1806b1ebd: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1806b1ecc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1806b1eea: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806b1ef9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1806b1f17: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v2736;

    // 0x1806b1f26: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v2749;

    // 0x1806b1f4a: mov rdx, r9
    rdx = v3158;

    // 0x1806b1f4d: xor rdx, rax
    rdx = v3160;

    // 0x1806b1f54: mov rcx, rdx
    rcx = v3171;

    // 0x1806b1f5b: mov rsi, rdx
    rsi = v3171;

    // 0x1806b1f72: mov r8, r9
    r8 = v3158;

    // 0x1806b1f75: xor r8, rdi
    r8 = v3207;

    // 0x1806b1f7c: mov rcx, r8
    rcx = v3218;

    // 0x1806b1f83: mov rdx, r8
    rdx = v3218;

    // 0x1806b1fa5: mov rdi, r9
    rdi = v3158;

    // 0x1806b1fa8: xor rdi, rax
    rdi = v3269;

    // 0x1806b1faf: mov rcx, rdi
    rcx = v3280;

    // 0x1806b1fb6: mov r8, rdi
    r8 = v3280;

    // 0x1806b1ff1: mov rdi, r9
    rdi = v3158;

    // 0x1806b1ff4: xor rdi, rsi
    rdi = v3352;

    // 0x1806b1ffb: mov rcx, rdi
    rcx = v3363;

    // 0x1806b2002: mov r8, rdi
    r8 = v3363;

    // 0x1806b203b: sub rdx, r15
    rdx = t6;

    // 0x1806b2064: mov rax, r9
    rax = v3158;

    // 0x1806b2067: mov rdx, r9
    rdx = v3158;

    // 0x1806b206e: mov r8, rdx
    r8 = v3505;

    // 0x1806b2084: mov r11, r9
    r11 = v3525;

    // 0x1806b209d: mov rdx, rax
    rdx = v3501;

    // 0x1806b20ad: mov r9, rdx
    r9 = v3581;

    // 0x1806b20dd: setne r13b
    r13 = t7;

    // 0x1806b20fa: mov rdx, r9
    rdx = v3608;

    // 0x1806b2128: mov r14, qword ptr [rbp - 0x20]
    r14 = v3441;

    // 0x1806b212c: lea rax, [rsi + r14]
    rax = t8;

    // 0x1806b2130: imul rax, rdx
    rax = v3865;

    // 0x1806b2134: add rsi, qword ptr [rbp - 0x18]
    rsi = t9;

    // 0x1806b2138: sub rsi, rax
    rsi = t10;

    // 0x1806b213b: add rcx, r15
    rcx = t11;

    // 0x1806b213e: add rcx, rax
    rcx = t12;

    // 0x1806b2141: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3879;

    // 0x1806b2146: add rcx, rsi
    rcx = t13;

    // 0x1806b216b: mov r12, rax
    r12 = v3917;

    // 0x1806b216e: mov r9, rax
    r9 = v3917;

    // 0x1806b21a3: mov rcx, r9
    rcx = v3941;

    // 0x1806b21d4: mov r9, qword ptr [rbp - 0x38]
    r9 = v3581;

    // 0x1806b21d8: mov r13, r9
    r13 = v4094;

    // 0x1806b21db: xor r13, rdx
    r13 = v4092;

    // 0x1806b21e2: mov rcx, r13
    rcx = v4105;

    // 0x1806b21e9: mov r12, r13
    r12 = v4105;

    // 0x1806b2207: mov rdx, r9
    rdx = v4094;

    // 0x1806b220a: xor rdx, rax
    rdx = v4152;

    // 0x1806b2211: mov rcx, rdx
    rcx = v4163;

    // 0x1806b2218: mov r13, rdx
    r13 = v4163;

    // 0x1806b2243: mov r15, r9
    r15 = v4094;

    // 0x1806b2246: xor r15, rax
    r15 = v4219;

    // 0x1806b224d: mov rcx, r15
    rcx = v4230;

    // 0x1806b2254: mov r13, r15
    r13 = v4230;

    // 0x1806b2272: mov rax, r9
    rax = v4094;

    // 0x1806b2275: xor rax, r8
    rax = v4277;

    // 0x1806b227c: mov rcx, rax
    rcx = v4288;

    // 0x1806b2283: mov r15, rax
    r15 = v4288;

    // 0x1806b230b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3525;

    // 0x1806b2324: mov rax, qword ptr [rbp - 0x90]
    rax = v3505;

    // 0x1806b234e: mov r13, qword ptr [rbp - 0x58]
    r13 = v3850;

    // 0x1806b235a: imul rax, r8
    rax = v4362;

    // 0x1806b2368: mov rcx, r8
    rcx = v4652;

    // 0x1806b236e: mov r15, qword ptr [rbp - 0x10]
    r15 = v2924;

    // 0x1806b2372: imul rcx, r15
    rcx = v4656;

    // 0x1806b2383: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2866;

    // 0x1806b239b: mov r10, qword ptr [rbp - 0x88]
    r10 = v2864;

    // 0x1806b23a2: mov rsi, r10
    rsi = v4700;

    // 0x1806b23a5: sub rsi, rax
    rsi = t14;

    // 0x1806b23a8: add rsi, rdx
    rsi = t15;

    // 0x1806b23ab: sub rsi, rcx
    rsi = t16;

    // 0x1806b23b8: add rdx, rsi
    rdx = t17;

    // 0x1806b23be: imul rdx, r12
    rdx = v4730;

    // 0x1806b23e4: mov r9, r14
    r9 = v3863;

    // 0x1806b23e7: add r9, rax
    r9 = t18;

    // 0x1806b23ea: imul r9, r13
    r9 = v4784;

    // 0x1806b23ee: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2941;

    // 0x1806b23f2: add rcx, rax
    rcx = t19;

    // 0x1806b23f5: sub rcx, r9
    rcx = t20;

    // 0x1806b23f8: mov r11, r9
    r11 = v4792;

    // 0x1806b23fb: mov r9, rcx
    r9 = v4806;

    // 0x1806b23fe: mov rcx, r10
    rcx = v4700;

    // 0x1806b2401: sub rax, r10
    rax = t21;

    // 0x1806b2404: add rax, rsi
    rax = v4820;

    // 0x1806b2407: sub rax, r11
    rax = t22;

    // 0x1806b240a: add rdx, r10
    rdx = t23;

    // 0x1806b240d: add rdx, r11
    rdx = t24;

    // 0x1806b2410: imul r9, r15
    r9 = v4816;

    // 0x1806b2414: sub rax, r9
    rax = t25;

    // 0x1806b2417: add rdx, r9
    rdx = t26;

    // 0x1806b241a: imul rax, r12
    rax = v4864;

    // 0x1806b241e: add rdx, rax
    rdx = t27;

    // 0x1806b2435: sub rcx, r8
    rcx = t28;

    // 0x1806b2438: add rcx, rax
    rcx = t29;

    // 0x1806b2445: add rax, rcx
    rax = t30;

    // 0x1806b2448: mov r10, rax
    r10 = v4930;

    // 0x1806b2458: mov r11, rdi
    r11 = v4679;

    // 0x1806b245b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3039;

    // 0x1806b2472: mov rbx, rax
    rbx = v4971;

    // 0x1806b247f: mov r9, qword ptr [rbp - 0x80]
    r9 = v3143;

    // 0x1806b2483: mov rax, r9
    rax = v4983;

    // 0x1806b248d: mov rcx, rax
    rcx = v4994;

    // 0x1806b2494: mov rdx, rax
    rdx = v4994;

    // 0x1806b24ab: mov r8, r9
    r8 = v4983;

    // 0x1806b24b5: mov rcx, r8
    rcx = v5041;

    // 0x1806b24bc: mov rax, r8
    rax = v5041;

    // 0x1806b24de: mov rdi, r9
    rdi = v4983;

    // 0x1806b24e8: mov rcx, rdi
    rcx = v5103;

    // 0x1806b24ef: mov r8, rdi
    r8 = v5103;

    // 0x1806b2524: imul r10, r12
    r10 = v4938;

    // 0x1806b252f: imul rbx, r12
    rbx = v4979;

    // 0x1806b2544: mov rdi, r13
    rdi = v4627;

    // 0x1806b2547: mov r12, r13
    r12 = v4627;

    // 0x1806b254a: imul r12, rsi
    r12 = v5209;

    // 0x1806b2568: imul r13, rdi
    r13 = v5232;

    // 0x1806b2581: imul rdi, rsi
    rdi = v5240;

    // 0x1806b2585: mov rbx, rdi
    rbx = v5261;

    // 0x1806b259f: mov rdi, r9
    rdi = v4983;

    // 0x1806b25a9: mov rcx, rdi
    rcx = v5298;

    // 0x1806b25b0: mov r8, rdi
    r8 = v5298;

    // 0x1806b25e2: mov r14, rsi
    r14 = v5368;

    // 0x1806b25f3: mov rsi, r9
    rsi = v4983;

    // 0x1806b25fd: mov rcx, rsi
    rcx = v5399;

    // 0x1806b2604: mov rdi, rsi
    rdi = v5399;

    // 0x1806b2618: mov r11, rdi
    r11 = v5439;

    // 0x1806b262c: mov rsi, r9
    rsi = v4983;

    // 0x1806b2636: mov rcx, rsi
    rcx = v5470;

    // 0x1806b263d: mov rax, rsi
    rax = v5470;

    // 0x1806b2654: mov r8, r9
    r8 = v4983;

    // 0x1806b265e: mov rcx, r8
    rcx = v5517;

    // 0x1806b2665: mov rsi, r8
    rsi = v5517;

    // 0x1806b266c: shr rsi, cl
    rsi = v5532;

    // 0x1806b2687: mov rdi, r9
    rdi = v4983;

    // 0x1806b2691: mov rcx, rdi
    rcx = v5579;

    // 0x1806b2698: mov r8, rdi
    r8 = v5579;

    // 0x1806b269f: shr r8, cl
    r8 = v5594;

    // 0x1806b26f0: mov rdi, r9
    rdi = v4983;

    // 0x1806b26fa: mov rcx, rdi
    rcx = v5701;

    // 0x1806b2701: mov r8, rdi
    r8 = v5701;

    // 0x1806b2730: mov r11, rsi
    r11 = v5764;

    // 0x1806b2741: mov rsi, r9
    rsi = v4983;

    // 0x1806b274b: mov rcx, rsi
    rcx = v5795;

    // 0x1806b2752: mov r8, rsi
    r8 = v5795;

    // 0x1806b276d: sub r13, rbx
    r13 = v5644;

    // 0x1806b2784: mov rax, r13
    rax = v5853;

    // 0x1806b2787: sub rax, r9
    rax = v5883;

    // 0x1806b27a1: mov r10, qword ptr [rbp - 0x40]
    r10 = v3026;

    // 0x1806b27a5: mov rsi, r10
    rsi = v5905;

    // 0x1806b27a8: xor rsi, r11
    rsi = t31;

    // 0x1806b27ab: imul rsi, r11
    rsi = t32;

    // 0x1806b27af: mov rcx, rsi
    rcx = v5916;

    // 0x1806b27b2: shr rcx, 0x3c
    rcx = t33;

    // 0x1806b27b6: mov rdx, rsi
    rdx = v5916;

    // 0x1806b27b9: shr rdx, 0x20
    rdx = t34;

    // 0x1806b27bd: shr rdx, cl
    rdx = t35;

    // 0x1806b27ca: mov rax, r10
    rax = v5905;

    // 0x1806b27cd: xor rax, r14
    rax = t36;

    // 0x1806b27d0: imul rax, r14
    rax = t37;

    // 0x1806b27d4: mov rcx, rax
    rcx = v5956;

    // 0x1806b27d7: shr rcx, 0x3c
    rcx = t38;

    // 0x1806b27db: mov r15, rax
    r15 = v5956;

    // 0x1806b27de: shr r15, 0x20
    r15 = t39;

    // 0x1806b27e2: shr r15, cl
    r15 = t40;

    // 0x1806b27e5: xor rdx, rsi
    rdx = t41;

    // 0x1806b27e8: imul rdx, r11
    rdx = t42;

    // 0x1806b27ec: xor r15, rax
    r15 = t43;

    // 0x1806b27ef: imul r15, r14
    r15 = t44;

    // 0x1806b27f3: xor r15, rdx
    r15 = t45;

    // 0x1806b2800: xor rsi, r15
    rsi = t46;

    // 0x1806b280d: mov r11, r10
    r11 = v5905;

    // 0x1806b2810: xor r11, rax
    r11 = t47;

    // 0x1806b2813: imul r11, rax
    r11 = t48;

    // 0x1806b2817: mov rcx, r11
    rcx = v6034;

    // 0x1806b281a: shr rcx, 0x3c
    rcx = t49;

    // 0x1806b281e: mov r14, r11
    r14 = v6034;

    // 0x1806b2821: shr r14, 0x20
    r14 = t50;

    // 0x1806b2825: shr r14, cl
    r14 = t51;

    // 0x1806b2828: xor r14, r11
    r14 = t52;

    // 0x1806b282b: imul r14, rax
    r14 = t53;

    // 0x1806b282f: xor r14, rdx
    r14 = t54;

    // 0x1806b283c: xor rax, r14
    rax = t55;

    // 0x1806b2849: mov r14, r10
    r14 = v5905;

    // 0x1806b284c: xor r14, r11
    r14 = t56;

    // 0x1806b284f: imul r14, r11
    r14 = t57;

    // 0x1806b2853: mov rcx, r14
    rcx = v6101;

    // 0x1806b2856: shr rcx, 0x3c
    rcx = t58;

    // 0x1806b285a: mov r15, r14
    r15 = v6101;

    // 0x1806b285d: shr r15, 0x20
    r15 = t59;

    // 0x1806b2861: shr r15, cl
    r15 = t60;

    // 0x1806b2864: or rax, rsi
    rax = t61;

    // 0x1806b2867: xor r15, r14
    r15 = t62;

    // 0x1806b286a: imul r15, r11
    r15 = t63;

    // 0x1806b286e: xor r15, rdx
    r15 = t64;

    // 0x1806b287b: xor rcx, r15
    rcx = t65;

    // 0x1806b287e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4689;

    // 0x1806b288f: imul r8, rsi
    r8 = v5895;

    // 0x1806b2893: mov r15, rsi
    r15 = v6175;

    // 0x1806b289f: or rcx, rax
    rcx = t66;

    // 0x1806b28a2: sete sil
    rsi = t67;

    // 0x1806b28a6: mov r14, rsi
    r14 = v6208;

    // 0x1806b28b3: xor r10, rax
    r10 = t68;

    // 0x1806b28b6: imul r10, rax
    r10 = t69;

    // 0x1806b28ba: mov rcx, r10
    rcx = v6221;

    // 0x1806b28bd: shr rcx, 0x3c
    rcx = t70;

    // 0x1806b28c1: mov rsi, r10
    rsi = v6221;

    // 0x1806b28c4: shr rsi, 0x20
    rsi = t71;

    // 0x1806b28c8: shr rsi, cl
    rsi = t72;

    // 0x1806b28cb: and r14d, edi
    r14 = t73;

    // 0x1806b28ce: xor rsi, r10
    rsi = t74;

    // 0x1806b28d1: imul rsi, rax
    rsi = t75;

    // 0x1806b28d5: xor rsi, rdx
    rsi = t76;

    // 0x1806b28d8: add rsi, r13
    rsi = t77;

    // 0x1806b28db: sub rsi, r9
    rsi = v6276;

    // 0x1806b28de: sub rsi, r8
    rsi = t78;

    // 0x1806b28eb: add rax, rsi
    rax = t79;

    // 0x1806b28fc: add r12, rbx
    r12 = v6318;

    // 0x1806b28ff: add r12, r9
    r12 = v6326;

    // 0x1806b2912: imul rax, r14
    rax = t80;

    // 0x1806b291a: add rcx, rax
    rcx = t81;

    // 0x1806b2926: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4750;

    // 0x1806b2941: mov r9, rdx
    r9 = v6396;

    // 0x1806b295f: mov r8, rdi
    r8 = v6489;

    // 0x1806b2966: or rax, r8
    rax = v6499;

    // 0x1806b296c: mov r12, r9
    r12 = v6442;

    // 0x1806b29a8: or rax, rdx
    rax = v6587;

    // 0x1806b29ab: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3917;

    // 0x1806b29d9: mov r8, rdi
    r8 = v6697;

    // 0x1806b29e0: or rdx, r8
    rdx = v6707;

    // 0x1806b29e3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3954;

    // 0x1806b29f0: mov r10, r8
    r10 = v6723;

    // 0x1806b2a23: mov r10, qword ptr [rbp - 0x38]
    r10 = v3581;

    // 0x1806b2a27: mov r9, r10
    r9 = v6811;

    // 0x1806b2a2a: xor r9, rdi
    r9 = v6809;

    // 0x1806b2a31: mov rcx, r9
    rcx = v6822;

    // 0x1806b2a38: mov r8, r9
    r8 = v6822;

    // 0x1806b2a42: or rdx, rsi
    rdx = v6795;

    // 0x1806b2a56: mov r9, r10
    r9 = v6811;

    // 0x1806b2a59: mov r11, r10
    r11 = v6811;

    // 0x1806b2a5c: xor r9, rdi
    r9 = v6869;

    // 0x1806b2a63: mov rcx, r9
    rcx = v6882;

    // 0x1806b2a6a: mov rsi, r9
    rsi = v6882;

    // 0x1806b2a95: xor r10, r9
    r10 = v6938;

    // 0x1806b2a9c: mov rcx, r10
    rcx = v6947;

    // 0x1806b2aa3: mov r8, r10
    r8 = v6947;

    // 0x1806b2ac1: mov r10, r11
    r10 = v6873;

    // 0x1806b2ac4: xor r10, r9
    r10 = v6994;

    // 0x1806b2acb: mov rcx, r10
    rcx = v7005;

    // 0x1806b2ad2: mov r11, r10
    r11 = v7005;

    // 0x1806b2b03: sub rdx, rax
    rdx = v6851;

    // 0x1806b2b13: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4884;

    // 0x1806b2b35: add rdx, rax
    rdx = v6603;

    // 0x1806b2b42: mov r9, qword ptr [rbp - 0x50]
    r9 = v2838;

    // 0x1806b2b46: imul rax, r9
    rax = t82;

    // 0x1806b2b4a: sub rax, rdx
    rax = v7138;

    // 0x1806b2b4d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3850;

    // 0x1806b2b51: imul rax, rdi
    rax = v7142;

    // 0x1806b2b55: sub r9, rdx
    r9 = v7136;

    // 0x1806b2b58: mov rcx, r12
    rcx = v6515;

    // 0x1806b2b5b: sub rcx, rdx
    rcx = v7164;

    // 0x1806b2b5e: lea rsi, [rdx + rax]
    rsi = v7152;

    // 0x1806b2b62: sub r9, rax
    r9 = t83;

    // 0x1806b2b65: sub rcx, rax
    rcx = t84;

    // 0x1806b2b68: mov r8, qword ptr [rbp - 0x28]
    r8 = v5368;

    // 0x1806b2b6c: or r8, qword ptr [rbp - 0x18]
    r8 = v5248;

    // 0x1806b2b74: or r8, qword ptr [rbp - 0x20]
    r8 = v7194;

    // 0x1806b2b78: mov rax, r9
    rax = v7176;

    // 0x1806b2b7b: imul rax, r8
    rax = v7219;

    // 0x1806b2b7f: add rsi, rax
    rsi = t85;

    // 0x1806b2b82: sub rcx, rax
    rcx = t86;

    // 0x1806b2b85: mov r11, r14
    r11 = v6251;

    // 0x1806b2b88: or r11, r15
    r11 = t87;

    // 0x1806b2b8b: imul rcx, r11
    rcx = t88;

    // 0x1806b2b8f: add rcx, rsi
    rcx = t89;

    // 0x1806b2bc6: mov r9, r13
    r9 = v7096;

    // 0x1806b2bd8: mov rsi, r13
    rsi = v7096;

    // 0x1806b2c0d: mov rbx, r13
    rbx = v7096;

    // 0x1806b2c14: mov r15, r13
    r15 = v7096;

    // 0x1806b2c64: mov r9, qword ptr [rbp - 0x110]
    r9 = v2980;

    // 0x1806b2c6b: sub r9, rax
    r9 = t90;

    // 0x1806b2c71: imul r9, r8
    r9 = v7609;

    // 0x1806b2c75: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3078;

    // 0x1806b2c7f: add rax, r9
    rax = t91;

    // 0x1806b2c82: sub rsi, r9
    rsi = t92;

    // 0x1806b2c85: imul rsi, r11
    rsi = t93;

    // 0x1806b2c89: add rsi, rax
    rsi = t94;

    // 0x1806b2c8c: mov r10, rsi
    r10 = v7658;

    // 0x1806b2c8f: mov rax, qword ptr [rbp - 0x38]
    rax = v3581;

    // 0x1806b2ca2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5179;

    // 0x1806b2cad: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3525;

    // 0x1806b2cb7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5194;

    // 0x1806b2cc8: or rax, rbx
    rax = v7678;

    // 0x1806b2cce: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1806b2cd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6375;

    // 0x1806b2ce7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3505;

    // 0x1806b2cfb: or rax, rcx
    rax = v7803;

    // 0x1806b2cfe: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4501;

    // 0x1806b2d09: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4473;

    // 0x1806b2d10: or r15, rcx
    r15 = v7826;

    // 0x1806b2d1e: or r15, rcx
    r15 = v7835;

    // 0x1806b2d21: mov r14, rax
    r14 = v7810;

    // 0x1806b2d2a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7104;

    // 0x1806b2d2e: imul r15, rdi
    r15 = v7868;

    // 0x1806b2d32: mov r9, r14
    r9 = v7860;

    // 0x1806b2d38: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3013;

    // 0x1806b2d3f: add rcx, r9
    rcx = t95;

    // 0x1806b2d42: add r9, qword ptr [rbp - 0x120]
    r9 = t96;

    // 0x1806b2d4c: imul rcx, r8
    rcx = v7894;

    // 0x1806b2d50: add r15, rcx
    r15 = t97;

    // 0x1806b2d53: sub r9, rcx
    r9 = t98;

    // 0x1806b2d60: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2866;

    // 0x1806b2d74: imul r9, r11
    r9 = t99;

    // 0x1806b2d7e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4750;

    // 0x1806b2d85: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3917;

    // 0x1806b2d8c: add r9, r15
    r9 = t100;

    // 0x1806b2d97: sub rsi, rdx
    rsi = v7988;

    // 0x1806b2d9a: mov r15, rdi
    r15 = v7876;

    // 0x1806b2da1: add rsi, rdx
    rsi = v7979;

    // 0x1806b2da4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3052;

    // 0x1806b2dab: sub rcx, rsi
    rcx = v8036;

    // 0x1806b2dae: imul rcx, r8
    rcx = v8038;

    // 0x1806b2db2: sub r10, rsi
    r10 = v7942;

    // 0x1806b2db5: add rsi, rcx
    rsi = v8046;

    // 0x1806b2db8: sub r10, rcx
    r10 = t101;

    // 0x1806b2dc5: add rcx, r10
    rcx = t102;

    // 0x1806b2dc8: imul rcx, r11
    rcx = t103;

    // 0x1806b2dcc: add rcx, rsi
    rcx = t104;

    // 0x1806b2dd7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7273;

    // 0x1806b2dde: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2894;

    // 0x1806b2de5: or rcx, rdx
    rcx = v8109;

    // 0x1806b2de8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3117;

    // 0x1806b2def: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3091;

    // 0x1806b2df6: sub rsi, r9
    rsi = t105;

    // 0x1806b2df9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5764;

    // 0x1806b2dfd: or rcx, rdx
    rcx = v8137;

    // 0x1806b2e00: or rcx, r11
    rcx = v7243;

    // 0x1806b2e03: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5368;

    // 0x1806b2e07: or rcx, rdi
    rcx = v8146;

    // 0x1806b2e0a: imul rcx, rsi
    rcx = t106;

    // 0x1806b2e0e: add rcx, r9
    rcx = t107;

    // 0x1806b2e19: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3581;

    // 0x1806b2e20: imul rcx, r15
    rcx = v8187;

    // 0x1806b2e2a: mov r15, qword ptr [rbp - 0x58]
    r15 = v3850;

    // 0x1806b2e2e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7194;

    // 0x1806b2e35: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3104;

    // 0x1806b2e3c: add rsi, r14
    rsi = v8207;

    // 0x1806b2e43: mov r8, qword ptr [rbp - 0x148]
    r8 = v3130;

    // 0x1806b2e4a: lea rcx, [r14 + r8]
    rcx = v8240;

    // 0x1806b2e4e: add r14, r13
    r14 = v7096;

    // 0x1806b2e51: add rax, rsi
    rax = v8236;

    // 0x1806b2e54: sub rcx, rsi
    rcx = v8242;

    // 0x1806b2e57: sub r14, rsi
    r14 = v8244;

    // 0x1806b2e5e: mov r13, rdx
    r13 = v8137;

    // 0x1806b2e61: add rax, rcx
    rax = v8276;

    // 0x1806b2e64: sub r14, rcx
    r14 = v8268;

    // 0x1806b2e6b: add r14, rax
    r14 = v8282;

    // 0x1806b2e76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2825;

    // 0x1806b2e7d: mov rax, qword ptr [rbp - 0x88]
    rax = v2864;

    // 0x1806b2e84: sub rax, rsi
    rax = t108;

    // 0x1806b2e87: add rax, rbx
    rax = t109;

    // 0x1806b2e94: add rcx, rax
    rcx = t110;

    // 0x1806b2e97: mov rax, r8
    rax = v8240;

    // 0x1806b2eae: mov rax, rsi
    rax = v8321;

    // 0x1806b2eb1: mov r9, rsi
    r9 = v8321;

    // 0x1806b2eb7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5248;

    // 0x1806b2ebb: imul rcx, r10
    rcx = v8343;

    // 0x1806b2ebf: mov rsi, rax
    rsi = v8382;

    // 0x1806b2ec2: sub rsi, rcx
    rsi = t111;

    // 0x1806b2ec5: add rdx, rsi
    rdx = t112;

    // 0x1806b2ec8: mov r11, rdi
    r11 = v8153;

    // 0x1806b2ecf: sub rsi, rdx
    rsi = v8398;

    // 0x1806b2edc: add rdi, rsi
    rdi = t113;

    // 0x1806b2edf: add rcx, r9
    rcx = t114;

    // 0x1806b2ee2: add rcx, rdx
    rcx = v8438;

    // 0x1806b2eef: add rdx, rcx
    rdx = t115;

    // 0x1806b2ef6: add rdx, rdi
    rdx = v8456;

    // 0x1806b2f01: mov rdx, r8
    rdx = v8240;

    // 0x1806b2f08: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3143;

    // 0x1806b2f0c: mov rcx, rdi
    rcx = v8496;

    // 0x1806b2f16: mov r8, qword ptr [rbp - 0x158]
    r8 = v2851;

    // 0x1806b2f34: sub rax, rdx
    rax = v8517;

    // 0x1806b2f44: add rdx, r9
    rdx = v8380;

    // 0x1806b2f5b: add rax, rcx
    rax = v8583;

    // 0x1806b2f66: mov rcx, rdi
    rcx = v8496;

    // 0x1806b2f8b: add rcx, rax
    rcx = v8625;

    // 0x1806b2f96: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5439;

    // 0x1806b2f9d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5835;

    // 0x1806b2fb7: mov rdx, rcx
    rdx = v8687;

    // 0x1806b2fcb: add rcx, rax
    rcx = v8699;

    // 0x1806b2ff2: imul r9, r15
    r9 = v8742;

    // 0x1806b2ff6: imul rdi, r15
    rdi = v8734;

    // 0x1806b3007: imul rax, r10
    rax = v8754;

    // 0x1806b301f: sub rdi, rcx
    rdi = v8766;

    // 0x1806b3033: sub rdi, rdx
    rdi = v8788;

    // 0x1806b3043: imul rsi, qword ptr [rbp - 0xc0]
    rsi = v8820;

    // 0x1806b304e: mov r10, rdi
    r10 = v8832;

    // 0x1806b305e: imul rdi, qword ptr [rbp - 0x40]
    rdi = t116;

    // 0x1806b3069: add r9, rcx
    r9 = v8864;

    // 0x1806b306c: add r9, rdx
    r9 = v8872;

    // 0x1806b306f: mov rax, r9
    rax = v8880;

    // 0x1806b3075: add rax, rdi
    rax = t117;

    // 0x1806b3078: add rax, qword ptr [rbp - 0x10]
    rax = t118;

    // 0x1806b307c: mov rcx, rax
    rcx = v8906;

    // 0x1806b3089: add rax, rcx
    rax = t119;

    // 0x1806b3093: pop rbp
    rbp = v2057;

    // 0x1803c68ca: mov rsp, r12
    rsp = v7747;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7254;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7666;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7995;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8088;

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
    rsi = v8166;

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
    rax = v8302;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c68da: call qword ptr [rax + 0x178]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t120;
    *(uint8_t*)0x7fff001fee4e = t121;
    *(uint8_t*)0x7fff001fee4d = t122;
    *(uint8_t*)0x7fff001fee4c = t123;
    *(uint8_t*)0x7fff001fee4b = t124;
    *(uint8_t*)0x7fff001fee4a = t125;
    *(uint8_t*)0x7fff001fee49 = t126;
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
    *(uint8_t*)0x7fff001fee7f = t127;
    *(uint8_t*)0x7fff001fee7e = t128;
    *(uint8_t*)0x7fff001fee7d = t129;
    *(uint8_t*)0x7fff001fee7c = t130;
    *(uint8_t*)0x7fff001fee7b = t131;
    *(uint8_t*)0x7fff001fee7a = t132;
    *(uint8_t*)0x7fff001fee79 = t133;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t134;
    *(uint8_t*)0x7fff001fee26 = t135;
    *(uint8_t*)0x7fff001fee25 = t136;
    *(uint8_t*)0x7fff001fee24 = t137;
    *(uint8_t*)0x7fff001fee23 = t138;
    *(uint8_t*)0x7fff001fee22 = t139;
    *(uint8_t*)0x7fff001fee21 = t140;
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
    *(uint8_t*)0x7fff001feebf = t141;
    *(uint8_t*)0x7fff001feebe = t142;
    *(uint8_t*)0x7fff001feebd = t143;
    *(uint8_t*)0x7fff001feebc = t144;
    *(uint8_t*)0x7fff001feebb = t145;
    *(uint8_t*)0x7fff001feeba = t146;
    *(uint8_t*)0x7fff001feeb9 = t147;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t148;
    *(uint8_t*)0x7fff001feec6 = t149;
    *(uint8_t*)0x7fff001feec5 = t150;
    *(uint8_t*)0x7fff001feec4 = t151;
    *(uint8_t*)0x7fff001feec3 = t152;
    *(uint8_t*)0x7fff001feec2 = t153;
    *(uint8_t*)0x7fff001feec1 = t154;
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
    *(uint8_t*)0x7fff001feee7 = t155;
    *(uint8_t*)0x7fff001feee6 = t156;
    *(uint8_t*)0x7fff001feee5 = t157;
    *(uint8_t*)0x7fff001feee4 = t158;
    *(uint8_t*)0x7fff001feee3 = t159;
    *(uint8_t*)0x7fff001feee2 = t160;
    *(uint8_t*)0x7fff001feee1 = t161;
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
    *(uint8_t*)0x7fff001feeff = t162;
    *(uint8_t*)0x7fff001feefe = t163;
    *(uint8_t*)0x7fff001feefd = t164;
    *(uint8_t*)0x7fff001feefc = t165;
    *(uint8_t*)0x7fff001feefb = t166;
    *(uint8_t*)0x7fff001feefa = t167;
    *(uint8_t*)0x7fff001feef9 = t168;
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
    *(uint8_t*)0x7fff001fef0f = t169;
    *(uint8_t*)0x7fff001fef0e = t170;
    *(uint8_t*)0x7fff001fef0d = t171;
    *(uint8_t*)0x7fff001fef0c = t172;
    *(uint8_t*)0x7fff001fef0b = t173;
    *(uint8_t*)0x7fff001fef0a = t174;
    *(uint8_t*)0x7fff001fef09 = t175;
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
    *(uint8_t*)0x7fff001fef37 = t176;
    *(uint8_t*)0x7fff001fef36 = t177;
    *(uint8_t*)0x7fff001fef35 = t178;
    *(uint8_t*)0x7fff001fef34 = t179;
    *(uint8_t*)0x7fff001fef33 = t180;
    *(uint8_t*)0x7fff001fef32 = t181;
    *(uint8_t*)0x7fff001fef31 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef7f = t190;
    *(uint8_t*)0x7fff001fef7e = t191;
    *(uint8_t*)0x7fff001fef7d = t192;
    *(uint8_t*)0x7fff001fef7c = t193;
    *(uint8_t*)0x7fff001fef7b = t194;
    *(uint8_t*)0x7fff001fef7a = t195;
    *(uint8_t*)0x7fff001fef79 = t196;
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
    *(uint8_t*)0x7fff001fefbf = t197;
    *(uint8_t*)0x7fff001fefbe = t198;
    *(uint8_t*)0x7fff001fefbd = t199;
    *(uint8_t*)0x7fff001fefbc = t200;
    *(uint8_t*)0x7fff001fefbb = t201;
    *(uint8_t*)0x7fff001fefba = t202;
    *(uint8_t*)0x7fff001fefb9 = t203;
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

    // 0x1803912d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180923cdd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180923ce1: mov dword ptr [r12 + 0x198], 0x3d131607
    *(uint32_t*)0x7fff001fefd8 = 0x3d131607;

    // 0x180923cf7: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x180923d09: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x180923d1e: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x1806b1de5: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806b1df4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x7a;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0xda;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint8_t*)0x7fff001fed93 = 0xd8;
    *(uint8_t*)0x7fff001fed92 = 0x67;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v2825;

    // 0x1806b1e00: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t204;
    *(uint8_t*)0x7fff001fede6 = t205;
    *(uint8_t*)0x7fff001fede5 = t206;
    *(uint8_t*)0x7fff001fede4 = t207;
    *(uint8_t*)0x7fff001fede3 = t208;
    *(uint8_t*)0x7fff001fede2 = t209;
    *(uint8_t*)0x7fff001fede1 = t210;
    *(uint64_t*)0x7fff001fede0 = v2838;

    // 0x1806b1e09: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2851;

    // 0x1806b1e39: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c3e501b31646cdd;

    // 0x1806b1e3f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2894;

    // 0x1806b1e52: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c3e501b31646cde;

    // 0x1806b1e5b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x1806b1e69: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t211;
    *(uint8_t*)0x7fff001fee1e = t212;
    *(uint8_t*)0x7fff001fee1d = t213;
    *(uint8_t*)0x7fff001fee1c = t214;
    *(uint8_t*)0x7fff001fee1b = t215;
    *(uint8_t*)0x7fff001fee1a = t216;
    *(uint8_t*)0x7fff001fee19 = t217;
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x1806b1e85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t218;
    *(uint8_t*)0x7fff001fed26 = t219;
    *(uint8_t*)0x7fff001fed25 = t220;
    *(uint8_t*)0x7fff001fed24 = t221;
    *(uint8_t*)0x7fff001fed23 = t222;
    *(uint8_t*)0x7fff001fed22 = t223;
    *(uint8_t*)0x7fff001fed21 = t224;
    *(uint64_t*)0x7fff001fed20 = v2980;

    // 0x1806b1e9e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t225;
    *(uint8_t*)0x7fff001fed1e = t226;
    *(uint8_t*)0x7fff001fed1d = t227;
    *(uint8_t*)0x7fff001fed1c = t228;
    *(uint8_t*)0x7fff001fed1b = t229;
    *(uint8_t*)0x7fff001fed1a = t230;
    *(uint8_t*)0x7fff001fed19 = t231;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x1806b1ead: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t232;
    *(uint8_t*)0x7fff001fedf6 = t233;
    *(uint8_t*)0x7fff001fedf5 = t234;
    *(uint8_t*)0x7fff001fedf4 = t235;
    *(uint8_t*)0x7fff001fedf3 = t236;
    *(uint8_t*)0x7fff001fedf2 = t237;
    *(uint8_t*)0x7fff001fedf1 = t238;
    *(uint64_t*)0x7fff001fedf0 = v3026;

    // 0x1806b1eb9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3039;

    // 0x1806b1ec5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t239;
    *(uint8_t*)0x7fff001fed0e = t240;
    *(uint8_t*)0x7fff001fed0d = t241;
    *(uint8_t*)0x7fff001fed0c = t242;
    *(uint8_t*)0x7fff001fed0b = t243;
    *(uint8_t*)0x7fff001fed0a = t244;
    *(uint8_t*)0x7fff001fed09 = t245;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x1806b1ed4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t246;
    *(uint8_t*)0x7fff001fed16 = t247;
    *(uint8_t*)0x7fff001fed15 = t248;
    *(uint8_t*)0x7fff001fed14 = t249;
    *(uint8_t*)0x7fff001fed13 = t250;
    *(uint8_t*)0x7fff001fed12 = t251;
    *(uint8_t*)0x7fff001fed11 = t252;
    *(uint64_t*)0x7fff001fed10 = v3065;

    // 0x1806b1ee3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3078;

    // 0x1806b1ef2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t253;
    *(uint8_t*)0x7fff001fecfe = t254;
    *(uint8_t*)0x7fff001fecfd = t255;
    *(uint8_t*)0x7fff001fecfc = t256;
    *(uint8_t*)0x7fff001fecfb = t257;
    *(uint8_t*)0x7fff001fecfa = t258;
    *(uint8_t*)0x7fff001fecf9 = t259;
    *(uint64_t*)0x7fff001fecf8 = v3091;

    // 0x1806b1f01: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x1806b1f10: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x3d;
    *(uint8_t*)0x7fff001fed02 = 0x13;
    *(uint8_t*)0x7fff001fed01 = 0x16;
    *(uint64_t*)0x7fff001fed00 = v3117;

    // 0x1806b1f1f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x36;
    *(uint8_t*)0x7fff001fecee = 0x6b;
    *(uint8_t*)0x7fff001feced = 0x9e;
    *(uint8_t*)0x7fff001fecec = 0xe7;
    *(uint8_t*)0x7fff001feceb = 0x24;
    *(uint8_t*)0x7fff001fecea = 0xb6;
    *(uint8_t*)0x7fff001fece9 = 0xe8;
    *(uint64_t*)0x7fff001fece8 = v3130;

    // 0x1806b1f2e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xcc;
    *(uint8_t*)0x7fff001fedb6 = 0x9c;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x24;
    *(uint8_t*)0x7fff001fedb3 = 0x8e;
    *(uint8_t*)0x7fff001fedb2 = 0x18;
    *(uint8_t*)0x7fff001fedb1 = 0x46;
    *(uint64_t*)0x7fff001fedb0 = v3143;

    // 0x1806b2030: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x90;
    *(uint8_t*)0x7fff001fedd6 = 0x9b;
    *(uint8_t*)0x7fff001fedd5 = 0x8;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0xcb;
    *(uint8_t*)0x7fff001fedd2 = 0x9b;
    *(uint8_t*)0x7fff001fedd1 = 0xf5;
    *(uint64_t*)0x7fff001fedd0 = v2866;

    // 0x1806b203e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t260;
    *(uint8_t*)0x7fff001fee16 = t261;
    *(uint8_t*)0x7fff001fee15 = t262;
    *(uint8_t*)0x7fff001fee14 = t263;
    *(uint8_t*)0x7fff001fee13 = t264;
    *(uint8_t*)0x7fff001fee12 = t265;
    *(uint8_t*)0x7fff001fee11 = t266;
    *(uint64_t*)0x7fff001fee10 = v3441;

    // 0x1806b2042: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t267;
    *(uint8_t*)0x7fff001fedae = t268;
    *(uint8_t*)0x7fff001fedad = t269;
    *(uint8_t*)0x7fff001fedac = t270;
    *(uint8_t*)0x7fff001fedab = t271;
    *(uint8_t*)0x7fff001fedaa = t272;
    *(uint8_t*)0x7fff001feda9 = t273;
    *(uint64_t*)0x7fff001feda8 = v2864;

    // 0x1806b2059: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1806b2071: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3505;

    // 0x1806b2087: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3525;

    // 0x1806b2090: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1806b2097: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1806b20b0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3581;

    // 0x1806b20bd: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b20ce: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1806b20db: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b20ed: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2124: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3850;

    // 0x1806b2171: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3917;

    // 0x1806b217c: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3954;

    // 0x1806b2185: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x1806b21aa: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1806b22d3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1806b22e6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2301: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4473;

    // 0x1806b2308: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2315: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4501;

    // 0x1806b2321: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b232d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806b234b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1806b2387: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x104f4482be9af2f6;

    // 0x1806b23c6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4750;

    // 0x1806b2421: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t274;
    *(uint8_t*)0x7fff001fed6e = t275;
    *(uint8_t*)0x7fff001fed6d = t276;
    *(uint8_t*)0x7fff001fed6c = t277;
    *(uint8_t*)0x7fff001fed6b = t278;
    *(uint8_t*)0x7fff001fed6a = t279;
    *(uint8_t*)0x7fff001fed69 = t280;
    *(uint64_t*)0x7fff001fed68 = v4884;

    // 0x1806b251d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4689;

    // 0x1806b2528: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v5179;

    // 0x1806b2533: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x2;
    *(uint64_t*)0x7fff001fed58 = v5194;

    // 0x1806b257d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5248;

    // 0x1806b2588: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x73;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0xed;
    *(uint8_t*)0x7fff001fed84 = 0x63;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x5a;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v5261;

    // 0x1806b25d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7751fcf3e3482005;

    // 0x1806b25e5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5368;

    // 0x1806b261b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0xcc;
    *(uint8_t*)0x7fff001fed4d = 0x3c;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xb6;
    *(uint8_t*)0x7fff001fed4a = 0x78;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v5439;

    // 0x1806b271f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x52ce6ab9e1952add;

    // 0x1806b2733: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5764;

    // 0x1806b2766: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x8a;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0xa9;
    *(uint8_t*)0x7fff001fed53 = 0x2b;
    *(uint8_t*)0x7fff001fed52 = 0xb7;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v5835;

    // 0x1806b2896: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6175;

    // 0x1806b28cb: and r14d, edi
    *(bytes<0>*)<sym> = t288;

    // 0x1806b2916: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t289;
    *(uint8_t*)0x7fff001fedf6 = t290;
    *(uint8_t*)0x7fff001fedf5 = t291;
    *(uint8_t*)0x7fff001fedf4 = t292;
    *(uint8_t*)0x7fff001fedf3 = t293;
    *(uint8_t*)0x7fff001fedf2 = t294;
    *(uint8_t*)0x7fff001fedf1 = t295;
    *(uint64_t*)0x7fff001fedf0 = v6251;

    // 0x1806b291d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
    *(uint64_t*)0x7fff001fee20 = v6375;

    // 0x1806b294e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2955: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806b297f: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b29c8: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b29d0: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806b29fa: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2b2d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7104;

    // 0x1806b2b70: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7194;

    // 0x1806b2ba0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7273;

    // 0x1806b2be8: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2bee: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x11101fb7;

    // 0x1806b2c22: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2c2e: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2c41: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x392fbd0f;

    // 0x1806b2c98: cmp eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1806b2cbe: mov dword ptr [rdi + r9], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1806b2ccb: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2cd9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t303;
    *(uint8_t*)0x7fff001fee46 = t304;
    *(uint8_t*)0x7fff001fee45 = t305;
    *(uint8_t*)0x7fff001fee44 = t306;
    *(uint8_t*)0x7fff001fee43 = t307;
    *(uint8_t*)0x7fff001fee42 = t308;
    *(uint8_t*)0x7fff001fee41 = t309;
    *(uint64_t*)0x7fff001fee40 = v7749;

    // 0x1806b2cdd: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t310;
    *(uint8_t*)0x7fff001fee7e = t311;
    *(uint8_t*)0x7fff001fee7d = t312;
    *(uint8_t*)0x7fff001fee7c = t313;
    *(uint8_t*)0x7fff001fee7b = t314;
    *(uint8_t*)0x7fff001fee7a = t315;
    *(uint8_t*)0x7fff001fee79 = t316;
    *(uint64_t*)0x7fff001fee78 = v7254;

    // 0x1806b2ce2: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t317;
    *(uint8_t*)0x7fff001feebe = t318;
    *(uint8_t*)0x7fff001feebd = t319;
    *(uint8_t*)0x7fff001feebc = t320;
    *(uint8_t*)0x7fff001feebb = t321;
    *(uint8_t*)0x7fff001feeba = t322;
    *(uint8_t*)0x7fff001feeb9 = t323;
    *(uint64_t*)0x7fff001feeb8 = v7666;

    // 0x1806b2d8f: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t324;
    *(uint8_t*)0x7fff001feec6 = t325;
    *(uint8_t*)0x7fff001feec5 = t326;
    *(uint8_t*)0x7fff001feec4 = t327;
    *(uint8_t*)0x7fff001feec3 = t328;
    *(uint8_t*)0x7fff001feec2 = t329;
    *(uint8_t*)0x7fff001feec1 = t330;
    *(uint64_t*)0x7fff001feec0 = v7995;

    // 0x1806b2dcf: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t331;
    *(uint8_t*)0x7fff001fef0e = t332;
    *(uint8_t*)0x7fff001fef0d = t333;
    *(uint8_t*)0x7fff001fef0c = t334;
    *(uint8_t*)0x7fff001fef0b = t335;
    *(uint8_t*)0x7fff001fef0a = t336;
    *(uint8_t*)0x7fff001fef09 = t337;
    *(uint64_t*)0x7fff001fef08 = v8088;

    // 0x1806b2e11: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v8166;

    // 0x1806b2e6e: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8302;

    // 0x1806b2ef9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t345;
    *(uint8_t*)0x7fff001fefde = t346;
    *(uint8_t*)0x7fff001fefdd = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v8468;

    // 0x1806b2f5e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v8595;

    // 0x1806b2f8e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x75;
    *(uint8_t*)0x7fff001fefee = 0xa8;
    *(uint8_t*)0x7fff001fefed = 0xa0;
    *(uint8_t*)0x7fff001fefeb = 0xcc;
    *(uint8_t*)0x7fff001fefea = 0x9c;
    *(uint8_t*)0x7fff001fefe9 = 0xfd;
    *(uint64_t*)0x7fff001fefe8 = v8646;

    // 0x1806b2fce: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x9b;
    *(uint8_t*)0x7fff001feff6 = 0x8d;
    *(uint8_t*)0x7fff001feff5 = 0x4c;
    *(uint8_t*)0x7fff001feff4 = 0x56;
    *(uint8_t*)0x7fff001feff3 = 0x9a;
    *(uint8_t*)0x7fff001feff2 = 0x1;
    *(uint8_t*)0x7fff001feff1 = 0x78;
    *(uint64_t*)0x7fff001feff0 = v8711;

    // 0x1803c68cd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803c68d2;

    // 0x1803c68da: call qword ptr [rax + 0x178]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803c68e0;

    // 0x4432: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
