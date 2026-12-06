# Devirtualized pseudocode — chain driver_14046e004

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e004` |
| seed | `0xc7de391bd809a01d` |
| insns_emulated | `4000` |
| expected_insns | `827` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d2e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 795 |
| raw mem_writes | 7139 |
| stmts after lifting | 7934 |
| constant-only writes before fold | 7288 |
| constant-only writes after fold  | 7288 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 6742 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d2e3
```

## CSE common sub-expressions

```
    t1 = (v4637 ^ v4633)
    t2 = (v4639 * v4633)
    t3 = (v4650 >> 0x3c)
    t4 = (v4659 >> 0x20)
    t5 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
    t6 = (v4668 ^ v4646)
    t7 = (v4684 ^ v4682)
    t8 = (v4686 * v4682)
    t9 = (v4697 >> 0x3c)
   t10 = (v4706 >> 0x20)
   t11 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t12 = (v4675 * v4633)
   t13 = (v4715 ^ v4693)
   t14 = (v4726 * v4682)
   t15 = (v4733 ^ v4722)
   t16 = (v4746 ^ v4744)
   t17 = (v4748 * v4744)
   t18 = (v4759 >> 0x3c)
   t19 = (v4768 >> 0x20)
   t20 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t21 = (v4784 ^ v4737)
   t22 = (v4777 ^ v4755)
   t23 = (v4804 * v4744)
   t24 = (v4811 ^ v4722)
   t25 = (v4877 ^ v4870)
   t26 = concat(0x0, ((v4891 == 1) ? 0x1 : 0x0))
   t27 = (v4904 ^ v4902)
   t28 = (v4906 * v4902)
   t29 = (v4917 >> 0x3c)
   t30 = (v4926 >> 0x20)
   t31 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t32 = (v4935 ^ v4913)
   t33 = (v4957 * v4902)
   t34 = (v4964 ^ v4722)
   t35 = (v4975 ^ v4968)
   t36 = (v4886 | v4786)
   t37 = (v4995 | v4977)
   t38 = concat(0x0, ((v5014 == 0) ? 0x1 : 0x0))
   t39 = zext<?>(v5018)
   t40 = zext<?>(v5066)
   t41 = zext<?>(v5074)
   t42 = (v5140 * v5075)
   t43 = (v5148 + v5111)
   t44 = (v5166 ^ v5162)
   t45 = (v5168 * v5162)
   t46 = (v5179 >> 0x3c)
   t47 = (v5188 >> 0x20)
   t48 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t49 = (v5206 ^ v5204)
   t50 = (v5210 * v5204)
   t51 = (v5221 >> 0x3c)
   t52 = (v5230 >> 0x20)
   t53 = (v5232 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
   t54 = (v5197 ^ v5175)
   t55 = (v5246 * v5162)
   t56 = (v5239 ^ v5217)
   t57 = (v5257 * v5204)
   t58 = (v5264 ^ v5253)
   t59 = (v5275 ^ v5268)
   t60 = (v5286 ^ v5284)
   t61 = (v5290 * v5284)
   t62 = (v5301 >> 0x3c)
   t63 = (v5310 >> 0x20)
   t64 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t65 = (v5319 ^ v5297)
   t66 = (v5326 * v5284)
   t67 = (v5333 ^ v5253)
   t68 = (v5344 ^ v5337)
   t69 = (v5366 - v5160)
   t70 = (v5346 | v5277)
   t71 = concat(0x0, ((v5398 == 1) ? 0x1 : 0x0))
   t72 = (v5404 ^ v5402)
   t73 = (v5406 * v5402)
   t74 = (v5417 >> 0x3c)
   t75 = (v5426 >> 0x20)
   t76 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t77 = concat(0x0, (((v5398 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v5435 ^ v5413)
   t79 = (v5449 * v5402)
   t80 = (v5456 ^ v5253)
   t81 = concat(0x0, ((v5482 == 1) ? 0x1 : 0x0))
   t82 = (v5488 ^ v5486)
   t83 = (v5490 * v5486)
   t84 = (v5501 >> 0x3c)
   t85 = (v5510 >> 0x20)
   t86 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t87 = zext<?>(v5527)
   t88 = zext<?>(v5530)
   t89 = (v5519 ^ v5497)
   t90 = (v5538 * v5486)
   t91 = (v5545 ^ v5253)
   t92 = (v5549 - v5160)
   t93 = (v5556 - v5389)
   t94 = (v5614 + v5564)
   t95 = (v5616 * v5531)
   t96 = (v5389 + v5771)
   t97 = (v5810 + v5160)
   t98 = (v5820 - v5812)
   t99 = (v5994 - v5160)
  t100 = (v5996 - v5389)
  t101 = (v6004 - v5771)
  t102 = (v6012 - v5830)
  t103 = (v6028 + v6020)
  t104 = (v5812 + v2794)
  t105 = (v6038 + v5830)
  t106 = (v6046 + v6058)
  t107 = (v6088 | v6090)
  t108 = (v6130 | v4786)
  t109 = concat(0x0, ((v6137 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6141)
  t111 = zext<?>(v6144)
  t112 = zext<?>(v6186)
  t113 = zext<?>(v6194)
  t114 = (v6195 | v6092)
  t115 = (v6202 * v6080)
  t116 = (v6215 - v6209)
  t117 = (v6080 - v6209)
  t118 = (v6223 + v6243)
  t119 = (v6233 - v6243)
  t120 = zext<?>(v6361)
  t121 = zext<?>(v6364)
  t122 = (v6365 + v6365)
  t123 = (v6359 + v6380)
  t124 = (v6382 - v6372)
  t125 = (v6384 & v6394)
  t126 = (v6403 >> 0x21)
  t127 = (v6359 >> 0x20)
  t128 = zext<?>(v6419)
  t129 = zext<?>(v6435)
  t130 = (v6386 & v6394)
  t131 = zext<?>(v6459)
  t132 = zext<?>(v6468)
  t133 = (v6469 << 0x21)
  t134 = (v6477 | v6444)
  t135 = (v6498 | v6092)
  t136 = (v6512 - v6484)
  t137 = (v6505 | v6522)
  t138 = (v6524 * v6514)
  t139 = (v6531 + v6484)
  t140 = (v6522 * v6677)
  t141 = (v6677 - v6685)
  t142 = (v6697 + v6689)
  t143 = (v6699 + 0x9f129)
  t144 = (v6689 - v6715)
  t145 = (v6727 + v6719)
  t146 = (v6729 * v5531)
  t147 = (v6719 - v6737)
  t148 = (v6749 + v6741)
  t149 = (v6741 - v6759)
  t150 = (v6771 + v6763)
  t151 = (v6793 + v6685)
  t152 = (v6801 + v6715)
  t153 = (v6809 + v6737)
  t154 = (v6817 + v6759)
  t155 = (v6841 + v6833)
  t156 = (v6843 + v6068)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2807)
  t242 = extract<55:48>(v2807)
  t243 = extract<47:40>(v2807)
  t244 = extract<39:32>(v2807)
  t245 = extract<31:24>(v2807)
  t246 = extract<23:16>(v2807)
  t247 = extract<15:8>(v2807)
  t248 = extract<63:56>(v2820)
  t249 = extract<55:48>(v2820)
  t250 = extract<47:40>(v2820)
  t251 = extract<39:32>(v2820)
  t252 = extract<31:24>(v2820)
  t253 = extract<23:16>(v2820)
  t254 = extract<15:8>(v2820)
  t255 = extract<63:56>(v2833)
  t256 = extract<55:48>(v2833)
  t257 = extract<47:40>(v2833)
  t258 = extract<39:32>(v2833)
  t259 = extract<31:24>(v2833)
  t260 = extract<23:16>(v2833)
  t261 = extract<15:8>(v2833)
  t262 = extract<63:56>(v3032)
  t263 = extract<55:48>(v3032)
  t264 = extract<47:40>(v3032)
  t265 = extract<39:32>(v3032)
  t266 = extract<31:24>(v3032)
  t267 = extract<23:16>(v3032)
  t268 = extract<15:8>(v3032)
  t269 = extract<63:56>(v3045)
  t270 = extract<55:48>(v3045)
  t271 = extract<47:40>(v3045)
  t272 = extract<39:32>(v3045)
  t273 = extract<31:24>(v3045)
  t274 = extract<23:16>(v3045)
  t275 = extract<15:8>(v3045)
  t276 = extract<63:56>(v4786)
  t277 = extract<55:48>(v4786)
  t278 = extract<47:40>(v4786)
  t279 = extract<39:32>(v4786)
  t280 = extract<31:24>(v4786)
  t281 = extract<23:16>(v4786)
  t282 = extract<15:8>(v4786)
  t283 = ((v4891 == 1) ? 0x1 : 0x0)
  t284 = extract<31:0>(v4893)
  t285 = extract<63:56>(v4977)
  t286 = extract<55:48>(v4977)
  t287 = extract<47:40>(v4977)
  t288 = extract<39:32>(v4977)
  t289 = extract<31:24>(v4977)
  t290 = extract<23:16>(v4977)
  t291 = extract<15:8>(v4977)
  t292 = (extract<31:0>(v5016) & 0x1)
  t293 = (v5018 & 0x1)
  t294 = (v5066 & 0x1)
  t295 = extract<63:56>(v5075)
  t296 = extract<55:48>(v5075)
  t297 = extract<47:40>(v5075)
  t298 = extract<39:32>(v5075)
  t299 = extract<31:24>(v5074)
  t300 = extract<23:16>(v5074)
  t301 = extract<15:8>(v5074)
  t302 = (v5460 - v5467)
  t303 = (((v5398 == 1) ? 0x1 : 0x0) & 0x1)
  t304 = zext<?>(v5526)
  t305 = (extract<31:0>(v5484) & v5527)
  t306 = extract<63:56>(v5531)
  t307 = extract<55:48>(v5531)
  t308 = extract<47:40>(v5531)
  t309 = extract<39:32>(v5531)
  t310 = extract<31:24>(v5530)
  t311 = extract<23:16>(v5530)
  t312 = extract<15:8>(v5530)
  t313 = (v6141 & extract<31:0>(v6139))
  t314 = (v6144 & 0x9a)
  t315 = (v6186 & 0x1)
  t316 = extract<63:56>(v6068)
  t317 = extract<55:48>(v6068)
  t318 = extract<47:40>(v6068)
  t319 = extract<39:32>(v6068)
  t320 = extract<31:24>(v6068)
  t321 = extract<23:16>(v6068)
  t322 = extract<15:8>(v6068)
  t323 = extract<63:56>(v6267)
  t324 = extract<55:48>(v6267)
  t325 = extract<47:40>(v6267)
  t326 = extract<39:32>(v6267)
  t327 = extract<31:24>(v6267)
  t328 = extract<23:16>(v6267)
  t329 = extract<15:8>(v6267)
  t330 = extract<31:0>(v6359)
  t331 = (v6361 & 0xb1188165)
  t332 = (extract<31:0>(v6412) & 0x36a79829)
  t333 = (v6396 - v6380)
  t334 = (extract<31:0>(v6405) + zext<?>(v6429))
  t335 = (v6396 - v6444)
  t336 = (v6435 - (v6419 + zext<?>(v6453)))
  t337 = (v6459 + 0x1b53cc14)
  t338 = extract<63:56>(v6535)
  t339 = extract<55:48>(v6535)
  t340 = extract<47:40>(v6535)
  t341 = extract<39:32>(v6535)
  t342 = extract<31:24>(v6535)
  t343 = extract<23:16>(v6535)
  t344 = extract<15:8>(v6535)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400cc0c4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425e0645: mov rbp, rsp
    rbp = v2770;

    // 0x1425e064f: mov r13, r12
    r13 = v2673;

    // 0x1425e0652: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425e065a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425e0666: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425e066f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1425e067b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1425e0683: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1425e06c9: mov rdi, rsi
    rdi = v2915;

    // 0x1425e0705: imul rcx, rdx
    rcx = v2890;

    // 0x1425e0709: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1425e0717: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1425e0723: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1425e0732: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425e0776: mov rsi, rcx
    rsi = v3060;

    // 0x1425e0779: mov r8, rcx
    r8 = v3060;

    // 0x1425e077c: xor rsi, rdx
    rsi = v3097;

    // 0x1425e0783: mov rcx, rsi
    rcx = v3110;

    // 0x1425e078a: mov r11, rsi
    r11 = v3110;

    // 0x1425e07b2: mov rdx, r8
    rdx = v3101;

    // 0x1425e07b5: xor rdx, rax
    rdx = v3160;

    // 0x1425e07bc: mov rcx, rdx
    rcx = v3171;

    // 0x1425e07c3: mov rsi, rdx
    rsi = v3171;

    // 0x1425e07e4: mov rax, r11
    rax = v3156;

    // 0x1425e080c: mov rsi, r8
    rsi = v3101;

    // 0x1425e0813: xor rsi, rdx
    rsi = v3264;

    // 0x1425e081a: mov rcx, rsi
    rcx = v3286;

    // 0x1425e0821: mov r11, rsi
    r11 = v3286;

    // 0x1425e0863: mov rsi, r8
    rsi = v3101;

    // 0x1425e0866: xor rsi, rdx
    rsi = v3383;

    // 0x1425e086d: mov rcx, rsi
    rcx = v3394;

    // 0x1425e0874: mov r11, rsi
    r11 = v3394;

    // 0x1425e08b4: imul rcx, rbx
    rcx = v3141;

    // 0x1425e08b8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2846;

    // 0x1425e08c2: mov rdi, r15
    rdi = v3507;

    // 0x1425e08d8: mov r15, qword ptr [rbp - 0x10]
    r15 = v2947;

    // 0x1425e08dc: imul rax, r15
    rax = v3543;

    // 0x1425e0900: mov r8, qword ptr [rbp - 0x18]
    r8 = v2915;

    // 0x1425e0904: imul rcx, r8
    rcx = v3584;

    // 0x1425e092c: mov r9, rsi
    r9 = v3629;

    // 0x1425e0962: imul rsi, r9
    rsi = v3687;

    // 0x1425e09a1: imul rsi, r15
    rsi = v3789;

    // 0x1425e09ca: mov rax, qword ptr [rbp - 0x20]
    rax = v3019;

    // 0x1425e09ce: mov r15, rax
    r15 = v3838;

    // 0x1425e09e2: mov rcx, r14
    rcx = v3863;

    // 0x1425e09f0: add rcx, r11
    rcx = v3876;

    // 0x1425e0a01: mov rdi, r12
    rdi = v3899;

    // 0x1425e0a08: add rdi, rcx
    rdi = v3880;

    // 0x1425e0a23: add rbx, rbx
    rbx = v3938;

    // 0x1425e0a2c: add rdi, r13
    rdi = v3953;

    // 0x1425e0a2f: mov rdx, rdi
    rdx = v3955;

    // 0x1425e0a32: sub rdi, rbx
    rdi = v3955;

    // 0x1425e0a35: imul r9, r8
    r9 = v3828;

    // 0x1425e0a68: mov r8, qword ptr [rbp - 0x20]
    r8 = v3019;

    // 0x1425e0a6c: mov rax, r8
    rax = v4041;

    // 0x1425e0a83: mov r14, r10
    r14 = v3929;

    // 0x1425e0ab4: mov rax, r14
    rax = v4081;

    // 0x1425e0aef: imul rcx, qword ptr [rbp - 0x58]
    rcx = v4242;

    // 0x1425e0b01: mov rsi, r8
    rsi = v4041;

    // 0x1425e0b04: xor rsi, rdx
    rsi = v4272;

    // 0x1425e0b0b: mov rcx, rsi
    rcx = v4283;

    // 0x1425e0b12: mov rax, rsi
    rax = v4283;

    // 0x1425e0b29: mov r10, r8
    r10 = v4041;

    // 0x1425e0b2c: xor r10, rsi
    r10 = v4319;

    // 0x1425e0b33: mov rcx, r10
    rcx = v4330;

    // 0x1425e0b3a: mov r9, r10
    r9 = v4330;

    // 0x1425e0b5c: mov rsi, r8
    rsi = v4041;

    // 0x1425e0b5f: xor rsi, rdx
    rsi = v4381;

    // 0x1425e0b66: mov rcx, rsi
    rcx = v4392;

    // 0x1425e0b6d: mov r10, rsi
    r10 = v4392;

    // 0x1425e0ba5: mov rsi, r8
    rsi = v4041;

    // 0x1425e0ba8: xor rsi, rax
    rsi = v4458;

    // 0x1425e0baf: mov rcx, rsi
    rcx = v4469;

    // 0x1425e0bb6: mov r10, rsi
    r10 = v4469;

    // 0x1425e0be9: mov rsi, r8
    rsi = v4041;

    // 0x1425e0bec: xor rsi, rdx
    rsi = v4541;

    // 0x1425e0bf3: mov rcx, rsi
    rcx = v4552;

    // 0x1425e0bfa: mov r10, rsi
    r10 = v4552;

    // 0x1425e0c25: mov r8, rcx
    r8 = v4613;

    // 0x1425e0c39: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x1425e0c3d: mov rdx, r14
    rdx = v4635;

    // 0x1425e0c40: xor rdx, rax
    rdx = t1;

    // 0x1425e0c43: imul rdx, rax
    rdx = t2;

    // 0x1425e0c47: mov rcx, rdx
    rcx = v4646;

    // 0x1425e0c4a: shr rcx, 0x3c
    rcx = t3;

    // 0x1425e0c4e: mov r9, rdx
    r9 = v4646;

    // 0x1425e0c51: shr r9, 0x20
    r9 = t4;

    // 0x1425e0c55: shr r9, cl
    r9 = t5;

    // 0x1425e0c58: xor r9, rdx
    r9 = t6;

    // 0x1425e0c65: mov r10, r14
    r10 = v4635;

    // 0x1425e0c68: xor r10, rsi
    r10 = t7;

    // 0x1425e0c6b: imul r10, rsi
    r10 = t8;

    // 0x1425e0c6f: mov rcx, r10
    rcx = v4693;

    // 0x1425e0c72: shr rcx, 0x3c
    rcx = t9;

    // 0x1425e0c76: mov rdx, r10
    rdx = v4693;

    // 0x1425e0c79: shr rdx, 0x20
    rdx = t10;

    // 0x1425e0c7d: shr rdx, cl
    rdx = t11;

    // 0x1425e0c80: imul r9, rax
    r9 = t12;

    // 0x1425e0c84: xor rdx, r10
    rdx = t13;

    // 0x1425e0c87: imul rdx, rsi
    rdx = t14;

    // 0x1425e0c8b: xor rdx, r9
    rdx = t15;

    // 0x1425e0c98: mov rsi, r14
    rsi = v4635;

    // 0x1425e0c9b: xor rsi, rax
    rsi = t16;

    // 0x1425e0c9e: imul rsi, rax
    rsi = t17;

    // 0x1425e0ca2: mov rcx, rsi
    rcx = v4755;

    // 0x1425e0ca5: shr rcx, 0x3c
    rcx = t18;

    // 0x1425e0ca9: mov r10, rsi
    r10 = v4755;

    // 0x1425e0cac: shr r10, 0x20
    r10 = t19;

    // 0x1425e0cb0: shr r10, cl
    r10 = t20;

    // 0x1425e0cbd: xor r11, rdx
    r11 = t21;

    // 0x1425e0cc7: xor r10, rsi
    r10 = t22;

    // 0x1425e0cca: imul r10, rax
    r10 = t23;

    // 0x1425e0cd2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2848;

    // 0x1425e0cdf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2947;

    // 0x1425e0cf6: sub r12, r15
    r12 = v4856;

    // 0x1425e0cf9: imul r12, rax
    r12 = v4858;

    // 0x1425e0cfd: xor r10, r9
    r10 = t24;

    // 0x1425e0d0c: xor rax, r10
    rax = t25;

    // 0x1425e0d0f: sete cl
    rcx = t26;

    // 0x1425e0d1f: mov r8, r14
    r8 = v4635;

    // 0x1425e0d22: xor r8, rdx
    r8 = t27;

    // 0x1425e0d25: imul r8, rdx
    r8 = t28;

    // 0x1425e0d29: mov rcx, r8
    rcx = v4913;

    // 0x1425e0d2c: shr rcx, 0x3c
    rcx = t29;

    // 0x1425e0d30: mov rsi, r8
    rsi = v4913;

    // 0x1425e0d33: shr rsi, 0x20
    rsi = t30;

    // 0x1425e0d37: shr rsi, cl
    rsi = t31;

    // 0x1425e0d44: mov r10, qword ptr [rbp - 0x90]
    r10 = v3723;

    // 0x1425e0d4f: xor rsi, r8
    rsi = t32;

    // 0x1425e0d52: imul rsi, rdx
    rsi = t33;

    // 0x1425e0d56: xor rsi, r9
    rsi = t34;

    // 0x1425e0d63: xor rcx, rsi
    rcx = t35;

    // 0x1425e0d6a: or rax, r11
    rax = t36;

    // 0x1425e0d70: or rax, rcx
    rax = t37;

    // 0x1425e0d73: setne r8b
    r8 = t38;

    // 0x1425e0d77: and r8d, edi
    r8 = t39;

    // 0x1425e0d84: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3101;

    // 0x1425e0d88: xor rdx, rax
    rdx = v5026;

    // 0x1425e0d8f: mov rcx, rdx
    rcx = v5037;

    // 0x1425e0d96: mov rsi, rdx
    rsi = v5037;

    // 0x1425e0da0: and r8d, dword ptr [rbp - 0x28]
    r8 = t40;

    // 0x1425e0da4: and r8d, dword ptr [rbp - 0x30]
    r8 = t41;

    // 0x1425e0db7: add r12, r15
    r12 = v4866;

    // 0x1425e0dce: imul rax, r8
    rax = t42;

    // 0x1425e0dd2: add rax, r12
    rax = t43;

    // 0x1425e0dd5: mov r12, rax
    r12 = v5152;

    // 0x1425e0de2: mov r9, qword ptr [rbp - 0x60]
    r9 = v2833;

    // 0x1425e0de6: mov rsi, r9
    rsi = v5164;

    // 0x1425e0de9: xor rsi, rdx
    rsi = t44;

    // 0x1425e0dec: imul rsi, rdx
    rsi = t45;

    // 0x1425e0df0: mov rcx, rsi
    rcx = v5175;

    // 0x1425e0df3: shr rcx, 0x3c
    rcx = t46;

    // 0x1425e0df7: mov rax, rsi
    rax = v5175;

    // 0x1425e0dfa: shr rax, 0x20
    rax = t47;

    // 0x1425e0dfe: shr rax, cl
    rax = t48;

    // 0x1425e0e0b: mov r8, r9
    r8 = v5164;

    // 0x1425e0e0e: mov r10, r9
    r10 = v5164;

    // 0x1425e0e11: xor r8, rdi
    r8 = t49;

    // 0x1425e0e14: imul r8, rdi
    r8 = t50;

    // 0x1425e0e18: mov rcx, r8
    rcx = v5217;

    // 0x1425e0e1b: shr rcx, 0x3c
    rcx = t51;

    // 0x1425e0e1f: mov r9, r8
    r9 = v5217;

    // 0x1425e0e22: shr r9, 0x20
    r9 = t52;

    // 0x1425e0e26: shr r9, cl
    r9 = t53;

    // 0x1425e0e29: xor rax, rsi
    rax = t54;

    // 0x1425e0e2c: imul rax, rdx
    rax = t55;

    // 0x1425e0e30: xor r9, r8
    r9 = t56;

    // 0x1425e0e33: imul r9, rdi
    r9 = t57;

    // 0x1425e0e37: xor r9, rax
    r9 = t58;

    // 0x1425e0e44: xor rdx, r9
    rdx = t59;

    // 0x1425e0e51: mov rdi, r10
    rdi = v5208;

    // 0x1425e0e54: mov r11, r10
    r11 = v5208;

    // 0x1425e0e57: xor rdi, rsi
    rdi = t60;

    // 0x1425e0e5a: imul rdi, rsi
    rdi = t61;

    // 0x1425e0e5e: mov rcx, rdi
    rcx = v5297;

    // 0x1425e0e61: shr rcx, 0x3c
    rcx = t62;

    // 0x1425e0e65: mov r8, rdi
    r8 = v5297;

    // 0x1425e0e68: shr r8, 0x20
    r8 = t63;

    // 0x1425e0e6c: shr r8, cl
    r8 = t64;

    // 0x1425e0e6f: xor r8, rdi
    r8 = t65;

    // 0x1425e0e72: imul r8, rsi
    r8 = t66;

    // 0x1425e0e76: xor r8, rax
    r8 = t67;

    // 0x1425e0e83: xor rcx, r8
    rcx = t68;

    // 0x1425e0e86: mov r13, rbx
    r13 = v4819;

    // 0x1425e0e8c: mov r9, qword ptr [rbp - 0x18]
    r9 = v2915;

    // 0x1425e0e9d: sub r10, r12
    r10 = t69;

    // 0x1425e0ea8: imul r10, rsi
    r10 = v5368;

    // 0x1425e0eac: or rcx, rdx
    rcx = t70;

    // 0x1425e0eaf: sete sil
    rsi = t71;

    // 0x1425e0ebd: mov rdi, r11
    rdi = v5288;

    // 0x1425e0ec0: xor rdi, rdx
    rdi = t72;

    // 0x1425e0ec3: imul rdi, rdx
    rdi = t73;

    // 0x1425e0ec7: mov rcx, rdi
    rcx = v5413;

    // 0x1425e0eca: shr rcx, 0x3c
    rcx = t74;

    // 0x1425e0ece: mov r8, rdi
    r8 = v5413;

    // 0x1425e0ed1: shr r8, 0x20
    r8 = t75;

    // 0x1425e0ed5: shr r8, cl
    r8 = t76;

    // 0x1425e0ed8: and sil, r9b
    rsi = t77;

    // 0x1425e0edb: xor r8, rdi
    r8 = t78;

    // 0x1425e0ede: imul r8, rdx
    r8 = t79;

    // 0x1425e0ee2: xor r8, rax
    r8 = t80;

    // 0x1425e0ef4: sete bl
    rbx = t81;

    // 0x1425e0f01: mov r8, r11
    r8 = v5288;

    // 0x1425e0f04: xor r8, rdi
    r8 = t82;

    // 0x1425e0f07: imul r8, rdi
    r8 = t83;

    // 0x1425e0f0b: mov rcx, r8
    rcx = v5497;

    // 0x1425e0f0e: shr rcx, 0x3c
    rcx = t84;

    // 0x1425e0f12: mov rdx, r8
    rdx = v5497;

    // 0x1425e0f15: shr rdx, 0x20
    rdx = t85;

    // 0x1425e0f19: shr rdx, cl
    rdx = t86;

    // 0x1425e0f1c: movzx ecx, sil
    rcx = t87;

    // 0x1425e0f20: and ebx, ecx
    rbx = t88;

    // 0x1425e0f22: xor rdx, r8
    rdx = t89;

    // 0x1425e0f25: imul rdx, rdi
    rdx = t90;

    // 0x1425e0f29: xor rdx, rax
    rdx = t91;

    // 0x1425e0f2c: sub rdx, r12
    rdx = t92;

    // 0x1425e0f2f: sub rdx, r10
    rdx = t93;

    // 0x1425e0f3c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3019;

    // 0x1425e0f40: mov r8, r15
    r8 = v5574;

    // 0x1425e0f43: xor r8, rsi
    r8 = v5572;

    // 0x1425e0f4a: mov rcx, r8
    rcx = v5585;

    // 0x1425e0f51: mov rdi, r8
    rdi = v5585;

    // 0x1425e0f65: add r11, rdx
    r11 = t94;

    // 0x1425e0f79: mov rsi, r15
    rsi = v5574;

    // 0x1425e0f7c: xor rsi, rdx
    rsi = v5635;

    // 0x1425e0f83: mov rcx, rsi
    rcx = v5646;

    // 0x1425e0f8a: mov r8, rsi
    r8 = v5646;

    // 0x1425e0f91: shr r8, cl
    r8 = v5661;

    // 0x1425e0fb5: mov r8, r15
    r8 = v5574;

    // 0x1425e0fb8: mov r14, r15
    r14 = v5574;

    // 0x1425e0fbb: xor r8, rsi
    r8 = v5702;

    // 0x1425e0fc2: mov rcx, r8
    rcx = v5715;

    // 0x1425e0fc9: mov r15, r8
    r15 = v5715;

    // 0x1425e0fea: imul r11, rbx
    r11 = t95;

    // 0x1425e0ff2: mov rax, qword ptr [rbp - 0x58]
    rax = v3629;

    // 0x1425e0ff6: mov rsi, r13
    rsi = v5353;

    // 0x1425e1004: lea r13, [r10 + r11]
    r13 = t96;

    // 0x1425e1008: add r13, r12
    r13 = t97;

    // 0x1425e1015: sub rsi, r13
    rsi = t98;

    // 0x1425e1018: imul rsi, r8
    rsi = v5822;

    // 0x1425e1030: mov rax, r14
    rax = v5706;

    // 0x1425e1033: xor rax, rdx
    rax = v5850;

    // 0x1425e103a: mov rcx, rax
    rcx = v5861;

    // 0x1425e1041: mov r8, rax
    r8 = v5861;

    // 0x1425e1073: mov r8, r14
    r8 = v5706;

    // 0x1425e1076: xor r8, rax
    r8 = v5927;

    // 0x1425e107d: mov rcx, r8
    rcx = v5938;

    // 0x1425e1084: mov rdx, r8
    rdx = v5938;

    // 0x1425e109f: mov rax, rdx
    rax = v5987;

    // 0x1425e10a2: sub rax, r12
    rax = t99;

    // 0x1425e10a5: sub rax, r10
    rax = t100;

    // 0x1425e10a8: sub rax, r11
    rax = t101;

    // 0x1425e10ab: sub rax, rsi
    rax = t102;

    // 0x1425e10b8: add rdi, rax
    rdi = t103;

    // 0x1425e10bb: add r13, qword ptr [rbp - 0x78]
    r13 = t104;

    // 0x1425e10bf: add r13, rsi
    r13 = t105;

    // 0x1425e10d0: add r13, rax
    r13 = t106;

    // 0x1425e10d3: add r13, rdi
    r13 = v6060;

    // 0x1425e10d6: mov rax, qword ptr [rbp - 0xc8]
    rax = v2807;

    // 0x1425e10dd: mov r11, qword ptr [rbp - 0x68]
    r11 = v3101;

    // 0x1425e10e1: sub rax, r11
    rax = v6076;

    // 0x1425e10e4: mov r12, rbx
    r12 = v5531;

    // 0x1425e10e7: mov r15, qword ptr [rbp - 0x38]
    r15 = v5376;

    // 0x1425e10eb: or r12, r15
    r12 = t107;

    // 0x1425e1106: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4977;

    // 0x1425e110a: or rbx, qword ptr [rbp - 0x88]
    rbx = t108;

    // 0x1425e1111: sete r8b
    r8 = t109;

    // 0x1425e1115: mov ebx, dword ptr [rbp - 0x44]
    rbx = t110;

    // 0x1425e1118: and ebx, r8d
    rbx = t111;

    // 0x1425e111e: or r8d, ebx
    r8 = t111;

    // 0x1425e1124: or ebx, r8d
    rbx = t111;

    // 0x1425e1127: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3368;

    // 0x1425e1132: or r10d, ebx
    r10 = t111;

    // 0x1425e1135: and r10d, edi
    r10 = t112;

    // 0x1425e1138: and r10d, 1
    r10 = t113;

    // 0x1425e113c: or r10, r12
    r10 = t114;

    // 0x1425e113f: imul r10, rax
    r10 = t115;

    // 0x1425e1143: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3032;

    // 0x1425e114a: sub r8, r11
    r8 = v6213;

    // 0x1425e114d: lea rdi, [r10 + r11]
    rdi = v6209;

    // 0x1425e1151: sub r8, r10
    r8 = t116;

    // 0x1425e1154: sub rax, r10
    rax = t117;

    // 0x1425e1157: mov r14, qword ptr [rbp - 0x28]
    r14 = v5797;

    // 0x1425e115b: imul r8, r14
    r8 = v6225;

    // 0x1425e115f: add rdi, r8
    rdi = t118;

    // 0x1425e1162: sub rax, r8
    rax = t119;

    // 0x1425e1169: add rax, rdi
    rax = v6247;

    // 0x1425e116c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x1425e1185: or rdi, r9
    rdi = v5969;

    // 0x1425e1188: mov rax, qword ptr [rbp - 0x20]
    rax = v3019;

    // 0x1425e118c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4206;

    // 0x1425e119a: add rax, rcx
    rax = v6326;

    // 0x1425e11a4: mov rax, qword ptr [rbp - 0x60]
    rax = v2833;

    // 0x1425e11a8: mov edi, eax
    rdi = t120;

    // 0x1425e11aa: and edi, 0xb1188165
    rdi = t121;

    // 0x1425e11b0: add rdi, rdi
    rdi = t122;

    // 0x1425e11bd: lea r10, [rax + r8]
    r10 = t123;

    // 0x1425e11c1: mov r11, r10
    r11 = v6382;

    // 0x1425e11c4: sub r10, rdi
    r10 = t124;

    // 0x1425e11d1: and r11, rcx
    r11 = t125;

    // 0x1425e11d4: mov rdi, rax
    rdi = v6359;

    // 0x1425e11d7: shr rdi, 0x21
    rdi = t126;

    // 0x1425e11db: shr rax, 0x20
    rax = t127;

    // 0x1425e11df: and eax, 0x36a79829
    rax = t128;

    // 0x1425e11e7: adc edi, 0
    rdi = t129;

    // 0x1425e11ea: and r10, rcx
    r10 = t130;

    // 0x1425e11f0: sbb edi, eax
    rdi = t131;

    // 0x1425e11f2: add edi, 0x1b53cc14
    rdi = t132;

    // 0x1425e11f8: shl rdi, 0x21
    rdi = t133;

    // 0x1425e11fc: or rdi, r10
    rdi = t134;

    // 0x1425e11ff: or rsi, r14
    rsi = v6241;

    // 0x1425e1202: or rsi, r9
    rsi = v6491;

    // 0x1425e1205: or rsi, r12
    rsi = t135;

    // 0x1425e1208: mov rax, qword ptr [rbp - 0xd0]
    rax = v3045;

    // 0x1425e120f: sub rax, rdi
    rax = t136;

    // 0x1425e1212: mov r11, qword ptr [rbp - 0x30]
    r11 = v5075;

    // 0x1425e1216: or rsi, r11
    rsi = t137;

    // 0x1425e1219: imul rsi, rax
    rsi = t138;

    // 0x1425e121d: add rsi, rdi
    rsi = t139;

    // 0x1425e1227: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5121;

    // 0x1425e1239: sub rax, rcx
    rax = v6560;

    // 0x1425e123c: imul rax, r15
    rax = v6562;

    // 0x1425e1240: sub rdx, rcx
    rdx = v5987;

    // 0x1425e1253: add rcx, qword ptr [rbp - 0x78]
    rcx = v2794;

    // 0x1425e126b: add rax, rsi
    rax = v6618;

    // 0x1425e127f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4613;

    // 0x1425e12a2: add rdx, rsi
    rdx = v6663;

    // 0x1425e12a5: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6665;

    // 0x1425e12b0: imul r11, rsi
    r11 = t140;

    // 0x1425e12b4: sub rsi, r11
    rsi = t141;

    // 0x1425e12c1: add rcx, rsi
    rcx = t142;

    // 0x1425e12c4: add rcx, 0x9f129
    rcx = t143;

    // 0x1425e12cb: imul rcx, r15
    rcx = v6707;

    // 0x1425e12cf: sub rsi, rcx
    rsi = t144;

    // 0x1425e12dc: add rdi, rsi
    rdi = t145;

    // 0x1425e12df: imul rdi, qword ptr [rbp - 0x18]
    rdi = t146;

    // 0x1425e12e4: sub rsi, rdi
    rsi = t147;

    // 0x1425e12f1: add r8, rsi
    r8 = t148;

    // 0x1425e12f4: imul r8, r14
    r8 = v6751;

    // 0x1425e12f8: sub rsi, r8
    rsi = t149;

    // 0x1425e1305: add r10, rsi
    r10 = t150;

    // 0x1425e130c: add rax, qword ptr [rbp - 0x70]
    rax = v2846;

    // 0x1425e1313: add rax, r11
    rax = t151;

    // 0x1425e1316: add rax, rcx
    rax = t152;

    // 0x1425e1319: add rax, rdi
    rax = t153;

    // 0x1425e131c: add rax, r8
    rax = t154;

    // 0x1425e131f: add rax, r10
    rax = v6825;

    // 0x1425e132c: add rcx, rax
    rcx = t155;

    // 0x1425e132f: add rcx, r13
    rcx = t156;

    // 0x1425e1332: mov r12, rbx
    r12 = v6275;

    // 0x1425e133c: pop rbp
    rbp = v2057;

    // 0x1403f62a4: mov rsp, r12
    rsp = v6859;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6267;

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
    rax = v6340;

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
    rdx = v6535;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f62b4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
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
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x14046e01b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400cc0d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400cc0e6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425e0644: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425e0656: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x9f;
    *(uint8_t*)0x7fff001fedbe = 0x7a;
    *(uint8_t*)0x7fff001fedbd = 0xb4;
    *(uint8_t*)0x7fff001fedbc = 0xcc;
    *(uint8_t*)0x7fff001fedbb = 0x2;
    *(uint8_t*)0x7fff001fedba = 0xa0;
    *(uint8_t*)0x7fff001fedb9 = 0x5f;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1425e065f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t241;
    *(uint8_t*)0x7fff001fed6e = t242;
    *(uint8_t*)0x7fff001fed6d = t243;
    *(uint8_t*)0x7fff001fed6c = t244;
    *(uint8_t*)0x7fff001fed6b = t245;
    *(uint8_t*)0x7fff001fed6a = t246;
    *(uint8_t*)0x7fff001fed69 = t247;
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x1425e066b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t248;
    *(uint8_t*)0x7fff001fedf6 = t249;
    *(uint8_t*)0x7fff001fedf5 = t250;
    *(uint8_t*)0x7fff001fedf4 = t251;
    *(uint8_t*)0x7fff001fedf3 = t252;
    *(uint8_t*)0x7fff001fedf2 = t253;
    *(uint8_t*)0x7fff001fedf1 = t254;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1425e0677: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t255;
    *(uint8_t*)0x7fff001fedd6 = t256;
    *(uint8_t*)0x7fff001fedd5 = t257;
    *(uint8_t*)0x7fff001fedd4 = t258;
    *(uint8_t*)0x7fff001fedd3 = t259;
    *(uint8_t*)0x7fff001fedd2 = t260;
    *(uint8_t*)0x7fff001fedd1 = t261;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x1425e06a2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x1425e06c2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2eb0d2a91cc73104;

    // 0x1425e06cc: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2915;

    // 0x1425e06dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81ca5e0208164eb6;

    // 0x1425e06e3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2947;

    // 0x1425e06f3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81ca5e0208164eb5;

    // 0x1425e06fa: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1425e071f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3019;

    // 0x1425e072b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t262;
    *(uint8_t*)0x7fff001fed76 = t263;
    *(uint8_t*)0x7fff001fed75 = t264;
    *(uint8_t*)0x7fff001fed74 = t265;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v3032;

    // 0x1425e073a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t269;
    *(uint8_t*)0x7fff001fed66 = t270;
    *(uint8_t*)0x7fff001fed65 = t271;
    *(uint8_t*)0x7fff001fed64 = t272;
    *(uint8_t*)0x7fff001fed63 = t273;
    *(uint8_t*)0x7fff001fed62 = t274;
    *(uint8_t*)0x7fff001fed61 = t275;
    *(uint64_t*)0x7fff001fed60 = v3045;

    // 0x1425e07f5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e07fb: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1425e080f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3101;

    // 0x1425e0835: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3227;

    // 0x1425e0848: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e084e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3368;

    // 0x1425e0881: mov dword ptr [rbp - 0x30], r12d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1425e089b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e08a1: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1425e08ac: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1425e0912: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xace55776465119b;

    // 0x1425e0915: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425e0925: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xace55776465119c;

    // 0x1425e092f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3629;

    // 0x1425e0969: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x3b;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x74;
    *(uint8_t*)0x7fff001feda4 = 0xfd;
    *(uint8_t*)0x7fff001feda3 = 0x28;
    *(uint8_t*)0x7fff001feda2 = 0xa4;
    *(uint8_t*)0x7fff001feda1 = 0xc0;
    *(uint64_t*)0x7fff001feda0 = v3723;

    // 0x1425e098a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xb2;
    *(uint8_t*)0x7fff001fedb5 = 0x52;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xd5;
    *(uint8_t*)0x7fff001fedb2 = 0x9d;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v2848;

    // 0x1425e09f3: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1425e0a4b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e0a8c: cmp r11, rcx
    *(bytes<0>*)<sym> = v3876;

    // 0x1425e0a92: cmp r10, rcx
    *(bytes<0>*)<sym> = v3929;

    // 0x1425e0ab1: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425e0ac8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0xee;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0xc7;
    *(uint8_t*)0x7fff001fed8a = 0xc8;
    *(uint8_t*)0x7fff001fed89 = 0xba;
    *(uint64_t*)0x7fff001fed88 = v4206;

    // 0x1425e0c18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20ad85ae8a0ed02f;

    // 0x1425e0c28: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4613;

    // 0x1425e0cc0: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v4786;

    // 0x1425e0cda: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x9a;

    // 0x1425e0ce5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4838;

    // 0x1425e0d12: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t283;
    *(uint32_t*)0x7fff001fedec = t284;

    // 0x1425e0d4b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4264;

    // 0x1425e0d66: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t285;
    *(uint8_t*)0x7fff001fedf6 = t286;
    *(uint8_t*)0x7fff001fedf5 = t287;
    *(uint8_t*)0x7fff001fedf4 = t288;
    *(uint8_t*)0x7fff001fedf3 = t289;
    *(uint8_t*)0x7fff001fedf2 = t290;
    *(uint8_t*)0x7fff001fedf1 = t291;
    *(uint64_t*)0x7fff001fedf0 = v4977;

    // 0x1425e0d77: and r8d, edi
    *(bytes<0>*)<sym> = t292;

    // 0x1425e0da0: and r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t293;

    // 0x1425e0da4: and r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t294;

    // 0x1425e0da8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t295;
    *(uint8_t*)0x7fff001fee06 = t296;
    *(uint8_t*)0x7fff001fee05 = t297;
    *(uint8_t*)0x7fff001fee04 = t298;
    *(uint8_t*)0x7fff001fee03 = t299;
    *(uint8_t*)0x7fff001fee02 = t300;
    *(uint8_t*)0x7fff001fee01 = t301;
    *(uint64_t*)0x7fff001fee00 = v5075;

    // 0x1425e0dc7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5121;

    // 0x1425e0ea4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5376;

    // 0x1425e0ef1: cmp r8, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x1425e0f1c: movzx ecx, sil
    *(bytes<0>*)<sym> = t303;
    *(bytes<0>*)<sym> = t304;

    // 0x1425e0f20: and ebx, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x1425e0fee: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t306;
    *(uint8_t*)0x7fff001fee1e = t307;
    *(uint8_t*)0x7fff001fee1d = t308;
    *(uint8_t*)0x7fff001fee1c = t309;
    *(uint8_t*)0x7fff001fee1b = t310;
    *(uint8_t*)0x7fff001fee1a = t311;
    *(uint8_t*)0x7fff001fee19 = t312;
    *(uint64_t*)0x7fff001fee18 = v5531;

    // 0x1425e1000: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5797;

    // 0x1425e1062: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfc7e8ab376c52188;

    // 0x1425e1115: mov ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t284;

    // 0x1425e1118: and ebx, r8d
    *(bytes<0>*)<sym> = t313;

    // 0x1425e1135: and r10d, edi
    *(bytes<0>*)<sym> = t314;

    // 0x1425e1138: and r10d, 1
    *(bytes<0>*)<sym> = t315;

    // 0x1425e1173: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t316;
    *(uint8_t*)0x7fff001fee46 = t317;
    *(uint8_t*)0x7fff001fee45 = t318;
    *(uint8_t*)0x7fff001fee44 = t319;
    *(uint8_t*)0x7fff001fee43 = t320;
    *(uint8_t*)0x7fff001fee42 = t321;
    *(uint8_t*)0x7fff001fee41 = t322;
    *(uint64_t*)0x7fff001fee40 = v6068;

    // 0x1425e1176: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v6267;

    // 0x1425e119d: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6340;

    // 0x1425e11a8: mov edi, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1425e11aa: and edi, 0xb1188165
    *(bytes<0>*)<sym> = t331;

    // 0x1425e11df: and eax, 0x36a79829
    *(bytes<0>*)<sym> = t332;

    // 0x1425e11e4: cmp r11, r8
    *(bytes<0>*)<sym> = t333;

    // 0x1425e11e7: adc edi, 0
    *(bytes<0>*)<sym> = t334;

    // 0x1425e11ed: cmp r11, r10
    *(bytes<0>*)<sym> = t335;

    // 0x1425e11f0: sbb edi, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1425e11f2: add edi, 0x1b53cc14
    *(bytes<0>*)<sym> = t337;

    // 0x1425e1220: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v6535;

    // 0x1425e126e: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0xf0;
    *(uint8_t*)0x7fff001fefdc = 0x95;
    *(uint8_t*)0x7fff001fefdb = 0x81;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0x42;
    *(uint64_t*)0x7fff001fefd8 = v6630;

    // 0x1403f62a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1403f62ac;

    // 0x1403f62b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1403f62b8;

    // 0xb473ee7ac7c8d2e1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xf8;
```
