# Devirtualized pseudocode — chain bdll_1803fe00b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe00b` |
| seed | `0x4a9221f22e0dc9b3` |
| insns_emulated | `4000` |
| expected_insns | `8098` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ae8127` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3508 |
| raw mem_writes | 2594 |
| stmts after lifting | 6102 |
| constant-only writes before fold | 5018 |
| constant-only writes after fold  | 5018 |
| byte-stores coalesced | 327 |
| stmts killed by DCE | 3545 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xb39cb1ad3bb7152f
   rcx = 0x1
   rdx = 0x3ff
   r12 = 0x2d88
   r13 = 0x1
   rsp = 0x7fff001fe9d0
   rip = 0x180ae812b
```

## CSE common sub-expressions

```
    t1 = (v2905 * v2833)
    t2 = (v2907 - v2911)
    t3 = (v2913 + v2897)
    t4 = (v2929 + v2921)
    t5 = (v4051 ^ v4049)
    t6 = (v4053 * v4049)
    t7 = (v4064 >> 0x3c)
    t8 = (v4073 >> 0x20)
    t9 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t10 = (v4082 ^ v4060)
   t11 = (v4089 * v4049)
   t12 = (v4102 ^ v4100)
   t13 = (v4104 * v4100)
   t14 = (v4115 >> 0x3c)
   t15 = (v4124 >> 0x20)
   t16 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t17 = (v4133 ^ v4111)
   t18 = (v4140 * v4100)
   t19 = (v4096 ^ v4147)
   t20 = (v4160 ^ v4151)
   t21 = (v4171 ^ v4169)
   t22 = (v4184 * v4169)
   t23 = (v4195 >> 0x3c)
   t24 = (v4204 >> 0x20)
   t25 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t26 = (v4213 ^ v4191)
   t27 = (v4220 * v4169)
   t28 = (v4227 ^ v4158)
   t29 = (v4253 ^ v4251)
   t30 = (v4255 * v4251)
   t31 = (v4266 >> 0x3c)
   t32 = (v4275 >> 0x20)
   t33 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t34 = (v4291 ^ v4231)
   t35 = (v4293 | v4162)
   t36 = (v4284 ^ v4262)
   t37 = (v4307 * v4251)
   t38 = (v4314 ^ v4238)
   t39 = (v4325 ^ v4318)
   t40 = (v4327 | v4300)
   t41 = concat(0x0, ((v4370 == 1) ? 0x1 : 0x0))
   t42 = (v4389 * v4374)
   t43 = (v4402 ^ v4400)
   t44 = (v4404 * v4400)
   t45 = (v4415 >> 0x3c)
   t46 = (v4424 >> 0x20)
   t47 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t48 = zext<?>(v4440)
   t49 = (v4433 ^ v4411)
   t50 = (v4459 * v4400)
   t51 = (v4472 ^ v4470)
   t52 = (v4474 * v4470)
   t53 = (v4485 >> 0x3c)
   t54 = (v4494 >> 0x20)
   t55 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t56 = (v4503 ^ v4481)
   t57 = (v4510 * v4470)
   t58 = (v4466 ^ v4517)
   t59 = concat(0x6ceed3df897724, ((v4547 == 1) ? 0x1 : 0x0))
   t60 = (v4557 ^ v4555)
   t61 = (v4559 * v4555)
   t62 = (v4570 >> 0x3c)
   t63 = (v4579 >> 0x20)
   t64 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t65 = (v4588 ^ v4566)
   t66 = (v4595 * v4555)
   t67 = (v4602 ^ v4517)
   t68 = concat(extract<63:8>(v4606), ((v4621 == 1) ? 0x1 : 0x0))
   t69 = (v4396 ^ v4629)
   t70 = (v4631 * v4629)
   t71 = (v4642 >> 0x3c)
   t72 = (v4651 >> 0x20)
   t73 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t74 = (v4660 ^ v4638)
   t75 = (v4667 * v4629)
   t76 = (v4674 ^ v4517)
   t77 = zext<?>(v4685)
   t78 = concat(extract<63:8>(v4686), (((v4621 == 1) ? 0x1 : 0x0) & ((v4547 == 1) ? 0x1 : 0x0)))
   t79 = concat(0x6ceed3df897724, ((v4703 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v4686), ((((v4621 == 1) ? 0x1 : 0x0) & ((v4547 == 1) ? 0x1 : 0x0)) & ((v4703 == 1) ? 0x1 : 0x0)))
   t81 = zext<?>(v4733)
   t82 = (v4789 | v4441)
   t83 = (v4796 | v3952)
   t84 = (v4718 | v4814)
   t85 = (v4832 | v4008)
   t86 = (v4853 * v4846)
   t87 = (v4859 + v4855)
   t88 = (v4869 * v4846)
   t89 = (v4890 + v4871)
   t90 = (v20944 ^ v20942)
   t91 = (v20946 * v20942)
   t92 = (v20957 >> 0x3c)
   t93 = (v20966 >> 0x20)
   t94 = (v20968 >> (zext<64>(extract<7:0>(v20959)) & 0x3f))
   t95 = concat(0xb26b9a933988b5, ((v4547 == 1) ? 0x1 : 0x0))
   t96 = concat(0xb26b9a933988b5, (((v4547 == 1) ? 0x1 : 0x0) & ((v4703 == 1) ? 0x1 : 0x0)))
   t97 = concat(0xb26b9a933988b5, ((((v4547 == 1) ? 0x1 : 0x0) & ((v4703 == 1) ? 0x1 : 0x0)) & ((v4621 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((v4547 == 1) ? 0x1 : 0x0) & ((v4703 == 1) ? 0x1 : 0x0)) & ((v4621 == 1) ? 0x1 : 0x0)))
   t99 = (v21333 ^ v20953)
  t100 = (v21335 * v21342)
  t101 = (v21344 ^ v4158)
  t102 = (v21355 - v21325)
  t103 = (v21398 - v21378)
  t104 = (v21406 - v21394)
  t105 = (v21422 + v21414)
  t106 = (v21424 * v4441)
  t107 = (v21394 + v21440)
  t108 = (v21432 - v21444)
  t109 = (v21454 + v21446)
  t110 = (v21500 - v21440)
  t111 = (v21528 + v21520)
  t112 = (v21546 + v21444)
  t113 = (v21595 * v21597)
  t114 = zext<?>(v21662)
  t115 = extract<63:56>(v2059)
  t116 = extract<55:48>(v2059)
  t117 = extract<47:40>(v2059)
  t118 = extract<39:32>(v2059)
  t119 = extract<31:24>(v2059)
  t120 = extract<23:16>(v2059)
  t121 = extract<15:8>(v2059)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2056)
  t130 = extract<55:48>(v2056)
  t131 = extract<47:40>(v2056)
  t132 = extract<39:32>(v2056)
  t133 = extract<31:24>(v2056)
  t134 = extract<23:16>(v2056)
  t135 = extract<15:8>(v2056)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = extract<63:56>(v2055)
  t151 = extract<55:48>(v2055)
  t152 = extract<47:40>(v2055)
  t153 = extract<39:32>(v2055)
  t154 = extract<31:24>(v2055)
  t155 = extract<23:16>(v2055)
  t156 = extract<15:8>(v2055)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2247)
  t172 = extract<55:48>(v2247)
  t173 = extract<47:40>(v2247)
  t174 = extract<39:32>(v2247)
  t175 = extract<31:24>(v2247)
  t176 = extract<23:16>(v2247)
  t177 = extract<15:8>(v2247)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2833)
  t200 = extract<55:48>(v2833)
  t201 = extract<47:40>(v2833)
  t202 = extract<39:32>(v2833)
  t203 = extract<31:24>(v2833)
  t204 = extract<23:16>(v2833)
  t205 = extract<15:8>(v2833)
  t206 = extract<63:56>(v4047)
  t207 = extract<55:48>(v4047)
  t208 = extract<47:40>(v4047)
  t209 = extract<39:32>(v4047)
  t210 = extract<31:24>(v4047)
  t211 = extract<23:16>(v4047)
  t212 = extract<15:8>(v4047)
  t213 = extract<63:56>(v4158)
  t214 = extract<55:48>(v4158)
  t215 = extract<47:40>(v4158)
  t216 = extract<39:32>(v4158)
  t217 = extract<31:24>(v4158)
  t218 = extract<23:16>(v4158)
  t219 = extract<15:8>(v4158)
  t220 = extract<63:56>(v4374)
  t221 = extract<55:48>(v4374)
  t222 = extract<47:40>(v4374)
  t223 = extract<39:32>(v4374)
  t224 = extract<31:24>(v4374)
  t225 = extract<23:16>(v4374)
  t226 = extract<15:8>(v4374)
  t227 = (0x1 & extract<31:0>(v4372))
  t228 = extract<63:56>(v4441)
  t229 = extract<55:48>(v4441)
  t230 = extract<47:40>(v4441)
  t231 = extract<39:32>(v4441)
  t232 = extract<31:24>(v4440)
  t233 = extract<23:16>(v4440)
  t234 = extract<15:8>(v4440)
  t235 = (v4532 - v4539)
  t236 = (v4606 - v4613)
  t237 = extract<31:0>(v4623)
  t238 = (v4678 - v4695)
  t239 = ((((v4621 == 1) ? 0x1 : 0x0) & ((v4547 == 1) ? 0x1 : 0x0)) & ((v4703 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v4732)
  t241 = extract<63:56>(v4796)
  t242 = extract<55:48>(v4796)
  t243 = extract<47:40>(v4796)
  t244 = extract<39:32>(v4796)
  t245 = extract<31:24>(v4796)
  t246 = extract<23:16>(v4796)
  t247 = extract<15:8>(v4796)
  t248 = extract<63:56>(v4814)
  t249 = extract<55:48>(v4814)
  t250 = extract<47:40>(v4814)
  t251 = extract<39:32>(v4814)
  t252 = extract<31:24>(v4814)
  t253 = extract<23:16>(v4814)
  t254 = extract<15:8>(v4814)
  t255 = extract<63:56>(v4964)
  t256 = extract<55:48>(v4964)
  t257 = extract<47:40>(v4964)
  t258 = extract<39:32>(v4964)
  t259 = extract<31:24>(v4964)
  t260 = extract<23:16>(v4964)
  t261 = extract<15:8>(v4964)
  t262 = extract<63:56>(v5003)
  t263 = extract<55:48>(v5003)
  t264 = extract<47:40>(v5003)
  t265 = extract<39:32>(v5003)
  t266 = extract<31:24>(v5003)
  t267 = extract<23:16>(v5003)
  t268 = extract<15:8>(v5003)
  t269 = extract<63:56>(v5016)
  t270 = extract<55:48>(v5016)
  t271 = extract<47:40>(v5016)
  t272 = extract<39:32>(v5016)
  t273 = extract<31:24>(v5016)
  t274 = extract<23:16>(v5016)
  t275 = extract<15:8>(v5016)
  t276 = extract<63:56>(v5042)
  t277 = extract<55:48>(v5042)
  t278 = extract<47:40>(v5042)
  t279 = extract<39:32>(v5042)
  t280 = extract<31:24>(v5042)
  t281 = extract<23:16>(v5042)
  t282 = extract<15:8>(v5042)
  t283 = extract<63:56>(v5055)
  t284 = extract<55:48>(v5055)
  t285 = extract<47:40>(v5055)
  t286 = extract<39:32>(v5055)
  t287 = extract<31:24>(v5055)
  t288 = extract<23:16>(v5055)
  t289 = extract<15:8>(v5055)
  t290 = extract<63:56>(v5068)
  t291 = extract<55:48>(v5068)
  t292 = extract<47:40>(v5068)
  t293 = extract<39:32>(v5068)
  t294 = extract<31:24>(v5068)
  t295 = extract<23:16>(v5068)
  t296 = extract<15:8>(v5068)
  t297 = extract<63:56>(v5081)
  t298 = extract<55:48>(v5081)
  t299 = extract<47:40>(v5081)
  t300 = extract<39:32>(v5081)
  t301 = extract<31:24>(v5081)
  t302 = extract<23:16>(v5081)
  t303 = extract<15:8>(v5081)
  t304 = extract<63:56>(v20975)
  t305 = extract<55:48>(v20975)
  t306 = extract<47:40>(v20975)
  t307 = extract<39:32>(v20975)
  t308 = extract<31:24>(v20975)
  t309 = extract<23:16>(v20975)
  t310 = extract<15:8>(v20975)
  t311 = ((((v4547 == 1) ? 0x1 : 0x0) & ((v4703 == 1) ? 0x1 : 0x0)) & ((v4621 == 1) ? 0x1 : 0x0))
  t312 = extract<31:0>(v21060)
  t313 = extract<63:56>(v21348)
  t314 = extract<55:48>(v21348)
  t315 = extract<47:40>(v21348)
  t316 = extract<39:32>(v21348)
  t317 = extract<31:24>(v21348)
  t318 = extract<23:16>(v21348)
  t319 = extract<15:8>(v21348)
  t320 = extract<63:56>(v21576)
  t321 = extract<55:48>(v21576)
  t322 = extract<47:40>(v21576)
  t323 = extract<39:32>(v21576)
  t324 = extract<31:24>(v21576)
  t325 = extract<23:16>(v21576)
  t326 = extract<15:8>(v21576)
  t327 = extract<63:56>(v21607)
  t328 = extract<55:48>(v21607)
  t329 = extract<47:40>(v21607)
  t330 = extract<39:32>(v21607)
  t331 = extract<31:24>(v21607)
  t332 = extract<23:16>(v21607)
  t333 = extract<15:8>(v21607)
  t334 = zext<?>(v21071)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016e14d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ae46d9: mov rbp, rsp
    rbp = v2809;

    // 0x180ae46dc: sub rsp, 0x460
    rsp = 0x7fff001fe9d0;

    // 0x180ae46e3: mov r13, r12
    r13 = v2673;

    // 0x180ae46e6: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ae46f2: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180ae46fa: mov r12, qword ptr [r12 + 0x1b0]
    r12 = v2770;

    // 0x180ae4714: mov r8, rcx
    r8 = v2867;

    // 0x180ae4739: add rcx, rax
    rcx = v2890;

    // 0x180ae4746: imul rdx, rsi
    rdx = t1;

    // 0x180ae4751: sub rdx, rax
    rdx = t2;

    // 0x180ae4754: add rdx, rcx
    rdx = t3;

    // 0x180ae4761: add rax, rdx
    rax = t4;

    // 0x180ae4764: mov r10, rax
    r10 = v2931;

    // 0x180ae477f: mov rdi, rax
    rdi = v2943;

    // 0x180ae4782: xor rdi, rsi
    rdi = v2947;

    // 0x180ae4789: mov rcx, rdi
    rcx = v2958;

    // 0x180ae4790: mov rdx, rdi
    rdx = v2958;

    // 0x180ae47b3: mov rdi, rax
    rdi = v2943;

    // 0x180ae47b6: mov r8, rax
    r8 = v2943;

    // 0x180ae47b9: xor rdi, rsi
    rdi = v3013;

    // 0x180ae47c0: mov rcx, rdi
    rcx = v3026;

    // 0x180ae47c7: mov rax, rdi
    rax = v3026;

    // 0x180ae47f2: mov rdi, r8
    rdi = v3017;

    // 0x180ae47f5: mov r10, r8
    r10 = v3017;

    // 0x180ae47ff: xor rdi, rdx
    rdi = v3082;

    // 0x180ae4806: mov rcx, rdi
    rcx = v3106;

    // 0x180ae480d: mov r8, rdi
    r8 = v3106;

    // 0x180ae484f: mov rsi, r10
    rsi = v3086;

    // 0x180ae4852: xor rsi, rdx
    rsi = v3198;

    // 0x180ae4859: mov rcx, rsi
    rcx = v3209;

    // 0x180ae4860: mov rdi, rsi
    rdi = v3209;

    // 0x180ae4896: mov rsi, r9
    rsi = v2846;

    // 0x180ae4899: xor rsi, rdx
    rsi = v3284;

    // 0x180ae48a0: mov rcx, rsi
    rcx = v3295;

    // 0x180ae48a7: mov rax, rsi
    rax = v3295;

    // 0x180ae48c2: mov rsi, r9
    rsi = v2846;

    // 0x180ae48c5: xor rsi, rdx
    rsi = v3335;

    // 0x180ae48cc: mov rcx, rsi
    rcx = v3346;

    // 0x180ae48d3: mov r8, rsi
    r8 = v3346;

    // 0x180ae4913: mov r8, r9
    r8 = v2846;

    // 0x180ae4916: mov r10, r9
    r10 = v2846;

    // 0x180ae4920: xor r8, rsi
    r8 = v3442;

    // 0x180ae4927: mov rcx, r8
    rcx = v3466;

    // 0x180ae492e: mov r9, r8
    r9 = v3466;

    // 0x180ae496d: mov r8, r10
    r8 = v3446;

    // 0x180ae4970: xor r8, rdi
    r8 = v3558;

    // 0x180ae4977: mov rcx, r8
    rcx = v3569;

    // 0x180ae497e: mov r9, r8
    r9 = v3569;

    // 0x180ae49c8: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180ae49d9: mov r8, rcx
    r8 = v3676;

    // 0x180ae49dc: mov r15, rcx
    r15 = v3676;

    // 0x180ae49e6: mov rcx, r8
    rcx = v3691;

    // 0x180ae49ed: mov r9, r8
    r9 = v3691;

    // 0x180ae4a04: mov r14, r15
    r14 = v3682;

    // 0x180ae4a0e: mov rcx, r14
    rcx = v3738;

    // 0x180ae4a15: mov r8, r14
    r8 = v3738;

    // 0x180ae4a37: mov r11, r15
    r11 = v3682;

    // 0x180ae4a48: mov rcx, r11
    rcx = v3811;

    // 0x180ae4a4f: mov r14, r11
    r14 = v3811;

    // 0x180ae4a56: shr r14, cl
    r14 = v3826;

    // 0x180ae4a8a: mov r11, r15
    r11 = v3682;

    // 0x180ae4a94: mov rcx, r11
    rcx = v3894;

    // 0x180ae4a9b: mov r14, r11
    r14 = v3894;

    // 0x180ae4b03: mov r14, r8
    r14 = v4043;

    // 0x180ae4b06: mov rax, qword ptr [r13 + 0xb8]
    rax = v2054;

    // 0x180ae4b17: mov r10, rax
    r10 = v4047;

    // 0x180ae4b1a: xor r10, r8
    r10 = t5;

    // 0x180ae4b1d: imul r10, r8
    r10 = t6;

    // 0x180ae4b21: mov rcx, r10
    rcx = v4060;

    // 0x180ae4b24: shr rcx, 0x3c
    rcx = t7;

    // 0x180ae4b28: mov r9, r10
    r9 = v4060;

    // 0x180ae4b2b: shr r9, 0x20
    r9 = t8;

    // 0x180ae4b2f: shr r9, cl
    r9 = t9;

    // 0x180ae4b32: xor r9, r10
    r9 = t10;

    // 0x180ae4b35: imul r9, r8
    r9 = t11;

    // 0x180ae4b43: mov r10, rax
    r10 = v4047;

    // 0x180ae4b46: xor r10, r8
    r10 = t12;

    // 0x180ae4b49: imul r10, r8
    r10 = t13;

    // 0x180ae4b4d: mov rcx, r10
    rcx = v4111;

    // 0x180ae4b50: shr rcx, 0x3c
    rcx = t14;

    // 0x180ae4b54: mov r11, r10
    r11 = v4111;

    // 0x180ae4b57: shr r11, 0x20
    r11 = t15;

    // 0x180ae4b5b: shr r11, cl
    r11 = t16;

    // 0x180ae4b5e: xor r11, r10
    r11 = t17;

    // 0x180ae4b61: imul r11, r8
    r11 = t18;

    // 0x180ae4b65: xor r9, r11
    r9 = t19;

    // 0x180ae4b68: mov rbx, r11
    rbx = v4147;

    // 0x180ae4b75: xor r8, r9
    r8 = t20;

    // 0x180ae4b82: mov r11, rax
    r11 = v4047;

    // 0x180ae4b8c: xor r11, r10
    r11 = t21;

    // 0x180ae4b8f: imul r11, r10
    r11 = t22;

    // 0x180ae4b93: mov rcx, r11
    rcx = v4191;

    // 0x180ae4b96: shr rcx, 0x3c
    rcx = t23;

    // 0x180ae4b9a: mov r9, r11
    r9 = v4191;

    // 0x180ae4b9d: shr r9, 0x20
    r9 = t24;

    // 0x180ae4ba1: shr r9, cl
    r9 = t25;

    // 0x180ae4ba4: xor r9, r11
    r9 = t26;

    // 0x180ae4ba7: imul r9, r10
    r9 = t27;

    // 0x180ae4bab: xor r9, rbx
    r9 = t28;

    // 0x180ae4bae: mov r15, rbx
    r15 = v4158;

    // 0x180ae4bc2: mov r11, rax
    r11 = v4047;

    // 0x180ae4bc5: xor r11, r10
    r11 = t29;

    // 0x180ae4bc8: imul r11, r10
    r11 = t30;

    // 0x180ae4bcc: mov rcx, r11
    rcx = v4262;

    // 0x180ae4bcf: shr rcx, 0x3c
    rcx = t31;

    // 0x180ae4bd3: mov rbx, r11
    rbx = v4262;

    // 0x180ae4bd6: shr rbx, 0x20
    rbx = t32;

    // 0x180ae4bda: shr rbx, cl
    rbx = t33;

    // 0x180ae4be7: xor rcx, r9
    rcx = t34;

    // 0x180ae4bea: or rcx, r8
    rcx = t35;

    // 0x180ae4bed: xor rbx, r11
    rbx = t36;

    // 0x180ae4bf0: imul rbx, r10
    rbx = t37;

    // 0x180ae4bf4: xor rbx, r15
    rbx = t38;

    // 0x180ae4c01: xor r9, rbx
    r9 = t39;

    // 0x180ae4c04: mov rax, r12
    rax = v2848;

    // 0x180ae4c10: mov r12, r14
    r12 = v4045;

    // 0x180ae4c19: or r9, rcx
    r9 = t40;

    // 0x180ae4c1c: sete r8b
    r8 = t41;

    // 0x180ae4c20: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x180ae4c3b: imul r9, rcx
    r9 = t42;

    // 0x180ae4c49: mov r14, r9
    r14 = v4396;

    // 0x180ae4c4c: xor r14, r10
    r14 = t43;

    // 0x180ae4c4f: imul r14, r10
    r14 = t44;

    // 0x180ae4c53: mov rcx, r14
    rcx = v4411;

    // 0x180ae4c56: shr rcx, 0x3c
    rcx = t45;

    // 0x180ae4c5a: mov r11, r14
    r11 = v4411;

    // 0x180ae4c5d: shr r11, 0x20
    r11 = t46;

    // 0x180ae4c61: shr r11, cl
    r11 = t47;

    // 0x180ae4c64: and r12d, r8d
    r12 = t48;

    // 0x180ae4c6e: xor r11, r14
    r11 = t49;

    // 0x180ae4c71: imul r11, r10
    r11 = t50;

    // 0x180ae4c7f: mov r14, r9
    r14 = v4396;

    // 0x180ae4c82: xor r14, r8
    r14 = t51;

    // 0x180ae4c85: imul r14, r8
    r14 = t52;

    // 0x180ae4c89: mov rcx, r14
    rcx = v4481;

    // 0x180ae4c8c: shr rcx, 0x3c
    rcx = t53;

    // 0x180ae4c90: mov r10, r14
    r10 = v4481;

    // 0x180ae4c93: shr r10, 0x20
    r10 = t54;

    // 0x180ae4c97: shr r10, cl
    r10 = t55;

    // 0x180ae4c9a: xor r10, r14
    r10 = t56;

    // 0x180ae4c9d: imul r10, r8
    r10 = t57;

    // 0x180ae4ca1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2867;

    // 0x180ae4cae: xor r11, r10
    r11 = t58;

    // 0x180ae4cbe: sete al
    rax = t59;

    // 0x180ae4cd1: mov r14, r9
    r14 = v4396;

    // 0x180ae4cd4: xor r14, r11
    r14 = t60;

    // 0x180ae4cd7: imul r14, r11
    r14 = t61;

    // 0x180ae4cdb: mov rcx, r14
    rcx = v4566;

    // 0x180ae4cde: shr rcx, 0x3c
    rcx = t62;

    // 0x180ae4ce2: mov r15, r14
    r15 = v4566;

    // 0x180ae4ce5: shr r15, 0x20
    r15 = t63;

    // 0x180ae4ce9: shr r15, cl
    r15 = t64;

    // 0x180ae4cec: xor r15, r14
    r15 = t65;

    // 0x180ae4cef: imul r15, r11
    r15 = t66;

    // 0x180ae4cf3: xor r15, r10
    r15 = t67;

    // 0x180ae4d03: sete r15b
    r15 = t68;

    // 0x180ae4d18: xor r9, r11
    r9 = t69;

    // 0x180ae4d1b: imul r9, r11
    r9 = t70;

    // 0x180ae4d1f: mov rcx, r9
    rcx = v4638;

    // 0x180ae4d22: shr rcx, 0x3c
    rcx = t71;

    // 0x180ae4d26: mov r14, r9
    r14 = v4638;

    // 0x180ae4d29: shr r14, 0x20
    r14 = t72;

    // 0x180ae4d2d: shr r14, cl
    r14 = t73;

    // 0x180ae4d30: xor r14, r9
    r14 = t74;

    // 0x180ae4d33: imul r14, r11
    r14 = t75;

    // 0x180ae4d37: xor r14, r10
    r14 = t76;

    // 0x180ae4d3a: mov ecx, r15d
    rcx = t77;

    // 0x180ae4d3d: and cl, al
    rcx = t78;

    // 0x180ae4d4c: sete al
    rax = t79;

    // 0x180ae4d55: or rdx, qword ptr [rbp - 0x30]
    rdx = v3540;

    // 0x180ae4d5c: and cl, al
    rcx = t80;

    // 0x180ae4d5e: movzx ecx, cl
    rcx = t81;

    // 0x180ae4d61: or ecx, dword ptr [rbp - 0xe8]
    rcx = t81;

    // 0x180ae4d69: mov r9, rcx
    r9 = v4743;

    // 0x180ae4d88: or rcx, rdx
    rcx = v4763;

    // 0x180ae4d8b: or rcx, r12
    rcx = t82;

    // 0x180ae4d95: or rcx, qword ptr [rbp - 0x270]
    rcx = t83;

    // 0x180ae4da3: or rdi, rcx
    rdi = t84;

    // 0x180ae4da6: or rdi, qword ptr [rbp - 0x2e8]
    rdi = t85;

    // 0x180ae4dad: or rdi, r9
    rdi = v4839;

    // 0x180ae4dba: imul rcx, rdi
    rcx = t86;

    // 0x180ae4dc8: add rax, rcx
    rax = t87;

    // 0x180ae4dd5: imul rcx, rdi
    rcx = t88;

    // 0x180ae4df2: add rax, rcx
    rax = t89;

    // 0x180ae4e1d: add rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x180ae4e28: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180ae4e33: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x180ae4e54: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x180ae4e5f: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x180ae4e6d: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2398;

    // 0x180ae4e7b: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180ae4e89: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180ae4e97: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180ae4ea5: mov rax, qword ptr [r13 + 0x138]
    rax = v2053;

    // 0x180ae4ee4: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x180ae4ef9: mov rax, qword ptr [rbp - 0x28]
    rax = v2987;

    // 0x180ae4efd: movdqu xmm0, xmmword ptr [rax + rdx]
    zmm0 = 0x0;

    // 0x180ae4f24: mov r13, qword ptr [rbp - 0x230]
    r13 = v2848;

    // 0x180ae4f4c: mov rax, qword ptr [rbp - 0x128]
    rax = v3017;

    // 0x180ae4f53: add rax, rcx
    rax = v5182;

    // 0x180ae4f59: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x180ae4f8c: mov rsi, rcx
    rsi = v5273;

    // 0x180ae4f99: mov r9, r8
    r9 = v5133;

    // 0x180ae4fa1: mov rdi, rcx
    rdi = v5328;

    // 0x180ae4faf: mov r15, rdx
    r15 = v5349;

    // 0x180ae503d: mov rcx, rsi
    rcx = v5304;

    // 0x180ae5107: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5458;

    // 0x180ae5149: mov r12, qword ptr [rbp - 0x40]
    r12 = v5328;

    // 0x180ae51f5: mov r9, rsi
    r9 = v6269;

    // 0x180ae51f8: xor r9, rax
    r9 = v6276;

    // 0x180ae51ff: mov rcx, r9
    rcx = v6287;

    // 0x180ae5206: mov rdx, r9
    rdx = v6287;

    // 0x180ae521d: mov r11, rsi
    r11 = v6269;

    // 0x180ae5220: xor r11, r10
    r11 = v6323;

    // 0x180ae5227: mov rcx, r11
    rcx = v6334;

    // 0x180ae522e: mov r9, r11
    r9 = v6334;

    // 0x180ae5250: mov r10, rsi
    r10 = v6269;

    // 0x180ae5253: xor r10, rax
    r10 = v6385;

    // 0x180ae525a: mov rcx, r10
    rcx = v6396;

    // 0x180ae5261: mov r11, r10
    r11 = v6396;

    // 0x180ae529c: xor rsi, rax
    rsi = v6468;

    // 0x180ae52a3: mov rcx, rsi
    rcx = v6477;

    // 0x180ae52aa: mov r10, rsi
    r10 = v6477;

    // 0x180ae52ea: mov r8, qword ptr [rbp - 0x88]
    r8 = v5304;

    // 0x180ae52f7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5324;

    // 0x180ae5347: mov rax, qword ptr [rbp - 0x230]
    rax = v2848;

    // 0x180ae5354: mov rsi, qword ptr [rbp - 0x228]
    rsi = v5512;

    // 0x180ae5382: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5349;

    // 0x180ae53a1: mov r13, rsi
    r13 = v6814;

    // 0x180ae53b1: mov rdi, r8
    rdi = v6588;

    // 0x180ae53b8: mov r8, r10
    r8 = v6599;

    // 0x180ae53d6: mov r9, r10
    r9 = v6599;

    // 0x180ae53e1: mov rsi, rdi
    rsi = v6885;

    // 0x180ae5431: mov rbx, r13
    rbx = v6863;

    // 0x180ae5434: mov rax, r13
    rax = v6863;

    // 0x180ae544d: mov rax, rbx
    rax = v7088;

    // 0x180ae545b: mov rax, rsi
    rax = v6958;

    // 0x180ae5586: mov r8, rdi
    r8 = v7643;

    // 0x180ae5589: xor r8, rax
    r8 = v7650;

    // 0x180ae5590: mov rcx, r8
    rcx = v7661;

    // 0x180ae5597: mov r11, r8
    r11 = v7661;

    // 0x180ae55ab: mov r10, rdi
    r10 = v7643;

    // 0x180ae55ae: xor r10, r13
    r10 = v7690;

    // 0x180ae55b5: mov rcx, r10
    rcx = v7701;

    // 0x180ae55bc: mov rsi, r10
    rsi = v7701;

    // 0x180ae55d0: mov rax, rdi
    rax = v7643;

    // 0x180ae55d3: xor rax, r14
    rax = v7730;

    // 0x180ae55da: mov rcx, rax
    rcx = v7741;

    // 0x180ae55e1: mov r9, rax
    r9 = v7741;

    // 0x180ae55f5: xor rdi, r12
    rdi = v7770;

    // 0x180ae55fc: mov rcx, rdi
    rcx = v7779;

    // 0x180ae5603: mov rdx, rdi
    rdx = v7779;

    // 0x180ae560d: mov r15, qword ptr [rbp - 0x58]
    r15 = v6940;

    // 0x180ae56af: mov rax, qword ptr [rbp - 0x40]
    rax = v6713;

    // 0x180ae56b9: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7056;

    // 0x180ae56ef: mov rdx, r8
    rdx = v8114;

    // 0x180ae56f2: xor rdx, rax
    rdx = v8121;

    // 0x180ae56f9: mov rcx, rdx
    rcx = v8132;

    // 0x180ae5700: mov rsi, rdx
    rsi = v8132;

    // 0x180ae5714: mov r10, r8
    r10 = v8114;

    // 0x180ae5717: xor r10, r9
    r10 = v8161;

    // 0x180ae571e: mov rcx, r10
    rcx = v8172;

    // 0x180ae5725: mov r14, r10
    r14 = v8172;

    // 0x180ae5739: mov r12, r8
    r12 = v8114;

    // 0x180ae573c: xor r12, r15
    r12 = v8201;

    // 0x180ae5743: mov rcx, r12
    rcx = v8212;

    // 0x180ae574a: mov r13, r12
    r13 = v8212;

    // 0x180ae575e: xor r8, rdi
    r8 = v8241;

    // 0x180ae5765: mov rcx, r8
    rcx = v8250;

    // 0x180ae576c: mov rax, r8
    rax = v8250;

    // 0x180ae57ed: mov r12, qword ptr [rbp - 0x58]
    r12 = v7810;

    // 0x180ae5800: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7017;

    // 0x180ae583a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5458;

    // 0x180ae5877: mov rdi, qword ptr [rbp - 0x218]
    rdi = v7539;

    // 0x180ae589a: mov r10, qword ptr [rbp - 0x220]
    r10 = v5306;

    // 0x180ae590f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5324;

    // 0x180ae5919: mov r9, qword ptr [rbp - 0x88]
    r9 = v5304;

    // 0x180ae5986: mov rax, r8
    rax = v8837;

    // 0x180ae598d: mov rcx, r9
    rcx = v8841;

    // 0x180ae599b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5349;

    // 0x180ae599f: mov rax, rsi
    rax = v9081;

    // 0x180ae59d1: mov rcx, r8
    rcx = v8837;

    // 0x180ae59d4: mov r14, r8
    r14 = v8837;

    // 0x180ae59e2: mov rax, rsi
    rax = v9081;

    // 0x180ae59e5: mov rdx, rsi
    rdx = v9081;

    // 0x180ae59f3: mov rax, r9
    rax = v8841;

    // 0x180ae59f6: mov r8, r9
    r8 = v8841;

    // 0x180ae5a1d: mov rax, rdx
    rax = v9194;

    // 0x180ae5a36: mov r15, rcx
    r15 = v9170;

    // 0x180ae5a39: mov r12, rcx
    r12 = v9170;

    // 0x180ae5a40: mov rax, rdx
    rax = v9194;

    // 0x180ae5a4e: mov rdx, r8
    rdx = v9216;

    // 0x180ae5ad6: mov rax, qword ptr [rbp - 0xc8]
    rax = v9112;

    // 0x180ae5bce: mov rdi, r8
    rdi = v9931;

    // 0x180ae5bd1: xor rdi, rax
    rdi = v9938;

    // 0x180ae5bd8: mov rcx, rdi
    rcx = v9949;

    // 0x180ae5bdf: mov rsi, rdi
    rsi = v9949;

    // 0x180ae5bf3: mov r10, r8
    r10 = v9931;

    // 0x180ae5bf6: xor r10, rax
    r10 = v9978;

    // 0x180ae5bfd: mov rcx, r10
    rcx = v9989;

    // 0x180ae5c04: mov r11, r10
    r11 = v9989;

    // 0x180ae5c18: mov r15, r8
    r15 = v9931;

    // 0x180ae5c1b: xor r15, r14
    r15 = v10018;

    // 0x180ae5c22: mov rcx, r15
    rcx = v10029;

    // 0x180ae5c29: mov r12, r15
    r12 = v10029;

    // 0x180ae5c3d: xor r8, r13
    r8 = v10058;

    // 0x180ae5c44: mov rcx, r8
    rcx = v10067;

    // 0x180ae5c4b: mov rdx, r8
    rdx = v10067;

    // 0x180ae5c55: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9174;

    // 0x180ae5cf1: mov rdx, qword ptr [rbp - 0x328]
    rdx = v9131;

    // 0x180ae5d72: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5324;

    // 0x180ae5d79: mov rcx, rbx
    rcx = v10492;

    // 0x180ae5d80: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5304;

    // 0x180ae5d87: mov rdx, rdi
    rdx = v10503;

    // 0x180ae5daa: mov r10, qword ptr [rbp - 0x50]
    r10 = v5349;

    // 0x180ae5dae: mov rcx, r10
    rcx = v10555;

    // 0x180ae5dc9: mov rcx, r10
    rcx = v10555;

    // 0x180ae5dd7: mov r13, rdi
    r13 = v10503;

    // 0x180ae5dde: mov rcx, rbx
    rcx = v10492;

    // 0x180ae5e0c: mov r15, r10
    r15 = v10555;

    // 0x180ae5e14: mov r9, qword ptr [rbp - 0x100]
    r9 = v5120;

    // 0x180ae5e1b: mov rdx, r9
    rdx = v10710;

    // 0x180ae5e3b: mov rdx, rdi
    rdx = v10503;

    // 0x180ae5e4a: mov r15, qword ptr [rbp - 0x138]
    r15 = v10670;

    // 0x180ae5e86: mov rdx, r10
    rdx = v10555;

    // 0x180ae5e94: mov r14, r9
    r14 = v10710;

    // 0x180ae5f10: mov r10, r15
    r10 = v10795;

    // 0x180ae5f6e: mov rdi, qword ptr [rbp - 0x210]
    rdi = v10527;

    // 0x180ae5ff1: mov r9, r8
    r9 = v11420;

    // 0x180ae5ff4: xor r9, rax
    r9 = v11427;

    // 0x180ae5ffb: mov rcx, r9
    rcx = v11438;

    // 0x180ae6002: mov rdi, r9
    rdi = v11438;

    // 0x180ae6016: mov r15, r8
    r15 = v11420;

    // 0x180ae6019: xor r15, rax
    r15 = v11467;

    // 0x180ae6020: mov rcx, r15
    rcx = v11478;

    // 0x180ae6027: mov r13, r15
    r13 = v11478;

    // 0x180ae603b: mov rsi, r8
    rsi = v11420;

    // 0x180ae603e: xor rsi, r14
    rsi = v11507;

    // 0x180ae6045: mov rcx, rsi
    rcx = v11518;

    // 0x180ae604c: mov rdx, rsi
    rdx = v11518;

    // 0x180ae6066: xor r8, r11
    r8 = v11561;

    // 0x180ae606d: mov rcx, r8
    rcx = v11570;

    // 0x180ae6074: mov r12, r8
    r12 = v11570;

    // 0x180ae607e: mov r10, qword ptr [rbp - 0x68]
    r10 = v10714;

    // 0x180ae6131: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10838;

    // 0x180ae6163: mov rsi, rax
    rsi = v11883;

    // 0x180ae6166: xor rsi, rdx
    rsi = v11890;

    // 0x180ae616d: mov rcx, rsi
    rcx = v11901;

    // 0x180ae6174: mov rdi, rsi
    rdi = v11901;

    // 0x180ae6188: mov r9, rax
    r9 = v11883;

    // 0x180ae618b: xor r9, rcx
    r9 = v11930;

    // 0x180ae6192: mov rcx, r9
    rcx = v11941;

    // 0x180ae6199: mov r8, r9
    r8 = v11941;

    // 0x180ae61ad: mov r11, rax
    r11 = v11883;

    // 0x180ae61b0: xor r11, r10
    r11 = v11970;

    // 0x180ae61b7: mov rcx, r11
    rcx = v11981;

    // 0x180ae61be: mov rbx, r11
    rbx = v11981;

    // 0x180ae61d2: xor rax, r14
    rax = v12010;

    // 0x180ae61d9: mov rcx, rax
    rcx = v12019;

    // 0x180ae61e0: mov r12, rax
    r12 = v12019;

    // 0x180ae6264: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11601;

    // 0x180ae6277: mov rdx, qword ptr [rbp - 0x198]
    rdx = v10799;

    // 0x180ae62a7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9635;

    // 0x180ae62d0: mov r9, qword ptr [rbp - 0x210]
    r9 = v11325;

    // 0x180ae6354: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5324;

    // 0x180ae63bd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10364;

    // 0x180ae63d5: mov rax, rdi
    rax = v12741;

    // 0x180ae63ec: mov r8, qword ptr [rbp - 0x190]
    r8 = v9834;

    // 0x180ae6461: mov rcx, qword ptr [rbp - 0x260]
    rcx = v5107;

    // 0x180ae647f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5349;

    // 0x180ae6483: mov rax, rdi
    rax = v12999;

    // 0x180ae64b8: mov r8, qword ptr [rbp - 0x100]
    r8 = v5120;

    // 0x180ae64c5: mov rax, rdi
    rax = v12999;

    // 0x180ae64f6: mov rax, r8
    rax = v13081;

    // 0x180ae64fc: mov r11, qword ptr [rbp - 0x188]
    r11 = v5366;

    // 0x180ae65a6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5677;

    // 0x180ae65d2: mov r14, r12
    r14 = v13398;

    // 0x180ae6624: mov r8, r14
    r8 = v13456;

    // 0x180ae66ce: mov rdi, rax
    rdi = v13837;

    // 0x180ae66d1: xor rdi, rcx
    rdi = v13844;

    // 0x180ae66d8: mov rcx, rdi
    rcx = v13855;

    // 0x180ae66df: mov r8, rdi
    r8 = v13855;

    // 0x180ae66f3: mov r11, rax
    r11 = v13837;

    // 0x180ae66f6: xor r11, rsi
    r11 = v13884;

    // 0x180ae66fd: mov rcx, r11
    rcx = v13895;

    // 0x180ae6704: mov r9, r11
    r9 = v13895;

    // 0x180ae6718: mov r15, rax
    r15 = v13837;

    // 0x180ae671b: xor r15, r14
    r15 = v13924;

    // 0x180ae6722: mov rcx, r15
    rcx = v13935;

    // 0x180ae6729: mov r12, r15
    r12 = v13935;

    // 0x180ae6758: xor rax, rdx
    rax = v14003;

    // 0x180ae675f: mov rcx, rax
    rcx = v14012;

    // 0x180ae6766: mov r13, rax
    r13 = v14012;

    // 0x180ae67fc: mov rdi, qword ptr [rbp - 0x158]
    rdi = v13282;

    // 0x180ae6803: mov rax, qword ptr [rbp - 0x40]
    rax = v6713;

    // 0x180ae6814: mov r10, qword ptr [rbp - 0x100]
    r10 = v5120;

    // 0x180ae6822: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6818;

    // 0x180ae6832: mov r8, rsi
    r8 = v14282;

    // 0x180ae686d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6865;

    // 0x180ae6892: mov rdx, rdi
    rdx = v14389;

    // 0x180ae68cb: mov rdi, r10
    rdi = v14265;

    // 0x180ae68db: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7092;

    // 0x180ae68ea: mov r8, qword ptr [rbp - 0x88]
    r8 = v12561;

    // 0x180ae6904: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v7128;

    // 0x180ae6911: mov rcx, rdx
    rcx = v14426;

    // 0x180ae6a49: mov r8, rsi
    r8 = v15092;

    // 0x180ae6a4c: xor r8, rax
    r8 = v15099;

    // 0x180ae6a53: mov rcx, r8
    rcx = v15110;

    // 0x180ae6a5a: mov r9, r8
    r9 = v15110;

    // 0x180ae6a6e: mov r13, rsi
    r13 = v15092;

    // 0x180ae6a71: xor r13, r12
    r13 = v15139;

    // 0x180ae6a78: mov rcx, r13
    rcx = v15150;

    // 0x180ae6a7f: mov rbx, r13
    rbx = v15150;

    // 0x180ae6a93: mov rdx, rsi
    rdx = v15092;

    // 0x180ae6a96: xor rdx, r10
    rdx = v15179;

    // 0x180ae6a9d: mov rcx, rdx
    rcx = v15190;

    // 0x180ae6aa4: mov rax, rdx
    rax = v15190;

    // 0x180ae6abb: xor rsi, r11
    rsi = v15226;

    // 0x180ae6ac2: mov rcx, rsi
    rcx = v15235;

    // 0x180ae6ac9: mov r15, rsi
    r15 = v15235;

    // 0x180ae6ad3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v14513;

    // 0x180ae6b80: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v14479;

    // 0x180ae6bb8: mov rdx, rdi
    rdx = v15553;

    // 0x180ae6bbb: xor rdx, rax
    rdx = v15560;

    // 0x180ae6bc2: mov rcx, rdx
    rcx = v15571;

    // 0x180ae6bc9: mov r9, rdx
    r9 = v15571;

    // 0x180ae6bdd: mov r15, rdi
    r15 = v15553;

    // 0x180ae6be0: xor r15, r14
    r15 = v15600;

    // 0x180ae6be7: mov rcx, r15
    rcx = v15611;

    // 0x180ae6bee: mov r10, r15
    r10 = v15611;

    // 0x180ae6c02: mov r12, rdi
    r12 = v15553;

    // 0x180ae6c05: xor r12, r11
    r12 = v15640;

    // 0x180ae6c0c: mov rcx, r12
    rcx = v15651;

    // 0x180ae6c13: mov r13, r12
    r13 = v15651;

    // 0x180ae6c27: xor rdi, rsi
    rdi = v15680;

    // 0x180ae6c2e: mov rcx, rdi
    rcx = v15689;

    // 0x180ae6c35: mov rax, rdi
    rax = v15689;

    // 0x180ae6cae: mov r12, qword ptr [rbp - 0x88]
    r12 = v12561;

    // 0x180ae6cbd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v15266;

    // 0x180ae6ccd: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v13246;

    // 0x180ae6d08: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v14990;

    // 0x180ae6d36: mov r9, qword ptr [rbp - 0x200]
    r9 = v13112;

    // 0x180ae6d92: mov rdx, qword ptr [rbp - 0x188]
    rdx = v14440;

    // 0x180ae6dd2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5120;

    // 0x180ae6e26: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14242;

    // 0x180ae6e3b: mov rax, rcx
    rax = v16460;

    // 0x180ae6e49: mov rcx, rdi
    rcx = v16280;

    // 0x180ae6e56: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9196;

    // 0x180ae6e76: mov rax, rcx
    rax = v16483;

    // 0x180ae6e79: mov rsi, rcx
    rsi = v16483;

    // 0x180ae6e80: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9085;

    // 0x180ae6eb1: mov r11, rsi
    r11 = v16560;

    // 0x180ae6eb4: mov r8, rsi
    r8 = v16560;

    // 0x180ae6ecf: mov rax, qword ptr [rbp - 0x130]
    rax = v9323;

    // 0x180ae6f04: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v9276;

    // 0x180ae6f41: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16616;

    // 0x180ae6ff7: mov rax, qword ptr [rbp - 0x60]
    rax = v16485;

    // 0x180ae706a: mov rdi, rax
    rdi = v17294;

    // 0x180ae706d: xor rdi, rsi
    rdi = v17301;

    // 0x180ae7074: mov rcx, rdi
    rcx = v17312;

    // 0x180ae707b: mov r8, rdi
    r8 = v17312;

    // 0x180ae708f: mov r11, rax
    r11 = v17294;

    // 0x180ae7092: xor r11, r10
    r11 = v17341;

    // 0x180ae7099: mov rcx, r11
    rcx = v17352;

    // 0x180ae70a0: mov r9, r11
    r9 = v17352;

    // 0x180ae70b4: mov r15, rax
    r15 = v17294;

    // 0x180ae70b7: xor r15, r14
    r15 = v17381;

    // 0x180ae70be: mov rcx, r15
    rcx = v17392;

    // 0x180ae70c5: mov r12, r15
    r12 = v17392;

    // 0x180ae70d9: xor rax, rdx
    rax = v17421;

    // 0x180ae70e0: mov rcx, rax
    rcx = v17430;

    // 0x180ae70e7: mov r13, rax
    r13 = v17430;

    // 0x180ae714a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17135;

    // 0x180ae71da: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5120;

    // 0x180ae71e1: mov rax, rsi
    rax = v17805;

    // 0x180ae71e8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10559;

    // 0x180ae71f6: mov rax, rdx
    rax = v17822;

    // 0x180ae720f: mov rax, rsi
    rax = v17805;

    // 0x180ae7212: mov rdi, rsi
    rdi = v17805;

    // 0x180ae7219: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v10602;

    // 0x180ae723b: mov r12, rdi
    r12 = v17873;

    // 0x180ae723e: mov r15, rdi
    r15 = v17873;

    // 0x180ae7248: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10872;

    // 0x180ae725a: mov rdx, rsi
    rdx = v17882;

    // 0x180ae7291: mov rdi, qword ptr [rbp - 0x290]
    rdi = v10899;

    // 0x180ae729d: mov r14, r15
    r14 = v17921;

    // 0x180ae7365: mov rax, qword ptr [rbp - 0xc8]
    rax = v10872;

    // 0x180ae73f1: mov r8, rax
    r8 = v18601;

    // 0x180ae73f4: xor r8, r15
    r8 = v18608;

    // 0x180ae73fb: mov rcx, r8
    rcx = v18619;

    // 0x180ae7402: mov rdi, r8
    rdi = v18619;

    // 0x180ae7416: mov rbx, rax
    rbx = v18601;

    // 0x180ae7419: xor rbx, r14
    rbx = v18648;

    // 0x180ae7420: mov rcx, rbx
    rcx = v18659;

    // 0x180ae7427: mov r10, rbx
    r10 = v18659;

    // 0x180ae743b: mov rsi, rax
    rsi = v18601;

    // 0x180ae743e: xor rsi, r9
    rsi = v18688;

    // 0x180ae7445: mov rcx, rsi
    rcx = v18699;

    // 0x180ae744c: mov rdx, rsi
    rdx = v18699;

    // 0x180ae7460: xor rax, r12
    rax = v18728;

    // 0x180ae7467: mov rcx, rax
    rcx = v18737;

    // 0x180ae746e: mov r13, rax
    r13 = v18737;

    // 0x180ae74d3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v18416;

    // 0x180ae74e3: mov rdx, rcx
    rdx = v18883;

    // 0x180ae74f4: mov rsi, qword ptr [rbp - 0x398]
    rsi = v18011;

    // 0x180ae7523: mov rdi, rax
    rdi = v18978;

    // 0x180ae7526: xor rdi, rsi
    rdi = v18985;

    // 0x180ae752d: mov rcx, rdi
    rcx = v18996;

    // 0x180ae7534: mov rdx, rdi
    rdx = v18996;

    // 0x180ae7548: mov r9, rax
    r9 = v18978;

    // 0x180ae754b: xor r9, r8
    r9 = v19025;

    // 0x180ae7552: mov rcx, r9
    rcx = v19036;

    // 0x180ae7559: mov r10, r9
    r10 = v19036;

    // 0x180ae756d: mov r14, rax
    r14 = v18978;

    // 0x180ae7570: xor r14, rbx
    r14 = v19065;

    // 0x180ae7577: mov rcx, r14
    rcx = v19076;

    // 0x180ae757e: mov r15, r14
    r15 = v19076;

    // 0x180ae7592: xor rax, r12
    rax = v19105;

    // 0x180ae7599: mov rcx, rax
    rcx = v19114;

    // 0x180ae75a0: mov r13, rax
    r13 = v19114;

    // 0x180ae760f: mov r9, qword ptr [rbp - 0x88]
    r9 = v12561;

    // 0x180ae761e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v18416;

    // 0x180ae762e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v16955;

    // 0x180ae7664: mov rdi, qword ptr [rbp - 0x148]
    rdi = v18487;

    // 0x180ae768b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v16573;

    // 0x180ae7724: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5120;

    // 0x180ae773c: mov rdi, r9
    rdi = v19264;

    // 0x180ae778f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17135;

    // 0x180ae77b3: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v17675;

    // 0x180ae77c7: mov rax, rsi
    rax = v19970;

    // 0x180ae77e3: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v10385;

    // 0x180ae7835: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v16540;

    // 0x180ae7867: mov rax, qword ptr [rbp - 0x260]
    rax = v5107;

    // 0x180ae78af: mov rcx, qword ptr [rbp - 0x140]
    rcx = v17698;

    // 0x180ae796d: mov r9, qword ptr [rbp - 0x260]
    r9 = v5107;

    // 0x180ae7974: mov rcx, r9
    rcx = v20578;

    // 0x180ae797d: mov rcx, r9
    rcx = v20578;

    // 0x180ae79f2: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v5249;

    // 0x180ae7a04: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v5202;

    // 0x180ae7a1c: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3388;

    // 0x180ae7a27: add rcx, rdx
    rcx = v20809;

    // 0x180ae7a47: mov rax, rsi
    rax = v20846;

    // 0x180ae7a68: mov r9, qword ptr [rbp - 0x378]
    r9 = v2846;

    // 0x180ae7a6f: xor r9, rax
    r9 = v20902;

    // 0x180ae7a76: mov rcx, r9
    rcx = v20913;

    // 0x180ae7a7d: mov rdi, r9
    rdi = v20913;

    // 0x180ae7a91: mov r8, qword ptr [rbp - 0x350]
    r8 = v4047;

    // 0x180ae7a98: xor r8, rax
    r8 = t90;

    // 0x180ae7a9b: imul r8, rax
    r8 = t91;

    // 0x180ae7a9f: mov rcx, r8
    rcx = v20953;

    // 0x180ae7aa2: shr rcx, 0x3c
    rcx = t92;

    // 0x180ae7aa6: mov rax, r8
    rax = v20953;

    // 0x180ae7aa9: shr rax, 0x20
    rax = t93;

    // 0x180ae7aad: shr rax, cl
    rax = t94;

    // 0x180ae7ac1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3017;

    // 0x180ae7ac8: mov r14, rbx
    r14 = v20995;

    // 0x180ae7acb: xor r14, rax
    r14 = v20993;

    // 0x180ae7ad2: mov rcx, r14
    rcx = v21006;

    // 0x180ae7ad9: mov r11, r14
    r11 = v21006;

    // 0x180ae7ae3: mov al, byte ptr [rbp - 0x240]
    rax = t95;

    // 0x180ae7ae9: and al, byte ptr [rbp - 0x2c8]
    rax = t96;

    // 0x180ae7aef: and al, byte ptr [rbp - 0x1d8]
    rax = t97;

    // 0x180ae7afe: or cl, al
    rcx = t98;

    // 0x180ae7b0d: mov r12, rbx
    r12 = v20995;

    // 0x180ae7b10: xor r12, r15
    r12 = v21074;

    // 0x180ae7b17: mov rcx, r12
    rcx = v21085;

    // 0x180ae7b1e: mov r13, r12
    r13 = v21085;

    // 0x180ae7b32: xor rbx, rax
    rbx = v21114;

    // 0x180ae7b39: mov rcx, rbx
    rcx = v21123;

    // 0x180ae7b40: mov r10, rbx
    r10 = v21123;

    // 0x180ae7b4e: mov rcx, rdx
    rcx = v20872;

    // 0x180ae7b5b: add rcx, rsi
    rcx = v21163;

    // 0x180ae7b5e: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v5163;

    // 0x180ae7b89: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3388;

    // 0x180ae7b98: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20809;

    // 0x180ae7b9c: add rcx, rdx
    rcx = v21226;

    // 0x180ae7ba6: add rax, rdx
    rax = v21226;

    // 0x180ae7bee: sub rax, rcx
    rax = v21311;

    // 0x180ae7bf1: imul rax, qword ptr [rbp - 0x270]
    rax = v21313;

    // 0x180ae7bf9: add rax, rcx
    rax = v21321;

    // 0x180ae7bfc: mov r9, qword ptr [rbp - 0x208]
    r9 = v20975;

    // 0x180ae7c03: xor r9, r8
    r9 = t99;

    // 0x180ae7c10: imul r9, rcx
    r9 = t100;

    // 0x180ae7c14: xor r9, qword ptr [rbp - 0x1c0]
    r9 = t101;

    // 0x180ae7c1b: mov rdi, r9
    rdi = v21348;

    // 0x180ae7c32: imul rcx, qword ptr [rbp - 0x2e8]
    rcx = v21370;

    // 0x180ae7c4b: imul rsi, qword ptr [rbp - 0x358]
    rsi = v21386;

    // 0x180ae7c53: sub rdi, rax
    rdi = t102;

    // 0x180ae7c56: sub rdi, rcx
    rdi = t103;

    // 0x180ae7c59: sub rdi, rsi
    rdi = t104;

    // 0x180ae7c66: add r8, rdi
    r8 = t105;

    // 0x180ae7c6c: imul r8, qword ptr [rbp - 0x360]
    r8 = t106;

    // 0x180ae7c74: lea rdi, [rsi + r8]
    rdi = t107;

    // 0x180ae7c78: sub rdx, rdi
    rdx = t108;

    // 0x180ae7c85: add r9, rdx
    r9 = t109;

    // 0x180ae7ca9: sub r11, r8
    r11 = t110;

    // 0x180ae7cb4: sub r11, r9
    r11 = v21508;

    // 0x180ae7cc1: add rdx, r11
    rdx = t111;

    // 0x180ae7cce: add rax, rdi
    rax = t112;

    // 0x180ae7cd1: add rax, r9
    rax = v21554;

    // 0x180ae7cd4: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v4743;

    // 0x180ae7cdf: add rax, rdx
    rax = v21562;

    // 0x180ae7cf3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4964;

    // 0x180ae7cfa: imul rax, rdx
    rax = t113;

    // 0x180ae7d02: add rax, rdx
    rax = v21597;

    // 0x180ae7d0c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2867;

    // 0x180ae7d13: mov rax, qword ptr [rbp - 0x1d8]
    rax = v21228;

    // 0x180ae7d25: mov rax, qword ptr [rbp - 0x1e0]
    rax = v21247;

    // 0x180ae7d37: movzx eax, byte ptr [rbp - 0xc]
    rax = t114;

    // 0x180ae7d65: mov rax, qword ptr [rbp - 0x268]
    rax = v3972;

    // 0x180ae7da0: mov rdx, rcx
    rdx = v21796;

    // 0x180ae7dc8: mov rdi, rax
    rdi = v21853;

    // 0x180ae7ddf: mov rsi, rcx
    rsi = v21888;

    // 0x180ae7df5: mov rax, qword ptr [rbp - 0x258]
    rax = v6162;

    // 0x180ae7ea2: mov rsi, rdx
    rsi = v22160;

    // 0x180ae7eac: mov rcx, rsi
    rcx = v22178;

    // 0x180ae7eb3: mov r9, rsi
    r9 = v22178;

    // 0x180ae7ec7: mov rbx, rdx
    rbx = v22160;

    // 0x180ae7ed1: mov rcx, rbx
    rcx = v22218;

    // 0x180ae7ed8: mov r10, rbx
    r10 = v22218;

    // 0x180ae7eec: mov r14, rdx
    r14 = v22160;

    // 0x180ae7ef6: mov rcx, r14
    rcx = v22258;

    // 0x180ae7efd: mov r15, r14
    r15 = v22258;

    // 0x180ae7f18: mov rcx, rdx
    rcx = v22296;

    // 0x180ae7f1f: mov r13, rdx
    r13 = v22296;

    // 0x180ae7f73: imul r10, rcx
    r10 = 0x1bae7fa8a0499732;

    // 0x180ae7f77: xor r9, r10
    r9 = 0x77a2974ee8bd8b1;

    // 0x180ae7f98: xor r15, r10
    r15 = 0xa3922f4768e3e089;

    // 0x180ae7ff4: mov rax, qword ptr [rbp - 0xd0]
    rax = v21707;

    // 0x180ae8035: mov rdx, qword ptr [rbp - 0x40]
    rdx = v21754;

    // 0x180ae8047: xor r11b, al
    r11 = 0xd1b1a100;

    // 0x180ae8054: mov rax, qword ptr [rbp - 0x218]
    rax = v7539;

    // 0x180ae805b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21796;

    // 0x180ae806e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21888;

    // 0x180ae807a: add sil, dl
    rsi = 0x6c;

    // 0x180ae8092: mov rax, qword ptr [rbp - 0x30]
    rax = v21853;

    // 0x180ae809e: add dil, al
    rdi = 0xb;

    // 0x180ae80b8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7810;

    // 0x180ae80bf: xor r13b, byte ptr [rbp - 0x28]
    r13 = 0x1;

    // 0x180ae80ca: xor bl, al
    rbx = 0x0;

    // 0x180ae80e8: mov edx, 0x3ff
    rdx = 0x3ff;

    // 0x180ae8106: and r12d, eax
    r12 = 0x2d88;

    // 0x180ae8109: movabs rax, 0xb39cb1ad3bb7152f
    rax = 0xb39cb1ad3bb7152f;

    // 0x180ae8113: mov r8, r12
    r8 = v22977;

    // 0x180ae8119: imul r8, rax
    r8 = 0x17b17e96faaa19a9;

    // 0x180ae811d: mov rcx, r8
    rcx = v22995;

    // 0x180ae8120: shr rcx, 0x3c
    rcx = 0x1;

    // 0x180ae8124: mov r14, r8
    r14 = v22995;

    // 0x180ae8127: shr r14, 0x20
    r14 = 0x17b17e96;

    // 0x1803fe013: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x1803fe018;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee7f = t122;
    *(uint8_t*)0x7fff001fee7e = t123;
    *(uint8_t*)0x7fff001fee7d = t124;
    *(uint8_t*)0x7fff001fee7c = t125;
    *(uint8_t*)0x7fff001fee7b = t126;
    *(uint8_t*)0x7fff001fee7a = t127;
    *(uint8_t*)0x7fff001fee79 = t128;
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
    *(uint8_t*)0x7fff001fee27 = t129;
    *(uint8_t*)0x7fff001fee26 = t130;
    *(uint8_t*)0x7fff001fee25 = t131;
    *(uint8_t*)0x7fff001fee24 = t132;
    *(uint8_t*)0x7fff001fee23 = t133;
    *(uint8_t*)0x7fff001fee22 = t134;
    *(uint8_t*)0x7fff001fee21 = t135;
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
    *(uint8_t*)0x7fff001feebf = t136;
    *(uint8_t*)0x7fff001feebe = t137;
    *(uint8_t*)0x7fff001feebd = t138;
    *(uint8_t*)0x7fff001feebc = t139;
    *(uint8_t*)0x7fff001feebb = t140;
    *(uint8_t*)0x7fff001feeba = t141;
    *(uint8_t*)0x7fff001feeb9 = t142;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t143;
    *(uint8_t*)0x7fff001feec6 = t144;
    *(uint8_t*)0x7fff001feec5 = t145;
    *(uint8_t*)0x7fff001feec4 = t146;
    *(uint8_t*)0x7fff001feec3 = t147;
    *(uint8_t*)0x7fff001feec2 = t148;
    *(uint8_t*)0x7fff001feec1 = t149;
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
    *(uint8_t*)0x7fff001feee7 = t150;
    *(uint8_t*)0x7fff001feee6 = t151;
    *(uint8_t*)0x7fff001feee5 = t152;
    *(uint8_t*)0x7fff001feee4 = t153;
    *(uint8_t*)0x7fff001feee3 = t154;
    *(uint8_t*)0x7fff001feee2 = t155;
    *(uint8_t*)0x7fff001feee1 = t156;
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
    *(uint8_t*)0x7fff001feeff = t157;
    *(uint8_t*)0x7fff001feefe = t158;
    *(uint8_t*)0x7fff001feefd = t159;
    *(uint8_t*)0x7fff001feefc = t160;
    *(uint8_t*)0x7fff001feefb = t161;
    *(uint8_t*)0x7fff001feefa = t162;
    *(uint8_t*)0x7fff001feef9 = t163;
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
    *(uint8_t*)0x7fff001fef0f = t164;
    *(uint8_t*)0x7fff001fef0e = t165;
    *(uint8_t*)0x7fff001fef0d = t166;
    *(uint8_t*)0x7fff001fef0c = t167;
    *(uint8_t*)0x7fff001fef0b = t168;
    *(uint8_t*)0x7fff001fef0a = t169;
    *(uint8_t*)0x7fff001fef09 = t170;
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
    *(uint8_t*)0x7fff001fef37 = t171;
    *(uint8_t*)0x7fff001fef36 = t172;
    *(uint8_t*)0x7fff001fef35 = t173;
    *(uint8_t*)0x7fff001fef34 = t174;
    *(uint8_t*)0x7fff001fef33 = t175;
    *(uint8_t*)0x7fff001fef32 = t176;
    *(uint8_t*)0x7fff001fef31 = t177;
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
    *(uint8_t*)0x7fff001fef67 = t178;
    *(uint8_t*)0x7fff001fef66 = t179;
    *(uint8_t*)0x7fff001fef65 = t180;
    *(uint8_t*)0x7fff001fef64 = t181;
    *(uint8_t*)0x7fff001fef63 = t182;
    *(uint8_t*)0x7fff001fef62 = t183;
    *(uint8_t*)0x7fff001fef61 = t184;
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
    *(uint8_t*)0x7fff001fef7f = t185;
    *(uint8_t*)0x7fff001fef7e = t186;
    *(uint8_t*)0x7fff001fef7d = t187;
    *(uint8_t*)0x7fff001fef7c = t188;
    *(uint8_t*)0x7fff001fef7b = t189;
    *(uint8_t*)0x7fff001fef7a = t190;
    *(uint8_t*)0x7fff001fef79 = t191;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t192;
    *(uint8_t*)0x7fff001fefbe = t193;
    *(uint8_t*)0x7fff001fefbd = t194;
    *(uint8_t*)0x7fff001fefbc = t195;
    *(uint8_t*)0x7fff001fefbb = t196;
    *(uint8_t*)0x7fff001fefba = t197;
    *(uint8_t*)0x7fff001fefb9 = t198;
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

    // 0x1803fe022: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016e15e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0x30;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x95;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016e16c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2b;
    *(uint8_t*)0x7fff001fefde = 0x27;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x20;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0x9e;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18016e17e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa;
    *(uint8_t*)0x7fff001fefe6 = 0x3b;
    *(uint8_t*)0x7fff001fefe5 = 0x8f;
    *(uint8_t*)0x7fff001fefe4 = 0x7d;
    *(uint8_t*)0x7fff001fefe3 = 0x8f;
    *(uint8_t*)0x7fff001fefe2 = 0x3;
    *(uint8_t*)0x7fff001fefe1 = 0xbb;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18016e190: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x19;
    *(uint8_t*)0x7fff001fefee = 0xd8;
    *(uint8_t*)0x7fff001fefed = 0x9b;
    *(uint8_t*)0x7fff001fefec = 0x67;
    *(uint8_t*)0x7fff001fefeb = 0xd;
    *(uint8_t*)0x7fff001fefea = 0x6;
    *(uint8_t*)0x7fff001fefe9 = 0x3e;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18016e1a5: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x6c;
    *(uint8_t*)0x7fff001feff6 = 0xee;
    *(uint8_t*)0x7fff001feff5 = 0xd3;
    *(uint8_t*)0x7fff001feff4 = 0xdf;
    *(uint8_t*)0x7fff001feff3 = 0x89;
    *(uint8_t*)0x7fff001feff2 = 0x77;
    *(uint8_t*)0x7fff001feff1 = 0x24;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180ae46d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ae46eb: mov qword ptr [rbp - 0x448], rsi
    *(uint8_t*)0x7fff001fe9ef = t199;
    *(uint8_t*)0x7fff001fe9ee = t200;
    *(uint8_t*)0x7fff001fe9ed = t201;
    *(uint8_t*)0x7fff001fe9ec = t202;
    *(uint8_t*)0x7fff001fe9eb = t203;
    *(uint8_t*)0x7fff001fe9ea = t204;
    *(uint8_t*)0x7fff001fe9e9 = t205;
    *(uint64_t*)0x7fff001fe9e8 = v2833;

    // 0x180ae470e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfcf7650eb7564966;

    // 0x180ae4717: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2867;

    // 0x180ae479e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x180ae47f8: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3017;

    // 0x180ae4821: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x6c;
    *(uint8_t*)0x7fff001fec66 = 0x20;
    *(uint8_t*)0x7fff001fec65 = 0xba;
    *(uint8_t*)0x7fff001fec64 = 0x83;
    *(uint8_t*)0x7fff001fec63 = 0x4d;
    *(uint8_t*)0x7fff001fec62 = 0xb5;
    *(uint8_t*)0x7fff001fec61 = 0xdb;
    *(uint64_t*)0x7fff001fec60 = v3062;

    // 0x180ae483f: mov dword ptr [rbp - 0x1e0], edx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180ae4880: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1fb83e83d49782cd;

    // 0x180ae48e9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3388;

    // 0x180ae4905: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3429;

    // 0x180ae4919: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v2846;

    // 0x180ae4942: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x80;
    *(uint8_t*)0x7fff001fec6e = 0x91;
    *(uint8_t*)0x7fff001fec6d = 0x7c;
    *(uint8_t*)0x7fff001fec6c = 0x16;
    *(uint8_t*)0x7fff001fec6b = 0xdd;
    *(uint8_t*)0x7fff001fec6a = 0x9f;
    *(uint8_t*)0x7fff001fec69 = 0x1c;
    *(uint64_t*)0x7fff001fec68 = v3331;

    // 0x180ae499e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd9c30ce36e62bd6;

    // 0x180ae49af: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3639;

    // 0x180ae49c2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x508d81631db4b314;

    // 0x180ae4a3a: mov qword ptr [rbp - 0x450], r15
    *(uint8_t*)0x7fff001fe9e7 = 0x2b;
    *(uint8_t*)0x7fff001fe9e6 = 0x27;
    *(uint8_t*)0x7fff001fe9e5 = 0x96;
    *(uint8_t*)0x7fff001fe9e4 = 0x92;
    *(uint8_t*)0x7fff001fe9e3 = 0x20;
    *(uint8_t*)0x7fff001fe9e2 = 0xef;
    *(uint8_t*)0x7fff001fe9e1 = 0x9e;
    *(uint64_t*)0x7fff001fe9e0 = v3682;

    // 0x180ae4ac1: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3952;

    // 0x180ae4ad2: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v3972;

    // 0x180ae4ae8: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4008;

    // 0x180ae4afc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x33cf64c75e5fe67c;

    // 0x180ae4b85: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t206;
    *(uint8_t*)0x7fff001feae6 = t207;
    *(uint8_t*)0x7fff001feae5 = t208;
    *(uint8_t*)0x7fff001feae4 = t209;
    *(uint8_t*)0x7fff001feae3 = t210;
    *(uint8_t*)0x7fff001feae2 = t211;
    *(uint8_t*)0x7fff001feae1 = t212;
    *(uint64_t*)0x7fff001feae0 = v4047;

    // 0x180ae4bb1: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = t213;
    *(uint8_t*)0x7fff001fec76 = t214;
    *(uint8_t*)0x7fff001fec75 = t215;
    *(uint8_t*)0x7fff001fec74 = t216;
    *(uint8_t*)0x7fff001fec73 = t217;
    *(uint8_t*)0x7fff001fec72 = t218;
    *(uint8_t*)0x7fff001fec71 = t219;
    *(uint64_t*)0x7fff001fec70 = v4158;

    // 0x180ae4c07: mov qword ptr [rbp - 0x230], r12
    *(uint8_t*)0x7fff001fec07 = 0x6c;
    *(uint8_t*)0x7fff001fec06 = 0xee;
    *(uint8_t*)0x7fff001fec05 = 0xd3;
    *(uint8_t*)0x7fff001fec04 = 0xdf;
    *(uint8_t*)0x7fff001fec03 = 0x89;
    *(uint8_t*)0x7fff001fec02 = 0x77;
    *(uint8_t*)0x7fff001fec01 = 0x24;
    *(uint64_t*)0x7fff001fec00 = v2848;

    // 0x180ae4c27: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = t220;
    *(uint8_t*)0x7fff001fe9f6 = t221;
    *(uint8_t*)0x7fff001fe9f5 = t222;
    *(uint8_t*)0x7fff001fe9f4 = t223;
    *(uint8_t*)0x7fff001fe9f3 = t224;
    *(uint8_t*)0x7fff001fe9f2 = t225;
    *(uint8_t*)0x7fff001fe9f1 = t226;
    *(uint64_t*)0x7fff001fe9f0 = v4374;

    // 0x180ae4c64: and r12d, r8d
    *(bytes<0>*)<sym> = t227;

    // 0x180ae4c67: mov qword ptr [rbp - 0x360], r12
    *(uint8_t*)0x7fff001fead7 = t228;
    *(uint8_t*)0x7fff001fead6 = t229;
    *(uint8_t*)0x7fff001fead5 = t230;
    *(uint8_t*)0x7fff001fead4 = t231;
    *(uint8_t*)0x7fff001fead3 = t232;
    *(uint8_t*)0x7fff001fead2 = t233;
    *(uint8_t*)0x7fff001fead1 = t234;
    *(uint64_t*)0x7fff001fead0 = v4441;

    // 0x180ae4cbb: cmp r11, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x180ae4d00: cmp r15, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x180ae4d3a: mov ecx, r15d
    *(bytes<0>*)<sym> = t237;

    // 0x180ae4d49: cmp r14, r9
    *(bytes<0>*)<sym> = t238;

    // 0x180ae4d5e: movzx ecx, cl
    *(bytes<0>*)<sym> = t239;
    *(bytes<0>*)<sym> = t240;

    // 0x180ae4d6c: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v4743;

    // 0x180ae4d76: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v4763;

    // 0x180ae4d81: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v4776;

    // 0x180ae4d8e: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = t241;
    *(uint8_t*)0x7fff001fea16 = t242;
    *(uint8_t*)0x7fff001fea15 = t243;
    *(uint8_t*)0x7fff001fea14 = t244;
    *(uint8_t*)0x7fff001fea13 = t245;
    *(uint8_t*)0x7fff001fea12 = t246;
    *(uint8_t*)0x7fff001fea11 = t247;
    *(uint64_t*)0x7fff001fea10 = v4796;

    // 0x180ae4d9c: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = t248;
    *(uint8_t*)0x7fff001fea36 = t249;
    *(uint8_t*)0x7fff001fea35 = t250;
    *(uint8_t*)0x7fff001fea34 = t251;
    *(uint8_t*)0x7fff001fea33 = t252;
    *(uint8_t*)0x7fff001fea32 = t253;
    *(uint8_t*)0x7fff001fea31 = t254;
    *(uint64_t*)0x7fff001fea30 = v4814;

    // 0x180ae4de1: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v4875;

    // 0x180ae4df5: mov qword ptr [rbp - 0x338], r13
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v2831;

    // 0x180ae4e04: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v4911;

    // 0x180ae4e21: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x1;
    *(uint8_t*)0x7fff001fe9fb = 0x7f;
    *(uint8_t*)0x7fff001fe9fa = 0xff;
    *(uint8_t*)0x7fff001fe9f9 = 0xb6;
    *(uint64_t*)0x7fff001fe9f8 = v4932;

    // 0x180ae4e2c: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x21;
    *(uint8_t*)0x7fff001feace = 0xc0;
    *(uint8_t*)0x7fff001feacd = 0xbc;
    *(uint8_t*)0x7fff001feacc = 0x28;
    *(uint8_t*)0x7fff001feacb = 0x30;
    *(uint8_t*)0x7fff001feaca = 0x62;
    *(uint8_t*)0x7fff001feac9 = 0x95;
    *(uint64_t*)0x7fff001feac8 = v4951;

    // 0x180ae4e37: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t255;
    *(uint8_t*)0x7fff001fec7e = t256;
    *(uint8_t*)0x7fff001fec7d = t257;
    *(uint8_t*)0x7fff001fec7c = t258;
    *(uint8_t*)0x7fff001fec7b = t259;
    *(uint8_t*)0x7fff001fec7a = t260;
    *(uint8_t*)0x7fff001fec79 = t261;
    *(uint64_t*)0x7fff001fec78 = v4964;

    // 0x180ae4e42: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v4977;

    // 0x180ae4e4d: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v4990;

    // 0x180ae4e58: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = t262;
    *(uint8_t*)0x7fff001fea4e = t263;
    *(uint8_t*)0x7fff001fea4d = t264;
    *(uint8_t*)0x7fff001fea4c = t265;
    *(uint8_t*)0x7fff001fea4b = t266;
    *(uint8_t*)0x7fff001fea4a = t267;
    *(uint8_t*)0x7fff001fea49 = t268;
    *(uint64_t*)0x7fff001fea48 = v5003;

    // 0x180ae4e66: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = t269;
    *(uint8_t*)0x7fff001fea3e = t270;
    *(uint8_t*)0x7fff001fea3d = t271;
    *(uint8_t*)0x7fff001fea3c = t272;
    *(uint8_t*)0x7fff001fea3b = t273;
    *(uint8_t*)0x7fff001fea3a = t274;
    *(uint8_t*)0x7fff001fea39 = t275;
    *(uint64_t*)0x7fff001fea38 = v5016;

    // 0x180ae4e74: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x7f;
    *(uint8_t*)0x7fff001fea24 = 0xff;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x1f;
    *(uint8_t*)0x7fff001fea21 = 0xf0;
    *(uint64_t*)0x7fff001fea20 = v5029;

    // 0x180ae4e82: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t276;
    *(uint8_t*)0x7fff001feaee = t277;
    *(uint8_t*)0x7fff001feaed = t278;
    *(uint8_t*)0x7fff001feaec = t279;
    *(uint8_t*)0x7fff001feaeb = t280;
    *(uint8_t*)0x7fff001feaea = t281;
    *(uint8_t*)0x7fff001feae9 = t282;
    *(uint64_t*)0x7fff001feae8 = v5042;

    // 0x180ae4e90: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = t283;
    *(uint8_t*)0x7fff001fea2e = t284;
    *(uint8_t*)0x7fff001fea2d = t285;
    *(uint8_t*)0x7fff001fea2c = t286;
    *(uint8_t*)0x7fff001fea2b = t287;
    *(uint8_t*)0x7fff001fea2a = t288;
    *(uint8_t*)0x7fff001fea29 = t289;
    *(uint64_t*)0x7fff001fea28 = v5055;

    // 0x180ae4e9e: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t290;
    *(uint8_t*)0x7fff001feaf6 = t291;
    *(uint8_t*)0x7fff001feaf5 = t292;
    *(uint8_t*)0x7fff001feaf4 = t293;
    *(uint8_t*)0x7fff001feaf3 = t294;
    *(uint8_t*)0x7fff001feaf2 = t295;
    *(uint8_t*)0x7fff001feaf1 = t296;
    *(uint64_t*)0x7fff001feaf0 = v5068;

    // 0x180ae4eac: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = t297;
    *(uint8_t*)0x7fff001fea0e = t298;
    *(uint8_t*)0x7fff001fea0d = t299;
    *(uint8_t*)0x7fff001fea0c = t300;
    *(uint8_t*)0x7fff001fea0b = t301;
    *(uint8_t*)0x7fff001fea0a = t302;
    *(uint8_t*)0x7fff001fea09 = t303;
    *(uint64_t*)0x7fff001fea08 = v5081;

    // 0x180ae4eba: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v5094;

    // 0x180ae4ec8: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5107;

    // 0x180ae4ed6: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5120;

    // 0x180ae4eeb: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0xa;
    *(uint8_t*)0x7fff001fea46 = 0x3b;
    *(uint8_t*)0x7fff001fea45 = 0x8f;
    *(uint8_t*)0x7fff001fea44 = 0x7d;
    *(uint8_t*)0x7fff001fea43 = 0x8f;
    *(uint8_t*)0x7fff001fea42 = 0x3;
    *(uint8_t*)0x7fff001fea41 = 0xbb;
    *(uint64_t*)0x7fff001fea40 = v5135;

    // 0x180ae4f13: mov qword ptr [rbp - 0x2c0], rax
    *(uint64_t*)0x7fff001feb70 = v5163;

    // 0x180ae4f2e: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v5182;

    // 0x180ae4f42: mov qword ptr [rbp - 0x2b0], rdi
    *(uint64_t*)0x7fff001feb80 = v5202;

    // 0x180ae4f62: mov qword ptr [rbp - 0x2a8], rdi
    *(uint64_t*)0x7fff001feb88 = v5249;

    // 0x180ae4f7d: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ae4f92: mov qword ptr [rbp - 0x220], rdi
    *(uint64_t*)0x7fff001fec10 = v5306;

    // 0x180ae4fa4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5328;

    // 0x180ae4fb2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5349;

    // 0x180ae4fb9: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v5366;

    // 0x180ae4fd9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae4fde: mov byte ptr [rbp - 0xf0], cl
    *(uint8_t*)0x7fff001fed40 = 0x0;

    // 0x180ae4fe8: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae4ffb: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v5458;

    // 0x180ae500b: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5485;

    // 0x180ae5019: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v5512;

    // 0x180ae5037: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ae5040: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5304;

    // 0x180ae504a: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5324;

    // 0x180ae507d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5677;

    // 0x180ae50a0: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50af: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50b9: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50d5: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50df: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50ff: mov byte ptr [rbp - 0xf], cl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x180ae5102: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5110: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5126: mov byte ptr [rbp - 0x174], al
    *(uint8_t*)0x7fff001fecbc = 0x0;

    // 0x180ae512c: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5138: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5152: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x180ae515c: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5169: cmp al, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae516e: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae517c: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae519d: mov dword ptr [rbp - 0x2b8], eax
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x180ae51a7: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v6162;

    // 0x180ae51ba: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x180ae51d2: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180ae5343: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180ae5350: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6713;

    // 0x180ae538b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6818;

    // 0x180ae53a7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6865;

    // 0x180ae53c7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae53cd: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae53cf: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ae53dd: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6940;

    // 0x180ae53e8: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v6960;

    // 0x180ae540e: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v7017;

    // 0x180ae5422: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7056;

    // 0x180ae543b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7092;

    // 0x180ae5454: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v7128;

    // 0x180ae546a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5472: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae548d: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5498: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54b7: mov byte ptr [rbp - 0xe], cl
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x180ae54ba: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54c2: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54d7: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180ae54da: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54e3: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54f2: cmp byte ptr [rbp - 2], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5502: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5508: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5516: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae552c: mov dword ptr [rbp - 0x318], edx
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x180ae5536: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7539;

    // 0x180ae5541: mov dword ptr [rbp - 0x31c], eax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x180ae5555: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x180ae5690: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7810;

    // 0x180ae56a9: mov byte ptr [rbp - 0x248], al
    *(uint8_t*)0x7fff001febe8 = 0x0;

    // 0x180ae56d7: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ae57df: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ae580e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8458;

    // 0x180ae5848: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8531;

    // 0x180ae58a8: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8649;

    // 0x180ae58dd: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae58ed: cmp r9b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae58f4: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae58ff: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5926: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180ae5932: mov byte ptr [rbp - 0x11], sil
    *(uint8_t*)0x7fff001fee1f = 0x88;

    // 0x180ae59a6: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v9085;

    // 0x180ae59b5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9112;

    // 0x180ae59be: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v9131;

    // 0x180ae59ce: mov byte ptr [rbp - 0x44], al
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x180ae59db: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v9174;

    // 0x180ae59ec: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9196;

    // 0x180ae59fd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9218;

    // 0x180ae5a24: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v9276;

    // 0x180ae5a47: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v9323;

    // 0x180ae5a5d: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a6e: mov dword ptr [rbp - 0x60], r8d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180ae5a7a: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a85: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a9e: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5aa8: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5abf: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ae1: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae5ae7: mov dword ptr [rbp - 0x310], r8d
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x180ae5af6: mov byte ptr [rbp - 0x72], r12b
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x180ae5afa: cmp r12b, dil
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae5b06: cmp r12b, byte ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b10: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v9635;

    // 0x180ae5b1c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b33: mov byte ptr [rbp - 0x73], dl
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x180ae5b3f: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5b46: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b52: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b70: mov dword ptr [rbp - 0x30c], edx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x180ae5b7d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9834;

    // 0x180ae5b98: mov dword ptr [rbp - 0x314], eax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x180ae5ce5: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10098;

    // 0x180ae5d15: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180ae5d29: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10364;

    // 0x180ae5d39: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10385;

    // 0x180ae5d5c: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10413;

    // 0x180ae5d9c: mov qword ptr [rbp - 0x210], r8
    *(uint64_t*)0x7fff001fec20 = v10527;

    // 0x180ae5db5: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v10559;

    // 0x180ae5dd0: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10602;

    // 0x180ae5deb: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v10640;

    // 0x180ae5df2: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5dfc: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10670;

    // 0x180ae5e03: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5e23: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v10714;

    // 0x180ae5e2c: mov qword ptr [rbp - 0x1f0], r15
    *(uint64_t*)0x7fff001fec40 = v10703;

    // 0x180ae5e58: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v10799;

    // 0x180ae5e71: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10838;

    // 0x180ae5e8d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v10872;

    // 0x180ae5ea0: mov qword ptr [rbp - 0x290], r10
    *(uint64_t*)0x7fff001feba0 = v10899;

    // 0x180ae5eb5: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ec6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ecf: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5eea: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ef5: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f1c: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f22: mov byte ptr [rbp - 0x6f], dl
    *(uint8_t*)0x7fff001fedc1 = 0x0;

    // 0x180ae5f2b: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f42: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f44: mov byte ptr [rbp - 0x70], dl
    *(uint8_t*)0x7fff001fedc0 = 0x0;

    // 0x180ae5f4f: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f64: mov dword ptr [rbp - 0x300], esi
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x180ae5f7a: cmp al, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae5f84: cmp r9b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae5f93: cmp dl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5f99: mov dword ptr [rbp - 0x304], ecx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x180ae5fa3: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11325;

    // 0x180ae5fbb: mov dword ptr [rbp - 0x308], ecx
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x180ae610c: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11601;

    // 0x180ae612b: mov byte ptr [rbp - 0x45], dl
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x180ae6285: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12225;

    // 0x180ae62b1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12296;

    // 0x180ae631c: cmp r9b, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x180ae632f: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6337: test al, 0x1f
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180ae6343: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae636a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12561;

    // 0x180ae6375: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12574;

    // 0x180ae637f: mov byte ptr [rbp - 0x71], r8b
    *(uint8_t*)0x7fff001fedbf = 0x88;

    // 0x180ae648a: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v13003;

    // 0x180ae6498: mov dword ptr [rbp - 0x288], edx
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180ae64a0: mov dword ptr [rbp - 0x280], esi
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x180ae64a9: mov dword ptr [rbp - 0x34], r10d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180ae64b2: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180ae64cc: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180ae64db: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v13112;

    // 0x180ae6509: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae650f: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6549: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v13246;

    // 0x180ae6550: mov byte ptr [rbp - 0x46], dil
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x180ae655b: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13282;

    // 0x180ae658e: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6598: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65bb: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65c6: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65ea: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65f7: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae660f: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae661a: mov dword ptr [rbp - 0x234], r10d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x180ae662d: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6640: cmp r13b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6650: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6656: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6663: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae667a: mov dword ptr [rbp - 0x2fc], ebx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x180ae6684: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v13736;

    // 0x180ae669c: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v13774;

    // 0x180ae67db: mov dword ptr [rbp - 0xd8], r10d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180ae67f9: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180ae680e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14242;

    // 0x180ae684e: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180ae687a: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6881: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae68a2: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v14440;

    // 0x180ae68bb: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v14479;

    // 0x180ae68d2: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v14513;

    // 0x180ae691e: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6927: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae693e: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6948: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6966: mov byte ptr [rbp - 0x6d], al
    *(uint8_t*)0x7fff001fedc3 = 0x0;

    // 0x180ae6969: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6972: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6984: mov byte ptr [rbp - 0x6e], al
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x180ae6987: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6993: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69a4: cmp byte ptr [rbp - 0x150], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae69b2: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69c2: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69ce: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69ef: mov dword ptr [rbp - 0x2f8], edx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x180ae69fc: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14990;

    // 0x180ae6a07: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180ae6a18: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x180ae6b5d: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15266;

    // 0x180ae6b7a: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180ae6b9f: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180ae6cda: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v15879;

    // 0x180ae6d44: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16018;

    // 0x180ae6d7a: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae6d83: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae6da0: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16160;

    // 0x180ae6dc7: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6de1: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180ae6e50: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v16485;

    // 0x180ae6e69: mov byte ptr [rbp - 0x6c], al
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x180ae6e6f: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v16540;

    // 0x180ae6e8c: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v16573;

    // 0x180ae6e9a: mov dword ptr [rbp - 0x2ec], ebx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x180ae6ea5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16616;

    // 0x180ae6ecd: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6eeb: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6ef6: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f19: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f24: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f4c: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f6f: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae6f7d: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae6f8a: cmp r15b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f94: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v16955;

    // 0x180ae6fa1: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6fc4: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6fce: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6fd5: mov qword ptr [rbp - 0x3c0], r11
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v17065;

    // 0x180ae6fe4: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7001: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17135;

    // 0x180ae701a: mov dword ptr [rbp - 0x2f4], edi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x180ae7023: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180ae7038: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v17231;

    // 0x180ae7159: mov byte ptr [rbp - 0x6a], dil
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x180ae718e: mov byte ptr [rbp - 0x6b], bl
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x180ae7194: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v17675;

    // 0x180ae71a6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17698;

    // 0x180ae71c7: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17724;

    // 0x180ae71d7: mov byte ptr [rbp - 0x69], al
    *(uint8_t*)0x7fff001fedc7 = 0x0;

    // 0x180ae71fe: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180ae7226: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae722c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7283: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v18011;

    // 0x180ae72ae: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72b8: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72d1: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72db: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72f2: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72fa: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7310: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae731c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7330: cmp byte ptr [rbp - 0xd0], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae7344: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae734b: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7359: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae736f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18416;

    // 0x180ae7390: mov dword ptr [rbp - 0x2f0], edi
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x180ae739d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18487;

    // 0x180ae73a8: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v18500;

    // 0x180ae73bf: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v18538;

    // 0x180ae7639: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19302;

    // 0x180ae7699: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19439;

    // 0x180ae76ca: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae76d2: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae7715: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae7735: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19709;

    // 0x180ae787e: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ae7891: cmp word ptr [rbp - 0x288], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae789f: cmp word ptr [rbp - 0x34], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7984: cmp word ptr [rbp - 0x30], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7996: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79a7: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79b5: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79f9: mov dword ptr [rcx + rax], r11d
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint8_t*)0x7fff001feaa0 = 0x0;
    *(uint32_t*)0x7fff001feaa0 = 0x0;

    // 0x180ae7a18: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint64_t*)0x7fff001fee08 = v20809;

    // 0x180ae7a36: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v20846;

    // 0x180ae7a58: cmp rdx, rax
    *(bytes<0>*)<sym> = v20872;

    // 0x180ae7ab0: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t304;
    *(uint8_t*)0x7fff001fec2e = t305;
    *(uint8_t*)0x7fff001fec2d = t306;
    *(uint8_t*)0x7fff001fec2c = t307;
    *(uint8_t*)0x7fff001fec2b = t308;
    *(uint8_t*)0x7fff001fec2a = t309;
    *(uint8_t*)0x7fff001fec29 = t310;
    *(uint64_t*)0x7fff001fec28 = v20975;

    // 0x180ae7b00: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint32_t*)0x7fff001fee24 = t312;

    // 0x180ae7b9f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v21228;

    // 0x180ae7ba9: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v21247;

    // 0x180ae7bc8: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0xc2;
    *(uint8_t*)0x7fff001feb6e = 0xd1;
    *(uint8_t*)0x7fff001feb6d = 0xd;
    *(uint8_t*)0x7fff001feb6c = 0x14;
    *(uint8_t*)0x7fff001feb6b = 0x87;
    *(uint8_t*)0x7fff001feb6a = 0xb1;
    *(uint8_t*)0x7fff001feb69 = 0x6d;
    *(uint64_t*)0x7fff001feb68 = v21279;

    // 0x180ae7c1e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = t313;
    *(uint8_t*)0x7fff001fec2e = t314;
    *(uint8_t*)0x7fff001fec2d = t315;
    *(uint8_t*)0x7fff001fec2c = t316;
    *(uint8_t*)0x7fff001fec2b = t317;
    *(uint8_t*)0x7fff001fec2a = t318;
    *(uint8_t*)0x7fff001fec29 = t319;
    *(uint64_t*)0x7fff001fec28 = v21348;

    // 0x180ae7ce2: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = t320;
    *(uint8_t*)0x7fff001feb8e = t321;
    *(uint8_t*)0x7fff001feb8d = t322;
    *(uint8_t*)0x7fff001feb8c = t323;
    *(uint8_t*)0x7fff001feb8b = t324;
    *(uint8_t*)0x7fff001feb8a = t325;
    *(uint8_t*)0x7fff001feb89 = t326;
    *(uint64_t*)0x7fff001feb88 = v21576;

    // 0x180ae7d05: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t327;
    *(uint8_t*)0x7fff001febae = t328;
    *(uint8_t*)0x7fff001febad = t329;
    *(uint8_t*)0x7fff001febac = t330;
    *(uint8_t*)0x7fff001febab = t331;
    *(uint8_t*)0x7fff001febaa = t332;
    *(uint8_t*)0x7fff001feba9 = t333;
    *(uint64_t*)0x7fff001feba8 = v21607;

    // 0x180ae7d1e: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v21630;

    // 0x180ae7d30: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21647;

    // 0x180ae7d37: movzx eax, byte ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t334;

    // 0x180ae7d3d: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21665;

    // 0x180ae7d5e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xd1;
    *(uint8_t*)0x7fff001fed62 = 0xb1;
    *(uint8_t*)0x7fff001fed61 = 0xa1;
    *(uint64_t*)0x7fff001fed60 = v21707;

    // 0x180ae7d6f: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v21727;

    // 0x180ae7d7c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0xb1;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v21754;

    // 0x180ae7da3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xd1;
    *(uint8_t*)0x7fff001fed9a = 0xb2;
    *(uint8_t*)0x7fff001fed99 = 0x2d;
    *(uint64_t*)0x7fff001fed98 = v21796;

    // 0x180ae7db6: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180ae7dcb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21853;

    // 0x180ae7de2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x6;
    *(uint8_t*)0x7fff001fee12 = 0x8d;
    *(uint8_t*)0x7fff001fee11 = 0x91;
    *(uint64_t*)0x7fff001fee10 = v21888;

    // 0x180ae7df2: mov byte ptr [rbp - 0x34], al
    *(uint8_t*)0x7fff001fedfc = 0x8;

    // 0x180ae7e03: cmp byte ptr [rbp - 0xf0], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae7e1f: cmp byte ptr [rbp - 0xf], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae7e25: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae7e42: cmp byte ptr [rbp - 0x174], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae7e4b: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae7e61: mov dword ptr [rbp - 0x15c], ecx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x88;
    *(uint32_t*)0x7fff001fecd4 = 0x88;

    // 0x180ae7f37: mov dword ptr [rbp - 0x28], r11d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180ae7fd9: mov dword ptr [rbp - 0xac], r11d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180ae7fed: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v22556;

    // 0x180ae7ffd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xd1;
    *(uint8_t*)0x7fff001fedb2 = 0xb1;
    *(uint8_t*)0x7fff001fedb1 = 0xa1;
    *(uint64_t*)0x7fff001fedb0 = v22571;

    // 0x180ae800b: mov byte ptr [rbp - 0xec], al
    *(uint8_t*)0x7fff001fed44 = 0x87;

    // 0x180ae8014: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0xd1;
    *(uint8_t*)0x7fff001febb2 = 0xb1;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22617;

    // 0x180ae8025: mov byte ptr [rbp - 0xd], dl
    *(uint8_t*)0x7fff001fee23 = 0x76;

    // 0x180ae8032: mov byte ptr [rbp - 0xc], dl
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x180ae8068: cmp byte ptr [rbp - 2], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae8082: cmp byte ptr [rbp - 0xe], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8088: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae80a6: cmp byte ptr [rbp - 3], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae80ac: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;
```
