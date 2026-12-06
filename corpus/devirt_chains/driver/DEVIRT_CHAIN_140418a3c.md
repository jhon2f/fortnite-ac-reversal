# Devirtualized pseudocode — chain driver_140418a3c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418a3c` |
| seed | `0xc229922b2a0092a` |
| insns_emulated | `4000` |
| expected_insns | `884` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b7b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 826 |
| raw mem_writes | 7220 |
| stmts after lifting | 8046 |
| constant-only writes before fold | 7329 |
| constant-only writes after fold  | 7329 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6683 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x1403375e8
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b7b5
```

## CSE common sub-expressions

```
    t1 = (v3076 - v3072)
    t2 = (v3078 - v3116)
    t3 = (v3131 + v3123)
    t4 = (v3116 + v3072)
    t5 = (v3145 + v3141)
    t6 = (v3392 + v3373)
    t7 = (v4130 ^ v4126)
    t8 = (v4132 * v4126)
    t9 = (v4143 >> 0x3c)
   t10 = (v4152 >> 0x20)
   t11 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t12 = (v4161 ^ v4139)
   t13 = (v4187 * v4126)
   t14 = (v4200 ^ v4198)
   t15 = (v4204 * v4198)
   t16 = (v4215 >> 0x3c)
   t17 = (v4224 >> 0x20)
   t18 = (v4226 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t19 = (v4233 ^ v4211)
   t20 = (v4240 * v4198)
   t21 = (v4194 ^ v4247)
   t22 = (v4258 + v4251)
   t23 = (v4128 ^ v4268)
   t24 = (v4270 * v4268)
   t25 = (v4281 >> 0x3c)
   t26 = (v4290 >> 0x20)
   t27 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t28 = (v4299 ^ v4277)
   t29 = (v4306 * v4268)
   t30 = (v4313 ^ v4247)
   t31 = (v4326 ^ v4324)
   t32 = (v4330 * v4324)
   t33 = (v4341 >> 0x3c)
   t34 = (v4350 >> 0x20)
   t35 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t36 = (v4366 ^ v4317)
   t37 = (v4359 ^ v4337)
   t38 = (v4375 * v4324)
   t39 = (v4382 ^ v4247)
   t40 = (v4393 ^ v4386)
   t41 = (v4395 | v4368)
   t42 = concat(0x0, ((v4435 == 1) ? 0x1 : 0x0))
   t43 = (v4441 ^ v4439)
   t44 = (v4443 * v4439)
   t45 = (v4454 >> 0x3c)
   t46 = (v4463 >> 0x20)
   t47 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t48 = (v4472 ^ v4450)
   t49 = (v4479 * v4439)
   t50 = (v4486 ^ v4247)
   t51 = concat(0x0, ((v4512 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4516)
   t53 = (v4517 * v4260)
   t54 = (v4534 ^ v4532)
   t55 = (v4536 * v4532)
   t56 = (v4547 >> 0x3c)
   t57 = (v4556 >> 0x20)
   t58 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t59 = (v4565 ^ v4543)
   t60 = (v4581 ^ v4579)
   t61 = (v4583 * v4579)
   t62 = (v4594 >> 0x3c)
   t63 = (v4603 >> 0x20)
   t64 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t65 = (v4572 * v4532)
   t66 = (v4612 ^ v4590)
   t67 = (v4623 * v4579)
   t68 = (v4671 - v4524)
   t69 = (v4673 + 0x27b19)
   t70 = (v4630 ^ v4619)
   t71 = (v4700 ^ v4693)
   t72 = (v4715 ^ v4713)
   t73 = (v4717 * v4713)
   t74 = (v4728 >> 0x3c)
   t75 = (v4737 >> 0x20)
   t76 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t77 = (v4746 ^ v4724)
   t78 = (v4852 * v4713)
   t79 = (v4859 ^ v4619)
   t80 = (v4870 ^ v4863)
   t81 = (v4885 ^ v4883)
   t82 = (v4887 * v4883)
   t83 = (v4898 >> 0x3c)
   t84 = (v4907 >> 0x20)
   t85 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t86 = (v4916 ^ v4894)
   t87 = (v4929 * v4883)
   t88 = (v4936 ^ v4619)
   t89 = (v4947 ^ v4940)
   t90 = (v4872 | v4702)
   t91 = (v4960 | v4949)
   t92 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4978)
   t94 = (v4530 ^ v4999)
   t95 = (v5001 * v4999)
   t96 = (v5012 >> 0x3c)
   t97 = (v5021 >> 0x20)
   t98 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
   t99 = (v5030 ^ v5008)
  t100 = (v5037 * v4999)
  t101 = (v5044 ^ v4619)
  t102 = (v4689 + v4524)
  t103 = (v5048 - v5055)
  t104 = (v5071 + v5063)
  t105 = (v5073 * v4986)
  t106 = (v5085 + v5055)
  t107 = (v5378 - v5135)
  t108 = (v5490 - v5135)
  t109 = (v5492 - v5401)
  t110 = (v5519 + v5511)
  t111 = (v5662 + v5135)
  t112 = (v5672 - v5664)
  t113 = (v5984 - v5135)
  t114 = (v5991 - v5401)
  t115 = (v6007 - v5695)
  t116 = (v6023 + v6015)
  t117 = (v5664 + v4755)
  t118 = (v6033 + v5695)
  t119 = (v6049 + v6041)
  t120 = concat(0x12aa01488778a2, ((v4877 == 0) ? 0x1 : 0x0))
  t121 = concat(0x12aa01488778a2, (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((v4954 == 0) ? 0x1 : 0x0))
  t123 = concat(extract<63:8>(v5401), 0x0)
  t124 = concat(0x0, (((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))))
  t125 = (v6159 - v5747)
  t126 = concat(0x0, ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x3a))
  t127 = (v6222 | v4979)
  t128 = (v6224 | v6215)
  t129 = zext<?>(v6239)
  t130 = (v6215 | v6240)
  t131 = (v6249 | v6197)
  t132 = (v6263 * v6161)
  t133 = (v6124 - v6267)
  t134 = (v6279 + v6271)
  t135 = (v6267 + v6169)
  t136 = (v6265 - v6267)
  t137 = (v6289 + v6299)
  t138 = (v6291 - v6299)
  t139 = (v6560 - v6562)
  t140 = (v6231 * v6564)
  t141 = (v6572 + v6562)
  t142 = (v6620 + v3072)
  t143 = (v6242 * v6622)
  t144 = (v6630 + v6638)
  t145 = concat(extract<63:8>(v6622), 0x0)
  t146 = concat(0x7fff001fee, ((v4954 == 0) ? 0x1 : 0x0))
  t147 = concat(0x7fff001fee, (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0)))
  t148 = concat(0x0, ((v4707 == 0) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))))
  t150 = concat(0x0, ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x3a))
  t151 = zext<?>(v6783)
  t152 = (v6784 | v6775)
  t153 = (v6256 * v6865)
  t154 = (v6857 - v6867)
  t155 = (v6879 + v6871)
  t156 = (v6889 - v6867)
  t157 = (v6867 + v6638)
  t158 = (v6891 - v6909)
  t159 = (v6899 + v6909)
  t160 = (v7013 * v4979)
  t161 = (v7007 - v7021)
  t162 = (v7033 + v7025)
  t163 = (v7025 - v7043)
  t164 = (v7055 + v7047)
  t165 = (v7077 + v7069)
  t166 = (v7069 - v7087)
  t167 = (v7101 + v7099)
  t168 = (v7115 + v7021)
  t169 = (v7123 + v7043)
  t170 = (v7139 + v7087)
  t171 = (v7163 + v7155)
  t172 = (v7165 + v6086)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v3072)
  t258 = extract<55:48>(v3072)
  t259 = extract<47:40>(v3072)
  t260 = extract<39:32>(v3072)
  t261 = extract<31:24>(v3072)
  t262 = extract<23:16>(v3072)
  t263 = extract<15:8>(v3072)
  t264 = extract<63:56>(v3099)
  t265 = extract<55:48>(v3099)
  t266 = extract<47:40>(v3099)
  t267 = extract<39:32>(v3099)
  t268 = extract<31:24>(v3099)
  t269 = extract<23:16>(v3099)
  t270 = extract<15:8>(v3099)
  t271 = extract<63:56>(v3153)
  t272 = extract<55:48>(v3153)
  t273 = extract<47:40>(v3153)
  t274 = extract<39:32>(v3153)
  t275 = extract<31:24>(v3153)
  t276 = extract<23:16>(v3153)
  t277 = extract<15:8>(v3153)
  t278 = extract<63:56>(v3333)
  t279 = extract<55:48>(v3333)
  t280 = extract<47:40>(v3333)
  t281 = extract<39:32>(v3333)
  t282 = extract<31:24>(v3333)
  t283 = extract<23:16>(v3333)
  t284 = extract<15:8>(v3333)
  t285 = extract<63:56>(v3352)
  t286 = extract<55:48>(v3352)
  t287 = extract<47:40>(v3352)
  t288 = extract<39:32>(v3352)
  t289 = extract<31:24>(v3352)
  t290 = extract<23:16>(v3352)
  t291 = extract<15:8>(v3352)
  t292 = extract<63:56>(v3394)
  t293 = extract<55:48>(v3394)
  t294 = extract<47:40>(v3394)
  t295 = extract<39:32>(v3394)
  t296 = extract<31:24>(v3394)
  t297 = extract<23:16>(v3394)
  t298 = extract<15:8>(v3394)
  t299 = (v4490 - v4497)
  t300 = (extract<31:0>(v4514) & extract<31:0>(v4437))
  t301 = ((v4707 == 0) ? 0x1 : 0x0)
  t302 = extract<63:56>(v4768)
  t303 = extract<55:48>(v4768)
  t304 = extract<47:40>(v4768)
  t305 = extract<39:32>(v4768)
  t306 = extract<31:24>(v4768)
  t307 = extract<23:16>(v4768)
  t308 = extract<15:8>(v4768)
  t309 = extract<63:56>(v4783)
  t310 = extract<55:48>(v4783)
  t311 = extract<47:40>(v4783)
  t312 = extract<39:32>(v4783)
  t313 = extract<31:24>(v4783)
  t314 = extract<23:16>(v4783)
  t315 = extract<15:8>(v4783)
  t316 = ((v4877 == 0) ? 0x1 : 0x0)
  t317 = ((v4954 == 0) ? 0x1 : 0x0)
  t318 = (extract<31:0>(v4976) & 0x1)
  t319 = extract<63:56>(v4979)
  t320 = extract<55:48>(v4979)
  t321 = extract<47:40>(v4979)
  t322 = extract<39:32>(v4979)
  t323 = extract<31:24>(v4978)
  t324 = extract<23:16>(v4978)
  t325 = extract<15:8>(v4978)
  t326 = extract<63:56>(v5135)
  t327 = extract<55:48>(v5135)
  t328 = extract<47:40>(v5135)
  t329 = extract<39:32>(v5135)
  t330 = extract<31:24>(v5135)
  t331 = extract<23:16>(v5135)
  t332 = extract<15:8>(v5135)
  t333 = extract<63:56>(v6086)
  t334 = extract<55:48>(v6086)
  t335 = extract<47:40>(v6086)
  t336 = extract<39:32>(v6086)
  t337 = extract<31:24>(v6086)
  t338 = extract<23:16>(v6086)
  t339 = extract<15:8>(v6086)
  t340 = ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x3a)
  t341 = zext<?>(v6238)
  t342 = extract<63:56>(v6333)
  t343 = extract<55:48>(v6333)
  t344 = extract<47:40>(v6333)
  t345 = extract<39:32>(v6333)
  t346 = extract<31:24>(v6333)
  t347 = extract<23:16>(v6333)
  t348 = extract<15:8>(v6333)
  t349 = extract<63:56>(v6323)
  t350 = extract<55:48>(v6323)
  t351 = extract<47:40>(v6323)
  t352 = extract<39:32>(v6323)
  t353 = extract<31:24>(v6323)
  t354 = extract<23:16>(v6323)
  t355 = extract<15:8>(v6323)
  t356 = extract<63:56>(v6576)
  t357 = extract<55:48>(v6576)
  t358 = extract<47:40>(v6576)
  t359 = extract<39:32>(v6576)
  t360 = extract<31:24>(v6576)
  t361 = extract<23:16>(v6576)
  t362 = extract<15:8>(v6576)
  t363 = extract<63:56>(v6646)
  t364 = extract<55:48>(v6646)
  t365 = extract<47:40>(v6646)
  t366 = extract<39:32>(v6646)
  t367 = extract<31:24>(v6646)
  t368 = extract<23:16>(v6646)
  t369 = extract<15:8>(v6646)
  t370 = ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x3a)
  t371 = zext<?>(v6782)
  t372 = extract<63:56>(v6935)
  t373 = extract<55:48>(v6935)
  t374 = extract<47:40>(v6935)
  t375 = extract<39:32>(v6935)
  t376 = extract<31:24>(v6935)
  t377 = extract<23:16>(v6935)
  t378 = extract<15:8>(v6935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14259ffef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3ca87: mov rbp, rsp
    rbp = v2783;

    // 0x141c3ca91: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141c3ca99: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141c3cadb: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141c3caf7: mov rbx, r8
    rbx = v2886;

    // 0x141c3cb14: mov r11, rsi
    r11 = v2865;

    // 0x141c3cb21: mov rcx, rsi
    rcx = v2928;

    // 0x141c3cb24: mov r9, rsi
    r9 = v2928;

    // 0x141c3cb3a: imul rsi, rax
    rsi = v2952;

    // 0x141c3cb55: mov rcx, r9
    rcx = v2932;

    // 0x141c3cb6f: imul rsi, rax
    rsi = v3031;

    // 0x141c3cb76: mov r8, rdi
    r8 = v2867;

    // 0x141c3cb80: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141c3cb88: mov rdi, r9
    rdi = v2932;

    // 0x141c3cb8b: mov rcx, r9
    rcx = v2932;

    // 0x141c3cb8e: sub rcx, r10
    rcx = t1;

    // 0x141c3cb95: mov rsi, rax
    rsi = v2926;

    // 0x141c3cb98: imul rsi, rcx
    rsi = v3078;

    // 0x141c3cbad: sub rcx, r9
    rcx = t2;

    // 0x141c3cbba: add rsi, rcx
    rsi = t3;

    // 0x141c3cbbd: imul rsi, rax
    rsi = v3133;

    // 0x141c3cbc1: add r9, r10
    r9 = t4;

    // 0x141c3cbc4: add r9, rsi
    r9 = t5;

    // 0x141c3cbdb: mov rsi, rax
    rsi = v3181;

    // 0x141c3cbe8: mov r10, rdi
    r10 = v3074;

    // 0x141c3cc22: imul rax, rbx
    rax = v3231;

    // 0x141c3cc29: mov rcx, r8
    rcx = v3051;

    // 0x141c3cc2c: mov r9, r8
    r9 = v3051;

    // 0x141c3cc5a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141c3cc5f: add r8, rcx
    r8 = v3331;

    // 0x141c3cc69: add rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c3cc8c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3cc94: add rcx, r8
    rcx = t6;

    // 0x141c3ccb0: imul rdi, r11
    rdi = v3293;

    // 0x141c3cce3: mov r10, rsi
    r10 = v3502;

    // 0x141c3cd0d: mov rsi, rax
    rsi = v3552;

    // 0x141c3cd10: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3cd1f: mov rax, rdx
    rax = v3562;

    // 0x141c3cd4f: add r8, rcx
    r8 = v3586;

    // 0x141c3cd52: imul rsi, r10
    rsi = v3560;

    // 0x141c3cd77: lea rdi, [rcx + rdx]
    rdi = v3647;

    // 0x141c3cd7b: imul rdi, r11
    rdi = v3655;

    // 0x141c3cdac: mov r13, r8
    r13 = v3605;

    // 0x141c3cdba: mov r12, r8
    r12 = v3605;

    // 0x141c3cdfc: mov rdx, r8
    rdx = v3605;

    // 0x141c3ce7c: add rcx, rdx
    rcx = v3999;

    // 0x141c3ce7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3502;

    // 0x141c3ce83: imul rcx, rsi
    rcx = v4043;

    // 0x141c3ce87: add rax, rcx
    rax = v4053;

    // 0x141c3ce9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3002;

    // 0x141c3ceaf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3ceb6: or rdx, rsi
    rdx = v4051;

    // 0x141c3ceb9: imul rdx, rax
    rdx = v4097;

    // 0x141c3cecb: mov r8, qword ptr [rbp - 0x68]
    r8 = v3072;

    // 0x141c3cecf: mov rdi, r8
    rdi = v4128;

    // 0x141c3ced2: xor rdi, rax
    rdi = t7;

    // 0x141c3ced5: imul rdi, rax
    rdi = t8;

    // 0x141c3ced9: mov rcx, rdi
    rcx = v4139;

    // 0x141c3cedc: shr rcx, 0x3c
    rcx = t9;

    // 0x141c3cee0: mov rsi, rdi
    rsi = v4139;

    // 0x141c3cee3: shr rsi, 0x20
    rsi = t10;

    // 0x141c3cee7: shr rsi, cl
    rsi = t11;

    // 0x141c3cef4: xor rsi, rdi
    rsi = t12;

    // 0x141c3cef7: imul rsi, rax
    rsi = t13;

    // 0x141c3cf05: mov rdi, r8
    rdi = v4128;

    // 0x141c3cf08: mov r9, r8
    r9 = v4128;

    // 0x141c3cf0b: xor rdi, rax
    rdi = t14;

    // 0x141c3cf0e: imul rdi, rax
    rdi = t15;

    // 0x141c3cf12: mov rcx, rdi
    rcx = v4211;

    // 0x141c3cf15: shr rcx, 0x3c
    rcx = t16;

    // 0x141c3cf19: mov rdx, rdi
    rdx = v4211;

    // 0x141c3cf1c: shr rdx, 0x20
    rdx = t17;

    // 0x141c3cf20: shr rdx, cl
    rdx = t18;

    // 0x141c3cf23: xor rdx, rdi
    rdx = t19;

    // 0x141c3cf26: imul rdx, rax
    rdx = t20;

    // 0x141c3cf2a: xor rsi, rdx
    rsi = t21;

    // 0x141c3cf37: add rax, rsi
    rax = t22;

    // 0x141c3cf44: xor r8, rdi
    r8 = t23;

    // 0x141c3cf47: imul r8, rdi
    r8 = t24;

    // 0x141c3cf4b: mov rcx, r8
    rcx = v4277;

    // 0x141c3cf4e: shr rcx, 0x3c
    rcx = t25;

    // 0x141c3cf52: mov rsi, r8
    rsi = v4277;

    // 0x141c3cf55: shr rsi, 0x20
    rsi = t26;

    // 0x141c3cf59: shr rsi, cl
    rsi = t27;

    // 0x141c3cf5c: xor rsi, r8
    rsi = t28;

    // 0x141c3cf5f: imul rsi, rdi
    rsi = t29;

    // 0x141c3cf63: xor rsi, rdx
    rsi = t30;

    // 0x141c3cf70: mov r8, r9
    r8 = v4202;

    // 0x141c3cf73: mov r10, r9
    r10 = v4202;

    // 0x141c3cf76: xor r8, rdi
    r8 = t31;

    // 0x141c3cf79: imul r8, rdi
    r8 = t32;

    // 0x141c3cf7d: mov rcx, r8
    rcx = v4337;

    // 0x141c3cf80: shr rcx, 0x3c
    rcx = t33;

    // 0x141c3cf84: mov r9, r8
    r9 = v4337;

    // 0x141c3cf87: shr r9, 0x20
    r9 = t34;

    // 0x141c3cf8b: shr r9, cl
    r9 = t35;

    // 0x141c3cf98: xor rcx, rsi
    rcx = t36;

    // 0x141c3cf9b: xor r9, r8
    r9 = t37;

    // 0x141c3cf9e: imul r9, rdi
    r9 = t38;

    // 0x141c3cfa2: xor r9, rdx
    r9 = t39;

    // 0x141c3cfaf: xor rdi, r9
    rdi = t40;

    // 0x141c3cfc0: or rdi, rcx
    rdi = t41;

    // 0x141c3cfc3: sete sil
    rsi = t42;

    // 0x141c3cfd1: mov r8, r10
    r8 = v4328;

    // 0x141c3cfd4: xor r8, rdi
    r8 = t43;

    // 0x141c3cfd7: imul r8, rdi
    r8 = t44;

    // 0x141c3cfdb: mov rcx, r8
    rcx = v4450;

    // 0x141c3cfde: shr rcx, 0x3c
    rcx = t45;

    // 0x141c3cfe2: mov r9, r8
    r9 = v4450;

    // 0x141c3cfe5: shr r9, 0x20
    r9 = t46;

    // 0x141c3cfe9: shr r9, cl
    r9 = t47;

    // 0x141c3cfec: xor r9, r8
    r9 = t48;

    // 0x141c3cfef: imul r9, rdi
    r9 = t49;

    // 0x141c3cff3: xor r9, rdx
    r9 = t50;

    // 0x141c3d006: sete r8b
    r8 = t51;

    // 0x141c3d00a: and r8d, esi
    r8 = t52;

    // 0x141c3d00d: imul r8, rax
    r8 = t53;

    // 0x141c3d011: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x141c3d018: mov r14, qword ptr [r11 + 0x50]
    r14 = v2054;

    // 0x141c3d026: mov rsi, r14
    rsi = v4530;

    // 0x141c3d029: xor rsi, rdx
    rsi = t54;

    // 0x141c3d02c: imul rsi, rdx
    rsi = t55;

    // 0x141c3d030: mov rcx, rsi
    rcx = v4543;

    // 0x141c3d033: shr rcx, 0x3c
    rcx = t56;

    // 0x141c3d037: mov rax, rsi
    rax = v4543;

    // 0x141c3d03a: shr rax, 0x20
    rax = t57;

    // 0x141c3d03e: shr rax, cl
    rax = t58;

    // 0x141c3d041: xor rax, rsi
    rax = t59;

    // 0x141c3d04e: mov rdi, r14
    rdi = v4530;

    // 0x141c3d051: xor rdi, rsi
    rdi = t60;

    // 0x141c3d054: imul rdi, rsi
    rdi = t61;

    // 0x141c3d058: mov rcx, rdi
    rcx = v4590;

    // 0x141c3d05b: shr rcx, 0x3c
    rcx = t62;

    // 0x141c3d05f: mov r9, rdi
    r9 = v4590;

    // 0x141c3d062: shr r9, 0x20
    r9 = t63;

    // 0x141c3d066: shr r9, cl
    r9 = t64;

    // 0x141c3d069: imul rax, rdx
    rax = t65;

    // 0x141c3d06d: xor r9, rdi
    r9 = t66;

    // 0x141c3d070: imul r9, rsi
    r9 = t67;

    // 0x141c3d080: mov r12, r15
    r12 = v2807;

    // 0x141c3d083: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x141c3d09b: sub rdx, r8
    rdx = t68;

    // 0x141c3d09e: add rdx, 0x27b19
    rdx = t69;

    // 0x141c3d0a5: imul rdx, rcx
    rdx = v4681;

    // 0x141c3d0a9: xor r9, rax
    r9 = t70;

    // 0x141c3d0b6: xor rdi, r9
    rdi = t71;

    // 0x141c3d0c7: mov r9, r14
    r9 = v4530;

    // 0x141c3d0ca: xor r9, rsi
    r9 = t72;

    // 0x141c3d0cd: imul r9, rsi
    r9 = t73;

    // 0x141c3d0d1: mov rcx, r9
    rcx = v4724;

    // 0x141c3d0d4: shr rcx, 0x3c
    rcx = t74;

    // 0x141c3d0d8: mov r13, r9
    r13 = v4724;

    // 0x141c3d0db: shr r13, 0x20
    r13 = t75;

    // 0x141c3d0df: shr r13, cl
    r13 = t76;

    // 0x141c3d0e2: mov rcx, r11
    rcx = v4528;

    // 0x141c3d0e5: mov r11, qword ptr [r11]
    r11 = v2710;

    // 0x141c3d0ec: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x141c3d0fb: mov r11, qword ptr [rcx + 0x100]
    r11 = v2055;

    // 0x141c3d125: mov r11, qword ptr [rcx + 0x198]
    r11 = v2729;

    // 0x141c3d13d: mov r11, qword ptr [rbp - 0x98]
    r11 = v3562;

    // 0x141c3d144: mov r15, qword ptr [rbp - 0x18]
    r15 = v2972;

    // 0x141c3d14c: xor r13, r9
    r13 = t77;

    // 0x141c3d14f: imul r13, rsi
    r13 = t78;

    // 0x141c3d153: xor r13, rax
    r13 = t79;

    // 0x141c3d160: xor r15, r13
    r15 = t80;

    // 0x141c3d171: mov r9, r14
    r9 = v4530;

    // 0x141c3d174: xor r9, rsi
    r9 = t81;

    // 0x141c3d177: imul r9, rsi
    r9 = t82;

    // 0x141c3d17b: mov rcx, r9
    rcx = v4894;

    // 0x141c3d17e: shr rcx, 0x3c
    rcx = t83;

    // 0x141c3d182: mov r13, r9
    r13 = v4894;

    // 0x141c3d185: shr r13, 0x20
    r13 = t84;

    // 0x141c3d189: shr r13, cl
    r13 = t85;

    // 0x141c3d196: mov r11, qword ptr [rbp - 0x38]
    r11 = v3053;

    // 0x141c3d1a0: xor r13, r9
    r13 = t86;

    // 0x141c3d1a3: imul r13, rsi
    r13 = t87;

    // 0x141c3d1a7: xor r13, rax
    r13 = t88;

    // 0x141c3d1b4: xor rcx, r13
    rcx = t89;

    // 0x141c3d1bb: or r15, rdi
    r15 = t90;

    // 0x141c3d1be: or r15, rcx
    r15 = t91;

    // 0x141c3d1c6: sete cl
    rcx = t92;

    // 0x141c3d1c9: and ecx, r10d
    rcx = t93;

    // 0x141c3d1cc: mov r9, rcx
    r9 = v4979;

    // 0x141c3d1dd: xor r14, rsi
    r14 = t94;

    // 0x141c3d1e0: imul r14, rsi
    r14 = t95;

    // 0x141c3d1e4: mov rcx, r14
    rcx = v5008;

    // 0x141c3d1e7: shr rcx, 0x3c
    rcx = t96;

    // 0x141c3d1eb: mov rdi, r14
    rdi = v5008;

    // 0x141c3d1ee: shr rdi, 0x20
    rdi = t97;

    // 0x141c3d1f2: shr rdi, cl
    rdi = t98;

    // 0x141c3d1f5: xor rdi, r14
    rdi = t99;

    // 0x141c3d1f8: imul rdi, rsi
    rdi = t100;

    // 0x141c3d1fc: xor rdi, rax
    rdi = t101;

    // 0x141c3d1ff: add rdx, r8
    rdx = t102;

    // 0x141c3d202: sub rdi, rdx
    rdi = t103;

    // 0x141c3d20f: add rax, rdi
    rax = t104;

    // 0x141c3d212: imul rax, r9
    rax = t105;

    // 0x141c3d216: mov rdi, rax
    rdi = v5081;

    // 0x141c3d223: mov rsi, rbx
    rsi = v4781;

    // 0x141c3d22d: mov rcx, rsi
    rcx = v5098;

    // 0x141c3d234: mov r14, rsi
    r14 = v5098;

    // 0x141c3d23e: add rdi, rdx
    rdi = t106;

    // 0x141c3d241: mov r8, rdi
    r8 = v5127;

    // 0x141c3d255: mov rdx, rbx
    rdx = v4781;

    // 0x141c3d25f: mov rcx, rdx
    rcx = v5159;

    // 0x141c3d266: mov rsi, rdx
    rsi = v5159;

    // 0x141c3d291: mov rdi, rbx
    rdi = v4781;

    // 0x141c3d29b: mov rcx, rdi
    rcx = v5226;

    // 0x141c3d2a2: mov rdx, rdi
    rdx = v5226;

    // 0x141c3d2c0: mov rdi, rbx
    rdi = v4781;

    // 0x141c3d2ca: mov rcx, rdi
    rcx = v5284;

    // 0x141c3d2d1: mov r9, rdi
    r9 = v5284;

    // 0x141c3d302: mov r9, qword ptr [rbp - 0x80]
    r9 = v2924;

    // 0x141c3d31a: sub rdi, r8
    rdi = t107;

    // 0x141c3d324: imul rdi, rdx
    rdi = v5380;

    // 0x141c3d33c: mov rdx, rbx
    rdx = v4781;

    // 0x141c3d346: mov rcx, rdx
    rcx = v5432;

    // 0x141c3d34d: mov rsi, rdx
    rsi = v5432;

    // 0x141c3d368: mov rax, rsi
    rax = v5472;

    // 0x141c3d36b: sub rax, r8
    rax = t108;

    // 0x141c3d375: sub rax, rdi
    rax = t109;

    // 0x141c3d382: add r14, rax
    r14 = t110;

    // 0x141c3d38f: mov rsi, rbx
    rsi = v4781;

    // 0x141c3d399: mov rcx, rsi
    rcx = v5540;

    // 0x141c3d3a0: mov r15, rsi
    r15 = v5540;

    // 0x141c3d3b4: mov r11, rbx
    r11 = v4781;

    // 0x141c3d3be: mov rcx, r11
    rcx = v5580;

    // 0x141c3d3c5: mov rax, r11
    rax = v5580;

    // 0x141c3d3eb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3502;

    // 0x141c3d3f2: lea rdx, [rdi + r14]
    rdx = v5401;

    // 0x141c3d3f6: add rdx, r8
    rdx = t111;

    // 0x141c3d403: sub rsi, rdx
    rsi = t112;

    // 0x141c3d40d: imul rsi, rcx
    rsi = v5674;

    // 0x141c3d421: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3099;

    // 0x141c3d425: mov r10, qword ptr [rbp - 0x68]
    r10 = v3072;

    // 0x141c3d43d: mov r15, rbx
    r15 = v4781;

    // 0x141c3d440: mov r8, rbx
    r8 = v4781;

    // 0x141c3d44a: mov rcx, r15
    rcx = v5756;

    // 0x141c3d451: mov r13, r15
    r13 = v5756;

    // 0x141c3d458: shr r13, cl
    r13 = v5771;

    // 0x141c3d465: mov r10, qword ptr [rbp - 0x30]
    r10 = v3153;

    // 0x141c3d471: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3452;

    // 0x141c3d475: mov r10, qword ptr [rbp - 0x58]
    r10 = v3613;

    // 0x141c3d479: mov r12, qword ptr [rbp - 0x50]
    r12 = v4057;

    // 0x141c3d4aa: mov r15, rbx
    r15 = v4781;

    // 0x141c3d4b4: mov rcx, r15
    rcx = v5860;

    // 0x141c3d4bb: mov r13, r15
    r13 = v5860;

    // 0x141c3d4cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4168;

    // 0x141c3d505: mov r11, r8
    r11 = v5747;

    // 0x141c3d50f: mov rcx, r11
    rcx = v5944;

    // 0x141c3d516: mov r13, r11
    r13 = v5944;

    // 0x141c3d52a: sub r13, qword ptr [rbp - 0xa8]
    r13 = t113;

    // 0x141c3d531: sub r13, rdi
    r13 = t114;

    // 0x141c3d534: sub r13, r14
    r13 = v5999;

    // 0x141c3d537: sub r13, rsi
    r13 = t115;

    // 0x141c3d544: add rax, r13
    rax = t116;

    // 0x141c3d547: add rdx, qword ptr [rbp - 0x40]
    rdx = t117;

    // 0x141c3d54b: add rdx, rsi
    rdx = t118;

    // 0x141c3d558: add rsi, rdx
    rsi = t119;

    // 0x141c3d56e: add rsi, rax
    rsi = v6051;

    // 0x141c3d575: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3051;

    // 0x141c3d58d: mov al, byte ptr [rbp - 2]
    rax = t120;

    // 0x141c3d590: or al, byte ptr [rbp - 3]
    rax = t121;

    // 0x141c3d593: mov cl, byte ptr [rbp - 1]
    rcx = t122;

    // 0x141c3d596: mov dil, byte ptr [rbp - 4]
    rdi = t123;

    // 0x141c3d59a: or cl, dil
    rcx = t122;

    // 0x141c3d59d: or cl, al
    rcx = t124;

    // 0x141c3d59f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4768;

    // 0x141c3d5a6: sub r15, r8
    r15 = t125;

    // 0x141c3d5a9: mov rax, r8
    rax = v5747;

    // 0x141c3d5b8: and cl, bl
    rcx = t126;

    // 0x141c3d5ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v5682;

    // 0x141c3d5be: mov rdi, r12
    rdi = v6193;

    // 0x141c3d5c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5388;

    // 0x141c3d5c8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5631;

    // 0x141c3d5cf: or rdi, r14
    rdi = v6199;

    // 0x141c3d5d2: or rdi, r10
    rdi = v6208;

    // 0x141c3d5d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v4653;

    // 0x141c3d5dc: or r8, qword ptr [rbp - 0x38]
    r8 = t127;

    // 0x141c3d5e0: or r8, rdi
    r8 = t128;

    // 0x141c3d5e3: movzx r9d, cl
    r9 = t129;

    // 0x141c3d5e7: or rdi, r9
    rdi = t130;

    // 0x141c3d5ea: or r9, r14
    r9 = v6240;

    // 0x141c3d5ed: or r9, r11
    r9 = t131;

    // 0x141c3d5f0: mov r11, r9
    r11 = v6256;

    // 0x141c3d5f3: mov rbx, r15
    rbx = v6161;

    // 0x141c3d5f6: imul r11, r15
    r11 = t132;

    // 0x141c3d5fa: sub rsi, r11
    rsi = t133;

    // 0x141c3d607: add r13, rsi
    r13 = t134;

    // 0x141c3d60a: lea rsi, [r11 + rax]
    rsi = t135;

    // 0x141c3d60e: sub rbx, r11
    rbx = t136;

    // 0x141c3d611: imul r13, r12
    r13 = v6281;

    // 0x141c3d615: add rsi, r13
    rsi = t137;

    // 0x141c3d618: sub rbx, r13
    rbx = t138;

    // 0x141c3d61f: add rbx, rsi
    rbx = v6303;

    // 0x141c3d622: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x141c3d629: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6086;

    // 0x141c3d652: or r11, r10
    r11 = v6075;

    // 0x141c3d659: mov rax, qword ptr [rbp - 0x100]
    rax = v3333;

    // 0x141c3d664: add rax, rsi
    rax = v6359;

    // 0x141c3d66e: or rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3d684: mov rax, qword ptr [rbp - 0x98]
    rax = v3562;

    // 0x141c3d68f: or rdx, r14
    rdx = v6206;

    // 0x141c3d6a0: mov rcx, rdx
    rcx = v6459;

    // 0x141c3d6a7: add rcx, r13
    rcx = v6448;

    // 0x141c3d6b6: add r12, rdx
    r12 = v6479;

    // 0x141c3d6b9: add r12, qword ptr [rbp - 0xf0]
    r12 = v3999;

    // 0x141c3d6c4: add rax, rdx
    rax = v6479;

    // 0x141c3d6c7: imul r12, qword ptr [rbp - 0x18]
    r12 = v6497;

    // 0x141c3d6cc: add rcx, r12
    rcx = v6517;

    // 0x141c3d6d6: add rax, rcx
    rax = v6521;

    // 0x141c3d6e0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4783;

    // 0x141c3d6e7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4822;

    // 0x141c3d6ee: sub rax, rcx
    rax = t139;

    // 0x141c3d6f1: imul r8, rax
    r8 = t140;

    // 0x141c3d6f5: add r8, rcx
    r8 = t141;

    // 0x141c3d707: add r11, rsi
    r11 = v6359;

    // 0x141c3d711: mov r12, r15
    r12 = v6331;

    // 0x141c3d714: mov rax, qword ptr [rbp - 0x108]
    rax = v3373;

    // 0x141c3d71b: add rax, qword ptr [rbp - 0x68]
    rax = t142;

    // 0x141c3d71f: imul rdi, rax
    rdi = t143;

    // 0x141c3d72d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3181;

    // 0x141c3d737: add rdi, rsi
    rdi = t144;

    // 0x141c3d74b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4809;

    // 0x141c3d752: sub r13, rdi
    r13 = v6669;

    // 0x141c3d75a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4796;

    // 0x141c3d761: sbb r11, r8
    r11 = v6681;

    // 0x141c3d764: mov al, byte ptr [rbp - 0x58]
    rax = t145;

    // 0x141c3d767: and al, byte ptr [rbp - 0xc]
    rax = t145;

    // 0x141c3d76a: and al, byte ptr [rbp - 0x28]
    rax = t145;

    // 0x141c3d770: mov rax, qword ptr [rbp - 0x48]
    rax = v3502;

    // 0x141c3d77c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4649;

    // 0x141c3d785: mov r15b, byte ptr [rbp - 1]
    r15 = t146;

    // 0x141c3d789: or r15b, byte ptr [rbp - 2]
    r15 = t147;

    // 0x141c3d78d: mov al, byte ptr [rbp - 3]
    rax = t148;

    // 0x141c3d790: or al, byte ptr [rbp - 4]
    rax = t148;

    // 0x141c3d793: or al, r15b
    rax = t149;

    // 0x141c3d796: and al, byte ptr [rbp - 0x60]
    rax = t150;

    // 0x141c3d79c: movzx eax, al
    rax = t151;

    // 0x141c3d79f: or rax, rdx
    rax = t152;

    // 0x141c3d7a9: add rdx, r11
    rdx = v6793;

    // 0x141c3d7ac: add rax, rdi
    rax = v6667;

    // 0x141c3d7d2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3394;

    // 0x141c3d7d9: imul r9, rdi
    r9 = t153;

    // 0x141c3d7dd: sub rax, r9
    rax = t154;

    // 0x141c3d7ea: add rdx, rax
    rdx = t155;

    // 0x141c3d7ed: mov rax, rdi
    rax = v6865;

    // 0x141c3d7f0: sub rax, r9
    rax = t156;

    // 0x141c3d7f3: add r9, rsi
    r9 = t157;

    // 0x141c3d7f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v5682;

    // 0x141c3d7fa: imul rdx, r10
    rdx = v6881;

    // 0x141c3d7fe: sub rax, rdx
    rax = t158;

    // 0x141c3d801: add r9, rdx
    r9 = t159;

    // 0x141c3d804: mov r11, qword ptr [rbp - 0x50]
    r11 = v6075;

    // 0x141c3d80c: add r9, rax
    r9 = v6921;

    // 0x141c3d83a: add rcx, rax
    rcx = v6966;

    // 0x141c3d84f: mov r8, qword ptr [rbp - 0x90]
    r8 = v4653;

    // 0x141c3d856: imul rax, r8
    rax = v6997;

    // 0x141c3d864: imul r8, rcx
    r8 = v7005;

    // 0x141c3d875: imul rcx, qword ptr [rbp - 0x38]
    rcx = t160;

    // 0x141c3d87a: sub r8, rcx
    r8 = t161;

    // 0x141c3d887: add rdx, r8
    rdx = t162;

    // 0x141c3d88a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7035;

    // 0x141c3d88f: sub r8, rdx
    r8 = t163;

    // 0x141c3d89c: add rsi, r8
    rsi = t164;

    // 0x141c3d8a3: sub r8, rsi
    r8 = v7047;

    // 0x141c3d8b0: add rdi, r8
    rdi = t165;

    // 0x141c3d8b3: imul rdi, r10
    rdi = v7079;

    // 0x141c3d8b7: sub r8, rdi
    r8 = t166;

    // 0x141c3d8ba: mov r9, r8
    r9 = v7091;

    // 0x141c3d8c7: add r8, r9
    r8 = t167;

    // 0x141c3d8d2: add rax, rcx
    rax = t168;

    // 0x141c3d8d5: add rax, rdx
    rax = t169;

    // 0x141c3d8d8: add rax, rsi
    rax = v7131;

    // 0x141c3d8db: add rax, rdi
    rax = t170;

    // 0x141c3d8de: add rax, r8
    rax = v7147;

    // 0x141c3d8eb: add rcx, rax
    rcx = t171;

    // 0x141c3d8ee: add rcx, qword ptr [rbp - 0x30]
    rcx = t172;

    // 0x141c3d8f9: pop rbp
    rbp = v2057;

    // 0x14048ee94: mov rsp, r12
    rsp = v6618;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6323;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6409;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6541;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6576;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6599;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6646;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048eea4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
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

    // 0x140418a53: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425a0000: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425a000e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425a0023: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf8;
    *(uint8_t*)0x7fff001fefe6 = 0x2f;
    *(uint8_t*)0x7fff001fefe5 = 0xaa;
    *(uint8_t*)0x7fff001fefe4 = 0x85;
    *(uint8_t*)0x7fff001fefe3 = 0xe0;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c3ca86: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3caba: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6a3fa45f1cc977a7;

    // 0x141c3cac1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x141c3cad4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6a3fa45f1cc977a8;

    // 0x141c3caf0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa9b9dae1016cff3e;

    // 0x141c3cafa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141c3cb08: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa9b9dae1016cff3d;

    // 0x141c3cb0e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141c3cb44: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x141c3cb5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3002;

    // 0x141c3cb7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3053;

    // 0x141c3cb91: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x141c3cb9c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t264;
    *(uint8_t*)0x7fff001fee0e = t265;
    *(uint8_t*)0x7fff001fee0d = t266;
    *(uint8_t*)0x7fff001fee0c = t267;
    *(uint8_t*)0x7fff001fee0b = t268;
    *(uint8_t*)0x7fff001fee0a = t269;
    *(uint8_t*)0x7fff001fee09 = t270;
    *(uint64_t*)0x7fff001fee08 = v3099;

    // 0x141c3cbc7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t271;
    *(uint8_t*)0x7fff001fee06 = t272;
    *(uint8_t*)0x7fff001fee05 = t273;
    *(uint8_t*)0x7fff001fee04 = t274;
    *(uint8_t*)0x7fff001fee03 = t275;
    *(uint8_t*)0x7fff001fee02 = t276;
    *(uint8_t*)0x7fff001fee01 = t277;
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x141c3cbde: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xa7;
    *(uint8_t*)0x7fff001fed1e = 0x7d;
    *(uint8_t*)0x7fff001fed1d = 0x5;
    *(uint8_t*)0x7fff001fed1c = 0x19;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0xfe;
    *(uint8_t*)0x7fff001fed19 = 0x75;
    *(uint64_t*)0x7fff001fed18 = v3181;

    // 0x141c3cc2f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3051;

    // 0x141c3cc46: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x33;
    *(uint8_t*)0x7fff001fed3e = 0xdb;
    *(uint8_t*)0x7fff001fed3d = 0x95;
    *(uint8_t*)0x7fff001fed3c = 0x1f;
    *(uint8_t*)0x7fff001fed3b = 0xe7;
    *(uint8_t*)0x7fff001fed3a = 0x9c;
    *(uint8_t*)0x7fff001fed39 = 0xd2;
    *(uint64_t*)0x7fff001fed38 = v3303;

    // 0x141c3cc62: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t278;
    *(uint8_t*)0x7fff001fed36 = t279;
    *(uint8_t*)0x7fff001fed35 = t280;
    *(uint8_t*)0x7fff001fed34 = t281;
    *(uint8_t*)0x7fff001fed33 = t282;
    *(uint8_t*)0x7fff001fed32 = t283;
    *(uint8_t*)0x7fff001fed31 = t284;
    *(uint64_t*)0x7fff001fed30 = v3333;

    // 0x141c3cc71: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t285;
    *(uint8_t*)0x7fff001fed26 = t286;
    *(uint8_t*)0x7fff001fed25 = t287;
    *(uint8_t*)0x7fff001fed24 = t288;
    *(uint8_t*)0x7fff001fed23 = t289;
    *(uint8_t*)0x7fff001fed22 = t290;
    *(uint8_t*)0x7fff001fed21 = t291;
    *(uint64_t*)0x7fff001fed20 = v3352;

    // 0x141c3cc85: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0x8;
    *(uint8_t*)0x7fff001fed2d = 0xa5;
    *(uint8_t*)0x7fff001fed2c = 0x3;
    *(uint8_t*)0x7fff001fed2b = 0xaa;
    *(uint8_t*)0x7fff001fed2a = 0x82;
    *(uint8_t*)0x7fff001fed29 = 0x61;
    *(uint64_t*)0x7fff001fed28 = v3373;

    // 0x141c3cc97: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t292;
    *(uint8_t*)0x7fff001fed16 = t293;
    *(uint8_t*)0x7fff001fed15 = t294;
    *(uint8_t*)0x7fff001fed14 = t295;
    *(uint8_t*)0x7fff001fed13 = t296;
    *(uint8_t*)0x7fff001fed12 = t297;
    *(uint8_t*)0x7fff001fed11 = t298;
    *(uint64_t*)0x7fff001fed10 = v3394;

    // 0x141c3ccad: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x34;
    *(uint8_t*)0x7fff001fee26 = 0x8b;
    *(uint8_t*)0x7fff001fee25 = 0x92;
    *(uint32_t*)0x7fff001fee24 = 0x348b920b;

    // 0x141c3ccb4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2924;

    // 0x141c3ccbb: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x5d;
    *(uint8_t*)0x7fff001fedd6 = 0xa9;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x15;
    *(uint8_t*)0x7fff001fedd2 = 0x6a;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v3452;

    // 0x141c3ccc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x106e3d0eb56db5d9;

    // 0x141c3cccc: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141c3ccdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x106e3d0eb56db5da;

    // 0x141c3cce6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3502;

    // 0x141c3cd18: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3562;

    // 0x141c3cd56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xa2;
    *(uint8_t*)0x7fff001fedde = 0x56;
    *(uint8_t*)0x7fff001feddd = 0xcf;
    *(uint8_t*)0x7fff001feddc = 0x86;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0xb5;
    *(uint8_t*)0x7fff001fedd9 = 0xcc;
    *(uint64_t*)0x7fff001fedd8 = v3613;

    // 0x141c3cdb3: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141c3cdca: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3cdd3: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce0b: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce12: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce23: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce2f: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce62: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0xf5;
    *(uint8_t*)0x7fff001fed45 = 0x48;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x89;
    *(uint8_t*)0x7fff001fed42 = 0x9;
    *(uint8_t*)0x7fff001fed41 = 0x9f;
    *(uint64_t*)0x7fff001fed40 = v3999;

    // 0x141c3ce8a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4057;

    // 0x141c3ceed: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xa;
    *(uint8_t*)0x7fff001fed6e = 0xac;
    *(uint8_t*)0x7fff001fed6d = 0x57;
    *(uint8_t*)0x7fff001fed6c = 0x24;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xf7;
    *(uint8_t*)0x7fff001fed69 = 0xab;
    *(uint64_t*)0x7fff001fed68 = v4168;

    // 0x141c3cfbb: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0xc1;

    // 0x141c3d003: cmp r9, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x141c3d00a: and r8d, esi
    *(bytes<0>*)<sym> = t300;

    // 0x141c3d07a: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x3a;

    // 0x141c3d08a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4653;

    // 0x141c3d0b9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t301;
    *(uint8_t*)0x7fff001fee2d = t301;

    // 0x141c3d0e8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x6a;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x60;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0xfd;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v4755;

    // 0x141c3d0f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v4768;

    // 0x141c3d102: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t309;
    *(uint8_t*)0x7fff001fed5e = t310;
    *(uint8_t*)0x7fff001fed5d = t311;
    *(uint8_t*)0x7fff001fed5c = t312;
    *(uint8_t*)0x7fff001fed5b = t313;
    *(uint8_t*)0x7fff001fed5a = t314;
    *(uint8_t*)0x7fff001fed59 = t315;
    *(uint64_t*)0x7fff001fed58 = v4783;

    // 0x141c3d110: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4796;

    // 0x141c3d11e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4809;

    // 0x141c3d12c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x1b;
    *(uint8_t*)0x7fff001fed66 = 0x7;
    *(uint8_t*)0x7fff001fed65 = 0x7;
    *(uint8_t*)0x7fff001fed64 = 0x85;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x58;
    *(uint64_t*)0x7fff001fed60 = v4822;

    // 0x141c3d148: mov qword ptr [rcx + r15], r11
    *(uint64_t*)0x7fff001fed00 = v4837;

    // 0x141c3d163: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t316;
    *(uint8_t*)0x7fff001fee2e = t316;

    // 0x141c3d1b7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t317;
    *(uint8_t*)0x7fff001fee2f = t317;

    // 0x141c3d1c9: and ecx, r10d
    *(bytes<0>*)<sym> = t318;

    // 0x141c3d1cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v4979;

    // 0x141c3d30c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xf8;
    *(uint8_t*)0x7fff001fedbe = 0x2f;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0x85;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0x48;
    *(uint8_t*)0x7fff001fedb9 = 0xda;
    *(uint64_t*)0x7fff001fedb8 = v4649;

    // 0x141c3d320: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x141c3d361: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0x43;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0xee;
    *(uint8_t*)0x7fff001fed73 = 0x5b;
    *(uint8_t*)0x7fff001fed72 = 0x88;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v5472;

    // 0x141c3d36e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t326;
    *(uint8_t*)0x7fff001fed8e = t327;
    *(uint8_t*)0x7fff001fed8d = t328;
    *(uint8_t*)0x7fff001fed8c = t329;
    *(uint8_t*)0x7fff001fed8b = t330;
    *(uint8_t*)0x7fff001fed8a = t331;
    *(uint8_t*)0x7fff001fed89 = t332;
    *(uint64_t*)0x7fff001fed88 = v5135;

    // 0x141c3d3e0: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5631;

    // 0x141c3d409: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x141c3d41e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2d9f3616f65992d;

    // 0x141c3d429: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x141c3d46d: mov dword ptr [rcx + r10], r12d
    *(uint8_t*)0x7fff001fed03 = 0x34;
    *(uint8_t*)0x7fff001fed02 = 0x8b;
    *(uint8_t*)0x7fff001fed01 = 0x92;
    *(uint32_t*)0x7fff001fed00 = 0x348b920b;

    // 0x141c3d47d: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v5802;

    // 0x141c3d495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c24fd6880abd8b0;

    // 0x141c3d49c: mov byte ptr [rbp - 0xc], r9b
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x141c3d4f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa055b0ea3fdd1d98;

    // 0x141c3d571: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t333;
    *(uint8_t*)0x7fff001fee06 = t334;
    *(uint8_t*)0x7fff001fee05 = t335;
    *(uint8_t*)0x7fff001fee04 = t336;
    *(uint8_t*)0x7fff001fee03 = t337;
    *(uint8_t*)0x7fff001fee02 = t338;
    *(uint8_t*)0x7fff001fee01 = t339;
    *(uint64_t*)0x7fff001fee00 = v6086;

    // 0x141c3d5e3: movzx r9d, cl
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x141c3d62d: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t342;
    *(uint8_t*)0x7fff001fee46 = t343;
    *(uint8_t*)0x7fff001fee45 = t344;
    *(uint8_t*)0x7fff001fee44 = t345;
    *(uint8_t*)0x7fff001fee43 = t346;
    *(uint8_t*)0x7fff001fee42 = t347;
    *(uint8_t*)0x7fff001fee41 = t348;
    *(uint64_t*)0x7fff001fee40 = v6333;

    // 0x141c3d630: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
    *(uint64_t*)0x7fff001fee48 = v6323;

    // 0x141c3d655: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6075;

    // 0x141c3d667: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6409;

    // 0x141c3d6d9: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xf;
    *(uint8_t*)0x7fff001fef36 = 0xf5;
    *(uint8_t*)0x7fff001fef35 = 0x48;
    *(uint8_t*)0x7fff001fef34 = 0x43;
    *(uint8_t*)0x7fff001fef33 = 0x89;
    *(uint8_t*)0x7fff001fef32 = 0x9;
    *(uint8_t*)0x7fff001fef31 = 0x9f;
    *(uint64_t*)0x7fff001fef30 = v6541;

    // 0x141c3d6f8: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
    *(uint64_t*)0x7fff001fef40 = v6576;

    // 0x141c3d70a: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6599;

    // 0x141c3d73a: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
    *(uint64_t*)0x7fff001fef98 = v6646;

    // 0x141c3d79c: movzx eax, al
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x141c3d7b2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6818;

    // 0x141c3d7ba: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6810;

    // 0x141c3d80f: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v6935;

    // 0x141c3d83d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x12;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0x47;
    *(uint8_t*)0x7fff001fefdc = 0x11;
    *(uint8_t*)0x7fff001fefdb = 0x89;
    *(uint8_t*)0x7fff001fefda = 0xdf;
    *(uint8_t*)0x7fff001fefd9 = 0xbc;
    *(uint64_t*)0x7fff001fefd8 = v6978;

    // 0x14048ee97: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14048ee9c;

    // 0x14048eea4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14048eea8;

    // 0xff548438909b7b3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = 0xb9;
```
