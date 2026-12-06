# Devirtualized pseudocode — chain driver_14048fe3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048fe3a` |
| seed | `0x38ec81a4572db7db` |
| insns_emulated | `4000` |
| expected_insns | `1069` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19c44ba9e536dcd6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1054 |
| raw mem_writes | 6886 |
| stmts after lifting | 7940 |
| constant-only writes before fold | 7009 |
| constant-only writes after fold  | 7009 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6352 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3a3d74e0207f7613
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x19c44ba9e536dcd8
```

## CSE common sub-expressions

```
    t1 = (v4031 ^ v4029)
    t2 = (v4033 * v4029)
    t3 = (v4044 >> 0x3c)
    t4 = (v4053 >> 0x20)
    t5 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
    t6 = (v4062 ^ v4040)
    t7 = (v4078 ^ v4076)
    t8 = (v4080 * v4076)
    t9 = (v4091 >> 0x3c)
   t10 = (v4100 >> 0x20)
   t11 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t12 = (v4069 * v4029)
   t13 = (v4109 ^ v4087)
   t14 = (v4120 * v4076)
   t15 = (v4127 ^ v4116)
   t16 = (v4140 ^ v4138)
   t17 = (v4142 * v4138)
   t18 = (v4153 >> 0x3c)
   t19 = (v4162 >> 0x20)
   t20 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t21 = (v4178 ^ v4131)
   t22 = (v4171 ^ v4149)
   t23 = (v4187 * v4138)
   t24 = (v4194 ^ v4116)
   t25 = (v4205 ^ v4198)
   t26 = (v4207 | v4180)
   t27 = (v4223 ^ v4221)
   t28 = (v4225 * v4221)
   t29 = (v4236 >> 0x3c)
   t30 = (v4245 >> 0x20)
   t31 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t32 = (v4254 ^ v4232)
   t33 = (v4261 * v4221)
   t34 = (v4268 ^ v4116)
   t35 = (v4279 ^ v4272)
   t36 = (v4281 | v4214)
   t37 = concat(0x0, ((v4358 == 1) ? 0x1 : 0x0))
   t38 = (v4027 ^ v4536)
   t39 = (v4538 * v4536)
   t40 = (v4549 >> 0x3c)
   t41 = (v4558 >> 0x20)
   t42 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t43 = (v4567 ^ v4545)
   t44 = (v4592 * v4536)
   t45 = (v4599 ^ v4116)
   t46 = (v4655 + v4647)
   t47 = (v4676 * v4455)
   t48 = zext<?>(v4766)
   t49 = zext<?>(v4769)
   t50 = zext<?>(v4777)
   t51 = zext<?>(v4780)
   t52 = (v4797 >> 0x18)
   t53 = zext<?>(v4806)
   t54 = zext<?>(v4809)
   t55 = zext<?>(v4842)
   t56 = zext<?>(v4851)
   t57 = (v4843 << 0x18)
   t58 = (v4781 | v4859)
   t59 = (v4760 >> 0x30)
   t60 = zext<?>(v4891)
   t61 = (v4972 & v4866)
   t62 = (v4964 << 0x30)
   t63 = (v4974 | v4981)
   t64 = (v4997 ^ v4995)
   t65 = (v4999 * v4995)
   t66 = (v5010 >> 0x3c)
   t67 = (v5019 >> 0x20)
   t68 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t69 = (v5028 ^ v5006)
   t70 = (v5050 * v4995)
   t71 = (v5063 ^ v5061)
   t72 = (v5065 * v5061)
   t73 = (v5076 >> 0x3c)
   t74 = (v5085 >> 0x20)
   t75 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
   t76 = (v5094 ^ v5072)
   t77 = (v5101 * v5061)
   t78 = (v5057 ^ v5108)
   t79 = (v5119 ^ v5112)
   t80 = (v5130 ^ v5128)
   t81 = (v5132 * v5128)
   t82 = (v5143 >> 0x3c)
   t83 = (v5152 >> 0x20)
   t84 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t85 = (v5161 ^ v5139)
   t86 = (v5168 * v5128)
   t87 = (v5175 ^ v5108)
   t88 = (v5186 ^ v5179)
   t89 = (v5188 | v5121)
   t90 = concat(extract<63:8>(v5121), ((v5200 == 1) ? 0x1 : 0x0))
   t91 = (v5206 ^ v5204)
   t92 = (v5208 * v5204)
   t93 = (v5219 >> 0x3c)
   t94 = (v5228 >> 0x20)
   t95 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
   t96 = (v5237 ^ v5215)
   t97 = (v5244 * v5204)
   t98 = concat(extract<63:8>(v5121), 0x0)
   t99 = (v5251 ^ v5108)
  t100 = concat(0x0, ((v5279 == 1) ? 0x1 : 0x0))
  t101 = (v4988 ^ v5296)
  t102 = (v5298 * v5296)
  t103 = (v5309 >> 0x3c)
  t104 = (v5318 >> 0x20)
  t105 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
  t106 = (v5327 ^ v5305)
  t107 = (v5334 * v5296)
  t108 = (v5341 ^ v5108)
  t109 = (v5415 + v5352)
  t110 = (v5893 * v4375)
  t111 = (v5941 * v4403)
  t112 = (v5957 * v4375)
  t113 = (v5971 * v4375)
  t114 = (v6234 ^ v4468)
  t115 = (v6251 * v6249)
  t116 = (v6257 * v6259)
  t117 = (v6265 * v6259)
  t118 = (v6259 - v6242)
  t119 = (v6316 * v4429)
  t120 = (v6327 - v6242)
  t121 = (v6343 - v6242)
  t122 = (v6359 - v6242)
  t123 = (v6651 * v6658)
  t124 = (v6939 * v6941)
  t125 = (v6947 * v6941)
  t126 = (v7212 * v7186)
  t127 = (v7186 * v7198)
  t128 = (v7250 * v7224)
  t129 = (v7224 * v7236)
  t130 = (v7303 * v7297)
  t131 = (v7297 * v7327)
  t132 = (v7546 * v7548)
  t133 = -(v7566)
  t134 = (v7609 - v7566)
  t135 = (v7613 - v7596)
  t136 = (v7566 + v7633)
  t137 = -(v7633)
  t138 = (v7982 + v4603)
  t139 = (v8008 + v8000)
  t140 = (v8431 * v8429)
  t141 = (v8437 >> 0x20)
  t142 = (v8446 >> 0x3c)
  t143 = (v8439 >> (zext<64>(extract<7:0>(v8448)) & 0x3f))
  t144 = (v8455 ^ v8433)
  t145 = (v8464 * v8429)
  t146 = (v8471 ^ v8425)
  t147 = (v8496 * v8475)
  t148 = -(v8498)
  t149 = (v8514 * v8475)
  t150 = (v8520 ^ v8425)
  t151 = (v8522 ^ v8516)
  t152 = (v8536 * v8475)
  t153 = (v8542 - v8538)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2403)
  t218 = extract<55:48>(v2403)
  t219 = extract<47:40>(v2403)
  t220 = extract<39:32>(v2403)
  t221 = extract<31:24>(v2403)
  t222 = extract<23:16>(v2403)
  t223 = extract<15:8>(v2403)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v4377)
  t239 = extract<55:48>(v4377)
  t240 = extract<47:40>(v4377)
  t241 = extract<39:32>(v4377)
  t242 = extract<31:24>(v4377)
  t243 = extract<23:16>(v4377)
  t244 = extract<15:8>(v4377)
  t245 = extract<63:56>(v4403)
  t246 = extract<55:48>(v4403)
  t247 = extract<47:40>(v4403)
  t248 = extract<39:32>(v4403)
  t249 = extract<31:24>(v4403)
  t250 = extract<23:16>(v4403)
  t251 = extract<15:8>(v4403)
  t252 = extract<63:56>(v4416)
  t253 = extract<55:48>(v4416)
  t254 = extract<47:40>(v4416)
  t255 = extract<39:32>(v4416)
  t256 = extract<31:24>(v4416)
  t257 = extract<23:16>(v4416)
  t258 = extract<15:8>(v4416)
  t259 = extract<63:56>(v4429)
  t260 = extract<55:48>(v4429)
  t261 = extract<47:40>(v4429)
  t262 = extract<39:32>(v4429)
  t263 = extract<31:24>(v4429)
  t264 = extract<23:16>(v4429)
  t265 = extract<15:8>(v4429)
  t266 = extract<63:56>(v4442)
  t267 = extract<55:48>(v4442)
  t268 = extract<47:40>(v4442)
  t269 = extract<39:32>(v4442)
  t270 = extract<31:24>(v4442)
  t271 = extract<23:16>(v4442)
  t272 = extract<15:8>(v4442)
  t273 = extract<63:56>(v4455)
  t274 = extract<55:48>(v4455)
  t275 = extract<47:40>(v4455)
  t276 = extract<39:32>(v4455)
  t277 = extract<31:24>(v4455)
  t278 = extract<23:16>(v4455)
  t279 = extract<15:8>(v4455)
  t280 = extract<63:56>(v4468)
  t281 = extract<55:48>(v4468)
  t282 = extract<47:40>(v4468)
  t283 = extract<39:32>(v4468)
  t284 = extract<31:24>(v4468)
  t285 = extract<23:16>(v4468)
  t286 = extract<15:8>(v4468)
  t287 = extract<63:56>(v4481)
  t288 = extract<55:48>(v4481)
  t289 = extract<47:40>(v4481)
  t290 = extract<39:32>(v4481)
  t291 = extract<31:24>(v4481)
  t292 = extract<23:16>(v4481)
  t293 = extract<15:8>(v4481)
  t294 = extract<63:56>(v4603)
  t295 = extract<55:48>(v4603)
  t296 = extract<47:40>(v4603)
  t297 = extract<39:32>(v4603)
  t298 = extract<31:24>(v4603)
  t299 = extract<23:16>(v4603)
  t300 = extract<15:8>(v4603)
  t301 = extract<31:0>(v4760)
  t302 = (v4766 & 0xffffff)
  t303 = (v4777 & 0xffffff)
  t304 = extract<31:0>(v4799)
  t305 = (v4806 & 0xffffff)
  t306 = (0xffffff & v4842)
  t307 = extract<31:0>(v4884)
  t308 = (v5264 - v5271)
  t309 = extract<63:56>(v5345)
  t310 = extract<55:48>(v5345)
  t311 = extract<47:40>(v5345)
  t312 = extract<39:32>(v5345)
  t313 = extract<31:24>(v5345)
  t314 = extract<23:16>(v5345)
  t315 = extract<15:8>(v5345)
  t316 = extract<63:56>(v6490)
  t317 = extract<55:48>(v6490)
  t318 = extract<47:40>(v6490)
  t319 = extract<39:32>(v6490)
  t320 = extract<31:24>(v6490)
  t321 = extract<23:16>(v6490)
  t322 = extract<15:8>(v6490)
  t323 = extract<63:56>(v7760)
  t324 = extract<55:48>(v7760)
  t325 = extract<47:40>(v7760)
  t326 = extract<39:32>(v7760)
  t327 = extract<31:24>(v7760)
  t328 = extract<23:16>(v7760)
  t329 = extract<15:8>(v7760)
  t330 = extract<63:56>(v7490)
  t331 = extract<55:48>(v7490)
  t332 = extract<47:40>(v7490)
  t333 = extract<39:32>(v7490)
  t334 = extract<31:24>(v7490)
  t335 = extract<23:16>(v7490)
  t336 = extract<15:8>(v7490)
  t337 = extract<63:56>(v7514)
  t338 = extract<55:48>(v7514)
  t339 = extract<47:40>(v7514)
  t340 = extract<39:32>(v7514)
  t341 = extract<31:24>(v7514)
  t342 = extract<23:16>(v7514)
  t343 = extract<15:8>(v7514)
  t344 = extract<63:56>(v7538)
  t345 = extract<55:48>(v7538)
  t346 = extract<47:40>(v7538)
  t347 = extract<39:32>(v7538)
  t348 = extract<31:24>(v7538)
  t349 = extract<23:16>(v7538)
  t350 = extract<15:8>(v7538)
  t351 = extract<63:56>(v7558)
  t352 = extract<55:48>(v7558)
  t353 = extract<47:40>(v7558)
  t354 = extract<39:32>(v7558)
  t355 = extract<31:24>(v7558)
  t356 = extract<23:16>(v7558)
  t357 = extract<15:8>(v7558)
  t358 = extract<63:56>(v7670)
  t359 = extract<55:48>(v7670)
  t360 = extract<47:40>(v7670)
  t361 = extract<39:32>(v7670)
  t362 = extract<31:24>(v7670)
  t363 = extract<23:16>(v7670)
  t364 = extract<15:8>(v7670)
  t365 = extract<63:56>(v8311)
  t366 = extract<55:48>(v8311)
  t367 = extract<47:40>(v8311)
  t368 = extract<39:32>(v8311)
  t369 = extract<31:24>(v8311)
  t370 = extract<23:16>(v8311)
  t371 = extract<15:8>(v8311)
  t372 = extract<63:56>(v8343)
  t373 = extract<55:48>(v8343)
  t374 = extract<47:40>(v8343)
  t375 = extract<39:32>(v8343)
  t376 = extract<31:24>(v8343)
  t377 = extract<23:16>(v8343)
  t378 = extract<15:8>(v8343)
  t379 = extract<63:56>(v8341)
  t380 = extract<55:48>(v8341)
  t381 = extract<47:40>(v8341)
  t382 = extract<39:32>(v8341)
  t383 = extract<31:24>(v8341)
  t384 = extract<23:16>(v8341)
  t385 = extract<15:8>(v8341)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fadfb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b54c2f: mov rbp, rsp
    rbp = v2770;

    // 0x140b54c39: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140b54c41: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b54c4d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140b54c65: mov rdx, rax
    rdx = v2818;

    // 0x140b54c6f: mov r11, r14
    r11 = v2827;

    // 0x140b54c8a: mov r15, rdx
    r15 = v2825;

    // 0x140b54cb7: mov r10, rsi
    r10 = v2890;

    // 0x140b54cc0: sub rax, r8
    rax = v2902;

    // 0x140b54cc6: add rbx, r8
    rbx = v2918;

    // 0x140b54ccd: add rbx, rax
    rbx = v2926;

    // 0x140b54ce1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140b54d0e: sub rax, rbx
    rax = v3011;

    // 0x140b54d14: add r9, rbx
    r9 = v3027;

    // 0x140b54d17: mov r8, rdx
    r8 = v2888;

    // 0x140b54d22: add r9, rax
    r9 = v3035;

    // 0x140b54d4d: mov r9, r15
    r9 = v2855;

    // 0x140b54d54: sub rdx, r14
    rdx = v3106;

    // 0x140b54d6f: add r14, rbx
    r14 = v3081;

    // 0x140b54db3: mov r13, r10
    r13 = v2894;

    // 0x140b54dcd: add r15, r11
    r15 = v3190;

    // 0x140b54dd9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2966;

    // 0x140b54de6: sub rcx, rdx
    rcx = v3307;

    // 0x140b54df9: add r14, rdx
    r14 = v3333;

    // 0x140b54e00: add r14, rbx
    r14 = v3341;

    // 0x140b54e1d: imul rcx, rax
    rcx = v3363;

    // 0x140b54e35: sub r12, r11
    r12 = v3226;

    // 0x140b54e38: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2888;

    // 0x140b54e40: sub r12, rax
    r12 = v3426;

    // 0x140b54e43: add r15, rax
    r15 = v3281;

    // 0x140b54e4a: add r15, r12
    r15 = v3448;

    // 0x140b54e8f: mov r8, rdx
    r8 = v3434;

    // 0x140b54e92: add rcx, rdi
    rcx = v3525;

    // 0x140b54ea3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x140b54ea7: mov r9, rdx
    r9 = v3560;

    // 0x140b54eaa: xor r9, rdi
    r9 = v3558;

    // 0x140b54eb1: mov rcx, r9
    rcx = v3571;

    // 0x140b54eb8: mov rax, r9
    rax = v3571;

    // 0x140b54ecf: mov r10, rdx
    r10 = v3560;

    // 0x140b54ed2: mov r11, rdx
    r11 = v3560;

    // 0x140b54ed5: xor r10, r9
    r10 = v3607;

    // 0x140b54edc: mov rcx, r10
    rcx = v3620;

    // 0x140b54ee3: mov rdx, r10
    rdx = v3620;

    // 0x140b54ef8: mov rsi, rdx
    rsi = v3660;

    // 0x140b54f05: mov rdx, r11
    rdx = v3611;

    // 0x140b54f08: mov r9, r11
    r9 = v3611;

    // 0x140b54f0b: xor r9, rdi
    r9 = v3666;

    // 0x140b54f12: mov rcx, r9
    rcx = v3679;

    // 0x140b54f19: mov r10, r9
    r10 = v3679;

    // 0x140b54f3a: mov r11, rcx
    r11 = v3728;

    // 0x140b54f4e: mov r9, rdx
    r9 = v3668;

    // 0x140b54f51: mov rbx, rdx
    rbx = v3668;

    // 0x140b54f54: xor r9, rdi
    r9 = v3748;

    // 0x140b54f5b: mov rcx, r9
    rcx = v3761;

    // 0x140b54f62: mov r10, r9
    r10 = v3761;

    // 0x140b54f83: mov r9, rcx
    r9 = v3810;

    // 0x140b54f97: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2855;

    // 0x140b54f9b: mov rdi, rcx
    rdi = v3832;

    // 0x140b54fd3: add rcx, rdx
    rcx = v3885;

    // 0x140b54fd9: mov rsi, rcx
    rsi = v3895;

    // 0x140b54fde: mov rcx, r9
    rcx = v3817;

    // 0x140b54ff2: mov r10, rbx
    r10 = v3752;

    // 0x140b54ff5: xor r10, r9
    r10 = v3923;

    // 0x140b54ffc: mov rcx, r10
    rcx = v3934;

    // 0x140b55003: mov r12, r10
    r12 = v3934;

    // 0x140b55035: mov r11, rax
    r11 = v4005;

    // 0x140b5503c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2673;

    // 0x140b55043: mov r10, qword ptr [rbx + 0x88]
    r10 = v2058;

    // 0x140b55054: mov r9, r10
    r9 = v4027;

    // 0x140b55057: xor r9, rdi
    r9 = t1;

    // 0x140b5505a: imul r9, rdi
    r9 = t2;

    // 0x140b5505e: mov rcx, r9
    rcx = v4040;

    // 0x140b55061: shr rcx, 0x3c
    rcx = t3;

    // 0x140b55065: mov rax, r9
    rax = v4040;

    // 0x140b55068: shr rax, 0x20
    rax = t4;

    // 0x140b5506c: shr rax, cl
    rax = t5;

    // 0x140b5506f: xor rax, r9
    rax = t6;

    // 0x140b5507c: mov r13, r10
    r13 = v4027;

    // 0x140b5507f: xor r13, r12
    r13 = t7;

    // 0x140b55082: imul r13, r12
    r13 = t8;

    // 0x140b55086: mov rcx, r13
    rcx = v4087;

    // 0x140b55089: shr rcx, 0x3c
    rcx = t9;

    // 0x140b5508d: mov r9, r13
    r9 = v4087;

    // 0x140b55090: shr r9, 0x20
    r9 = t10;

    // 0x140b55094: shr r9, cl
    r9 = t11;

    // 0x140b55097: imul rax, rdi
    rax = t12;

    // 0x140b5509b: xor r9, r13
    r9 = t13;

    // 0x140b5509e: imul r9, r12
    r9 = t14;

    // 0x140b550a2: xor r9, rax
    r9 = t15;

    // 0x140b550af: mov r12, r10
    r12 = v4027;

    // 0x140b550b2: xor r12, rdi
    r12 = t16;

    // 0x140b550b5: imul r12, rdi
    r12 = t17;

    // 0x140b550b9: mov rcx, r12
    rcx = v4149;

    // 0x140b550bc: shr rcx, 0x3c
    rcx = t18;

    // 0x140b550c0: mov r13, r12
    r13 = v4149;

    // 0x140b550c3: shr r13, 0x20
    r13 = t19;

    // 0x140b550c7: shr r13, cl
    r13 = t20;

    // 0x140b550d4: xor rcx, r9
    rcx = t21;

    // 0x140b550d7: xor r13, r12
    r13 = t22;

    // 0x140b550da: imul r13, rdi
    r13 = t23;

    // 0x140b550de: xor r13, rax
    r13 = t24;

    // 0x140b550eb: xor rdi, r13
    rdi = t25;

    // 0x140b550ee: or rdi, rcx
    rdi = t26;

    // 0x140b550fb: mov r12, r10
    r12 = v4027;

    // 0x140b550fe: xor r12, r9
    r12 = t27;

    // 0x140b55101: imul r12, r9
    r12 = t28;

    // 0x140b55105: mov rcx, r12
    rcx = v4232;

    // 0x140b55108: shr rcx, 0x3c
    rcx = t29;

    // 0x140b5510c: mov r13, r12
    r13 = v4232;

    // 0x140b5510f: shr r13, 0x20
    r13 = t30;

    // 0x140b55113: shr r13, cl
    r13 = t31;

    // 0x140b55116: xor r13, r12
    r13 = t32;

    // 0x140b55119: imul r13, r9
    r13 = t33;

    // 0x140b5511d: xor r13, rax
    r13 = t34;

    // 0x140b5512a: xor rcx, r13
    rcx = t35;

    // 0x140b55138: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x140b5513f: sub rdx, rsi
    rdx = v3863;

    // 0x140b5514c: add rsi, rdx
    rsi = v4322;

    // 0x140b5514f: mov r13, rdx
    r13 = v4314;

    // 0x140b5515e: mov r9, rsi
    r9 = v4347;

    // 0x140b55161: or rcx, rdi
    rcx = t36;

    // 0x140b55164: mov rcx, rbx
    rcx = v4025;

    // 0x140b55167: mov rdx, qword ptr [rbx]
    rdx = v2710;

    // 0x140b55171: mov rbx, qword ptr [rbx + 8]
    rbx = v2048;

    // 0x140b55175: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140b55188: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140b55190: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140b5519e: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x140b551ac: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140b551ba: mov r12, qword ptr [rcx + 0x120]
    r12 = v2057;

    // 0x140b551c8: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140b551d6: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140b551ee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2938;

    // 0x140b55206: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3060;

    // 0x140b55225: sete sil
    rsi = t37;

    // 0x140b55233: xor r10, rdx
    r10 = t38;

    // 0x140b55236: imul r10, rdx
    r10 = t39;

    // 0x140b5523a: mov rcx, r10
    rcx = v4545;

    // 0x140b5523d: shr rcx, 0x3c
    rcx = t40;

    // 0x140b55241: mov rdi, r10
    rdi = v4545;

    // 0x140b55244: shr rdi, 0x20
    rdi = t41;

    // 0x140b55248: shr rdi, cl
    rdi = t42;

    // 0x140b55252: xor rdi, r10
    rdi = t43;

    // 0x140b55255: imul rdi, rdx
    rdi = t44;

    // 0x140b55259: xor rdi, rax
    rdi = t45;

    // 0x140b55263: mov r10, r13
    r10 = v4332;

    // 0x140b5526d: lea rcx, [rdi + r13]
    rcx = v4603;

    // 0x140b55278: sub rcx, r9
    rcx = v4634;

    // 0x140b55285: add rdi, rcx
    rdi = t46;

    // 0x140b552a2: mov rdx, rdi
    rdx = v4657;

    // 0x140b552b3: mov r8, qword ptr [rbp - 0x60]
    r8 = v3160;

    // 0x140b552c2: sub r10, rcx
    r10 = v4621;

    // 0x140b552cf: add r9, r10
    r9 = v4733;

    // 0x140b552de: imul rax, r12
    rax = t47;

    // 0x140b552e7: mov r13d, eax
    r13 = t48;

    // 0x140b552ea: and r13d, edi
    r13 = t49;

    // 0x140b552ed: lea r11d, [r14 + rax]
    r11 = t50;

    // 0x140b552f1: and r11d, edi
    r11 = t51;

    // 0x140b552f4: mov rsi, r14
    rsi = v4530;

    // 0x140b552fb: mov rcx, rax
    rcx = v4760;

    // 0x140b552fe: shr rcx, 0x18
    rcx = t52;

    // 0x140b55302: mov edx, ecx
    rdx = t53;

    // 0x140b55304: and edx, edi
    rdx = t54;

    // 0x140b55313: add ecx, r14d
    rcx = t55;

    // 0x140b55316: and edi, ecx
    rdi = t56;

    // 0x140b55318: shl rcx, 0x18
    rcx = t57;

    // 0x140b5531c: or r11, rcx
    r11 = t58;

    // 0x140b5531f: mov rcx, rsi
    rcx = v4788;

    // 0x140b55322: mov r13, rsi
    r13 = v4788;

    // 0x140b55329: shr rax, 0x30
    rax = t59;

    // 0x140b5532d: add eax, ecx
    rax = t60;

    // 0x140b55340: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x140b55344: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3397;

    // 0x140b5535d: add edx, eax
    rdx = t60;

    // 0x140b55369: and rdi, r11
    rdi = t61;

    // 0x140b5536c: shl rdx, 0x30
    rdx = t62;

    // 0x140b55370: or rdi, rdx
    rdi = t63;

    // 0x140b5537d: mov rdx, rdi
    rdx = v4988;

    // 0x140b55380: xor rdx, rax
    rdx = t64;

    // 0x140b55383: imul rdx, rax
    rdx = t65;

    // 0x140b55387: mov rcx, rdx
    rcx = v5006;

    // 0x140b5538a: shr rcx, 0x3c
    rcx = t66;

    // 0x140b5538e: mov r11, rdx
    r11 = v5006;

    // 0x140b55391: shr r11, 0x20
    r11 = t67;

    // 0x140b55395: shr r11, cl
    r11 = t68;

    // 0x140b553a2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3539;

    // 0x140b553aa: xor r11, rdx
    r11 = t69;

    // 0x140b553ad: imul r11, rax
    r11 = t70;

    // 0x140b553bb: mov rdx, rdi
    rdx = v4988;

    // 0x140b553be: xor rdx, rax
    rdx = t71;

    // 0x140b553c1: imul rdx, rax
    rdx = t72;

    // 0x140b553c5: mov rcx, rdx
    rcx = v5072;

    // 0x140b553c8: shr rcx, 0x3c
    rcx = t73;

    // 0x140b553cc: mov rsi, rdx
    rsi = v5072;

    // 0x140b553cf: shr rsi, 0x20
    rsi = t74;

    // 0x140b553d3: shr rsi, cl
    rsi = t75;

    // 0x140b553d6: xor rsi, rdx
    rsi = t76;

    // 0x140b553d9: imul rsi, rax
    rsi = t77;

    // 0x140b553dd: xor r11, rsi
    r11 = t78;

    // 0x140b553ea: xor rax, r11
    rax = t79;

    // 0x140b553f7: mov r11, rdi
    r11 = v4988;

    // 0x140b553fa: xor r11, rdx
    r11 = t80;

    // 0x140b553fd: imul r11, rdx
    r11 = t81;

    // 0x140b55401: mov rcx, r11
    rcx = v5139;

    // 0x140b55404: shr rcx, 0x3c
    rcx = t82;

    // 0x140b55408: mov r14, r11
    r14 = v5139;

    // 0x140b5540b: shr r14, 0x20
    r14 = t83;

    // 0x140b5540f: shr r14, cl
    r14 = t84;

    // 0x140b55412: xor r14, r11
    r14 = t85;

    // 0x140b55415: imul r14, rdx
    r14 = t86;

    // 0x140b55419: xor r14, rsi
    r14 = t87;

    // 0x140b55426: xor rcx, r14
    rcx = t88;

    // 0x140b55429: or rcx, rax
    rcx = t89;

    // 0x140b5542c: sete al
    rax = t90;

    // 0x140b55439: mov r11, rdi
    r11 = v4988;

    // 0x140b5543c: xor r11, rdx
    r11 = t91;

    // 0x140b5543f: imul r11, rdx
    r11 = t92;

    // 0x140b55443: mov rcx, r11
    rcx = v5215;

    // 0x140b55446: shr rcx, 0x3c
    rcx = t93;

    // 0x140b5544a: mov r14, r11
    r14 = v5215;

    // 0x140b5544d: shr r14, 0x20
    r14 = t94;

    // 0x140b55451: shr r14, cl
    r14 = t95;

    // 0x140b55454: xor r14, r11
    r14 = t96;

    // 0x140b55457: imul r14, rdx
    r14 = t97;

    // 0x140b5545b: mov r15, r8
    r15 = v4703;

    // 0x140b5545e: and al, r15b
    rax = t98;

    // 0x140b55461: xor r14, rsi
    r14 = t99;

    // 0x140b55476: sete cl
    rcx = t100;

    // 0x140b5547e: mov r14, rcx
    r14 = v5287;

    // 0x140b5548b: xor rdi, rax
    rdi = t101;

    // 0x140b5548e: imul rdi, rax
    rdi = t102;

    // 0x140b55492: mov rcx, rdi
    rcx = v5305;

    // 0x140b55495: shr rcx, 0x3c
    rcx = t103;

    // 0x140b55499: mov rdx, rdi
    rdx = v5305;

    // 0x140b5549c: shr rdx, 0x20
    rdx = t104;

    // 0x140b554a0: shr rdx, cl
    rdx = t105;

    // 0x140b554a3: xor rdx, rdi
    rdx = t106;

    // 0x140b554a6: imul rdx, rax
    rdx = t107;

    // 0x140b554aa: xor rdx, rsi
    rdx = t108;

    // 0x140b554ad: mov r12, rdx
    r12 = v5345;

    // 0x140b554b4: sub r10, r9
    r10 = v4725;

    // 0x140b554c1: mov rdx, r13
    rdx = v4875;

    // 0x140b554c4: xor rdx, rax
    rdx = v5373;

    // 0x140b554cb: mov rcx, rdx
    rcx = v5384;

    // 0x140b554d2: mov rdi, rdx
    rdi = v5384;

    // 0x140b554e6: add rsi, r10
    rsi = v5413;

    // 0x140b554fa: mov rdx, r13
    rdx = v4875;

    // 0x140b554fd: xor rdx, rax
    rdx = v5434;

    // 0x140b55504: mov rcx, rdx
    rcx = v5445;

    // 0x140b5550b: mov r10, rdx
    r10 = v5445;

    // 0x140b55529: mov rdx, r13
    rdx = v4875;

    // 0x140b5552c: xor rdx, rax
    rdx = v5492;

    // 0x140b55533: mov rcx, rdx
    rcx = v5503;

    // 0x140b5553a: mov r11, rdx
    r11 = v5503;

    // 0x140b55568: add rsi, r12
    rsi = t109;

    // 0x140b5556f: mov r12, r14
    r12 = v5294;

    // 0x140b55585: mov r10, r13
    r10 = v4875;

    // 0x140b5558c: xor r10, rdx
    r10 = v5598;

    // 0x140b55593: mov rcx, r10
    rcx = v5620;

    // 0x140b5559a: mov r11, r10
    r11 = v5620;

    // 0x140b555d5: mov rdx, r13
    rdx = v4875;

    // 0x140b555d8: xor rdx, rax
    rdx = v5690;

    // 0x140b555df: mov rcx, rdx
    rcx = v5701;

    // 0x140b555e6: mov r10, rdx
    r10 = v5701;

    // 0x140b555fa: add r10, qword ptr [rbp - 0xc0]
    r10 = v5741;

    // 0x140b55601: sub r10, qword ptr [rbp - 0xc8]
    r10 = v5748;

    // 0x140b55608: sub r10, qword ptr [rbp - 0xd0]
    r10 = v5756;

    // 0x140b5560f: sub r10, r9
    r10 = v5764;

    // 0x140b55612: sub r10, rsi
    r10 = v5772;

    // 0x140b55622: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3836;

    // 0x140b55629: add rcx, qword ptr [rbp - 0x90]
    rcx = v4362;

    // 0x140b55630: add rcx, qword ptr [rbp - 0x68]
    rcx = v5800;

    // 0x140b55634: add rcx, qword ptr [rbp - 0x58]
    rcx = v5808;

    // 0x140b55638: add rcx, r9
    rcx = v5816;

    // 0x140b5563b: add rcx, rsi
    rcx = v5824;

    // 0x140b5563e: mov rsi, rcx
    rsi = v5832;

    // 0x140b55645: mov r9, qword ptr [rbp - 0x18]
    r9 = v2807;

    // 0x140b55652: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4515;

    // 0x140b55659: add rsi, rax
    rsi = v5840;

    // 0x140b5566d: imul rax, rbx
    rax = t110;

    // 0x140b55671: sub rax, rdx
    rax = v5895;

    // 0x140b55674: mov rdi, rax
    rdi = v5899;

    // 0x140b55686: mov rsi, rdx
    rsi = v5867;

    // 0x140b5568d: sub rsi, rdi
    rsi = v5917;

    // 0x140b55695: add rsi, rdi
    rsi = v5909;

    // 0x140b556a2: imul r15, qword ptr [rbp - 0x38]
    r15 = t111;

    // 0x140b556a7: mov rdi, r15
    rdi = v5943;

    // 0x140b556aa: sub rdi, rsi
    rdi = v5947;

    // 0x140b556b7: imul r8, rbx
    r8 = t112;

    // 0x140b556bb: sub r8, rsi
    r8 = v5959;

    // 0x140b556c1: imul rcx, rbx
    rcx = t113;

    // 0x140b556c5: sub rcx, rsi
    rcx = v5978;

    // 0x140b556c8: sub rax, rsi
    rax = v5899;

    // 0x140b556cb: sub rbx, rsi
    rbx = v4375;

    // 0x140b556ce: add rsi, rdx
    rsi = v5867;

    // 0x140b556d1: sub rdi, rdx
    rdi = v5949;

    // 0x140b556d4: sub r8, rdx
    r8 = v5963;

    // 0x140b556d7: sub rcx, rdx
    rcx = v5982;

    // 0x140b556da: sub rbx, rdx
    rbx = v5998;

    // 0x140b556e2: add rsi, rdi
    rsi = v6046;

    // 0x140b556e5: sub r8, rdi
    r8 = v6022;

    // 0x140b556e8: sub rcx, rdi
    rcx = v6030;

    // 0x140b556eb: sub rax, rdi
    rax = v5990;

    // 0x140b556ee: sub rbx, rdi
    rbx = v6038;

    // 0x140b556f1: mov r13, qword ptr [rbp - 0x30]
    r13 = v4574;

    // 0x140b556f9: add rsi, r8
    rsi = v6092;

    // 0x140b556fc: sub rcx, r8
    rcx = v6066;

    // 0x140b556ff: sub rax, r8
    rax = v6074;

    // 0x140b55702: sub rbx, r8
    rbx = v6082;

    // 0x140b55705: mov r11, qword ptr [rbp - 0x20]
    r11 = v4743;

    // 0x140b5570d: add rsi, rcx
    rsi = v6130;

    // 0x140b55710: sub rax, rcx
    rax = v6112;

    // 0x140b55713: sub rbx, rcx
    rbx = v6120;

    // 0x140b55721: add rsi, rax
    rsi = v6158;

    // 0x140b55724: sub rbx, rax
    rbx = v6150;

    // 0x140b5572f: add rbx, rsi
    rbx = v6173;

    // 0x140b55750: xor r8, qword ptr [rbp - 0xa8]
    r8 = t114;

    // 0x140b55761: mov rdx, r8
    rdx = v6242;

    // 0x140b55764: imul rdx, rax
    rdx = t115;

    // 0x140b55772: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4377;

    // 0x140b55776: imul rsi, rcx
    rsi = t116;

    // 0x140b5577d: imul rax, rcx
    rax = t117;

    // 0x140b55781: sub rcx, r8
    rcx = t118;

    // 0x140b55784: mov rdi, rcx
    rdi = v6276;

    // 0x140b55787: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2855;

    // 0x140b5578f: sub rdx, rdi
    rdx = v6253;

    // 0x140b55792: mov r10, qword ptr [rbp - 8]
    r10 = v4005;

    // 0x140b5579a: add rdx, rdi
    rdx = v6288;

    // 0x140b557aa: imul rdi, qword ptr [rbp - 0x98]
    rdi = t119;

    // 0x140b557b2: sub rdi, rdx
    rdi = v6323;

    // 0x140b557b5: sub rdi, r8
    rdi = t120;

    // 0x140b557b8: sub rsi, rdx
    rsi = v6261;

    // 0x140b557bb: sub rsi, r8
    rsi = t121;

    // 0x140b557be: sub rax, rdx
    rax = v6272;

    // 0x140b557c1: sub rax, r8
    rax = t122;

    // 0x140b557c4: add r8, rdx
    r8 = v6242;

    // 0x140b557c7: sub rcx, rdx
    rcx = v6276;

    // 0x140b557ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4334;

    // 0x140b557d2: add r8, rdi
    r8 = v6375;

    // 0x140b557d5: sub rsi, rdi
    rsi = v6351;

    // 0x140b557d8: sub rax, rdi
    rax = v6367;

    // 0x140b557db: sub rcx, rdi
    rcx = v6383;

    // 0x140b557e2: add r8, rsi
    r8 = v6397;

    // 0x140b557e5: sub rax, rsi
    rax = v6413;

    // 0x140b557e8: sub rcx, rsi
    rcx = v6421;

    // 0x140b557ef: add r8, rax
    r8 = v6433;

    // 0x140b557f2: sub rcx, rax
    rcx = v6449;

    // 0x140b557f5: or r12, r14
    r12 = v5683;

    // 0x140b557fc: mov rdi, r12
    rdi = v6477;

    // 0x140b557ff: add rcx, r8
    rcx = v6461;

    // 0x140b55806: mov rax, r10
    rax = v6300;

    // 0x140b55809: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4390;

    // 0x140b55830: add rax, rsi
    rax = v6511;

    // 0x140b55833: mov r14, r13
    r14 = v6090;

    // 0x140b55836: mov r12, r13
    r12 = v6090;

    // 0x140b55839: or r14, rdx
    r14 = v6391;

    // 0x140b5583c: mov r13, rdx
    r13 = v6391;

    // 0x140b55849: mov rdx, rsi
    rdx = v6511;

    // 0x140b55850: add rdx, r8
    rdx = v6554;

    // 0x140b55857: add rax, rdx
    rax = v6529;

    // 0x140b5585a: sub r8, rdx
    r8 = v6519;

    // 0x140b55861: add rcx, r8
    rcx = v6586;

    // 0x140b55868: add rax, rcx
    rax = v6570;

    // 0x140b5586b: sub r8, rcx
    r8 = v6578;

    // 0x140b55872: add r8, rax
    r8 = v6602;

    // 0x140b55883: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4498;

    // 0x140b5588a: mov rcx, rsi
    rcx = v6643;

    // 0x140b55894: mov r8, qword ptr [rbp - 0x38]
    r8 = v4403;

    // 0x140b55898: imul rax, r8
    rax = t123;

    // 0x140b5589c: sub r8, rsi
    r8 = v6658;

    // 0x140b5589f: mov rdx, r8
    rdx = v6664;

    // 0x140b558a6: sub rcx, rdx
    rcx = v6647;

    // 0x140b558ad: add rcx, rdx
    rcx = v6674;

    // 0x140b558b0: sub r15, rcx
    r15 = v5943;

    // 0x140b558b3: sub r15, rsi
    r15 = v6698;

    // 0x140b558b6: sub rax, rcx
    rax = v6660;

    // 0x140b558b9: sub rax, rsi
    rax = v6714;

    // 0x140b558c0: sub r8, rcx
    r8 = v6664;

    // 0x140b558c7: add rdx, r15
    rdx = v6740;

    // 0x140b558ca: sub rax, r15
    rax = v6722;

    // 0x140b558cd: sub r8, r15
    r8 = v6732;

    // 0x140b558d4: mov r15, r11
    r15 = v6128;

    // 0x140b558d7: add rdx, rax
    rdx = v6768;

    // 0x140b558da: sub r8, rax
    r8 = v6760;

    // 0x140b558e5: add r8, rdx
    r8 = v6774;

    // 0x140b558ec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4515;

    // 0x140b558f0: mov rax, rcx
    rax = v6824;

    // 0x140b55904: mov r11, rcx
    r11 = v6824;

    // 0x140b55911: and r8, r9
    r8 = v6850;

    // 0x140b5591e: mov rax, r11
    rax = v6848;

    // 0x140b5592f: or rcx, rax
    rcx = v6886;

    // 0x140b5593c: mov rdx, rcx
    rdx = v6924;

    // 0x140b5594d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4416;

    // 0x140b55954: imul rsi, r11
    rsi = t124;

    // 0x140b5595b: imul rax, r11
    rax = t125;

    // 0x140b5595f: sub r11, rcx
    r11 = v6941;

    // 0x140b55962: mov r8, r11
    r8 = v6958;

    // 0x140b55969: sub rdx, r8
    rdx = v6935;

    // 0x140b55970: add rdx, r8
    rdx = v6968;

    // 0x140b55981: sub r8, rdx
    r8 = v6994;

    // 0x140b55984: sub r8, rcx
    r8 = v7001;

    // 0x140b55994: sub rsi, rdx
    rsi = v6943;

    // 0x140b55997: sub rsi, rcx
    rsi = v7027;

    // 0x140b5599a: sub rax, rdx
    rax = v6954;

    // 0x140b5599d: sub rax, rcx
    rax = v7043;

    // 0x140b559a0: add rcx, rdx
    rcx = v6984;

    // 0x140b559a3: sub r11, rdx
    r11 = v6958;

    // 0x140b559aa: add rcx, r9
    rcx = v7075;

    // 0x140b559ad: sub rsi, r9
    rsi = v7035;

    // 0x140b559b0: sub rax, r9
    rax = v7051;

    // 0x140b559b3: sub r11, r9
    r11 = v7067;

    // 0x140b559ba: add rcx, rsi
    rcx = v7111;

    // 0x140b559bd: sub rax, rsi
    rax = v7095;

    // 0x140b559c0: sub r11, rsi
    r11 = v7103;

    // 0x140b559c7: add rcx, rax
    rcx = v7139;

    // 0x140b559ca: sub r11, rax
    r11 = v7131;

    // 0x140b559d1: add r11, rcx
    r11 = v7143;

    // 0x140b559d8: mov rcx, r10
    rcx = v6300;

    // 0x140b559db: mov rbx, r10
    rbx = v6300;

    // 0x140b559de: mov r12, qword ptr [rbp - 0x98]
    r12 = v4429;

    // 0x140b55a05: add rbx, r12
    rbx = v7186;

    // 0x140b55a12: imul rdi, r12
    rdi = t126;

    // 0x140b55a16: imul r12, rax
    r12 = t127;

    // 0x140b55a1a: mov r8, r10
    r8 = v6300;

    // 0x140b55a1d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4442;

    // 0x140b55a44: add r8, r9
    r8 = v7224;

    // 0x140b55a51: imul r10, r9
    r10 = t128;

    // 0x140b55a55: imul r9, rax
    r9 = t129;

    // 0x140b55a59: add rdi, r15
    rdi = v7214;

    // 0x140b55a64: add r10, r11
    r10 = v7252;

    // 0x140b55a6b: mov rax, rcx
    rax = v7182;

    // 0x140b55a6e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4455;

    // 0x140b55a83: imul rdx, rsi
    rdx = t130;

    // 0x140b55a95: add rdx, r13
    rdx = v7305;

    // 0x140b55aaa: add rax, rsi
    rax = v7297;

    // 0x140b55aad: imul rsi, rcx
    rsi = t131;

    // 0x140b55ab1: mov r14, qword ptr [rbp - 0x48]
    r14 = v4875;

    // 0x140b55ab5: sub r14, qword ptr [rbp - 0x10]
    r14 = v7345;

    // 0x140b55ab9: sub r15, rdi
    r15 = v7194;

    // 0x140b55abc: add r12, r15
    r12 = v7218;

    // 0x140b55abf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4743;

    // 0x140b55ac7: sub r15, r12
    r15 = v7355;

    // 0x140b55aca: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6488;

    // 0x140b55ad2: sub r11, r10
    r11 = v7232;

    // 0x140b55ad5: add r9, r11
    r9 = v7256;

    // 0x140b55adc: sub r11, r9
    r11 = v7391;

    // 0x140b55ae3: sub r13, rdx
    r13 = v7311;

    // 0x140b55ae6: add rsi, r13
    rsi = v7341;

    // 0x140b55aed: sub r13, rsi
    r13 = v7423;

    // 0x140b55af4: or rdi, rcx
    rdi = v7371;

    // 0x140b55afb: add r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x140b55aff: add rbx, qword ptr [rbp - 0x40]
    rbx = v7204;

    // 0x140b55b03: add rbx, r12
    rbx = v7474;

    // 0x140b55b06: add r15, rbx
    r15 = v7482;

    // 0x140b55b09: add r8, r10
    r8 = v7242;

    // 0x140b55b0c: add r8, r9
    r8 = v7498;

    // 0x140b55b0f: add r11, r8
    r11 = v7506;

    // 0x140b55b12: add rax, rdx
    rax = v7333;

    // 0x140b55b15: add rax, rsi
    rax = v7522;

    // 0x140b55b18: add r13, rax
    r13 = v7530;

    // 0x140b55b25: mov rax, qword ptr [rbp - 0xa8]
    rax = v4468;

    // 0x140b55b2c: imul rsi, rax
    rsi = t132;

    // 0x140b55b34: add rsi, rax
    rsi = v7548;

    // 0x140b55b37: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4481;

    // 0x140b55b3e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4875;

    // 0x140b55b42: sub rdx, rcx
    rdx = t133;

    // 0x140b55b45: mov rax, qword ptr [rbp - 0x28]
    rax = v2855;

    // 0x140b55b4e: or rax, qword ptr [rbp - 8]
    rax = v7587;

    // 0x140b55b52: imul rax, rdx
    rax = v7570;

    // 0x140b55b6b: sub rdx, rcx
    rdx = t134;

    // 0x140b55b6e: sub rdx, rax
    rdx = t135;

    // 0x140b55b76: add rdx, rax
    rdx = v7596;

    // 0x140b55b79: add rcx, rdx
    rcx = t136;

    // 0x140b55b7c: neg rdx
    rdx = t137;

    // 0x140b55b7f: mov r10, qword ptr [rbp - 0x30]
    r10 = v4574;

    // 0x140b55b83: or rdi, r10
    rdi = v7657;

    // 0x140b55b8a: add rdi, rcx
    rdi = v7641;

    // 0x140b55b8d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3983;

    // 0x140b55b9b: mov rax, qword ptr [rbp - 0x120]
    rax = v3867;

    // 0x140b55ba2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4362;

    // 0x140b55bce: mov r8, qword ptr [rbp - 0x88]
    r8 = v5874;

    // 0x140b55be1: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x140b55bec: mov r8, qword ptr [rbp - 0x68]
    r8 = v6204;

    // 0x140b55bf5: mov r8, qword ptr [rbp - 0x78]
    r8 = v6490;

    // 0x140b55bfe: mov r8, qword ptr [rbp - 0x60]
    r8 = v6622;

    // 0x140b55c07: mov r8, qword ptr [rbp - 0x38]
    r8 = v6805;

    // 0x140b55c10: mov r8, qword ptr [rbp - 0x18]
    r8 = v7163;

    // 0x140b55c50: or r9, r10
    r9 = v7878;

    // 0x140b55c53: imul r9, rdx
    r9 = v7695;

    // 0x140b55c6d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4743;

    // 0x140b55c75: sub rdx, rsi
    rdx = v7909;

    // 0x140b55c78: add r9, rsi
    r9 = v7917;

    // 0x140b55c88: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5580;

    // 0x140b55c93: add rsi, rdx
    rsi = v7949;

    // 0x140b55ca8: add rdx, qword ptr [rbp - 0x108]
    rdx = t138;

    // 0x140b55cb3: mov rax, r10
    rax = v7657;

    // 0x140b55cb6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5345;

    // 0x140b55cba: sub rdi, rdx
    rdi = v7998;

    // 0x140b55cc7: add rsi, rdi
    rsi = t139;

    // 0x140b55cca: add rdx, qword ptr [rbp - 0x90]
    rdx = v4362;

    // 0x140b55ce2: add rdi, rsi
    rdi = v8028;

    // 0x140b55cff: mov r8, qword ptr [rbp - 0x28]
    r8 = v2855;

    // 0x140b55d07: lea rdx, [r10 + rcx]
    rdx = v7717;

    // 0x140b55d10: sub r10, rdx
    r10 = v8073;

    // 0x140b55d1d: add rsi, r10
    rsi = v8091;

    // 0x140b55d25: sub r10, rsi
    r10 = v8083;

    // 0x140b55d32: lea rdi, [r10 + r9]
    rdi = v8113;

    // 0x140b55d3a: sub r10, rdi
    r10 = v8105;

    // 0x140b55d3d: add rcx, r10
    rcx = v7717;

    // 0x140b55d48: sub r10, rcx
    r10 = v8121;

    // 0x140b55d4b: add r9, r10
    r9 = v8113;

    // 0x140b55d52: sub r10, r9
    r10 = v8145;

    // 0x140b55d55: mov r11, r10
    r11 = v8165;

    // 0x140b55d58: mov r10, r9
    r10 = v8161;

    // 0x140b55d65: add r9, r11
    r9 = v8177;

    // 0x140b55d6d: add r8, qword ptr [rbp - 0xb8]
    r8 = v2966;

    // 0x140b55d74: add r8, rdx
    r8 = v8191;

    // 0x140b55d77: add r8, rsi
    r8 = v8199;

    // 0x140b55d7a: add r8, rdi
    r8 = v8207;

    // 0x140b55d7d: add r8, rcx
    r8 = v8215;

    // 0x140b55d80: add r8, r10
    r8 = v8223;

    // 0x140b55d83: add r8, r9
    r8 = v8231;

    // 0x140b55d9e: pop rbp
    rbp = v2057;

    // 0x140470fd5: mov rsp, r12
    rsp = v7734;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7747;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7760;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7773;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7786;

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
    r9 = v7799;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7466;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7490;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7514;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7538;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7558;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7670;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8297;

    // 0x14014ff7b: mov rax, rcx
    rax = v8291;

    // 0x14014ff88: mov r10, rsi
    r10 = v8425;

    // 0x14014ff8b: imul r10, r8
    r10 = t140;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8433;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t141;

    // 0x14014ff96: mov rcx, r10
    rcx = v8433;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t142;

    // 0x14014ff9d: shr rbx, cl
    rbx = t143;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8347;

    // 0x14014ffa3: xor rbx, r10
    rbx = t144;

    // 0x14014ffa6: imul rbx, r8
    rbx = t145;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t146;

    // 0x14014ffb1: or rax, r9
    rax = v8321;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t147;

    // 0x14014ffc9: neg rcx
    rcx = t148;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t149;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t150;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t151;

    // 0x14014fff8: imul rdx, rbx
    rdx = t152;

    // 0x140150003: sub r9, rdx
    r9 = t153;

    // 0x140150006: mov rdx, rax
    rdx = v8489;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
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
    *(uint8_t*)0x7fff001fee97 = t168;
    *(uint8_t*)0x7fff001fee96 = t169;
    *(uint8_t*)0x7fff001fee95 = t170;
    *(uint8_t*)0x7fff001fee94 = t171;
    *(uint8_t*)0x7fff001fee93 = t172;
    *(uint8_t*)0x7fff001fee92 = t173;
    *(uint8_t*)0x7fff001fee91 = t174;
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
    *(uint8_t*)0x7fff001feecf = t175;
    *(uint8_t*)0x7fff001feece = t176;
    *(uint8_t*)0x7fff001feecd = t177;
    *(uint8_t*)0x7fff001feecc = t178;
    *(uint8_t*)0x7fff001feecb = t179;
    *(uint8_t*)0x7fff001feeca = t180;
    *(uint8_t*)0x7fff001feec9 = t181;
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
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001fef2f = t189;
    *(uint8_t*)0x7fff001fef2e = t190;
    *(uint8_t*)0x7fff001fef2d = t191;
    *(uint8_t*)0x7fff001fef2c = t192;
    *(uint8_t*)0x7fff001fef2b = t193;
    *(uint8_t*)0x7fff001fef2a = t194;
    *(uint8_t*)0x7fff001fef29 = t195;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t196;
    *(uint8_t*)0x7fff001fef3e = t197;
    *(uint8_t*)0x7fff001fef3d = t198;
    *(uint8_t*)0x7fff001fef3c = t199;
    *(uint8_t*)0x7fff001fef3b = t200;
    *(uint8_t*)0x7fff001fef3a = t201;
    *(uint8_t*)0x7fff001fef39 = t202;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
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
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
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
    *(uint8_t*)0x7fff001fef97 = t217;
    *(uint8_t*)0x7fff001fef96 = t218;
    *(uint8_t*)0x7fff001fef95 = t219;
    *(uint8_t*)0x7fff001fef94 = t220;
    *(uint8_t*)0x7fff001fef93 = t221;
    *(uint8_t*)0x7fff001fef92 = t222;
    *(uint8_t*)0x7fff001fef91 = t223;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t224;
    *(uint8_t*)0x7fff001fef9e = t225;
    *(uint8_t*)0x7fff001fef9d = t226;
    *(uint8_t*)0x7fff001fef9c = t227;
    *(uint8_t*)0x7fff001fef9b = t228;
    *(uint8_t*)0x7fff001fef9a = t229;
    *(uint8_t*)0x7fff001fef99 = t230;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t231;
    *(uint8_t*)0x7fff001fefb6 = t232;
    *(uint8_t*)0x7fff001fefb5 = t233;
    *(uint8_t*)0x7fff001fefb4 = t234;
    *(uint8_t*)0x7fff001fefb3 = t235;
    *(uint8_t*)0x7fff001fefb2 = t236;
    *(uint8_t*)0x7fff001fefb1 = t237;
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

    // 0x14048fe51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fadfc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fadfda: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b54c2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b54c49: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140b54c97: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xf4a46c63e7604d0f;

    // 0x140b54caa: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xf4a46c63e7604d10;

    // 0x140b54cd0: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2938;

    // 0x140b54ce9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2966;

    // 0x140b54d1a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2888;

    // 0x140b54d25: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3060;

    // 0x140b54d50: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2855;

    // 0x140b54d68: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe0e10c7ad5545370;

    // 0x140b54d99: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140b54e16: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3160;

    // 0x140b54e24: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3397;

    // 0x140b54e57: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140b54e95: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3539;

    // 0x140b54f3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc5;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x4b;
    *(uint8_t*)0x7fff001fed1a = 0xb5;
    *(uint8_t*)0x7fff001fed19 = 0x59;
    *(uint64_t*)0x7fff001fed18 = v3728;

    // 0x140b54f86: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x66;
    *(uint8_t*)0x7fff001fed0e = 0x7;
    *(uint8_t*)0x7fff001fed0d = 0x2b;
    *(uint8_t*)0x7fff001fed0c = 0x14;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0xc4;
    *(uint8_t*)0x7fff001fed09 = 0xf1;
    *(uint64_t*)0x7fff001fed08 = v3810;

    // 0x140b54fa2: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3836;

    // 0x140b54fc2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xac;
    *(uint8_t*)0x7fff001fed16 = 0x19;
    *(uint8_t*)0x7fff001fed15 = 0x24;
    *(uint8_t*)0x7fff001fed14 = 0x74;
    *(uint8_t*)0x7fff001fed13 = 0x11;
    *(uint8_t*)0x7fff001fed12 = 0xe8;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v3867;

    // 0x140b55024: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xca;
    *(uint8_t*)0x7fff001fed26 = 0x7b;
    *(uint8_t*)0x7fff001fed25 = 0x8c;
    *(uint8_t*)0x7fff001fed24 = 0x49;
    *(uint8_t*)0x7fff001fed23 = 0xa1;
    *(uint8_t*)0x7fff001fed22 = 0xb4;
    *(uint8_t*)0x7fff001fed21 = 0xf7;
    *(uint64_t*)0x7fff001fed20 = v3983;

    // 0x140b55038: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4005;

    // 0x140b55131: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4288;

    // 0x140b55156: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4334;

    // 0x140b5516a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x50;
    *(uint8_t*)0x7fff001feda6 = 0x1d;
    *(uint8_t*)0x7fff001feda5 = 0xa7;
    *(uint8_t*)0x7fff001feda4 = 0xe7;
    *(uint8_t*)0x7fff001feda3 = 0x73;
    *(uint8_t*)0x7fff001feda2 = 0xf2;
    *(uint8_t*)0x7fff001feda1 = 0x7e;
    *(uint64_t*)0x7fff001feda0 = v4362;

    // 0x140b55179: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t238;
    *(uint8_t*)0x7fff001fedbe = t239;
    *(uint8_t*)0x7fff001fedbd = t240;
    *(uint8_t*)0x7fff001fedbc = t241;
    *(uint8_t*)0x7fff001fedbb = t242;
    *(uint8_t*)0x7fff001fedba = t243;
    *(uint8_t*)0x7fff001fedb9 = t244;
    *(uint64_t*)0x7fff001fedb8 = v4377;

    // 0x140b55181: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4390;

    // 0x140b5518c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v4403;

    // 0x140b55197: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t252;
    *(uint8_t*)0x7fff001fed4e = t253;
    *(uint8_t*)0x7fff001fed4d = t254;
    *(uint8_t*)0x7fff001fed4c = t255;
    *(uint8_t*)0x7fff001fed4b = t256;
    *(uint8_t*)0x7fff001fed4a = t257;
    *(uint8_t*)0x7fff001fed49 = t258;
    *(uint64_t*)0x7fff001fed48 = v4416;

    // 0x140b551a5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t259;
    *(uint8_t*)0x7fff001fed9e = t260;
    *(uint8_t*)0x7fff001fed9d = t261;
    *(uint8_t*)0x7fff001fed9c = t262;
    *(uint8_t*)0x7fff001fed9b = t263;
    *(uint8_t*)0x7fff001fed9a = t264;
    *(uint8_t*)0x7fff001fed99 = t265;
    *(uint64_t*)0x7fff001fed98 = v4429;

    // 0x140b551b3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t266;
    *(uint8_t*)0x7fff001fed3e = t267;
    *(uint8_t*)0x7fff001fed3d = t268;
    *(uint8_t*)0x7fff001fed3c = t269;
    *(uint8_t*)0x7fff001fed3b = t270;
    *(uint8_t*)0x7fff001fed3a = t271;
    *(uint8_t*)0x7fff001fed39 = t272;
    *(uint64_t*)0x7fff001fed38 = v4442;

    // 0x140b551c1: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t273;
    *(uint8_t*)0x7fff001fed46 = t274;
    *(uint8_t*)0x7fff001fed45 = t275;
    *(uint8_t*)0x7fff001fed44 = t276;
    *(uint8_t*)0x7fff001fed43 = t277;
    *(uint8_t*)0x7fff001fed42 = t278;
    *(uint8_t*)0x7fff001fed41 = t279;
    *(uint64_t*)0x7fff001fed40 = v4455;

    // 0x140b551cf: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t280;
    *(uint8_t*)0x7fff001fed8e = t281;
    *(uint8_t*)0x7fff001fed8d = t282;
    *(uint8_t*)0x7fff001fed8c = t283;
    *(uint8_t*)0x7fff001fed8b = t284;
    *(uint8_t*)0x7fff001fed8a = t285;
    *(uint8_t*)0x7fff001fed89 = t286;
    *(uint64_t*)0x7fff001fed88 = v4468;

    // 0x140b551dd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t287;
    *(uint8_t*)0x7fff001fed36 = t288;
    *(uint8_t*)0x7fff001fed35 = t289;
    *(uint8_t*)0x7fff001fed34 = t290;
    *(uint8_t*)0x7fff001fed33 = t291;
    *(uint8_t*)0x7fff001fed32 = t292;
    *(uint8_t*)0x7fff001fed31 = t293;
    *(uint64_t*)0x7fff001fed30 = v4481;

    // 0x140b551f5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4498;

    // 0x140b5520e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4515;

    // 0x140b5524e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4574;

    // 0x140b5525c: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t294;
    *(uint8_t*)0x7fff001fed2e = t295;
    *(uint8_t*)0x7fff001fed2d = t296;
    *(uint8_t*)0x7fff001fed2c = t297;
    *(uint8_t*)0x7fff001fed2b = t298;
    *(uint8_t*)0x7fff001fed2a = t299;
    *(uint8_t*)0x7fff001fed29 = t300;
    *(uint64_t*)0x7fff001fed28 = v4603;

    // 0x140b55266: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4332;

    // 0x140b55271: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4351;

    // 0x140b552a9: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4686;

    // 0x140b552be: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4712;

    // 0x140b552d6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4743;

    // 0x140b552e7: mov r13d, eax
    *(bytes<0>*)<sym> = t301;

    // 0x140b552ea: and r13d, edi
    *(bytes<0>*)<sym> = t302;

    // 0x140b552ed: lea r11d, [r14 + rax]
    *(bytes<0>*)<sym> = t301;

    // 0x140b552f1: and r11d, edi
    *(bytes<0>*)<sym> = t303;

    // 0x140b55302: mov edx, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x140b55304: and edx, edi
    *(bytes<0>*)<sym> = t305;

    // 0x140b55309: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b55313: add ecx, r14d
    *(bytes<0>*)<sym> = t304;

    // 0x140b55316: and edi, ecx
    *(bytes<0>*)<sym> = t306;

    // 0x140b5532d: add eax, ecx
    *(bytes<0>*)<sym> = t307;

    // 0x140b55331: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b55348: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4919;

    // 0x140b5534e: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b553a6: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5037;

    // 0x140b5546e: cmp r14, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x140b554b0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t309;
    *(uint8_t*)0x7fff001fedb6 = t310;
    *(uint8_t*)0x7fff001fedb5 = t311;
    *(uint8_t*)0x7fff001fedb4 = t312;
    *(uint8_t*)0x7fff001fedb3 = t313;
    *(uint8_t*)0x7fff001fedb2 = t314;
    *(uint8_t*)0x7fff001fedb1 = t315;
    *(uint64_t*)0x7fff001fedb0 = v5345;

    // 0x140b55588: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4875;

    // 0x140b555b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x67f48a5104e3aa75;

    // 0x140b5565c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x50;
    *(uint8_t*)0x7fff001fedae = 0x1d;
    *(uint8_t*)0x7fff001fedad = 0xa7;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0x73;
    *(uint8_t*)0x7fff001fedaa = 0xf2;
    *(uint8_t*)0x7fff001feda9 = 0x7e;
    *(uint64_t*)0x7fff001feda8 = v5874;

    // 0x140b5571a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5580;

    // 0x140b5572b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5683;

    // 0x140b55732: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6204;

    // 0x140b55802: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t316;
    *(uint8_t*)0x7fff001fedbe = t317;
    *(uint8_t*)0x7fff001fedbd = t318;
    *(uint8_t*)0x7fff001fedbc = t319;
    *(uint8_t*)0x7fff001fedbb = t320;
    *(uint8_t*)0x7fff001fedba = t321;
    *(uint8_t*)0x7fff001fedb9 = t322;
    *(uint64_t*)0x7fff001fedb8 = v6490;

    // 0x140b55875: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6622;

    // 0x140b558e1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6488;

    // 0x140b558e8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6805;

    // 0x140b55916: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b55924: cmp r8, rax
    *(bytes<0>*)<sym> = v6852;

    // 0x140b559d4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7163;

    // 0x140b55a60: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7268;

    // 0x140b55bdd: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x11;
    *(uint8_t*)0x7fff001fee26 = 0x18;
    *(uint8_t*)0x7fff001fee25 = 0x31;
    *(uint8_t*)0x7fff001fee24 = 0xcb;
    *(uint8_t*)0x7fff001fee23 = 0x93;
    *(uint8_t*)0x7fff001fee22 = 0xd6;
    *(uint8_t*)0x7fff001fee21 = 0xb6;
    *(uint64_t*)0x7fff001fee20 = v7721;

    // 0x140b55be8: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x31;
    *(uint8_t*)0x7fff001fee44 = 0xcb;
    *(uint8_t*)0x7fff001fee43 = 0x93;
    *(uint8_t*)0x7fff001fee42 = 0xd6;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v7721;

    // 0x140b55bf0: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7747;

    // 0x140b55bf9: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v7760;

    // 0x140b55c02: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7773;

    // 0x140b55c0b: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7786;

    // 0x140b55c14: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7799;

    // 0x140b55c1c: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7466;

    // 0x140b55c24: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v7490;

    // 0x140b55c2c: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
    *(uint64_t*)0x7fff001fef40 = v7514;

    // 0x140b55c34: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
    *(uint64_t*)0x7fff001fef60 = v7538;

    // 0x140b55c3c: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v7558;

    // 0x140b55c44: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
    *(uint64_t*)0x7fff001fefb0 = v7670;

    // 0x140b55c96: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7963;

    // 0x140b55ce5: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v8040;

    // 0x140470fd8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140470fdd;

    // 0x140470fe5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140470fe9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8303;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t365;
    *(uint8_t*)0x7fff001fefee = t366;
    *(uint8_t*)0x7fff001fefed = t367;
    *(uint8_t*)0x7fff001fefec = t368;
    *(uint8_t*)0x7fff001fefeb = t369;
    *(uint8_t*)0x7fff001fefea = t370;
    *(uint8_t*)0x7fff001fefe9 = t371;
    *(uint64_t*)0x7fff001fefe8 = v8311;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t372;
    *(uint8_t*)0x7fff001fefe6 = t373;
    *(uint8_t*)0x7fff001fefe5 = t374;
    *(uint8_t*)0x7fff001fefe4 = t375;
    *(uint8_t*)0x7fff001fefe3 = t376;
    *(uint8_t*)0x7fff001fefe2 = t377;
    *(uint8_t*)0x7fff001fefe1 = t378;
    *(uint64_t*)0x7fff001fefe0 = v8343;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v8341;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x19c44ba9e536dcd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
