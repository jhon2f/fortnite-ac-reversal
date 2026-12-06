# Devirtualized pseudocode — chain driver_1403ca7a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca7a2` |
| seed | `0xeaeaebe3b8236b03` |
| insns_emulated | `4000` |
| expected_insns | `926` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeecdcb6494fee5d5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 7134 |
| stmts after lifting | 7990 |
| constant-only writes before fold | 7315 |
| constant-only writes after fold  | 7315 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6683 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xeecdcb6494fece4d
   rcx = 0x14032bb50
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeecdcb6494fee5d7
```

## CSE common sub-expressions

```
    t1 = (v3958 ^ v3956)
    t2 = (v3960 * v3956)
    t3 = (v3971 >> 0x3c)
    t4 = (v3980 >> 0x20)
    t5 = (v3982 >> (zext<64>(extract<7:0>(v3973)) & 0x3f))
    t6 = (v3989 ^ v3967)
    t7 = (v4019 * v3956)
    t8 = (v4032 ^ v4030)
    t9 = (v4034 * v4030)
   t10 = (v4045 >> 0x3c)
   t11 = (v4054 >> 0x20)
   t12 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t13 = (v4072 ^ v4070)
   t14 = (v4074 * v4070)
   t15 = (v4085 >> 0x3c)
   t16 = (v4094 >> 0x20)
   t17 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t18 = (v4063 ^ v4041)
   t19 = (v4110 * v4030)
   t20 = (v4103 ^ v4081)
   t21 = (v4121 * v4070)
   t22 = (v4026 ^ v4117)
   t23 = (v4139 + v4132)
   t24 = (v4128 ^ v4117)
   t25 = concat(0x0, ((v4171 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4175)
   t27 = (v4187 ^ v4185)
   t28 = (v4189 * v4185)
   t29 = (v4200 >> 0x3c)
   t30 = (v4209 >> 0x20)
   t31 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t32 = (v4218 ^ v4196)
   t33 = (v4225 * v4185)
   t34 = (v4232 ^ v4117)
   t35 = concat(0x0, ((v4258 == 1) ? 0x1 : 0x0))
   t36 = (v3954 ^ v4275)
   t37 = (v4277 * v4275)
   t38 = (v4288 >> 0x3c)
   t39 = (v4297 >> 0x20)
   t40 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t41 = (v4306 ^ v4284)
   t42 = (v4313 * v4275)
   t43 = (v4320 ^ v4117)
   t44 = zext<?>(v4331)
   t45 = concat(extract<63:8>(v4332), (((v4258 == 1) ? 0x1 : 0x0) & ((v4171 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, ((v4349 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4363)
   t48 = zext<?>(v4366)
   t49 = (v4367 * v4141)
   t50 = (v4514 - v4424)
   t51 = (v4516 + 0x87111)
   t52 = (v4532 + v4424)
   t53 = (v4809 - v4801)
   t54 = (v4819 + v4811)
   t55 = (v5075 - v4869)
   t56 = (v5270 - v4869)
   t57 = (v5277 - v5098)
   t58 = (v5310 ^ v5308)
   t59 = (v5312 * v5308)
   t60 = (v5323 >> 0x3c)
   t61 = (v5332 >> 0x20)
   t62 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
   t63 = (v5348 + v5285)
   t64 = (v5341 ^ v5319)
   t65 = (v5358 * v5308)
   t66 = (v5371 ^ v5369)
   t67 = (v5373 * v5369)
   t68 = (v5384 >> 0x3c)
   t69 = (v5393 >> 0x20)
   t70 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
   t71 = (v5402 ^ v5380)
   t72 = (v5409 * v5369)
   t73 = (v5448 + v4869)
   t74 = (v5458 - v5450)
   t75 = (v5416 ^ v5365)
   t76 = concat(0x0, ((v5518 == 1) ? 0x1 : 0x0))
   t77 = (v5524 ^ v5522)
   t78 = (v5526 * v5522)
   t79 = (v5537 >> 0x3c)
   t80 = (v5546 >> 0x20)
   t81 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
   t82 = (v5555 ^ v5533)
   t83 = (v5562 * v5522)
   t84 = zext<?>(v5573)
   t85 = (v5569 ^ v5365)
   t86 = concat(0x0, ((v5612 == 1) ? 0x1 : 0x0))
   t87 = (v5618 ^ v5616)
   t88 = (v5620 * v5616)
   t89 = (v5631 >> 0x3c)
   t90 = (v5640 >> 0x20)
   t91 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t92 = (v5649 ^ v5627)
   t93 = (v5712 * v5616)
   t94 = (v5719 ^ v5365)
   t95 = concat(0x0, ((v5745 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5828)
   t97 = zext<?>(v5831)
   t98 = concat(0x0, (((v5745 == 1) ? 0x1 : 0x0) & ((v5612 == 1) ? 0x1 : 0x0)))
   t99 = (v5885 + v4132)
  t100 = concat(extract<63:8>(v5912), (extract<7:0>(v5912) - 0x14))
  t101 = concat(extract<63:16>(v5912), 0x0)
  t102 = zext<?>(v5938)
  t103 = concat(extract<63:8>(v5939), (extract<7:0>(v5904) - 0x43))
  t104 = concat(0x0, (((v4258 == 1) ? 0x1 : 0x0) & v4359))
  t105 = concat(0x0, ((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182))
  t106 = concat(0x0, (zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43))))
  t107 = (v5306 ^ v6005)
  t108 = (v6007 * v6005)
  t109 = (v6018 >> 0x3c)
  t110 = (v6027 >> 0x20)
  t111 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
  t112 = (v6036 ^ v6014)
  t113 = (v6043 * v6005)
  t114 = (v6050 ^ v5365)
  t115 = (v6063 + v6054)
  t116 = (v6054 - v4869)
  t117 = (v6090 - v5098)
  t118 = (v6124 + v6116)
  t119 = (v5450 + v5877)
  t120 = (v6150 + v6142)
  t121 = (v6198 - v6205)
  t122 = (v6215 + v6207)
  t123 = (v6374 - v6205)
  t124 = (v6392 + v6365)
  t125 = (v6400 - v6408)
  t126 = (v6420 + v6412)
  t127 = (v6430 + v6408)
  t128 = (v6442 + v6434)
  t129 = -(v6434)
  t130 = zext<?>(v6702)
  t131 = zext<?>(v6705)
  t132 = concat(extract<63:8>(v6703), (((v4349 == 1) ? 0x1 : 0x0) & ((v4171 == 1) ? 0x1 : 0x0)))
  t133 = zext<?>(v6723)
  t134 = zext<?>(v6726)
  t135 = zext<?>(v6766)
  t136 = (v5904 >> 0x20)
  t137 = zext<?>(v6776)
  t138 = zext<?>(v6785)
  t139 = zext<?>(v6790)
  t140 = zext<?>(v6886)
  t141 = zext<?>(v6903)
  t142 = zext<?>(v6906)
  t143 = (v6901 >> 0x20)
  t144 = zext<?>(v6954)
  t145 = zext<?>(v6995)
  t146 = zext<?>(v7003)
  t147 = concat(0x0, (extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43)))) + 0x43))
  t148 = concat(0x0, (0x51 - (extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43)))) + 0x43)))
  t149 = zext<?>(v7175)
  t150 = concat(extract<63:16>(v7176), 0x0)
  t151 = zext<?>(v7182)
  t152 = concat(0x239cc9, (0xc8 - (extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43)))) + 0x43)))
  t153 = zext<?>(v7214)
  t154 = zext<?>(v7219)
  t155 = zext<?>(v7236)
  t156 = zext<?>(v7244)
  t157 = zext<?>(v7253)
  t158 = zext<?>(v7273)
  t159 = zext<?>(v7282)
  t160 = concat(0x239c00, (extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43)))) + 0x43))
  t161 = zext<?>(v7330)
  t162 = (v7424 + v6177)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = (v4149 - v4156)
  t248 = extract<31:0>(v4173)
  t249 = (v4236 - v4243)
  t250 = extract<31:0>(v4262)
  t251 = (v4324 - v4341)
  t252 = extract<31:0>(v4353)
  t253 = (((v4258 == 1) ? 0x1 : 0x0) & ((v4171 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v4362)
  t255 = (v4363 & extract<31:0>(v4353))
  t256 = extract<63:56>(v5098)
  t257 = extract<55:48>(v5098)
  t258 = extract<47:40>(v5098)
  t259 = extract<39:32>(v5098)
  t260 = extract<31:24>(v5098)
  t261 = extract<23:16>(v5098)
  t262 = extract<15:8>(v5098)
  t263 = (v5496 - v5503)
  t264 = extract<31:0>(v5520)
  t265 = (v5590 - v5597)
  t266 = extract<63:56>(v5669)
  t267 = extract<55:48>(v5669)
  t268 = extract<47:40>(v5669)
  t269 = extract<39:32>(v5669)
  t270 = extract<31:24>(v5669)
  t271 = extract<23:16>(v5669)
  t272 = extract<15:8>(v5669)
  t273 = extract<63:56>(v5682)
  t274 = extract<55:48>(v5682)
  t275 = extract<47:40>(v5682)
  t276 = extract<39:32>(v5682)
  t277 = extract<31:24>(v5682)
  t278 = extract<23:16>(v5682)
  t279 = extract<15:8>(v5682)
  t280 = (v5723 - v5730)
  t281 = extract<31:0>(v5614)
  t282 = (v5828 & extract<31:0>(v5747))
  t283 = extract<31:0>(v5904)
  t284 = (((v4258 == 1) ? 0x1 : 0x0) & v4359)
  t285 = extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43))))
  t286 = extract<63:56>(v6071)
  t287 = extract<55:48>(v6071)
  t288 = extract<47:40>(v6071)
  t289 = extract<39:32>(v6071)
  t290 = extract<31:24>(v6071)
  t291 = extract<23:16>(v6071)
  t292 = extract<15:8>(v6071)
  t293 = extract<63:56>(v6177)
  t294 = extract<55:48>(v6177)
  t295 = extract<47:40>(v6177)
  t296 = extract<39:32>(v6177)
  t297 = extract<31:24>(v6177)
  t298 = extract<23:16>(v6177)
  t299 = extract<15:8>(v6177)
  t300 = extract<63:56>(v6475)
  t301 = extract<55:48>(v6475)
  t302 = extract<47:40>(v6475)
  t303 = extract<39:32>(v6475)
  t304 = extract<31:24>(v6475)
  t305 = extract<23:16>(v6475)
  t306 = extract<15:8>(v6475)
  t307 = extract<31:0>(v6708)
  t308 = zext<?>(v6722)
  t309 = (v6705 & v6723)
  t310 = (extract<7:0>((zext<16>(((((v4258 == 1) ? 0x1 : 0x0) & v4359) & v4182)) * zext<16>((extract<7:0>(v5904) - 0x43)))) + 0x43)
  t311 = (extract<31:0>(v6769) - 0x1)
  t312 = (v6726 * v6776)
  t313 = (v6785 + 0x1)
  t314 = extract<31:24>(v6790)
  t315 = extract<23:16>(v6790)
  t316 = extract<15:8>(v6790)
  t317 = (0x403d1132 - v6790)
  t318 = extract<31:0>(v6901)
  t319 = (v6903 - v6790)
  t320 = (extract<31:0>(v6947) - 0x1)
  t321 = (extract<31:0>(v6993) >> 0x8)
  t322 = (v6995 - 0xf9805)
  t323 = extract<31:0>(v7167)
  t324 = extract<31:0>(v7178)
  t325 = zext<?>(v6719)
  t326 = (extract<31:0>(v7217) & v7214)
  t327 = (v6766 >> 0x8)
  t328 = (v7236 - 0x403abe)
  t329 = (v7219 * v7244)
  t330 = (0x403abe + v7253)
  t331 = (0xffe3620b - v7253)
  t332 = extract<15:8>(v7273)
  t333 = extract<7:0>(v7273)
  t334 = extract<15:0>(v7273)
  t335 = (v7273 >> 0x10)
  t336 = extract<7:0>(v7330)
  t337 = extract<7:0>(v6790)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400db8d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c33a62: mov rbp, rsp
    rbp = v2770;

    // 0x140c33a6c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140c33a74: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140c33a8f: mov r8, rsi
    r8 = v2813;

    // 0x140c33a96: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140c33aab: mov rsi, rdx
    rsi = v2794;

    // 0x140c33ac8: imul rdx, r8
    rdx = v2861;

    // 0x140c33ae0: mov r9, r8
    r9 = v2890;

    // 0x140c33b07: imul r8, r9
    r8 = v2932;

    // 0x140c33b57: mov rdx, rdi
    rdx = v2828;

    // 0x140c33b5e: mov r14, rdi
    r14 = v2828;

    // 0x140c33b72: mov r13, r15
    r13 = v3095;

    // 0x140c33b88: add r13, rax
    r13 = v3119;

    // 0x140c33b92: mov r10, rsi
    r10 = v3142;

    // 0x140c33b99: add r10, r13
    r10 = v3134;

    // 0x140c33bd7: mov rdi, r10
    rdi = v3155;

    // 0x140c33c2c: mov rax, qword ptr [rbp - 0x38]
    rax = v2828;

    // 0x140c33c4f: mov rsi, r9
    rsi = v3172;

    // 0x140c33d4e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x140c33d52: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x140c33d6b: btr r10, 0x3f
    r10 = v3706;

    // 0x140c33d7a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3039;

    // 0x140c33d9e: mov r8, rax
    r8 = v3944;

    // 0x140c33da1: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x140c33daf: mov rsi, rdi
    rsi = v3954;

    // 0x140c33db2: xor rsi, rax
    rsi = t1;

    // 0x140c33db5: imul rsi, rax
    rsi = t2;

    // 0x140c33db9: mov rcx, rsi
    rcx = v3967;

    // 0x140c33dbc: shr rcx, 0x3c
    rcx = t3;

    // 0x140c33dc0: mov r12, rsi
    r12 = v3967;

    // 0x140c33dc3: shr r12, 0x20
    r12 = t4;

    // 0x140c33dc7: shr r12, cl
    r12 = t5;

    // 0x140c33dca: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3934;

    // 0x140c33dd6: xor r12, rsi
    r12 = t6;

    // 0x140c33dd9: imul r12, rax
    r12 = t7;

    // 0x140c33de7: mov rdx, rdi
    rdx = v3954;

    // 0x140c33dea: xor rdx, rax
    rdx = t8;

    // 0x140c33ded: imul rdx, rax
    rdx = t9;

    // 0x140c33df1: mov rcx, rdx
    rcx = v4041;

    // 0x140c33df4: shr rcx, 0x3c
    rcx = t10;

    // 0x140c33df8: mov r9, rdx
    r9 = v4041;

    // 0x140c33dfb: shr r9, 0x20
    r9 = t11;

    // 0x140c33dff: shr r9, cl
    r9 = t12;

    // 0x140c33e0c: mov r10, rdi
    r10 = v3954;

    // 0x140c33e0f: xor r10, rsi
    r10 = t13;

    // 0x140c33e12: imul r10, rsi
    r10 = t14;

    // 0x140c33e16: mov rcx, r10
    rcx = v4081;

    // 0x140c33e19: shr rcx, 0x3c
    rcx = t15;

    // 0x140c33e1d: mov r11, r10
    r11 = v4081;

    // 0x140c33e20: shr r11, 0x20
    r11 = t16;

    // 0x140c33e24: shr r11, cl
    r11 = t17;

    // 0x140c33e27: xor r9, rdx
    r9 = t18;

    // 0x140c33e2a: imul r9, rax
    r9 = t19;

    // 0x140c33e2e: xor r11, r10
    r11 = t20;

    // 0x140c33e31: imul r11, rsi
    r11 = t21;

    // 0x140c33e35: xor r12, r9
    r12 = t22;

    // 0x140c33e42: add r10, r12
    r10 = t23;

    // 0x140c33e45: xor r11, r9
    r11 = t24;

    // 0x140c33e57: sete cl
    rcx = t25;

    // 0x140c33e5a: mov r11d, ecx
    r11 = t26;

    // 0x140c33e6a: mov rdx, rdi
    rdx = v3954;

    // 0x140c33e6d: xor rdx, rax
    rdx = t27;

    // 0x140c33e70: imul rdx, rax
    rdx = t28;

    // 0x140c33e74: mov rcx, rdx
    rcx = v4196;

    // 0x140c33e77: shr rcx, 0x3c
    rcx = t29;

    // 0x140c33e7b: mov rsi, rdx
    rsi = v4196;

    // 0x140c33e7e: shr rsi, 0x20
    rsi = t30;

    // 0x140c33e82: shr rsi, cl
    rsi = t31;

    // 0x140c33e85: xor rsi, rdx
    rsi = t32;

    // 0x140c33e88: imul rsi, rax
    rsi = t33;

    // 0x140c33e8c: xor rsi, r9
    rsi = t34;

    // 0x140c33e9e: sete cl
    rcx = t35;

    // 0x140c33ea1: mov rsi, rcx
    rsi = v4260;

    // 0x140c33eb5: xor rdi, rax
    rdi = t36;

    // 0x140c33eb8: imul rdi, rax
    rdi = t37;

    // 0x140c33ebc: mov rcx, rdi
    rcx = v4284;

    // 0x140c33ebf: shr rcx, 0x3c
    rcx = t38;

    // 0x140c33ec3: mov rdx, rdi
    rdx = v4284;

    // 0x140c33ec6: shr rdx, 0x20
    rdx = t39;

    // 0x140c33eca: shr rdx, cl
    rdx = t40;

    // 0x140c33ecd: xor rdx, rdi
    rdx = t41;

    // 0x140c33ed0: imul rdx, rax
    rdx = t42;

    // 0x140c33ed4: xor rdx, r9
    rdx = t43;

    // 0x140c33ed7: mov eax, esi
    rax = t44;

    // 0x140c33ed9: and al, r11b
    rax = t45;

    // 0x140c33eee: sete cl
    rcx = t46;

    // 0x140c33ef4: movzx edi, al
    rdi = t47;

    // 0x140c33ef7: and edi, ecx
    rdi = t48;

    // 0x140c33f07: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2828;

    // 0x140c33f19: mov rsi, r9
    rsi = v4380;

    // 0x140c33f1c: xor rsi, rdx
    rsi = v4384;

    // 0x140c33f23: mov rcx, rsi
    rcx = v4395;

    // 0x140c33f2a: mov rax, rsi
    rax = v4395;

    // 0x140c33f34: imul rdi, r10
    rdi = t49;

    // 0x140c33f49: mov rsi, r9
    rsi = v4380;

    // 0x140c33f4c: xor rsi, rdx
    rsi = v4439;

    // 0x140c33f53: mov rcx, rsi
    rcx = v4450;

    // 0x140c33f5a: mov r11, rsi
    r11 = v4450;

    // 0x140c33f6b: mov r13, qword ptr [rbp - 0x70]
    r13 = v2839;

    // 0x140c33f72: mov r8, qword ptr [rbp - 0x68]
    r8 = v2813;

    // 0x140c33f87: sub r10, rdi
    r10 = t50;

    // 0x140c33f8a: add r10, 0x87111
    r10 = t51;

    // 0x140c33f91: imul r10, rcx
    r10 = v4524;

    // 0x140c33fb2: mov rsi, r9
    rsi = v4380;

    // 0x140c33fb5: xor rsi, rdx
    rsi = v4555;

    // 0x140c33fbc: mov rcx, rsi
    rcx = v4566;

    // 0x140c33fc3: mov r14, rsi
    r14 = v4566;

    // 0x140c33ffc: mov rdx, r9
    rdx = v4380;

    // 0x140c33fff: xor rdx, rax
    rdx = v4648;

    // 0x140c34006: mov rcx, rdx
    rcx = v4659;

    // 0x140c3400d: mov rsi, rdx
    rsi = v4659;

    // 0x140c34042: xor r9, rax
    r9 = v4734;

    // 0x140c34049: mov rcx, r9
    rcx = v4743;

    // 0x140c34050: mov rsi, r9
    rsi = v4743;

    // 0x140c3406b: add r10, rdi
    r10 = t52;

    // 0x140c3406e: mov rax, rsi
    rax = v4783;

    // 0x140c34071: sub rax, r10
    rax = t53;

    // 0x140c3407e: add r15, rax
    r15 = t54;

    // 0x140c3409a: add r15, r10
    r15 = v4801;

    // 0x140c340a7: mov rdx, rbx
    rdx = v4378;

    // 0x140c340aa: xor rdx, rax
    rdx = v4877;

    // 0x140c340b1: mov rcx, rdx
    rcx = v4888;

    // 0x140c340b8: mov rsi, rdx
    rsi = v4888;

    // 0x140c340cf: mov r9, rbx
    r9 = v4378;

    // 0x140c340d2: xor r9, rdi
    r9 = v4924;

    // 0x140c340d9: mov rcx, r9
    rcx = v4935;

    // 0x140c340e0: mov rdx, r9
    rdx = v4935;

    // 0x140c340e7: shr rdx, cl
    rdx = v4950;

    // 0x140c34102: mov rdi, rbx
    rdi = v4378;

    // 0x140c34105: xor rdi, rax
    rdi = v4986;

    // 0x140c3410c: mov rcx, rdi
    rcx = v4997;

    // 0x140c34113: mov r9, rdi
    r9 = v4997;

    // 0x140c34141: mov r10, r13
    r10 = v4490;

    // 0x140c34147: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2890;

    // 0x140c34158: sub r8, r15
    r8 = t55;

    // 0x140c34165: imul r8, rdx
    r8 = v5077;

    // 0x140c3417c: mov rdi, rbx
    rdi = v4378;

    // 0x140c3417f: mov r11, rbx
    r11 = v4378;

    // 0x140c34182: xor rdi, rax
    rdi = v5118;

    // 0x140c34189: mov rcx, rdi
    rcx = v5131;

    // 0x140c34190: mov r9, rdi
    r9 = v5131;

    // 0x140c341b6: mov rbx, rcx
    rbx = v5195;

    // 0x140c341c3: mov r9, r11
    r9 = v5122;

    // 0x140c341c6: xor r9, rdi
    r9 = v5199;

    // 0x140c341cd: mov rcx, r9
    rcx = v5210;

    // 0x140c341d4: mov rax, r9
    rax = v5210;

    // 0x140c341db: shr rax, cl
    rax = v5225;

    // 0x140c341f4: sub rax, r15
    rax = t56;

    // 0x140c341f7: sub rax, r8
    rax = t57;

    // 0x140c34201: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x140c34205: mov rdi, qword ptr [r13 + 0x50]
    rdi = v2054;

    // 0x140c34213: mov r9, rdi
    r9 = v5306;

    // 0x140c34216: xor r9, rsi
    r9 = t58;

    // 0x140c34219: imul r9, rsi
    r9 = t59;

    // 0x140c3421d: mov rcx, r9
    rcx = v5319;

    // 0x140c34220: shr rcx, 0x3c
    rcx = t60;

    // 0x140c34224: mov rdx, r9
    rdx = v5319;

    // 0x140c34227: shr rdx, 0x20
    rdx = t61;

    // 0x140c3422b: shr rdx, cl
    rdx = t62;

    // 0x140c34238: add r11, rax
    r11 = t63;

    // 0x140c3423b: xor rdx, r9
    rdx = t64;

    // 0x140c3423e: imul rdx, rsi
    rdx = t65;

    // 0x140c3424c: mov rsi, rdi
    rsi = v5306;

    // 0x140c3424f: xor rsi, rax
    rsi = t66;

    // 0x140c34252: imul rsi, rax
    rsi = t67;

    // 0x140c34256: mov rcx, rsi
    rcx = v5380;

    // 0x140c34259: shr rcx, 0x3c
    rcx = t68;

    // 0x140c3425d: mov r9, rsi
    r9 = v5380;

    // 0x140c34260: shr r9, 0x20
    r9 = t69;

    // 0x140c34264: shr r9, cl
    r9 = t70;

    // 0x140c34267: xor r9, rsi
    r9 = t71;

    // 0x140c3426a: imul r9, rax
    r9 = t72;

    // 0x140c3426e: mov rcx, r11
    rcx = v5350;

    // 0x140c3427f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3001;

    // 0x140c34286: lea r14, [r8 + rcx]
    r14 = v5098;

    // 0x140c3428a: add r14, r15
    r14 = t73;

    // 0x140c34297: sub rcx, r14
    rcx = t74;

    // 0x140c342af: xor r9, rdx
    r9 = t75;

    // 0x140c342c1: sete sil
    rsi = t76;

    // 0x140c342cf: mov r9, rdi
    r9 = v5306;

    // 0x140c342d2: xor r9, rax
    r9 = t77;

    // 0x140c342d5: imul r9, rax
    r9 = t78;

    // 0x140c342d9: mov rcx, r9
    rcx = v5533;

    // 0x140c342dc: shr rcx, 0x3c
    rcx = t79;

    // 0x140c342e0: mov r10, r9
    r10 = v5533;

    // 0x140c342e3: shr r10, 0x20
    r10 = t80;

    // 0x140c342e7: shr r10, cl
    r10 = t81;

    // 0x140c342ea: xor r10, r9
    r10 = t82;

    // 0x140c342ed: imul r10, rax
    r10 = t83;

    // 0x140c342f1: mov eax, esi
    rax = t84;

    // 0x140c342f9: xor r10, rdx
    r10 = t85;

    // 0x140c3430c: sete r9b
    r9 = t86;

    // 0x140c3431a: mov r10, rdi
    r10 = v5306;

    // 0x140c3431d: xor r10, rax
    r10 = t87;

    // 0x140c34320: imul r10, rax
    r10 = t88;

    // 0x140c34324: mov rcx, r10
    rcx = v5627;

    // 0x140c34327: shr rcx, 0x3c
    rcx = t89;

    // 0x140c3432b: mov r11, r10
    r11 = v5627;

    // 0x140c3432e: shr r11, 0x20
    r11 = t90;

    // 0x140c34332: shr r11, cl
    r11 = t91;

    // 0x140c34335: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x140c34340: mov rbx, qword ptr [r13 + 8]
    rbx = v2048;

    // 0x140c3434b: mov rbx, qword ptr [r13 + 0x88]
    rbx = v2058;

    // 0x140c34356: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2954;

    // 0x140c3435a: mov r13, qword ptr [rbp - 0x58]
    r13 = v3022;

    // 0x140c3435e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4000;

    // 0x140c34367: xor r11, r10
    r11 = t92;

    // 0x140c3436a: imul r11, rax
    r11 = t93;

    // 0x140c3436e: xor r11, rdx
    r11 = t94;

    // 0x140c34380: sete cl
    rcx = t95;

    // 0x140c3438d: mov r10, qword ptr [rbp - 0x70]
    r10 = v2839;

    // 0x140c343c2: mov eax, r9d
    rax = t96;

    // 0x140c343c5: and eax, ecx
    rax = t97;

    // 0x140c343c7: mov r11, rax
    r11 = v5832;

    // 0x140c343ca: and cl, r9b
    rcx = t98;

    // 0x140c343d4: mov rax, qword ptr [rbp - 0xa8]
    rax = v5468;

    // 0x140c343e3: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5656;

    // 0x140c343ea: mov rax, qword ptr [rbp - 0x18]
    rax = v3855;

    // 0x140c34406: add rbx, r12
    rbx = t99;

    // 0x140c34409: mov rax, qword ptr [rbp - 0x30]
    rax = v5682;

    // 0x140c3440d: sub al, r8b
    rax = t100;

    // 0x140c34410: sub al, r13b
    rax = t100;

    // 0x140c34413: mul cl
    rax = t101;

    // 0x140c34418: mov ecx, ebx
    rcx = t102;

    // 0x140c3442e: sub cl, al
    rcx = t103;

    // 0x140c34430: mov rax, qword ptr [rbp - 0xb8]
    rax = v4260;

    // 0x140c34437: and al, byte ptr [rbp - 0x28]
    rax = t104;

    // 0x140c3443d: and al, byte ptr [rbp - 0x20]
    rax = t105;

    // 0x140c34440: mul cl
    rax = t106;

    // 0x140c34453: xor rdi, rsi
    rdi = t107;

    // 0x140c34456: imul rdi, rsi
    rdi = t108;

    // 0x140c3445a: mov rcx, rdi
    rcx = v6014;

    // 0x140c3445d: shr rcx, 0x3c
    rcx = t109;

    // 0x140c34461: mov rax, rdi
    rax = v6014;

    // 0x140c34464: shr rax, 0x20
    rax = t110;

    // 0x140c34468: shr rax, cl
    rax = t111;

    // 0x140c3446b: xor rax, rdi
    rax = t112;

    // 0x140c3446e: imul rax, rsi
    rax = t113;

    // 0x140c34472: xor rax, rdx
    rax = t114;

    // 0x140c34482: add rcx, rax
    rcx = t115;

    // 0x140c34489: sub rax, r15
    rax = t116;

    // 0x140c3448c: sub rax, qword ptr [rbp - 0x90]
    rax = t117;

    // 0x140c34493: sub rax, qword ptr [rbp - 0x98]
    rax = v6098;

    // 0x140c3449a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5481;

    // 0x140c344a1: sub rax, rsi
    rax = v6106;

    // 0x140c344ae: add rcx, rax
    rcx = t118;

    // 0x140c344b1: add r14, r9
    r14 = t119;

    // 0x140c344b4: add r14, rsi
    r14 = v6134;

    // 0x140c344c1: add r13, r14
    r13 = t120;

    // 0x140c344c8: mov r15, r11
    r15 = v5998;

    // 0x140c344d2: add r13, rcx
    r13 = v6152;

    // 0x140c344e9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5669;

    // 0x140c344f0: sub rax, r11
    rax = t121;

    // 0x140c344fd: add rdx, rax
    rdx = t122;

    // 0x140c34500: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4847;

    // 0x140c34507: mov rax, rsi
    rax = v6225;

    // 0x140c3450a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4496;

    // 0x140c3450e: or rax, rcx
    rax = v6229;

    // 0x140c3451b: imul r12, rcx
    r12 = v6238;

    // 0x140c34529: imul rcx, rdi
    rcx = v6244;

    // 0x140c34545: sub rcx, rdi
    rcx = v6246;

    // 0x140c34555: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5085;

    // 0x140c3455c: imul rdi, rsi
    rdi = v6285;

    // 0x140c3457b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5241;

    // 0x140c3458a: or rdi, rsi
    rdi = v6293;

    // 0x140c345a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v3855;

    // 0x140c345ae: sub r9, r11
    r9 = t123;

    // 0x140c345b1: add r9, rsi
    r9 = t124;

    // 0x140c345b4: imul rdx, rax
    rdx = v6217;

    // 0x140c345b8: sub r9, rdx
    r9 = t125;

    // 0x140c345c5: add rsi, r9
    rsi = t126;

    // 0x140c345c8: imul rsi, rdi
    rsi = v6422;

    // 0x140c345cc: add rsi, rdx
    rsi = t127;

    // 0x140c345cf: mov r9, r11
    r9 = v6205;

    // 0x140c345d2: add r9, rsi
    r9 = t128;

    // 0x140c345d5: mov rdx, r15
    rdx = v6164;

    // 0x140c345d8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5468;

    // 0x140c345df: or rdx, r8
    rdx = v6454;

    // 0x140c345e2: neg rsi
    rsi = t129;

    // 0x140c345e9: add rsi, r9
    rsi = v6444;

    // 0x140c345ec: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x140c345f7: mov r9, qword ptr [rbp - 0x38]
    r9 = v2828;

    // 0x140c3461b: add r15, r9
    r15 = v6507;

    // 0x140c3461e: sub rsi, r9
    rsi = v6521;

    // 0x140c34621: mov r11, qword ptr [rbp - 0x100]
    r11 = v3896;

    // 0x140c34628: add r11, rsi
    r11 = v6541;

    // 0x140c3462b: imul r11, rdi
    r11 = v6543;

    // 0x140c34639: mov r9, r10
    r9 = v5751;

    // 0x140c3463f: add rax, rsi
    rax = v6559;

    // 0x140c34642: add r15, r11
    r15 = v6551;

    // 0x140c34659: add rsi, r15
    rsi = v6574;

    // 0x140c34663: mov r11, qword ptr [rbp - 0x58]
    r11 = v5762;

    // 0x140c34667: mov rax, qword ptr [rbp - 0xc8]
    rax = v5815;

    // 0x140c346a4: mov edx, dword ptr [rbp - 0x28]
    rdx = t130;

    // 0x140c346a7: mov r13d, dword ptr [rbp - 0x20]
    r13 = t131;

    // 0x140c346ab: and dl, r13b
    rdx = t132;

    // 0x140c346b1: movzx edx, byte ptr [rbp - 2]
    rdx = t133;

    // 0x140c346b5: and r13d, edx
    r13 = t134;

    // 0x140c346b8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5943;

    // 0x140c346ce: mov r15d, ebx
    r15 = t135;

    // 0x140c346d1: shr rbx, 0x20
    rbx = t136;

    // 0x140c346d5: sub ebx, r10d
    rbx = t137;

    // 0x140c346d8: imul r13d, ebx
    r13 = t138;

    // 0x140c346dc: add r13d, r10d
    r13 = t139;

    // 0x140c346e9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5881;

    // 0x140c346fb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6310;

    // 0x140c346ff: sub rdx, qword ptr [rbp - 0x50]
    rdx = v6813;

    // 0x140c34718: sub rdx, rax
    rdx = v6815;

    // 0x140c34728: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3001;

    // 0x140c34732: mov rax, rbx
    rax = v6805;

    // 0x140c34739: sub r10d, r13d
    r10 = t140;

    // 0x140c34740: mov r9, rdx
    r9 = v6868;

    // 0x140c34743: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6071;

    // 0x140c34747: mov edx, esi
    rdx = t141;

    // 0x140c34749: sub edx, r13d
    rdx = t142;

    // 0x140c3474c: sub edx, r10d
    rdx = t142;

    // 0x140c3474f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5998;

    // 0x140c34761: shr rsi, 0x20
    rsi = t143;

    // 0x140c34765: sub esi, eax
    rsi = t144;

    // 0x140c3476a: mov r13, rsi
    r13 = v6963;

    // 0x140c3477b: mov r9, qword ptr [rbp - 0x30]
    r9 = v5682;

    // 0x140c3477f: shr r9d, 8
    r9 = t145;

    // 0x140c34783: sub r9d, r11d
    r9 = t146;

    // 0x140c34786: sub r9d, edi
    r9 = t146;

    // 0x140c34793: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x140c347b6: mov r9, qword ptr [rbp - 0x58]
    r9 = v5762;

    // 0x140c347be: mov rsi, rcx
    rsi = v6655;

    // 0x140c347fd: mov bl, byte ptr [rbp - 1]
    rbx = t147;

    // 0x140c34800: sub cl, bl
    rcx = t148;

    // 0x140c34802: mov eax, ecx
    rax = t149;

    // 0x140c34804: mul byte ptr [rbp - 4]
    rax = t150;

    // 0x140c34807: mov esi, eax
    rsi = t151;

    // 0x140c34809: mov rax, r14
    rax = v7105;

    // 0x140c34810: sub al, bl
    rax = t152;

    // 0x140c34812: sub al, sil
    rax = t152;

    // 0x140c34818: movzx edi, byte ptr [rbp - 0x28]
    rdi = t153;

    // 0x140c3481c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4260;

    // 0x140c34823: and r9d, edi
    r9 = t154;

    // 0x140c34826: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6746;

    // 0x140c3482d: shr r15d, 8
    r15 = t155;

    // 0x140c34831: sub r15d, edi
    r15 = t156;

    // 0x140c34834: imul r9d, r15d
    r9 = t157;

    // 0x140c3483f: add edi, r9d
    rdi = t158;

    // 0x140c34842: sub r14d, r9d
    r14 = t159;

    // 0x140c34849: add r14d, edi
    r14 = t158;

    // 0x140c3484c: add bl, sil
    rbx = t147;

    // 0x140c3484f: add al, bl
    rax = t160;

    // 0x140c34860: mov eax, r14d
    rax = t158;

    // 0x140c34863: shr eax, 0x10
    rax = t161;

    // 0x140c3486d: mov eax, dword ptr [rbp - 0x20]
    rax = t139;

    // 0x140c34870: add eax, r10d
    rax = t139;

    // 0x140c34873: add edx, eax
    rdx = t139;

    // 0x140c34887: add r12, qword ptr [rbp - 0x98]
    r12 = v6384;

    // 0x140c34895: add r12, qword ptr [rbp - 0x50]
    r12 = v7390;

    // 0x140c34899: add r12, qword ptr [rbp - 0x38]
    r12 = v7398;

    // 0x140c3489d: add r12, qword ptr [rbp - 0x10]
    r12 = v7406;

    // 0x140c348ae: add rax, qword ptr [rbp - 0x88]
    rax = t162;

    // 0x140c348b5: mov r12, r11
    r12 = v7040;

    // 0x140c348bf: pop rbp
    rbp = v2057;

    // 0x140463230: mov rsp, r12
    rsp = v7440;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6475;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v6604;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140463240: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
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
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x1403ca7b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400db8e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400db8f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c33a61: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c33a88: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6157642a1f17be2c;

    // 0x140c33a92: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2813;

    // 0x140c33ad9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x91c6dfd09f301cc;

    // 0x140c33ae3: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2890;

    // 0x140c33b18: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2954;

    // 0x140c33b28: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x96;
    *(uint8_t*)0x7fff001fedc6 = 0x51;
    *(uint8_t*)0x7fff001fedc5 = 0x1a;
    *(uint8_t*)0x7fff001fedc4 = 0xf1;
    *(uint8_t*)0x7fff001fedc3 = 0xf4;
    *(uint8_t*)0x7fff001fedc2 = 0x80;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v2839;

    // 0x140c33b2c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfdddc7597a190102;

    // 0x140c33b32: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3001;

    // 0x140c33b3d: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3022;

    // 0x140c33b4e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0xde;
    *(uint8_t*)0x7fff001fee0d = 0xb4;
    *(uint8_t*)0x7fff001fee0c = 0xd3;
    *(uint64_t*)0x7fff001fee08 = v3039;

    // 0x140c33b5a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2828;

    // 0x140c33b79: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140c33b84: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3119;

    // 0x140c33bec: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33bf4: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33bfa: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140c33c00: mov dword ptr [rbp - 0x18], r12d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140c33c59: cmp qword ptr [rbp - 0x20], r13
    *(bytes<0>*)<sym> = v3119;

    // 0x140c33c61: cmp r9, r13
    *(bytes<0>*)<sym> = v3172;

    // 0x140c33c77: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33c80: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33cac: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33cbe: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33d18: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33d29: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33d3f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33d4b: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c33d59: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3855;

    // 0x140c33d73: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xee;
    *(uint8_t*)0x7fff001fed36 = 0xcd;
    *(uint8_t*)0x7fff001fed35 = 0xcb;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0x94;
    *(uint8_t*)0x7fff001fed32 = 0xfe;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v3896;

    // 0x140c33dd2: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4000;

    // 0x140c33e54: cmp r11, rax
    *(bytes<0>*)<sym> = t247;

    // 0x140c33e5a: mov r11d, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x140c33e5d: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = t248;

    // 0x140c33e9b: cmp rsi, rax
    *(bytes<0>*)<sym> = t249;

    // 0x140c33ea4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4260;

    // 0x140c33ed7: mov eax, esi
    *(bytes<0>*)<sym> = t250;

    // 0x140c33ee6: cmp rdx, rcx
    *(bytes<0>*)<sym> = t251;

    // 0x140c33ef1: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = t252;

    // 0x140c33ef4: movzx edi, al
    *(bytes<0>*)<sym> = t253;
    *(bytes<0>*)<sym> = t254;

    // 0x140c33ef7: and edi, ecx
    *(bytes<0>*)<sym> = t255;

    // 0x140c33f79: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4496;

    // 0x140c33fa2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x70e43adc4b646231;

    // 0x140c33fe6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x705659968a00e17b;

    // 0x140c33fef: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140c3402d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x33ad3a148d8fd57d;

    // 0x140c34035: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140c34064: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x2;
    *(uint8_t*)0x7fff001fed3e = 0x27;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0x20;
    *(uint8_t*)0x7fff001fed3b = 0x77;
    *(uint8_t*)0x7fff001fed3a = 0x81;
    *(uint8_t*)0x7fff001fed39 = 0x71;
    *(uint64_t*)0x7fff001fed38 = v4783;

    // 0x140c34085: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140c3408f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4847;

    // 0x140c3415e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5085;

    // 0x140c341b0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb5262e74f0b9244;

    // 0x140c341e3: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5241;

    // 0x140c341fa: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t256;
    *(uint8_t*)0x7fff001feda6 = t257;
    *(uint8_t*)0x7fff001feda5 = t258;
    *(uint8_t*)0x7fff001feda4 = t259;
    *(uint8_t*)0x7fff001feda3 = t260;
    *(uint8_t*)0x7fff001feda2 = t261;
    *(uint8_t*)0x7fff001feda1 = t262;
    *(uint64_t*)0x7fff001feda0 = v5098;

    // 0x140c34275: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5422;

    // 0x140c3429d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5468;

    // 0x140c342a8: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5481;

    // 0x140c342be: cmp r9, rax
    *(bytes<0>*)<sym> = t263;

    // 0x140c342f1: mov eax, esi
    *(bytes<0>*)<sym> = t264;

    // 0x140c342f6: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c34309: cmp r10, rax
    *(bytes<0>*)<sym> = t265;

    // 0x140c34339: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xcc;
    *(uint8_t*)0x7fff001fed96 = 0x4e;
    *(uint8_t*)0x7fff001fed95 = 0x4;
    *(uint8_t*)0x7fff001fed94 = 0xfe;
    *(uint8_t*)0x7fff001fed93 = 0x86;
    *(uint8_t*)0x7fff001fed92 = 0x17;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v5656;

    // 0x140c34344: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v5669;

    // 0x140c34352: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t273;
    *(uint8_t*)0x7fff001fee06 = t274;
    *(uint8_t*)0x7fff001fee05 = t275;
    *(uint8_t*)0x7fff001fee04 = t276;
    *(uint8_t*)0x7fff001fee03 = t277;
    *(uint8_t*)0x7fff001fee02 = t278;
    *(uint8_t*)0x7fff001fee01 = t279;
    *(uint64_t*)0x7fff001fee00 = v5682;

    // 0x140c34362: mov qword ptr [r13 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0xee;
    *(uint8_t*)0x7fff001ff00e = 0xcd;
    *(uint8_t*)0x7fff001ff00d = 0xcb;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x94;
    *(uint8_t*)0x7fff001ff00a = 0xfe;
    *(uint8_t*)0x7fff001ff009 = 0xce;
    *(uint64_t*)0x7fff001ff008 = v5699;

    // 0x140c3437d: cmp r11, rax
    *(bytes<0>*)<sym> = t280;

    // 0x140c343a6: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x47;
    *(uint8_t*)0x7fff001fedde = 0x18;
    *(uint8_t*)0x7fff001feddd = 0xcb;
    *(uint8_t*)0x7fff001feddc = 0xd1;
    *(uint8_t*)0x7fff001feddb = 0xf;
    *(uint8_t*)0x7fff001fedda = 0x98;
    *(uint8_t*)0x7fff001fedd9 = 0x5;
    *(uint64_t*)0x7fff001fedd8 = v5762;

    // 0x140c343b3: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140c343bb: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5815;

    // 0x140c343c2: mov eax, r9d
    *(bytes<0>*)<sym> = t281;

    // 0x140c343c5: and eax, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x140c343e0: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140c343ff: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xcc;
    *(uint8_t*)0x7fff001fed5e = 0x4e;
    *(uint8_t*)0x7fff001fed5d = 0x4;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xc6;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v5881;

    // 0x140c34418: mov ecx, ebx
    *(bytes<0>*)<sym> = t283;

    // 0x140c34427: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x3a;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v5943;

    // 0x140c3443a: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t284;
    *(uint8_t*)0x7fff001fee2e = t284;

    // 0x140c34442: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t285;
    *(uint8_t*)0x7fff001fee2f = t285;

    // 0x140c34485: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t286;
    *(uint8_t*)0x7fff001fedb6 = t287;
    *(uint8_t*)0x7fff001fedb5 = t288;
    *(uint8_t*)0x7fff001fedb4 = t289;
    *(uint8_t*)0x7fff001fedb3 = t290;
    *(uint8_t*)0x7fff001fedb2 = t291;
    *(uint8_t*)0x7fff001fedb1 = t292;
    *(uint64_t*)0x7fff001fedb0 = v6071;

    // 0x140c344cb: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5998;

    // 0x140c344d5: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t293;
    *(uint8_t*)0x7fff001fedae = t294;
    *(uint8_t*)0x7fff001fedad = t295;
    *(uint8_t*)0x7fff001fedac = t296;
    *(uint8_t*)0x7fff001fedab = t297;
    *(uint8_t*)0x7fff001fedaa = t298;
    *(uint8_t*)0x7fff001feda9 = t299;
    *(uint64_t*)0x7fff001feda8 = v6177;

    // 0x140c3453e: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6260;

    // 0x140c34560: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0x40;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0xcd;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xb;
    *(uint8_t*)0x7fff001feda1 = 0xf8;
    *(uint64_t*)0x7fff001feda0 = v6295;

    // 0x140c3456a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6310;

    // 0x140c34586: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6341;

    // 0x140c345f0: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t293;
    *(uint8_t*)0x7fff001fee46 = t294;
    *(uint8_t*)0x7fff001fee45 = t295;
    *(uint8_t*)0x7fff001fee44 = t296;
    *(uint8_t*)0x7fff001fee43 = t297;
    *(uint8_t*)0x7fff001fee42 = t298;
    *(uint8_t*)0x7fff001fee41 = t299;
    *(uint64_t*)0x7fff001fee40 = v6177;

    // 0x140c345f3: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v6475;

    // 0x140c3465c: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xee;
    *(uint8_t*)0x7fff001fef36 = 0xcd;
    *(uint8_t*)0x7fff001fef35 = 0xcb;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x94;
    *(uint8_t*)0x7fff001fef32 = 0xfe;
    *(uint8_t*)0x7fff001fef31 = 0xce;
    *(uint64_t*)0x7fff001fef30 = v6604;

    // 0x140c346a4: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t252;

    // 0x140c346a7: mov r13d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t248;

    // 0x140c346ae: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t307;

    // 0x140c346b1: movzx edx, byte ptr [rbp - 2]
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t308;

    // 0x140c346b5: and r13d, edx
    *(bytes<0>*)<sym> = t309;

    // 0x140c346bf: add byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t310;
    *(uint8_t*)0x7fff001fee2f = t310;

    // 0x140c346c6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x3a;
    *(uint8_t*)0x7fff001fee19 = 0xbe;
    *(uint64_t*)0x7fff001fee18 = v6746;

    // 0x140c346ce: mov r15d, ebx
    *(bytes<0>*)<sym> = t283;

    // 0x140c346d5: sub ebx, r10d
    *(bytes<0>*)<sym> = t311;

    // 0x140c346d8: imul r13d, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x140c346dc: add r13d, r10d
    *(bytes<0>*)<sym> = t313;

    // 0x140c34714: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6833;

    // 0x140c34735: mov dword ptr [rbp - 0x20], r13d
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint32_t*)0x7fff001fee10 = v6790;

    // 0x140c34739: sub r10d, r13d
    *(bytes<0>*)<sym> = t317;

    // 0x140c34747: mov edx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x140c34749: sub edx, r13d
    *(bytes<0>*)<sym> = t319;

    // 0x140c3475d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6929;

    // 0x140c34765: sub esi, eax
    *(bytes<0>*)<sym> = t320;

    // 0x140c34771: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6969;

    // 0x140c3477f: shr r9d, 8
    *(bytes<0>*)<sym> = t321;

    // 0x140c34783: sub r9d, r11d
    *(bytes<0>*)<sym> = t322;

    // 0x140c347a1: mov word ptr [r11 + 0x199], r9w
    *(uint8_t*)0x7fff001fefda = 0x98;
    *(uint8_t*)0x7fff001fefd9 = 0x5;
    *(uint16_t*)0x7fff001fefd9 = 0x9805;

    // 0x140c347af: mov byte ptr [r11 + 0x19b], sil
    *(uint8_t*)0x7fff001fefdb = 0xf;

    // 0x140c347f2: mov dword ptr [r11 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = 0x47;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0xcb;
    *(uint8_t*)0x7fff001fefdc = 0xd1;
    *(uint32_t*)0x7fff001fefdc = 0x4718cbd1;

    // 0x140c34802: mov eax, ecx
    *(bytes<0>*)<sym> = t323;

    // 0x140c34807: mov esi, eax
    *(bytes<0>*)<sym> = t324;

    // 0x140c34818: movzx edi, byte ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t325;

    // 0x140c34823: and r9d, edi
    *(bytes<0>*)<sym> = t326;

    // 0x140c3482d: shr r15d, 8
    *(bytes<0>*)<sym> = t327;

    // 0x140c34831: sub r15d, edi
    *(bytes<0>*)<sym> = t328;

    // 0x140c34834: imul r9d, r15d
    *(bytes<0>*)<sym> = t329;

    // 0x140c3483f: add edi, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x140c34842: sub r14d, r9d
    *(bytes<0>*)<sym> = t331;

    // 0x140c34851: mov byte ptr [r11 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = t310;
    *(uint8_t*)0x7fff001fefe0 = t310;

    // 0x140c34858: mov word ptr [r11 + 0x1a1], r14w
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint16_t*)0x7fff001fefe1 = t334;

    // 0x140c34863: shr eax, 0x10
    *(bytes<0>*)<sym> = t335;

    // 0x140c34866: mov byte ptr [r11 + 0x1a3], al
    *(uint8_t*)0x7fff001fefe3 = t336;
    *(uint8_t*)0x7fff001fefe3 = t336;

    // 0x140c34875: mov dword ptr [r11 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = t314;
    *(uint8_t*)0x7fff001fefe6 = t315;
    *(uint8_t*)0x7fff001fefe5 = t316;
    *(uint8_t*)0x7fff001fefe4 = t337;
    *(uint32_t*)0x7fff001fefe4 = v6790;

    // 0x140c34880: mov dword ptr [r11 + 0x1a8], r13d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x140463233: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x140463238;

    // 0x140463240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x140463244;

    // 0xeecdcb6494fee5d5: add byte ptr [rax], al
    *(uint8_t*)0xeecdcb6494fece4d = 0x41;
```
