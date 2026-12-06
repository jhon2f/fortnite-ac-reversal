# Devirtualized pseudocode — chain driver_140453987

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453987` |
| seed | `0xa1fdeef9250d36a2` |
| insns_emulated | `4000` |
| expected_insns | `1589` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x125a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1511 |
| raw mem_writes | 6078 |
| stmts after lifting | 7589 |
| constant-only writes before fold | 6582 |
| constant-only writes after fold  | 6582 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 5816 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x125c
```

## CSE common sub-expressions

```
    t1 = (v2813 & v2811)
    t2 = (0x8 + v2792)
    t3 = (v2822 & v2811)
    t4 = (v2831 >> 0x21)
    t5 = zext<?>(v2848)
    t6 = zext<?>(v2851)
    t7 = (v2852 << 0x21)
    t8 = (v2860 | v2824)
    t9 = (v2904 - v2867)
   t10 = (v2972 + v2051)
   t11 = (v3129 + v3370)
   t12 = (v3131 + v3370)
   t13 = (v3427 - v2792)
   t14 = (v3551 - v2792)
   t15 = (v3566 - v3532)
   t16 = (v3532 + v2792)
   t17 = (0x2 + v3553)
   t18 = (v3596 & v3598)
   t19 = zext<?>(v3615)
   t20 = (v3616 << 0x21)
   t21 = (v3626 | v3600)
   t22 = (v3851 - v3633)
   t23 = (v3993 - v3633)
   t24 = (v3976 + v3633)
   t25 = (v3995 - v3976)
   t26 = (v4237 - v4239)
   t27 = (v4241 + v4251)
   t28 = (v4415 - v4239)
   t29 = (v4417 + v4251)
   t30 = (v4425 - v4400)
   t31 = (v4437 + v4239)
   t32 = (v4400 + v4456)
   t33 = (v4839 - v4835)
   t34 = (v4835 + v4464)
   t35 = (v4241 + v5085)
   t36 = (v5085 + v4417)
   t37 = (v5220 - v5216)
   t38 = (v5076 + v4464)
   t39 = (v5236 + v5216)
   t40 = (v5244 + v5254)
   t41 = (v6190 + v6204)
   t42 = (v6206 - v6208)
   t43 = (v6210 - v6200)
   t44 = (v6266 - v6226)
   t45 = (v6282 + v6226)
   t46 = (v7953 ^ v7949)
   t47 = (v7955 * v7949)
   t48 = (v7966 >> 0x3c)
   t49 = (v7975 >> 0x20)
   t50 = (v7977 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
   t51 = (v7993 ^ v7991)
   t52 = (v7995 * v7991)
   t53 = (v8006 >> 0x3c)
   t54 = (v8015 >> 0x20)
   t55 = (v8017 >> (zext<64>(extract<7:0>(v8008)) & 0x3f))
   t56 = (v7984 ^ v7962)
   t57 = (v8031 * v7949)
   t58 = (v8024 ^ v8002)
   t59 = (v8042 * v7991)
   t60 = (v8038 ^ v8049)
   t61 = (v8060 ^ v8053)
   t62 = (v8071 ^ v8069)
   t63 = (v8073 * v8069)
   t64 = (v8084 >> 0x3c)
   t65 = (v8093 >> 0x20)
   t66 = (v8095 >> (zext<64>(extract<7:0>(v8086)) & 0x3f))
   t67 = (v8102 ^ v8080)
   t68 = (v8109 * v8069)
   t69 = (v8116 ^ v8049)
   t70 = (v8127 ^ v8120)
   t71 = (v8138 ^ v8136)
   t72 = (v8140 * v8136)
   t73 = (v8151 >> 0x3c)
   t74 = (v8160 >> 0x20)
   t75 = (v8162 >> (zext<64>(extract<7:0>(v8153)) & 0x3f))
   t76 = (v8129 | v8062)
   t77 = (v8169 ^ v8147)
   t78 = (v8183 * v8136)
   t79 = (v8190 ^ v8049)
   t80 = (v8201 ^ v8194)
   t81 = (v8203 | v8176)
   t82 = concat(0x0, ((v8266 == 1) ? 0x1 : 0x0))
   t83 = (v7951 ^ v8281)
   t84 = (v8283 * v8281)
   t85 = (v8294 >> 0x3c)
   t86 = (v8303 >> 0x20)
   t87 = (v8305 >> (zext<64>(extract<7:0>(v8296)) & 0x3f))
   t88 = (v8312 ^ v8290)
   t89 = (v8319 * v8281)
   t90 = (v8326 ^ v8049)
   t91 = (v8330 - v6741)
   t92 = (v8377 - v7825)
   t93 = (v8409 + v8401)
   t94 = (v8540 - v8534)
   t95 = (v8526 - v8534)
   t96 = (v8548 + v8588)
   t97 = (v8558 - v8588)
   t98 = (v8779 + v8687)
   t99 = (v8804 - v8802)
  t100 = (v8814 + v8802)
  t101 = (v8957 - v8961)
  t102 = (v8971 + v8963)
  t103 = (v8981 + v8961)
  t104 = (v9103 - v9107)
  t105 = (v9117 + v9109)
  t106 = (v9107 + v9245)
  t107 = (v9245 + v8981)
  t108 = -(v9257)
  t109 = (v9405 - v8961)
  t110 = (v9427 + v9407)
  t111 = (v9431 - v9423)
  t112 = (v9447 + v9439)
  t113 = (v9579 + v9407)
  t114 = (v9583 - v9423)
  t115 = (v9591 - v9575)
  t116 = (v9607 + v9599)
  t117 = (v9735 + v9407)
  t118 = (v9739 - v9423)
  t119 = (v9751 - v9575)
  t120 = (v9759 - v9747)
  t121 = (v9775 + v9767)
  t122 = (v9249 + v9423)
  t123 = (v9397 - v9423)
  t124 = (v9785 + v9575)
  t125 = (v9793 - v9575)
  t126 = (v9801 + v9747)
  t127 = (v9809 - v9747)
  t128 = (v9817 + v9835)
  t129 = (v9825 - v9835)
  t130 = (v9839 + v9859)
  t131 = (v9871 * v9878)
  t132 = (v9880 + v9847)
  t133 = (v9884 - v9859)
  t134 = (v9847 - v9859)
  t135 = (v9961 + v5617)
  t136 = (v10229 * v10225)
  t137 = (v10231 + v9878)
  t138 = (v10243 * v10227)
  t139 = (v10249 * v10227)
  t140 = (v10245 + v10262)
  t141 = (v10256 - v10262)
  t142 = (v10282 + v10266)
  t143 = (v10305 + v3090)
  t144 = (v10307 - v10317)
  t145 = (v10317 + v8679)
  t146 = (v10333 + v10329)
  t147 = (v10360 - v10362)
  t148 = (v10372 + v10362)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = (v2824 - v2815)
  t234 = extract<31:0>(v2833)
  t235 = (v2848 + zext<?>(v2842))
  t236 = extract<63:56>(v2980)
  t237 = extract<55:48>(v2980)
  t238 = extract<47:40>(v2980)
  t239 = extract<39:32>(v2980)
  t240 = extract<31:24>(v2980)
  t241 = extract<23:16>(v2980)
  t242 = extract<15:8>(v2980)
  t243 = extract<63:56>(v3012)
  t244 = extract<55:48>(v3012)
  t245 = extract<47:40>(v3012)
  t246 = extract<39:32>(v3012)
  t247 = extract<31:24>(v3012)
  t248 = extract<23:16>(v3012)
  t249 = extract<15:8>(v3012)
  t250 = extract<63:56>(v3038)
  t251 = extract<55:48>(v3038)
  t252 = extract<47:40>(v3038)
  t253 = extract<39:32>(v3038)
  t254 = extract<31:24>(v3038)
  t255 = extract<23:16>(v3038)
  t256 = extract<15:8>(v3038)
  t257 = extract<63:56>(v3077)
  t258 = extract<55:48>(v3077)
  t259 = extract<47:40>(v3077)
  t260 = extract<39:32>(v3077)
  t261 = extract<31:24>(v3077)
  t262 = extract<23:16>(v3077)
  t263 = extract<15:8>(v3077)
  t264 = extract<63:56>(v3090)
  t265 = extract<55:48>(v3090)
  t266 = extract<47:40>(v3090)
  t267 = extract<39:32>(v3090)
  t268 = extract<31:24>(v3090)
  t269 = extract<23:16>(v3090)
  t270 = extract<15:8>(v3090)
  t271 = extract<63:56>(v3103)
  t272 = extract<55:48>(v3103)
  t273 = extract<47:40>(v3103)
  t274 = extract<39:32>(v3103)
  t275 = extract<31:24>(v3103)
  t276 = extract<23:16>(v3103)
  t277 = extract<15:8>(v3103)
  t278 = extract<63:56>(v3116)
  t279 = extract<55:48>(v3116)
  t280 = extract<47:40>(v3116)
  t281 = extract<39:32>(v3116)
  t282 = extract<31:24>(v3116)
  t283 = extract<23:16>(v3116)
  t284 = extract<15:8>(v3116)
  t285 = extract<63:56>(v3389)
  t286 = extract<55:48>(v3389)
  t287 = extract<47:40>(v3389)
  t288 = extract<39:32>(v3389)
  t289 = extract<31:24>(v3389)
  t290 = extract<23:16>(v3389)
  t291 = extract<15:8>(v3389)
  t292 = extract<63:56>(v3408)
  t293 = extract<55:48>(v3408)
  t294 = extract<47:40>(v3408)
  t295 = extract<39:32>(v3408)
  t296 = extract<31:24>(v3408)
  t297 = extract<23:16>(v3408)
  t298 = extract<15:8>(v3408)
  t299 = extract<63:56>(v2792)
  t300 = extract<55:48>(v2792)
  t301 = extract<47:40>(v2792)
  t302 = extract<39:32>(v2792)
  t303 = extract<31:24>(v2792)
  t304 = extract<23:16>(v2792)
  t305 = extract<15:8>(v2792)
  t306 = (v3600 - 0x2)
  t307 = (extract<31:0>(v2833) + zext<?>(v3609))
  t308 = extract<63:56>(v8645)
  t309 = extract<55:48>(v8645)
  t310 = extract<47:40>(v8645)
  t311 = extract<39:32>(v8645)
  t312 = extract<31:24>(v8645)
  t313 = extract<23:16>(v8645)
  t314 = extract<15:8>(v8645)
  t315 = extract<63:56>(v8783)
  t316 = extract<55:48>(v8783)
  t317 = extract<47:40>(v8783)
  t318 = extract<39:32>(v8783)
  t319 = extract<31:24>(v8783)
  t320 = extract<23:16>(v8783)
  t321 = extract<15:8>(v8783)
  t322 = extract<63:56>(v8818)
  t323 = extract<55:48>(v8818)
  t324 = extract<47:40>(v8818)
  t325 = extract<39:32>(v8818)
  t326 = extract<31:24>(v8818)
  t327 = extract<23:16>(v8818)
  t328 = extract<15:8>(v8818)
  t329 = extract<63:56>(v9936)
  t330 = extract<55:48>(v9936)
  t331 = extract<47:40>(v9936)
  t332 = extract<39:32>(v9936)
  t333 = extract<31:24>(v9936)
  t334 = extract<23:16>(v9936)
  t335 = extract<15:8>(v9936)
  t336 = extract<63:56>(v9965)
  t337 = extract<55:48>(v9965)
  t338 = extract<47:40>(v9965)
  t339 = extract<39:32>(v9965)
  t340 = extract<31:24>(v9965)
  t341 = extract<23:16>(v9965)
  t342 = extract<15:8>(v9965)
  t343 = extract<63:56>(v10286)
  t344 = extract<55:48>(v10286)
  t345 = extract<47:40>(v10286)
  t346 = extract<39:32>(v10286)
  t347 = extract<31:24>(v10286)
  t348 = extract<23:16>(v10286)
  t349 = extract<15:8>(v10286)
  t350 = extract<63:56>(v10341)
  t351 = extract<55:48>(v10341)
  t352 = extract<47:40>(v10341)
  t353 = extract<39:32>(v10341)
  t354 = extract<31:24>(v10341)
  t355 = extract<23:16>(v10341)
  t356 = extract<15:8>(v10341)
  t357 = extract<63:56>(v10376)
  t358 = extract<55:48>(v10376)
  t359 = extract<47:40>(v10376)
  t360 = extract<39:32>(v10376)
  t361 = extract<31:24>(v10376)
  t362 = extract<23:16>(v10376)
  t363 = extract<15:8>(v10376)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401812a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424cc89b: mov rbp, rsp
    rbp = v2770;

    // 0x1424cc8a5: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1424cc8aa: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1424cc8bf: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1424cc8d1: mov rcx, r15
    rcx = v2792;

    // 0x1424cc8d4: and rcx, rax
    rcx = t1;

    // 0x1424cc8d7: lea rdx, [r15 + 8]
    rdx = t2;

    // 0x1424cc8db: and rdx, rax
    rdx = t3;

    // 0x1424cc8de: mov r11, r15
    r11 = v2792;

    // 0x1424cc8e1: shr r11, 0x21
    r11 = t4;

    // 0x1424cc8e8: mov ecx, r11d
    rcx = t5;

    // 0x1424cc8eb: adc ecx, 0
    rcx = t6;

    // 0x1424cc8ee: shl rcx, 0x21
    rcx = t7;

    // 0x1424cc8f2: or rcx, rdx
    rcx = t8;

    // 0x1424cc913: sub rdx, rcx
    rdx = t9;

    // 0x1424cc916: imul rdx, rsi
    rdx = v2906;

    // 0x1424cc943: mov rsi, rax
    rsi = v2951;

    // 0x1424cc949: add rsi, qword ptr [r12 + 0xe8]
    rsi = t10;

    // 0x1424cc958: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1424cc963: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1424cc97b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1424cc98a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1424cc999: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1424cc9a8: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1424cc9b7: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1424cc9c6: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1424cc9d5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424cc9e4: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x1424cc9e9: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1424cc9ff: mov r8, rcx
    r8 = v3133;

    // 0x1424cca02: mov rbx, rcx
    rbx = v3133;

    // 0x1424cca05: xor r8, rdi
    r8 = v3135;

    // 0x1424cca0c: mov rcx, r8
    rcx = v3148;

    // 0x1424cca13: mov rdx, r8
    rdx = v3148;

    // 0x1424cca27: mov rax, rbx
    rax = v3139;

    // 0x1424cca2a: xor rax, r9
    rax = v3177;

    // 0x1424cca31: mov rcx, rax
    rcx = v3188;

    // 0x1424cca38: mov r10, rax
    r10 = v3188;

    // 0x1424cca53: mov rax, r10
    rax = v3235;

    // 0x1424cca6d: mov r10, rbx
    r10 = v3139;

    // 0x1424cca77: mov r8, rbx
    r8 = v3139;

    // 0x1424cca7a: xor r8, rdx
    r8 = v3257;

    // 0x1424cca81: mov rcx, r8
    rcx = v3281;

    // 0x1424cca88: mov r9, r8
    r9 = v3281;

    // 0x1424ccad5: add r14, rdx
    r14 = t11;

    // 0x1424ccadf: add rsi, rdx
    rsi = t12;

    // 0x1424ccaf0: sub rdx, r15
    rdx = t13;

    // 0x1424ccaf5: or rcx, rdi
    rcx = v3250;

    // 0x1424ccb05: mov r8, r10
    r8 = v3259;

    // 0x1424ccb08: xor r8, rdi
    r8 = v3453;

    // 0x1424ccb0f: mov rcx, r8
    rcx = v3464;

    // 0x1424ccb16: mov r9, r8
    r9 = v3464;

    // 0x1424ccb41: imul rdx, rcx
    rdx = v3429;

    // 0x1424ccb45: mov rsi, rcx
    rsi = v3525;

    // 0x1424ccb56: mov rcx, r13
    rcx = v3549;

    // 0x1424ccb59: mov r14, r15
    r14 = v2792;

    // 0x1424ccb63: sub rcx, r15
    rcx = t14;

    // 0x1424ccb66: sub rcx, rdx
    rcx = t15;

    // 0x1424ccb69: add rdx, r15
    rdx = t16;

    // 0x1424ccb6c: mov r15, qword ptr [rbp - 8]
    r15 = v2891;

    // 0x1424ccb70: imul rcx, r15
    rcx = v3574;

    // 0x1424ccb74: lea rdi, [r14 + 2]
    rdi = t17;

    // 0x1424ccb82: and rdi, rax
    rdi = t18;

    // 0x1424ccb89: adc r11d, 0
    r11 = t19;

    // 0x1424ccb91: shl r11, 0x21
    r11 = t20;

    // 0x1424ccb95: or r11, rdi
    r11 = t21;

    // 0x1424ccba2: mov r8, rax
    r8 = v3624;

    // 0x1424ccba5: xor r8, rdi
    r8 = v3640;

    // 0x1424ccbac: mov rcx, r8
    rcx = v3651;

    // 0x1424ccbb3: mov rdx, r8
    rdx = v3651;

    // 0x1424ccbca: mov r9, rax
    r9 = v3624;

    // 0x1424ccbcd: mov r10, rax
    r10 = v3624;

    // 0x1424ccbd0: xor r9, r8
    r9 = v3687;

    // 0x1424ccbd7: mov rcx, r9
    rcx = v3700;

    // 0x1424ccbde: mov rax, r9
    rax = v3700;

    // 0x1424ccc00: mov r8, r10
    r8 = v3691;

    // 0x1424ccc0a: xor r8, rdi
    r8 = v3751;

    // 0x1424ccc11: mov rcx, r8
    rcx = v3773;

    // 0x1424ccc18: mov r9, r8
    r9 = v3773;

    // 0x1424ccc1f: shr r9, cl
    r9 = v3788;

    // 0x1424ccc51: mov rdx, r14
    rdx = v3849;

    // 0x1424ccc54: sub rdx, r11
    rdx = t22;

    // 0x1424ccc59: or r8, rcx
    r8 = v3804;

    // 0x1424ccc6a: mov r9, r10
    r9 = v3691;

    // 0x1424ccc6d: xor r9, r8
    r9 = v3877;

    // 0x1424ccc74: mov rcx, r9
    rcx = v3888;

    // 0x1424ccc7b: mov r10, r9
    r10 = v3888;

    // 0x1424cccaa: mov rdi, rax
    rdi = v3949;

    // 0x1424cccad: or rdi, rsi
    rdi = v3967;

    // 0x1424cccb0: imul rdx, rdi
    rdx = v3853;

    // 0x1424cccb4: mov rbx, rdi
    rbx = v3969;

    // 0x1424cccbe: mov rcx, r13
    rcx = v3549;

    // 0x1424cccc1: sub rcx, r11
    rcx = t23;

    // 0x1424cccc4: lea rax, [rdx + r11]
    rax = t24;

    // 0x1424cccc8: sub rcx, rdx
    rcx = t25;

    // 0x1424ccccb: imul rcx, r15
    rcx = v4005;

    // 0x1424cccdd: mov rdi, rax
    rdi = v4017;

    // 0x1424ccce0: mov r10, rax
    r10 = v4017;

    // 0x1424ccce3: xor rdi, rdx
    rdi = v4019;

    // 0x1424cccea: mov rcx, rdi
    rcx = v4032;

    // 0x1424cccf1: mov rax, rdi
    rax = v4032;

    // 0x1424ccd08: mov r8, r10
    r8 = v4023;

    // 0x1424ccd0b: xor r8, rdi
    r8 = v4068;

    // 0x1424ccd12: mov rcx, r8
    rcx = v4079;

    // 0x1424ccd19: mov r11, r8
    r11 = v4079;

    // 0x1424ccd3b: mov rdi, r10
    rdi = v4023;

    // 0x1424ccd45: xor rdi, rdx
    rdi = v4130;

    // 0x1424ccd4c: mov rcx, rdi
    rcx = v4152;

    // 0x1424ccd53: mov r8, rdi
    r8 = v4152;

    // 0x1424ccd93: mov r15, r14
    r15 = v3849;

    // 0x1424ccd96: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3090;

    // 0x1424ccd9d: sub r15, rsi
    r15 = t26;

    // 0x1424ccdb3: or rdx, rcx
    rdx = v4183;

    // 0x1424ccdc3: mov rdi, r10
    rdi = v4023;

    // 0x1424ccdc6: xor rdi, rdx
    rdi = v4286;

    // 0x1424ccdcd: mov rcx, rdi
    rcx = v4297;

    // 0x1424ccdd4: mov r8, rdi
    r8 = v4297;

    // 0x1424ccdff: mov rax, rbx
    rax = v3980;

    // 0x1424cce05: mov r14, rcx
    r14 = v4358;

    // 0x1424cce10: lea rcx, [r15 + r13]
    rcx = t27;

    // 0x1424cce14: imul rax, rcx
    rax = v4398;

    // 0x1424cce26: sub r12, rsi
    r12 = t28;

    // 0x1424cce29: lea rcx, [r12 + r13]
    rcx = t29;

    // 0x1424cce2d: sub rcx, rax
    rcx = t30;

    // 0x1424cce41: add rdx, rsi
    rdx = t31;

    // 0x1424cce44: mov r11, rsi
    r11 = v4239;

    // 0x1424cce47: add rax, rdx
    rax = t32;

    // 0x1424cce4a: mov rsi, qword ptr [rbp - 8]
    rsi = v2891;

    // 0x1424cce4e: imul rcx, rsi
    rcx = v4427;

    // 0x1424cce60: mov rdi, rax
    rdi = v4480;

    // 0x1424cce63: mov r8, rax
    r8 = v4480;

    // 0x1424cce66: xor rdi, rdx
    rdi = v4482;

    // 0x1424cce6d: mov rcx, rdi
    rcx = v4495;

    // 0x1424cce74: mov rax, rdi
    rax = v4495;

    // 0x1424cce8f: mov rdi, r8
    rdi = v4486;

    // 0x1424cce92: xor rdi, rdx
    rdi = v4535;

    // 0x1424cce99: mov rcx, rdi
    rcx = v4546;

    // 0x1424ccea0: mov r10, rdi
    r10 = v4546;

    // 0x1424cceb4: mov rbx, r10
    rbx = v4582;

    // 0x1424ccece: mov rdi, r8
    rdi = v4486;

    // 0x1424cced1: mov r10, r8
    r10 = v4486;

    // 0x1424ccedb: xor rdi, rax
    rdi = v4604;

    // 0x1424ccee2: mov rcx, rdi
    rcx = v4628;

    // 0x1424ccee9: mov r8, rdi
    r8 = v4628;

    // 0x1424ccf10: or rcx, rdx
    rcx = v4597;

    // 0x1424ccf20: mov rdi, r10
    rdi = v4608;

    // 0x1424ccf23: xor rdi, rdx
    rdi = v4711;

    // 0x1424ccf2a: mov rcx, rdi
    rcx = v4722;

    // 0x1424ccf31: mov r8, rdi
    r8 = v4722;

    // 0x1424ccf63: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4783;

    // 0x1424ccf78: mov rax, r14
    rax = v4826;

    // 0x1424ccf7b: imul rax, r15
    rax = v4241;

    // 0x1424ccf7f: mov rcx, r12
    rcx = v4417;

    // 0x1424ccf82: sub rcx, rax
    rcx = t33;

    // 0x1424ccf85: add rax, r11
    rax = t34;

    // 0x1424ccf88: imul rcx, rsi
    rcx = v4841;

    // 0x1424ccf9a: mov rdx, rax
    rdx = v4861;

    // 0x1424ccf9d: xor rdx, rsi
    rdx = v4863;

    // 0x1424ccfa4: mov rcx, rdx
    rcx = v4874;

    // 0x1424ccfab: mov r10, rdx
    r10 = v4874;

    // 0x1424ccfb2: shr r10, cl
    r10 = v4889;

    // 0x1424ccfbf: mov r9, rax
    r9 = v4861;

    // 0x1424ccfc2: xor rax, rdi
    rax = v4903;

    // 0x1424ccfc9: mov rcx, rax
    rcx = v4914;

    // 0x1424ccfd0: mov r8, rax
    r8 = v4914;

    // 0x1424ccfeb: mov rbx, r10
    rbx = v4950;

    // 0x1424cd005: mov rsi, r9
    rsi = v4905;

    // 0x1424cd008: mov r10, r9
    r10 = v4905;

    // 0x1424cd012: xor rsi, rdx
    rsi = v4983;

    // 0x1424cd019: mov rcx, rsi
    rcx = v5007;

    // 0x1424cd020: mov rdi, rsi
    rdi = v5007;

    // 0x1424cd060: add r15, rdx
    r15 = t35;

    // 0x1424cd065: or rcx, rax
    rcx = v4976;

    // 0x1424cd076: mov rax, r10
    rax = v4987;

    // 0x1424cd079: xor rax, r9
    rax = v5117;

    // 0x1424cd080: mov rcx, rax
    rcx = v5128;

    // 0x1424cd087: mov rsi, rax
    rsi = v5128;

    // 0x1424cd0b2: mov rax, r14
    rax = v4826;

    // 0x1424cd0bf: imul rax, r15
    rax = v5093;

    // 0x1424cd0c3: add rdx, r12
    rdx = t36;

    // 0x1424cd0c6: sub rdx, rax
    rdx = t37;

    // 0x1424cd0c9: add r8, r11
    r8 = t38;

    // 0x1424cd0cc: add r8, rax
    r8 = t39;

    // 0x1424cd0cf: mov r9, qword ptr [rbp - 8]
    r9 = v2891;

    // 0x1424cd0d3: imul rdx, r9
    rdx = v5228;

    // 0x1424cd0d7: add r8, rdx
    r8 = t40;

    // 0x1424cd0f3: mov rsi, rax
    rsi = v5268;

    // 0x1424cd0f6: mov r8, rax
    r8 = v5268;

    // 0x1424cd0f9: xor rsi, rdx
    rsi = v5270;

    // 0x1424cd100: mov rcx, rsi
    rcx = v5283;

    // 0x1424cd107: mov rax, rsi
    rax = v5283;

    // 0x1424cd11e: mov rdi, r8
    rdi = v5274;

    // 0x1424cd121: xor rdi, rsi
    rdi = v5319;

    // 0x1424cd128: mov rcx, rdi
    rcx = v5330;

    // 0x1424cd12f: mov r10, rdi
    r10 = v5330;

    // 0x1424cd151: mov rsi, r8
    rsi = v5274;

    // 0x1424cd15b: xor rsi, rdx
    rsi = v5381;

    // 0x1424cd162: mov rcx, rsi
    rcx = v5403;

    // 0x1424cd169: mov rdi, rsi
    rdi = v5403;

    // 0x1424cd1a2: mov r12, r11
    r12 = v5479;

    // 0x1424cd1a5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x1424cd1ae: or rdx, rcx
    rdx = v5434;

    // 0x1424cd1be: mov rsi, r8
    rsi = v5274;

    // 0x1424cd1c1: xor rsi, rdx
    rsi = v5509;

    // 0x1424cd1c8: mov rcx, rsi
    rcx = v5520;

    // 0x1424cd1cf: mov rdi, rsi
    rdi = v5520;

    // 0x1424cd212: mov rdx, rax
    rdx = v5609;

    // 0x1424cd215: or rcx, rbx
    rcx = v5581;

    // 0x1424cd222: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2951;

    // 0x1424cd22d: imul rax, r14
    rax = v5646;

    // 0x1424cd238: mov r15, r10
    r15 = v5652;

    // 0x1424cd244: mov rbx, r9
    rbx = v5252;

    // 0x1424cd247: imul rcx, r9
    rcx = v5672;

    // 0x1424cd24e: mov r9, rdx
    r9 = v5617;

    // 0x1424cd258: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2809;

    // 0x1424cd28b: imul rdx, r14
    rdx = v5752;

    // 0x1424cd29b: imul rax, rbx
    rax = v5766;

    // 0x1424cd2ac: mov r8, rdi
    r8 = v5707;

    // 0x1424cd2f2: imul r8, r14
    r8 = v5863;

    // 0x1424cd302: imul rdx, rbx
    rdx = v5877;

    // 0x1424cd317: mov rsi, qword ptr [rdi + rsi]
    rsi = v5694;

    // 0x1424cd31b: mov rcx, r11
    rcx = v5479;

    // 0x1424cd31e: mov rdi, r11
    rdi = v5479;

    // 0x1424cd324: imul rdi, r14
    rdi = v5932;

    // 0x1424cd328: mov r8, r10
    r8 = v5652;

    // 0x1424cd32b: mov r11, r10
    r11 = v5652;

    // 0x1424cd337: imul r8, rbx
    r8 = v5964;

    // 0x1424cd346: mov rdx, qword ptr [rdx + rax]
    rdx = v5694;

    // 0x1424cd37a: mov r13, r14
    r13 = v5637;

    // 0x1424cd37d: imul rcx, r14
    rcx = v6046;

    // 0x1424cd381: mov rsi, r11
    rsi = v5946;

    // 0x1424cd38a: imul rsi, rbx
    rsi = v6070;

    // 0x1424cd3d6: mov r10, qword ptr [rbp - 0x28]
    r10 = v2809;

    // 0x1424cd3ee: imul rdi, r13
    rdi = v6198;

    // 0x1424cd3f2: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2792;

    // 0x1424cd3f9: lea r11, [r8 + rdx]
    r11 = t41;

    // 0x1424cd3fd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x1424cd401: sub r11, r9
    r11 = t42;

    // 0x1424cd404: sub r11, rdi
    r11 = t43;

    // 0x1424cd407: imul r11, rbx
    r11 = v6218;

    // 0x1424cd41d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6131;

    // 0x1424cd431: sub r8, r11
    r8 = t44;

    // 0x1424cd434: add rax, r11
    rax = t45;

    // 0x1424cd43b: mov r11, rcx
    r11 = v6247;

    // 0x1424cd43e: add rax, r8
    rax = v6298;

    // 0x1424cd456: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4251;

    // 0x1424cd45d: imul r12, r13
    r12 = v6337;

    // 0x1424cd46e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4230;

    // 0x1424cd488: mov r8, qword ptr [rbp - 8]
    r8 = v2891;

    // 0x1424cd48c: imul rdx, r8
    rdx = v6378;

    // 0x1424cd496: mov rax, qword ptr [rbp - 0x78]
    rax = v4437;

    // 0x1424cd4a3: mov rdi, rax
    rdi = v6434;

    // 0x1424cd4ba: mov rdx, rcx
    rdx = v6322;

    // 0x1424cd4da: imul rsi, r8
    rsi = v6473;

    // 0x1424cd4fa: mov r14, r10
    r14 = v6179;

    // 0x1424cd529: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5274;

    // 0x1424cd530: xor rdx, rax
    rdx = v6591;

    // 0x1424cd537: mov rcx, rdx
    rcx = v6602;

    // 0x1424cd53e: mov rsi, rdx
    rsi = v6602;

    // 0x1424cd54b: mov rdi, rsi
    rdi = v6631;

    // 0x1424cd558: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4905;

    // 0x1424cd55f: xor rsi, rdx
    rsi = v6640;

    // 0x1424cd566: mov rcx, rsi
    rcx = v6651;

    // 0x1424cd56d: mov r8, rsi
    r8 = v6651;

    // 0x1424cd59f: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v6733;

    // 0x1424cd5a7: mov rax, r8
    rax = v6713;

    // 0x1424cd5ad: mov r8, rcx
    r8 = v6741;

    // 0x1424cd5cb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4486;

    // 0x1424cd5d2: xor rdx, rax
    rdx = v6778;

    // 0x1424cd5d9: mov rcx, rdx
    rcx = v6789;

    // 0x1424cd5e0: mov rsi, rdx
    rsi = v6789;

    // 0x1424cd605: lea r11, [r8 + rdi]
    r11 = v6755;

    // 0x1424cd609: mov rdx, rsi
    rdx = v6829;

    // 0x1424cd619: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3691;

    // 0x1424cd620: mov r8, rdi
    r8 = v6876;

    // 0x1424cd623: xor r8, rsi
    r8 = v6874;

    // 0x1424cd62a: mov rcx, r8
    rcx = v6887;

    // 0x1424cd631: mov rax, r8
    rax = v6887;

    // 0x1424cd648: mov rbx, rcx
    rbx = v6918;

    // 0x1424cd65c: mov rsi, rdi
    rsi = v6876;

    // 0x1424cd65f: xor rsi, rdx
    rsi = v6939;

    // 0x1424cd666: mov rcx, rsi
    rcx = v6950;

    // 0x1424cd66d: mov r8, rsi
    r8 = v6950;

    // 0x1424cd698: mov r9, rdi
    r9 = v6876;

    // 0x1424cd69b: xor r9, r8
    r9 = v7006;

    // 0x1424cd6a2: mov rcx, r9
    rcx = v7017;

    // 0x1424cd6a9: mov rsi, r9
    rsi = v7017;

    // 0x1424cd6c7: mov r9, rdi
    r9 = v6876;

    // 0x1424cd6ca: xor r9, r8
    r9 = v7064;

    // 0x1424cd6d1: mov rcx, r9
    rcx = v7075;

    // 0x1424cd6d8: mov r10, r9
    r10 = v7075;

    // 0x1424cd726: mov r8, rax
    r8 = v7173;

    // 0x1424cd737: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4023;

    // 0x1424cd73e: xor rdx, rax
    rdx = v7193;

    // 0x1424cd745: mov rcx, rdx
    rcx = v7204;

    // 0x1424cd74c: mov rsi, rdx
    rsi = v7204;

    // 0x1424cd765: add r11, rbx
    r11 = v6862;

    // 0x1424cd768: mov rax, rsi
    rax = v7244;

    // 0x1424cd785: mov rdx, rdi
    rdx = v6876;

    // 0x1424cd788: xor rdx, rax
    rdx = v7290;

    // 0x1424cd78f: mov rcx, rdx
    rcx = v7301;

    // 0x1424cd796: mov rsi, rdx
    rsi = v7301;

    // 0x1424cd7ba: add r11, r9
    r11 = v7262;

    // 0x1424cd7bd: mov rax, rsi
    rax = v7341;

    // 0x1424cd7cd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3139;

    // 0x1424cd7d4: xor rsi, rdx
    rsi = v7392;

    // 0x1424cd7db: mov rcx, rsi
    rcx = v7403;

    // 0x1424cd7e2: mov rdi, rsi
    rdi = v7403;

    // 0x1424cd7e9: shr rdi, cl
    rdi = v7418;

    // 0x1424cd814: add r11, rcx
    r11 = v7374;

    // 0x1424cd817: mov rdx, rdi
    rdx = v7453;

    // 0x1424cd827: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3025;

    // 0x1424cd82e: mov r8, rdi
    r8 = v7506;

    // 0x1424cd838: mov rcx, r8
    rcx = v7517;

    // 0x1424cd83f: mov rax, r8
    rax = v7517;

    // 0x1424cd867: mov r8, rdi
    r8 = v7506;

    // 0x1424cd871: mov rcx, r8
    rcx = v7578;

    // 0x1424cd878: mov rdx, r8
    rdx = v7578;

    // 0x1424cd896: mov r8, rdi
    r8 = v7506;

    // 0x1424cd8a0: mov rcx, r8
    rcx = v7636;

    // 0x1424cd8a7: mov r9, r8
    r9 = v7636;

    // 0x1424cd8e2: mov r8, rdi
    r8 = v7506;

    // 0x1424cd8e5: mov r15, rdi
    r15 = v7506;

    // 0x1424cd8ef: mov rcx, r8
    rcx = v7721;

    // 0x1424cd8f6: mov r9, r8
    r9 = v7721;

    // 0x1424cd91f: mov rsi, qword ptr [rbp - 8]
    rsi = v2891;

    // 0x1424cd925: mov r13, r14
    r13 = v6538;

    // 0x1424cd92b: add r11, r12
    r11 = v7486;

    // 0x1424cd942: imul r10, rdi
    r10 = v7804;

    // 0x1424cd961: mov rsi, r15
    rsi = v7712;

    // 0x1424cd96b: mov rcx, rsi
    rcx = v7869;

    // 0x1424cd972: mov r8, rsi
    r8 = v7869;

    // 0x1424cd98e: mov rax, r8
    rax = v7909;

    // 0x1424cd9ab: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3038;

    // 0x1424cd9b2: mov r14, rdi
    r14 = v7951;

    // 0x1424cd9b5: xor r14, rbx
    r14 = t46;

    // 0x1424cd9b8: imul r14, rbx
    r14 = t47;

    // 0x1424cd9bc: mov rcx, r14
    rcx = v7962;

    // 0x1424cd9bf: shr rcx, 0x3c
    rcx = t48;

    // 0x1424cd9c3: mov rdx, r14
    rdx = v7962;

    // 0x1424cd9c6: shr rdx, 0x20
    rdx = t49;

    // 0x1424cd9ca: shr rdx, cl
    rdx = t50;

    // 0x1424cd9d7: mov rax, rdi
    rax = v7951;

    // 0x1424cd9da: xor rax, r15
    rax = t51;

    // 0x1424cd9dd: imul rax, r15
    rax = t52;

    // 0x1424cd9e1: mov rcx, rax
    rcx = v8002;

    // 0x1424cd9e4: shr rcx, 0x3c
    rcx = t53;

    // 0x1424cd9e8: mov rsi, rax
    rsi = v8002;

    // 0x1424cd9eb: shr rsi, 0x20
    rsi = t54;

    // 0x1424cd9ef: shr rsi, cl
    rsi = t55;

    // 0x1424cd9f2: xor rdx, r14
    rdx = t56;

    // 0x1424cd9f5: imul rdx, rbx
    rdx = t57;

    // 0x1424cd9f9: xor rsi, rax
    rsi = t58;

    // 0x1424cd9fc: imul rsi, r15
    rsi = t59;

    // 0x1424cda00: xor rdx, rsi
    rdx = t60;

    // 0x1424cda0d: xor rbx, rdx
    rbx = t61;

    // 0x1424cda1a: mov rdx, rdi
    rdx = v7951;

    // 0x1424cda1d: xor rdx, rax
    rdx = t62;

    // 0x1424cda20: imul rdx, rax
    rdx = t63;

    // 0x1424cda24: mov rcx, rdx
    rcx = v8080;

    // 0x1424cda27: shr rcx, 0x3c
    rcx = t64;

    // 0x1424cda2b: mov r14, rdx
    r14 = v8080;

    // 0x1424cda2e: shr r14, 0x20
    r14 = t65;

    // 0x1424cda32: shr r14, cl
    r14 = t66;

    // 0x1424cda35: xor r14, rdx
    r14 = t67;

    // 0x1424cda38: imul r14, rax
    r14 = t68;

    // 0x1424cda3c: xor r14, rsi
    r14 = t69;

    // 0x1424cda49: xor rdx, r14
    rdx = t70;

    // 0x1424cda56: mov r14, rdi
    r14 = v7951;

    // 0x1424cda59: xor r14, rax
    r14 = t71;

    // 0x1424cda5c: imul r14, rax
    r14 = t72;

    // 0x1424cda60: mov rcx, r14
    rcx = v8147;

    // 0x1424cda63: shr rcx, 0x3c
    rcx = t73;

    // 0x1424cda67: mov r15, r14
    r15 = v8147;

    // 0x1424cda6a: shr r15, 0x20
    r15 = t74;

    // 0x1424cda6e: shr r15, cl
    r15 = t75;

    // 0x1424cda71: or rdx, rbx
    rdx = t76;

    // 0x1424cda74: xor r15, r14
    r15 = t77;

    // 0x1424cda77: imul r15, rax
    r15 = t78;

    // 0x1424cda7b: xor r15, rsi
    r15 = t79;

    // 0x1424cda88: xor rax, r15
    rax = t80;

    // 0x1424cda8b: mov r14, qword ptr [rbp - 8]
    r14 = v7840;

    // 0x1424cda96: mov r15, qword ptr [rbp - 0x48]
    r15 = v6310;

    // 0x1424cdaa0: sub r9, r8
    r9 = v8227;

    // 0x1424cdab7: mov r13, rcx
    r13 = v8253;

    // 0x1424cdaba: or rax, rdx
    rax = t81;

    // 0x1424cdac2: sete al
    rax = t82;

    // 0x1424cdac8: mov r15, rax
    r15 = v8272;

    // 0x1424cdad5: xor rdi, rax
    rdi = t83;

    // 0x1424cdad8: imul rdi, rax
    rdi = t84;

    // 0x1424cdadc: mov rcx, rdi
    rcx = v8290;

    // 0x1424cdadf: shr rcx, 0x3c
    rcx = t85;

    // 0x1424cdae3: mov rdx, rdi
    rdx = v8290;

    // 0x1424cdae6: shr rdx, 0x20
    rdx = t86;

    // 0x1424cdaea: shr rdx, cl
    rdx = t87;

    // 0x1424cdaed: xor rdx, rdi
    rdx = t88;

    // 0x1424cdaf0: imul rdx, rax
    rdx = t89;

    // 0x1424cdaf4: xor rdx, rsi
    rdx = t90;

    // 0x1424cdaf7: sub rdx, qword ptr [rbp - 0x40]
    rdx = t91;

    // 0x1424cdafb: sub rdx, qword ptr [rbp - 0x18]
    rdx = v8337;

    // 0x1424cdaff: sub rdx, qword ptr [rbp - 0x168]
    rdx = v8345;

    // 0x1424cdb06: sub rdx, qword ptr [rbp - 0x160]
    rdx = v8353;

    // 0x1424cdb0d: sub rdx, qword ptr [rbp - 0x158]
    rdx = v8361;

    // 0x1424cdb14: sub rdx, r12
    rdx = v8369;

    // 0x1424cdb17: sub rdx, r10
    rdx = t92;

    // 0x1424cdb1a: sub rdx, r8
    rdx = v8385;

    // 0x1424cdb1d: sub rdx, r9
    rdx = v8393;

    // 0x1424cdb2a: add rax, rdx
    rax = t93;

    // 0x1424cdb37: add r11, r8
    r11 = v8427;

    // 0x1424cdb3a: add r11, r9
    r11 = v8435;

    // 0x1424cdb4e: add rcx, rax
    rcx = v8453;

    // 0x1424cdb51: mov r10, rcx
    r10 = v8465;

    // 0x1424cdb58: mov rax, qword ptr [rbp - 0xb0]
    rax = v4801;

    // 0x1424cdb63: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7173;

    // 0x1424cdb78: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3012;

    // 0x1424cdb7f: mov r8, qword ptr [rbp - 0x170]
    r8 = v6322;

    // 0x1424cdb86: sub rdx, r8
    rdx = v8522;

    // 0x1424cdb89: imul rax, rdx
    rax = v8526;

    // 0x1424cdb8d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3103;

    // 0x1424cdb94: sub rsi, r8
    rsi = v8538;

    // 0x1424cdb97: lea rcx, [rax + r8]
    rcx = v8534;

    // 0x1424cdb9b: sub rsi, rax
    rsi = t94;

    // 0x1424cdb9e: sub rdx, rax
    rdx = t95;

    // 0x1424cdba1: mov rax, r14
    rax = v8210;

    // 0x1424cdba4: mov r8, qword ptr [rbp - 0x20]
    r8 = v7812;

    // 0x1424cdba8: or rax, r8
    rax = v8568;

    // 0x1424cdbb2: imul rsi, rax
    rsi = v8550;

    // 0x1424cdbb6: add rcx, rsi
    rcx = t96;

    // 0x1424cdbb9: sub rdx, rsi
    rdx = t97;

    // 0x1424cdbc0: mov rax, r15
    rax = v8279;

    // 0x1424cdbc3: mov r12, r13
    r12 = v8259;

    // 0x1424cdbca: or rax, r13
    rax = v8259;

    // 0x1424cdbd1: add rdx, rcx
    rdx = v8592;

    // 0x1424cdbd4: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x1424cdbf3: mov rdx, rax
    rdx = v8679;

    // 0x1424cdbfd: or r12, r8
    r12 = v8568;

    // 0x1424cdc00: or r12, r14
    r12 = v8700;

    // 0x1424cdc03: or r12, r15
    r12 = v8707;

    // 0x1424cdc06: mov rax, qword ptr [rbp - 0xc0]
    rax = v3969;

    // 0x1424cdc13: mov r13, rdi
    r13 = v8495;

    // 0x1424cdc16: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4783;

    // 0x1424cdc20: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5189;

    // 0x1424cdc2a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5581;

    // 0x1424cdc3b: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3389;

    // 0x1424cdc42: imul rcx, rax
    rcx = v8777;

    // 0x1424cdc46: add rcx, rdx
    rcx = t98;

    // 0x1424cdc4d: mov rax, qword ptr [rbp - 0xa8]
    rax = v3090;

    // 0x1424cdc54: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3025;

    // 0x1424cdc5b: sub rcx, rax
    rcx = t99;

    // 0x1424cdc5e: imul rcx, r12
    rcx = v8806;

    // 0x1424cdc62: add rcx, rax
    rcx = t100;

    // 0x1424cdc73: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5274;

    // 0x1424cdc7a: mov rsi, r8
    rsi = v8839;

    // 0x1424cdc7d: xor rsi, rax
    rsi = v8837;

    // 0x1424cdc84: mov rcx, rsi
    rcx = v8850;

    // 0x1424cdc8b: mov rdx, rsi
    rdx = v8850;

    // 0x1424cdca2: xor r8, rsi
    r8 = v8886;

    // 0x1424cdca9: mov rcx, r8
    rcx = v8895;

    // 0x1424cdcb0: mov rdi, r8
    rdi = v8895;

    // 0x1424cdce3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3038;

    // 0x1424cdcea: sub rax, rbx
    rax = t101;

    // 0x1424cdcf7: add rsi, rax
    rsi = t102;

    // 0x1424cdcfa: imul rsi, r9
    rsi = v8973;

    // 0x1424cdd08: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4905;

    // 0x1424cdd0f: mov r8, rdx
    r8 = v8987;

    // 0x1424cdd12: xor r8, rax
    r8 = v8985;

    // 0x1424cdd19: mov rcx, r8
    rcx = v8998;

    // 0x1424cdd20: mov rdi, r8
    rdi = v8998;

    // 0x1424cdd37: xor rdx, r8
    rdx = v9034;

    // 0x1424cdd3e: mov rcx, rdx
    rcx = v9043;

    // 0x1424cdd45: mov r9, rdx
    r9 = v9043;

    // 0x1424cdd6e: lea r14, [rsi + rbx]
    r14 = t103;

    // 0x1424cdd72: sub rax, r14
    rax = t104;

    // 0x1424cdd7f: add r9, rax
    r9 = t105;

    // 0x1424cdd8c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4486;

    // 0x1424cdd93: mov rdi, rdx
    rdi = v9129;

    // 0x1424cdd96: xor rdi, rax
    rdi = v9127;

    // 0x1424cdd9d: mov rcx, rdi
    rcx = v9140;

    // 0x1424cdda4: mov r8, rdi
    r8 = v9140;

    // 0x1424cddbf: xor rdx, rax
    rdx = v9180;

    // 0x1424cddc6: mov rcx, rdx
    rcx = v9189;

    // 0x1424cddcd: mov rdi, rdx
    rdi = v9189;

    // 0x1424cddee: imul r9, r11
    r9 = v9119;

    // 0x1424cddf2: add r14, r9
    r14 = t106;

    // 0x1424cddf5: add r9, rsi
    r9 = t107;

    // 0x1424cde13: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4023;

    // 0x1424cde1a: mov rdi, rdx
    rdi = v9281;

    // 0x1424cde1d: xor rdi, rax
    rdi = v9279;

    // 0x1424cde24: mov rcx, rdi
    rcx = v9292;

    // 0x1424cde2b: mov r8, rdi
    r8 = v9292;

    // 0x1424cde46: xor rdx, rax
    rdx = v9332;

    // 0x1424cde4d: mov rcx, rdx
    rcx = v9341;

    // 0x1424cde54: mov rdi, rdx
    rdi = v9341;

    // 0x1424cde75: neg r9
    r9 = t108;

    // 0x1424cde78: mov rdi, r9
    rdi = v9397;

    // 0x1424cde7b: sub rdi, rbx
    rdi = t109;

    // 0x1424cde7e: add r11, rdi
    r11 = v9407;

    // 0x1424cde81: imul r11, r10
    r11 = v9415;

    // 0x1424cde89: add rax, rdi
    rax = t110;

    // 0x1424cde8c: sub rax, r11
    rax = t111;

    // 0x1424cde99: add r8, rax
    r8 = t112;

    // 0x1424cdea6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3691;

    // 0x1424cdead: mov r10, rdx
    r10 = v9459;

    // 0x1424cdeb0: xor r10, rax
    r10 = v9457;

    // 0x1424cdeb7: mov rcx, r10
    rcx = v9470;

    // 0x1424cdebe: mov rbx, r10
    rbx = v9470;

    // 0x1424cded9: xor rdx, rax
    rdx = v9510;

    // 0x1424cdee0: mov rcx, rdx
    rcx = v9519;

    // 0x1424cdee7: mov r10, rdx
    r10 = v9519;

    // 0x1424cdf08: imul r8, r13
    r8 = v9449;

    // 0x1424cdf10: add rax, rdi
    rax = t113;

    // 0x1424cdf13: sub rax, r11
    rax = t114;

    // 0x1424cdf16: sub rax, r8
    rax = t115;

    // 0x1424cdf23: add r10, rax
    r10 = t116;

    // 0x1424cdf30: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3139;

    // 0x1424cdf37: mov r13, rsi
    r13 = v9619;

    // 0x1424cdf3a: xor r13, rbx
    r13 = v9617;

    // 0x1424cdf41: mov rcx, r13
    rcx = v9630;

    // 0x1424cdf48: mov rdx, r13
    rdx = v9630;

    // 0x1424cdf5f: xor rsi, r13
    rsi = v9666;

    // 0x1424cdf66: mov rcx, rsi
    rcx = v9675;

    // 0x1424cdf6d: mov rax, rsi
    rax = v9675;

    // 0x1424cdf96: add rcx, rdi
    rcx = t117;

    // 0x1424cdf99: imul r10, qword ptr [rbp - 0x30]
    r10 = v9609;

    // 0x1424cdf9e: sub rcx, r11
    rcx = t118;

    // 0x1424cdfa1: sub rcx, r8
    rcx = t119;

    // 0x1424cdfa4: sub rcx, r10
    rcx = t120;

    // 0x1424cdfb1: add rax, rcx
    rax = t121;

    // 0x1424cdfb4: add r14, r11
    r14 = t122;

    // 0x1424cdfb7: sub r9, r11
    r9 = t123;

    // 0x1424cdfba: add r14, r8
    r14 = t124;

    // 0x1424cdfbd: sub r9, r8
    r9 = t125;

    // 0x1424cdfc0: add r14, r10
    r14 = t126;

    // 0x1424cdfc3: sub r9, r10
    r9 = t127;

    // 0x1424cdfc6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3525;

    // 0x1424cdfcd: imul rax, rbx
    rax = v9777;

    // 0x1424cdfd1: add r14, rax
    r14 = t128;

    // 0x1424cdfd4: sub r9, rax
    r9 = t129;

    // 0x1424cdfd7: mov rax, r9
    rax = v9847;

    // 0x1424cdfda: mov r13, qword ptr [rbp - 0x90]
    r13 = v8570;

    // 0x1424cdfe1: imul rax, r13
    rax = v9855;

    // 0x1424cdfe5: add r14, rax
    r14 = t130;

    // 0x1424cdfeb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3038;

    // 0x1424cdff2: imul r15, rdi
    r15 = t131;

    // 0x1424cdff6: add r15, r9
    r15 = t132;

    // 0x1424cdff9: sub r15, rax
    r15 = t133;

    // 0x1424cdffc: sub r9, rax
    r9 = t134;

    // 0x1424cdfff: mov r8, qword ptr [rbp - 0x38]
    r8 = v8259;

    // 0x1424ce007: add r14, r15
    r14 = v9863;

    // 0x1424ce00a: sub r9, r15
    r9 = v9900;

    // 0x1424ce00d: mov r10, qword ptr [rbp - 0x48]
    r10 = v8279;

    // 0x1424ce015: add r9, r14
    r9 = v9914;

    // 0x1424ce018: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2673;

    // 0x1424ce026: mov rax, qword ptr [rbp - 0x198]
    rax = v2980;

    // 0x1424ce02d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8759;

    // 0x1424ce034: imul rax, r14
    rax = v9957;

    // 0x1424ce038: add rax, qword ptr [rbp - 0x180]
    rax = t135;

    // 0x1424ce046: mov r9, rcx
    r9 = v9944;

    // 0x1424ce049: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x1424ce057: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5976;

    // 0x1424ce063: mov rdx, rax
    rdx = v10012;

    // 0x1424ce06e: mov rcx, rsi
    rcx = v10024;

    // 0x1424ce093: or rdx, rcx
    rdx = v10061;

    // 0x1424ce0a0: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3064;

    // 0x1424ce0ae: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8504;

    // 0x1424ce0b5: imul rax, r11
    rax = v10106;

    // 0x1424ce0c6: mov rdx, rsi
    rdx = v10100;

    // 0x1424ce0cd: sub rdx, rax
    rdx = v10130;

    // 0x1424ce0d0: mov rsi, r13
    rsi = v9857;

    // 0x1424ce0d7: sub rcx, rax
    rcx = v10132;

    // 0x1424ce0da: add rax, rsi
    rax = v10146;

    // 0x1424ce0dd: sub rcx, rsi
    rcx = v10150;

    // 0x1424ce0e0: sub rdx, rsi
    rdx = v10136;

    // 0x1424ce0e7: add rax, rcx
    rax = v10182;

    // 0x1424ce0ea: sub rdx, rcx
    rdx = v10174;

    // 0x1424ce0f1: add rdx, rax
    rdx = v10186;

    // 0x1424ce105: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3077;

    // 0x1424ce10c: mov rcx, rsi
    rcx = v10227;

    // 0x1424ce10f: imul rcx, rax
    rcx = t136;

    // 0x1424ce113: add rcx, rdi
    rcx = t137;

    // 0x1424ce120: imul rdx, rsi
    rdx = t138;

    // 0x1424ce127: imul rax, rsi
    rax = t139;

    // 0x1424ce12b: mov rsi, r11
    rsi = v10114;

    // 0x1424ce12e: imul rcx, r11
    rcx = v10235;

    // 0x1424ce132: add rdx, rcx
    rdx = t140;

    // 0x1424ce135: sub rax, rcx
    rax = t141;

    // 0x1424ce138: imul rax, r12
    rax = v10274;

    // 0x1424ce13c: add rax, rdx
    rax = t142;

    // 0x1424ce146: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3370;

    // 0x1424ce14d: add rcx, qword ptr [rbp - 0xa8]
    rcx = t143;

    // 0x1424ce154: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3408;

    // 0x1424ce15b: imul rax, r11
    rax = v10315;

    // 0x1424ce15f: sub rcx, rax
    rcx = t144;

    // 0x1424ce162: imul rcx, r12
    rcx = v10321;

    // 0x1424ce166: add rax, qword ptr [rbp - 0x98]
    rax = t145;

    // 0x1424ce16d: add rax, rcx
    rax = t146;

    // 0x1424ce177: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3116;

    // 0x1424ce17e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2792;

    // 0x1424ce185: sub rax, rcx
    rax = t147;

    // 0x1424ce188: imul rax, r14
    rax = v10364;

    // 0x1424ce18c: add rax, rcx
    rax = t148;

    // 0x1424ce196: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6684;

    // 0x1424ce19a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6713;

    // 0x1424ce1b6: add rax, rcx
    rax = v10395;

    // 0x1424ce1b9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6829;

    // 0x1424ce1d5: add rcx, rax
    rcx = v10421;

    // 0x1424ce1d8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7244;

    // 0x1424ce1f1: add rax, rcx
    rax = v10453;

    // 0x1424ce1f4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7341;

    // 0x1424ce20d: add rcx, rax
    rcx = v10485;

    // 0x1424ce210: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7453;

    // 0x1424ce228: add rax, rcx
    rax = v10517;

    // 0x1424ce22b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7909;

    // 0x1424ce23f: mov r11, qword ptr [rbp - 8]
    r11 = v7840;

    // 0x1424ce247: add rcx, rax
    rcx = v10549;

    // 0x1424ce26f: add rdx, rax
    rdx = v10611;

    // 0x1424ce28a: imul rdi, rsi
    rdi = v10644;

    // 0x1424ce29b: imul rax, qword ptr [rbp - 0x20]
    rax = v10658;

    // 0x1424ce2be: imul rsi, rdx
    rsi = v10692;

    // 0x1424ce2c2: sub rdi, rcx
    rdi = v10670;

    // 0x1424ce2cc: sub rdi, rdx
    rdi = v10698;

    // 0x1424ce2cf: mov r8, rdi
    r8 = v10718;

    // 0x1424ce2ed: add rsi, rcx
    rsi = v10750;

    // 0x1424ce2f0: add rsi, rdx
    rsi = v10758;

    // 0x1424ce2f3: add rsi, rdi
    rsi = v10766;

    // 0x1424ce307: mov r12, r9
    r12 = v9984;

    // 0x1424ce311: pop rbp
    rbp = v2057;

    // 0x140491226: mov rsp, r12
    rsp = v10800;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8645;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8783;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8818;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9936;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9965;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10206;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10286;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10341;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v10376;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140491236: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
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
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x14045399e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401812b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401812c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424cc89a: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424cc8b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1424cc8e5: cmp rdx, rcx
    *(bytes<0>*)<sym> = t233;

    // 0x1424cc8e8: mov ecx, r11d
    *(bytes<0>*)<sym> = t234;

    // 0x1424cc8eb: adc ecx, 0
    *(bytes<0>*)<sym> = t235;

    // 0x1424cc901: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x31b8685c82de5684;

    // 0x1424cc908: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2891;

    // 0x1424cc927: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2920;

    // 0x1424cc92b: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x69;
    *(uint8_t*)0x7fff001fee0e = 0xf0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0xe;
    *(uint8_t*)0x7fff001fee0b = 0x93;
    *(uint8_t*)0x7fff001fee0a = 0xd3;
    *(uint8_t*)0x7fff001fee09 = 0xed;
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x1424cc93c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2951;

    // 0x1424cc951: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t236;
    *(uint8_t*)0x7fff001fec9e = t237;
    *(uint8_t*)0x7fff001fec9d = t238;
    *(uint8_t*)0x7fff001fec9c = t239;
    *(uint8_t*)0x7fff001fec9b = t240;
    *(uint8_t*)0x7fff001fec9a = t241;
    *(uint8_t*)0x7fff001fec99 = t242;
    *(uint64_t*)0x7fff001fec98 = v2980;

    // 0x1424cc95c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xe2;
    *(uint8_t*)0x7fff001fed06 = 0xf1;
    *(uint8_t*)0x7fff001fed05 = 0xf;
    *(uint8_t*)0x7fff001fed04 = 0x37;
    *(uint8_t*)0x7fff001fed03 = 0x75;
    *(uint8_t*)0x7fff001fed02 = 0xca;
    *(uint8_t*)0x7fff001fed01 = 0xab;
    *(uint64_t*)0x7fff001fed00 = v2999;

    // 0x1424cc968: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t243;
    *(uint8_t*)0x7fff001fed9e = t244;
    *(uint8_t*)0x7fff001fed9d = t245;
    *(uint8_t*)0x7fff001fed9c = t246;
    *(uint8_t*)0x7fff001fed9b = t247;
    *(uint8_t*)0x7fff001fed9a = t248;
    *(uint8_t*)0x7fff001fed99 = t249;
    *(uint64_t*)0x7fff001fed98 = v3012;

    // 0x1424cc974: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3025;

    // 0x1424cc983: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t250;
    *(uint8_t*)0x7fff001fed6e = t251;
    *(uint8_t*)0x7fff001fed6d = t252;
    *(uint8_t*)0x7fff001fed6c = t253;
    *(uint8_t*)0x7fff001fed6b = t254;
    *(uint8_t*)0x7fff001fed6a = t255;
    *(uint8_t*)0x7fff001fed69 = t256;
    *(uint64_t*)0x7fff001fed68 = v3038;

    // 0x1424cc992: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3051;

    // 0x1424cc9a1: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3064;

    // 0x1424cc9b0: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t257;
    *(uint8_t*)0x7fff001fec7e = t258;
    *(uint8_t*)0x7fff001fec7d = t259;
    *(uint8_t*)0x7fff001fec7c = t260;
    *(uint8_t*)0x7fff001fec7b = t261;
    *(uint8_t*)0x7fff001fec7a = t262;
    *(uint8_t*)0x7fff001fec79 = t263;
    *(uint64_t*)0x7fff001fec78 = v3077;

    // 0x1424cc9bf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t264;
    *(uint8_t*)0x7fff001fed8e = t265;
    *(uint8_t*)0x7fff001fed8d = t266;
    *(uint8_t*)0x7fff001fed8c = t267;
    *(uint8_t*)0x7fff001fed8b = t268;
    *(uint8_t*)0x7fff001fed8a = t269;
    *(uint8_t*)0x7fff001fed89 = t270;
    *(uint64_t*)0x7fff001fed88 = v3090;

    // 0x1424cc9ce: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t271;
    *(uint8_t*)0x7fff001feda6 = t272;
    *(uint8_t*)0x7fff001feda5 = t273;
    *(uint8_t*)0x7fff001feda4 = t274;
    *(uint8_t*)0x7fff001feda3 = t275;
    *(uint8_t*)0x7fff001feda2 = t276;
    *(uint8_t*)0x7fff001feda1 = t277;
    *(uint64_t*)0x7fff001feda0 = v3103;

    // 0x1424cc9dd: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t278;
    *(uint8_t*)0x7fff001fec76 = t279;
    *(uint8_t*)0x7fff001fec75 = t280;
    *(uint8_t*)0x7fff001fec74 = t281;
    *(uint8_t*)0x7fff001fec73 = t282;
    *(uint8_t*)0x7fff001fec72 = t283;
    *(uint8_t*)0x7fff001fec71 = t284;
    *(uint64_t*)0x7fff001fec70 = v3116;

    // 0x1424cca70: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3139;

    // 0x1424cca9c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3246;

    // 0x1424ccaba: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x2c;
    *(uint8_t*)0x7fff001fecae = 0x54;
    *(uint8_t*)0x7fff001fecad = 0x68;
    *(uint8_t*)0x7fff001fecac = 0xdf;
    *(uint8_t*)0x7fff001fecab = 0x2e;
    *(uint8_t*)0x7fff001fecaa = 0x78;
    *(uint8_t*)0x7fff001feca9 = 0xe3;
    *(uint64_t*)0x7fff001feca8 = v3350;

    // 0x1424ccace: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x48;
    *(uint8_t*)0x7fff001fec96 = 0xe7;
    *(uint8_t*)0x7fff001fec95 = 0x96;
    *(uint8_t*)0x7fff001fec94 = 0x69;
    *(uint8_t*)0x7fff001fec93 = 0xf4;
    *(uint8_t*)0x7fff001fec92 = 0x18;
    *(uint8_t*)0x7fff001fec91 = 0xa3;
    *(uint64_t*)0x7fff001fec90 = v3370;

    // 0x1424ccad8: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = t285;
    *(uint8_t*)0x7fff001feca6 = t286;
    *(uint8_t*)0x7fff001feca5 = t287;
    *(uint8_t*)0x7fff001feca4 = t288;
    *(uint8_t*)0x7fff001feca3 = t289;
    *(uint8_t*)0x7fff001feca2 = t290;
    *(uint8_t*)0x7fff001feca1 = t291;
    *(uint64_t*)0x7fff001feca0 = v3389;

    // 0x1424ccae2: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t292;
    *(uint8_t*)0x7fff001fec8e = t293;
    *(uint8_t*)0x7fff001fec8d = t294;
    *(uint8_t*)0x7fff001fec8c = t295;
    *(uint8_t*)0x7fff001fec8b = t296;
    *(uint8_t*)0x7fff001fec8a = t297;
    *(uint8_t*)0x7fff001fec89 = t298;
    *(uint64_t*)0x7fff001fec88 = v3408;

    // 0x1424ccb34: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ccb48: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3525;

    // 0x1424ccb5c: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t299;
    *(uint8_t*)0x7fff001fed0e = t300;
    *(uint8_t*)0x7fff001fed0d = t301;
    *(uint8_t*)0x7fff001fed0c = t302;
    *(uint8_t*)0x7fff001fed0b = t303;
    *(uint8_t*)0x7fff001fed0a = t304;
    *(uint8_t*)0x7fff001fed09 = t305;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1424ccb85: cmp rdi, 2
    *(bytes<0>*)<sym> = t306;

    // 0x1424ccb89: adc r11d, 0
    *(bytes<0>*)<sym> = t307;

    // 0x1424ccc03: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3691;

    // 0x1424ccc39: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3740;

    // 0x1424ccc99: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ccca6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3949;

    // 0x1424cccb7: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3969;

    // 0x1424ccd3e: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4023;

    // 0x1424ccd74: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4119;

    // 0x1424ccdad: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4230;

    // 0x1424ccdf2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424cce08: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4358;

    // 0x1424cce0c: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4251;

    // 0x1424cce18: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1424cce3d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4437;

    // 0x1424cced4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4486;

    // 0x1424ccefd: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4593;

    // 0x1424ccf4f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ccf5c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4783;

    // 0x1424ccf6a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4801;

    // 0x1424cd00b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4905;

    // 0x1424cd034: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4972;

    // 0x1424cd0a5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424cd0b8: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5189;

    // 0x1424cd154: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5274;

    // 0x1424cd18a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5370;

    // 0x1424cd1ed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424cd1fa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5581;

    // 0x1424cd218: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5619;

    // 0x1424cd251: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x27;
    *(uint8_t*)0x7fff001fecb6 = 0x56;
    *(uint8_t*)0x7fff001fecb5 = 0x17;
    *(uint8_t*)0x7fff001fecb4 = 0x95;
    *(uint8_t*)0x7fff001fecb3 = 0xb;
    *(uint8_t*)0x7fff001fecb2 = 0xb7;
    *(uint8_t*)0x7fff001fecb1 = 0xd;
    *(uint64_t*)0x7fff001fecb0 = v5617;

    // 0x1424cd2d0: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fece0 = v5823;

    // 0x1424cd313: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fece0 = v5694;

    // 0x1424cd33f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xb;
    *(uint8_t*)0x7fff001fedaa = 0xb7;
    *(uint8_t*)0x7fff001feda9 = 0xd;
    *(uint64_t*)0x7fff001feda8 = v5976;

    // 0x1424cd3a3: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x202c4;

    // 0x1424cd3ab: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffff0d62;

    // 0x1424cd3b1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6131;

    // 0x1424cd417: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbf207be661dd3918;

    // 0x1424cd421: mov dword ptr [rsi + rdx], r14d
    *(uint32_t*)0x7fff001fece0 = 0x9920bc9d;

    // 0x1424cd44f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6322;

    // 0x1424cd4e1: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6310;

    // 0x1424cd4e9: mov qword ptr [r15 + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6495;

    // 0x1424cd51b: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x1424cd57f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xdb;
    *(uint8_t*)0x7fff001fedbe = 0x13;
    *(uint8_t*)0x7fff001fedbd = 0x89;
    *(uint8_t*)0x7fff001fedbc = 0xc4;
    *(uint8_t*)0x7fff001fedbb = 0xed;
    *(uint8_t*)0x7fff001fedba = 0xa3;
    *(uint8_t*)0x7fff001fedb9 = 0x8b;
    *(uint64_t*)0x7fff001fedb8 = v6684;

    // 0x1424cd58e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x9;
    *(uint8_t*)0x7fff001fedc6 = 0xa6;
    *(uint8_t*)0x7fff001fedc5 = 0x5e;
    *(uint8_t*)0x7fff001fedc4 = 0x6c;
    *(uint8_t*)0x7fff001fedc3 = 0xa7;
    *(uint8_t*)0x7fff001fedc2 = 0x36;
    *(uint8_t*)0x7fff001fedc1 = 0x29;
    *(uint64_t*)0x7fff001fedc0 = v6713;

    // 0x1424cd5b0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x74;
    *(uint8_t*)0x7fff001fedf6 = 0x2e;
    *(uint8_t*)0x7fff001fedf5 = 0x5d;
    *(uint8_t*)0x7fff001fedf4 = 0x47;
    *(uint8_t*)0x7fff001fedf3 = 0xec;
    *(uint8_t*)0x7fff001fedf2 = 0x1;
    *(uint8_t*)0x7fff001fedf1 = 0x93;
    *(uint64_t*)0x7fff001fedf0 = v6741;

    // 0x1424cd5f5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x18;
    *(uint8_t*)0x7fff001fedce = 0xe3;
    *(uint8_t*)0x7fff001fedcd = 0x57;
    *(uint8_t*)0x7fff001fedcc = 0xf3;
    *(uint8_t*)0x7fff001fedcb = 0xeb;
    *(uint8_t*)0x7fff001fedca = 0x3e;
    *(uint8_t*)0x7fff001fedc9 = 0x13;
    *(uint64_t*)0x7fff001fedc8 = v6829;

    // 0x1424cd601: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6847;

    // 0x1424cd711: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7147;

    // 0x1424cd729: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7173;

    // 0x1424cd761: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xdf;
    *(uint8_t*)0x7fff001fedde = 0x65;
    *(uint8_t*)0x7fff001feddd = 0xd8;
    *(uint8_t*)0x7fff001feddc = 0x4;
    *(uint8_t*)0x7fff001feddb = 0x75;
    *(uint8_t*)0x7fff001fedda = 0x1;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v7244;

    // 0x1424cd7ab: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x47;
    *(uint8_t*)0x7fff001fedd6 = 0x16;
    *(uint8_t*)0x7fff001fedd5 = 0x8d;
    *(uint8_t*)0x7fff001fedd4 = 0x93;
    *(uint8_t*)0x7fff001fedd3 = 0x6e;
    *(uint8_t*)0x7fff001fedd2 = 0xb1;
    *(uint8_t*)0x7fff001fedd1 = 0xca;
    *(uint64_t*)0x7fff001fedd0 = v7341;

    // 0x1424cd7b3: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7359;

    // 0x1424cd804: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe1;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0x30;
    *(uint8_t*)0x7fff001fedb4 = 0x4f;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0x4c;
    *(uint8_t*)0x7fff001fedb1 = 0x43;
    *(uint64_t*)0x7fff001fedb0 = v7453;

    // 0x1424cd80d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7471;

    // 0x1424cd93e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7812;

    // 0x1424cd953: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7840;

    // 0x1424cd986: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x58;
    *(uint8_t*)0x7fff001fede6 = 0xf;
    *(uint8_t*)0x7fff001fede5 = 0x5a;
    *(uint8_t*)0x7fff001fede4 = 0xc;
    *(uint8_t*)0x7fff001fede3 = 0x36;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x28;
    *(uint64_t*)0x7fff001fede0 = v7909;

    // 0x1424cdb54: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xed;
    *(uint8_t*)0x7fff001fee1e = 0x51;
    *(uint8_t*)0x7fff001fee1d = 0x58;
    *(uint8_t*)0x7fff001fee1c = 0x7a;
    *(uint8_t*)0x7fff001fee1b = 0x26;
    *(uint8_t*)0x7fff001fee1a = 0x3f;
    *(uint8_t*)0x7fff001fee19 = 0xaf;
    *(uint64_t*)0x7fff001fee18 = v8465;

    // 0x1424cdb71: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8504;

    // 0x1424cdbab: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8570;

    // 0x1424cdbbc: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8279;

    // 0x1424cdbc6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8259;

    // 0x1424cdbdb: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = 0xed;
    *(uint8_t*)0x7fff001fee46 = 0x51;
    *(uint8_t*)0x7fff001fee45 = 0x58;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0x3f;
    *(uint8_t*)0x7fff001fee41 = 0xaf;
    *(uint64_t*)0x7fff001fee40 = v8473;

    // 0x1424cdbde: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v8645;

    // 0x1424cdbf6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb7;
    *(uint8_t*)0x7fff001fed9e = 0x18;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x96;
    *(uint8_t*)0x7fff001fed9b = 0xb;
    *(uint8_t*)0x7fff001fed9a = 0xe7;
    *(uint8_t*)0x7fff001fed99 = 0x5c;
    *(uint64_t*)0x7fff001fed98 = v8679;

    // 0x1424cdc34: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8759;

    // 0x1424cdc49: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v8783;

    // 0x1424cdc65: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t322;
    *(uint8_t*)0x7fff001fee8e = t323;
    *(uint8_t*)0x7fff001fee8d = t324;
    *(uint8_t*)0x7fff001fee8c = t325;
    *(uint8_t*)0x7fff001fee8b = t326;
    *(uint8_t*)0x7fff001fee8a = t327;
    *(uint8_t*)0x7fff001fee89 = t328;
    *(uint64_t*)0x7fff001fee88 = v8818;

    // 0x1424ce01f: mov qword ptr [rcx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
    *(uint64_t*)0x7fff001feec8 = v9936;

    // 0x1424ce03f: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v9965;

    // 0x1424ce076: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbb70d62;

    // 0x1424ce089: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x64c1800;

    // 0x1424ce0f4: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10206;

    // 0x1424ce13f: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v10286;

    // 0x1424ce170: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
    *(uint64_t*)0x7fff001fef60 = v10341;

    // 0x1424ce18f: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v10376;

    // 0x1424ce272: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0xfb;
    *(uint8_t*)0x7fff001fefdc = 0x2d;
    *(uint8_t*)0x7fff001fefdb = 0x2c;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v10623;

    // 0x140491229: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x14049122e;

    // 0x140491236: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x14049123a;

    // 0x125a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
