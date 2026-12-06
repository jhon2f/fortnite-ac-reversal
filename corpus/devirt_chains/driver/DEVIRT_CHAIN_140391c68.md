# Devirtualized pseudocode — chain driver_140391c68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140391c68` |
| seed | `0x1bb3239be210b823` |
| insns_emulated | `10000` |
| expected_insns | `877` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37109103f7e2f499` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 841 |
| raw mem_writes | 19134 |
| stmts after lifting | 19975 |
| constant-only writes before fold | 19273 |
| constant-only writes after fold  | 19273 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 18712 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x37109103f7e2adcf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x37109103f7e2f49b
```

## CSE common sub-expressions

```
    t1 = (v4525 ^ v4523)
    t2 = (v4527 * v4523)
    t3 = (v4538 >> 0x3c)
    t4 = (v4547 >> 0x20)
    t5 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
    t6 = (v4565 ^ v4563)
    t7 = (v4567 * v4563)
    t8 = (v4578 >> 0x3c)
    t9 = (v4587 >> 0x20)
   t10 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t11 = (v4556 ^ v4534)
   t12 = (v4603 * v4523)
   t13 = (v4596 ^ v4574)
   t14 = (v4614 * v4563)
   t15 = (v4621 ^ v4610)
   t16 = (v4632 ^ v4625)
   t17 = (v4643 ^ v4641)
   t18 = (v4645 * v4641)
   t19 = (v4656 >> 0x3c)
   t20 = (v4665 >> 0x20)
   t21 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t22 = (v4674 ^ v4652)
   t23 = (v4681 * v4641)
   t24 = (v4688 ^ v4610)
   t25 = (v4699 ^ v4692)
   t26 = (v4710 ^ v4708)
   t27 = (v4723 * v4708)
   t28 = (v4734 >> 0x3c)
   t29 = (v4743 >> 0x20)
   t30 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t31 = (v4701 | v4634)
   t32 = (v4752 ^ v4730)
   t33 = (v4766 * v4708)
   t34 = (v4773 ^ v4610)
   t35 = (v4784 ^ v4777)
   t36 = (v4786 | v4759)
   t37 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4846)
   t39 = (v4869 ^ v4867)
   t40 = (v4871 * v4867)
   t41 = (v4882 >> 0x3c)
   t42 = (v4891 >> 0x20)
   t43 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t44 = (v4900 ^ v4878)
   t45 = (v4907 * v4867)
   t46 = (v4914 ^ v4610)
   t47 = (v4944 - v4936)
   t48 = (v4954 + v4946)
   t49 = (v4956 * v4854)
   t50 = (v5004 + v4936)
   t51 = (v5174 - v5008)
   t52 = (v5370 - v5008)
   t53 = (v5377 - v5197)
   t54 = (v5393 + v5385)
   t55 = (v5614 + v5008)
   t56 = (v5624 - v5616)
   t57 = (v5811 - v5008)
   t58 = (v5813 - v5197)
   t59 = (v5829 - v5636)
   t60 = (v5845 + v5837)
   t61 = (v5616 + v3624)
   t62 = (v5855 + v5636)
   t63 = (v5871 + v5863)
   t64 = -(v5936)
   t65 = (v5968 - v5936)
   t66 = (v5978 * v5936)
   t67 = (v5936 + v5964)
   t68 = (v5970 - v5964)
   t69 = (v5980 - v5964)
   t70 = (v5984 + v6008)
   t71 = (v6000 - v6008)
   t72 = (v6046 - v6044)
   t73 = (v6169 + v6044)
   t74 = (v6238 & v6248)
   t75 = (v6227 >> 0x21)
   t76 = zext<?>(v6282)
   t77 = zext<?>(v6298)
   t78 = zext<?>(v6322)
   t79 = (v6323 << 0x21)
   t80 = (v6345 * v6347)
   t81 = (v6347 - v6338)
   t82 = (v6349 - v6338)
   t83 = (v6372 - v6368)
   t84 = (v6394 + v6338)
   t85 = (v6534 | v6532)
   t86 = (v6429 | v6536)
   t87 = (v6512 * v6536)
   t88 = (v6556 * v6536)
   t89 = (v6536 | v5184)
   t90 = (v6691 + v6689)
   t91 = (v6693 + v6685)
   t92 = (v6543 * v6711)
   t93 = (v6685 - v6719)
   t94 = (v6703 + v6723)
   t95 = (v6711 - v6739)
   t96 = (v6743 - v6719)
   t97 = (v6719 + v6679)
   t98 = (v6763 + v6739)
   t99 = (v6779 + v6771)
  t100 = (v6781 + v6759)
  t101 = (v6847 - v6550)
  t102 = (v6863 + v6855)
  t103 = (v6875 + v6550)
  t104 = (v6891 + v6883)
  t105 = (v6926 + v4918)
  t106 = (v6928 * v6532)
  t107 = (v6952 + v6936)
  t108 = (v6528 - v6564)
  t109 = (v6987 + v6979)
  t110 = (v6979 - v6997)
  t111 = (v7009 + v7001)
  t112 = (v7031 + v7023)
  t113 = (v7023 - v7041)
  t114 = (v7053 + v7045)
  t115 = (v7067 + v6564)
  t116 = (v7075 + v6997)
  t117 = (v7091 + v7041)
  t118 = (v7115 + v7107)
  t119 = (v7117 + v5885)
  t120 = extract<63:56>(v2048)
  t121 = extract<55:48>(v2048)
  t122 = extract<47:40>(v2048)
  t123 = extract<39:32>(v2048)
  t124 = extract<31:24>(v2048)
  t125 = extract<23:16>(v2048)
  t126 = extract<15:8>(v2048)
  t127 = extract<63:56>(v2050)
  t128 = extract<55:48>(v2050)
  t129 = extract<47:40>(v2050)
  t130 = extract<39:32>(v2050)
  t131 = extract<31:24>(v2050)
  t132 = extract<23:16>(v2050)
  t133 = extract<15:8>(v2050)
  t134 = extract<63:56>(v2054)
  t135 = extract<55:48>(v2054)
  t136 = extract<47:40>(v2054)
  t137 = extract<39:32>(v2054)
  t138 = extract<31:24>(v2054)
  t139 = extract<23:16>(v2054)
  t140 = extract<15:8>(v2054)
  t141 = extract<63:56>(v2058)
  t142 = extract<55:48>(v2058)
  t143 = extract<47:40>(v2058)
  t144 = extract<39:32>(v2058)
  t145 = extract<31:24>(v2058)
  t146 = extract<23:16>(v2058)
  t147 = extract<15:8>(v2058)
  t148 = extract<63:56>(v2056)
  t149 = extract<55:48>(v2056)
  t150 = extract<47:40>(v2056)
  t151 = extract<39:32>(v2056)
  t152 = extract<31:24>(v2056)
  t153 = extract<23:16>(v2056)
  t154 = extract<15:8>(v2056)
  t155 = extract<63:56>(v2051)
  t156 = extract<55:48>(v2051)
  t157 = extract<47:40>(v2051)
  t158 = extract<39:32>(v2051)
  t159 = extract<31:24>(v2051)
  t160 = extract<23:16>(v2051)
  t161 = extract<15:8>(v2051)
  t162 = extract<63:56>(v2053)
  t163 = extract<55:48>(v2053)
  t164 = extract<47:40>(v2053)
  t165 = extract<39:32>(v2053)
  t166 = extract<31:24>(v2053)
  t167 = extract<23:16>(v2053)
  t168 = extract<15:8>(v2053)
  t169 = extract<63:56>(v2055)
  t170 = extract<55:48>(v2055)
  t171 = extract<47:40>(v2055)
  t172 = extract<39:32>(v2055)
  t173 = extract<31:24>(v2055)
  t174 = extract<23:16>(v2055)
  t175 = extract<15:8>(v2055)
  t176 = extract<63:56>(v2057)
  t177 = extract<55:48>(v2057)
  t178 = extract<47:40>(v2057)
  t179 = extract<39:32>(v2057)
  t180 = extract<31:24>(v2057)
  t181 = extract<23:16>(v2057)
  t182 = extract<15:8>(v2057)
  t183 = extract<63:56>(v2403)
  t184 = extract<55:48>(v2403)
  t185 = extract<47:40>(v2403)
  t186 = extract<39:32>(v2403)
  t187 = extract<31:24>(v2403)
  t188 = extract<23:16>(v2403)
  t189 = extract<15:8>(v2403)
  t190 = extract<63:56>(v2059)
  t191 = extract<55:48>(v2059)
  t192 = extract<47:40>(v2059)
  t193 = extract<39:32>(v2059)
  t194 = extract<31:24>(v2059)
  t195 = extract<23:16>(v2059)
  t196 = extract<15:8>(v2059)
  t197 = extract<63:56>(v2049)
  t198 = extract<55:48>(v2049)
  t199 = extract<47:40>(v2049)
  t200 = extract<39:32>(v2049)
  t201 = extract<31:24>(v2049)
  t202 = extract<23:16>(v2049)
  t203 = extract<15:8>(v2049)
  t204 = extract<63:56>(v3637)
  t205 = extract<55:48>(v3637)
  t206 = extract<47:40>(v3637)
  t207 = extract<39:32>(v3637)
  t208 = extract<31:24>(v3637)
  t209 = extract<23:16>(v3637)
  t210 = extract<15:8>(v3637)
  t211 = extract<63:56>(v3652)
  t212 = extract<55:48>(v3652)
  t213 = extract<47:40>(v3652)
  t214 = extract<39:32>(v3652)
  t215 = extract<31:24>(v3652)
  t216 = extract<23:16>(v3652)
  t217 = extract<15:8>(v3652)
  t218 = extract<63:56>(v3665)
  t219 = extract<55:48>(v3665)
  t220 = extract<47:40>(v3665)
  t221 = extract<39:32>(v3665)
  t222 = extract<31:24>(v3665)
  t223 = extract<23:16>(v3665)
  t224 = extract<15:8>(v3665)
  t225 = extract<63:56>(v3678)
  t226 = extract<55:48>(v3678)
  t227 = extract<47:40>(v3678)
  t228 = extract<39:32>(v3678)
  t229 = extract<31:24>(v3678)
  t230 = extract<23:16>(v3678)
  t231 = extract<15:8>(v3678)
  t232 = extract<63:56>(v3691)
  t233 = extract<55:48>(v3691)
  t234 = extract<47:40>(v3691)
  t235 = extract<39:32>(v3691)
  t236 = extract<31:24>(v3691)
  t237 = extract<23:16>(v3691)
  t238 = extract<15:8>(v3691)
  t239 = extract<63:56>(v3704)
  t240 = extract<55:48>(v3704)
  t241 = extract<47:40>(v3704)
  t242 = extract<39:32>(v3704)
  t243 = extract<31:24>(v3704)
  t244 = extract<23:16>(v3704)
  t245 = extract<15:8>(v3704)
  t246 = extract<63:56>(v3650)
  t247 = extract<55:48>(v3650)
  t248 = extract<47:40>(v3650)
  t249 = extract<39:32>(v3650)
  t250 = extract<31:24>(v3650)
  t251 = extract<23:16>(v3650)
  t252 = extract<15:8>(v3650)
  t253 = (extract<31:0>(v4844) & 0x1)
  t254 = extract<63:56>(v4847)
  t255 = extract<55:48>(v4847)
  t256 = extract<47:40>(v4847)
  t257 = extract<39:32>(v4847)
  t258 = extract<31:24>(v4846)
  t259 = extract<23:16>(v4846)
  t260 = extract<15:8>(v4846)
  t261 = extract<63:56>(v4918)
  t262 = extract<55:48>(v4918)
  t263 = extract<47:40>(v4918)
  t264 = extract<39:32>(v4918)
  t265 = extract<31:24>(v4918)
  t266 = extract<23:16>(v4918)
  t267 = extract<15:8>(v4918)
  t268 = extract<63:56>(v5885)
  t269 = extract<55:48>(v5885)
  t270 = extract<47:40>(v5885)
  t271 = extract<39:32>(v5885)
  t272 = extract<31:24>(v5885)
  t273 = extract<23:16>(v5885)
  t274 = extract<15:8>(v5885)
  t275 = extract<63:56>(v5893)
  t276 = extract<55:48>(v5893)
  t277 = extract<47:40>(v5893)
  t278 = extract<39:32>(v5893)
  t279 = extract<31:24>(v5893)
  t280 = extract<23:16>(v5893)
  t281 = extract<15:8>(v5893)
  t282 = extract<63:56>(v6032)
  t283 = extract<55:48>(v6032)
  t284 = extract<47:40>(v6032)
  t285 = extract<39:32>(v6032)
  t286 = extract<31:24>(v6032)
  t287 = extract<23:16>(v6032)
  t288 = extract<15:8>(v6032)
  t289 = extract<63:56>(v6173)
  t290 = extract<55:48>(v6173)
  t291 = extract<47:40>(v6173)
  t292 = extract<39:32>(v6173)
  t293 = extract<31:24>(v6173)
  t294 = extract<23:16>(v6173)
  t295 = extract<15:8>(v6173)
  t296 = extract<31:0>(v6273)
  t297 = (extract<31:0>(v6273) + zext<?>(v6292))
  t298 = (v6298 - (v6282 + zext<?>(v6316)))
  t299 = extract<63:56>(v6402)
  t300 = extract<55:48>(v6402)
  t301 = extract<47:40>(v6402)
  t302 = extract<39:32>(v6402)
  t303 = extract<31:24>(v6402)
  t304 = extract<23:16>(v6402)
  t305 = extract<15:8>(v6402)
  t306 = extract<63:56>(v6789)
  t307 = extract<55:48>(v6789)
  t308 = extract<47:40>(v6789)
  t309 = extract<39:32>(v6789)
  t310 = extract<31:24>(v6789)
  t311 = extract<23:16>(v6789)
  t312 = extract<15:8>(v6789)
  t313 = extract<63:56>(v6824)
  t314 = extract<55:48>(v6824)
  t315 = extract<47:40>(v6824)
  t316 = extract<39:32>(v6824)
  t317 = extract<31:24>(v6824)
  t318 = extract<23:16>(v6824)
  t319 = extract<15:8>(v6824)
  t320 = extract<63:56>(v6907)
  t321 = extract<55:48>(v6907)
  t322 = extract<47:40>(v6907)
  t323 = extract<39:32>(v6907)
  t324 = extract<31:24>(v6907)
  t325 = extract<23:16>(v6907)
  t326 = extract<15:8>(v6907)
  t327 = extract<63:56>(v6960)
  t328 = extract<55:48>(v6960)
  t329 = extract<47:40>(v6960)
  t330 = extract<39:32>(v6960)
  t331 = extract<31:24>(v6960)
  t332 = extract<23:16>(v6960)
  t333 = extract<15:8>(v6960)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14174ab5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428bc31e: mov rbp, rsp
    rbp = v2783;

    // 0x1428bc328: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1428bc330: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1428bc34c: mov rdi, rcx
    rdi = v2818;

    // 0x1428bc34f: mov rbx, rcx
    rbx = v2818;

    // 0x1428bc355: mov rcx, rax
    rcx = v2805;

    // 0x1428bc358: mov rax, rdi
    rax = v2824;

    // 0x1428bc391: mov r11, r9
    r11 = v2890;

    // 0x1428bc3b0: imul rax, rsi
    rax = v2846;

    // 0x1428bc3f7: mov rdi, rax
    rdi = v3021;

    // 0x1428bc3fa: imul rdi, r8
    rdi = v3029;

    // 0x1428bc427: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1428bc437: imul r9, r11
    r9 = v3062;

    // 0x1428bc43e: imul rax, rdx
    rax = v3122;

    // 0x1428bc47c: imul r8, r11
    r8 = v3188;

    // 0x1428bc497: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1428bc4a4: mov r13, rdx
    r13 = v3254;

    // 0x1428bc4aa: mov rax, rdx
    rax = v3254;

    // 0x1428bc4bf: mov r9, r11
    r9 = v3294;

    // 0x1428bc4d1: mov r12, r14
    r12 = v3307;

    // 0x1428bc4df: add r12, r15
    r12 = v3331;

    // 0x1428bc4e2: mov rcx, r12
    rcx = v3335;

    // 0x1428bc4e5: add r12, r9
    r12 = v3300;

    // 0x1428bc502: mov rdi, r12
    rdi = v3345;

    // 0x1428bc508: mov r10, r12
    r10 = v3345;

    // 0x1428bc50b: add r12, rbx
    r12 = v3369;

    // 0x1428bc50e: add rdi, rdi
    rdi = v3373;

    // 0x1428bc511: mov rbx, r12
    rbx = v3382;

    // 0x1428bc514: sub r12, rdi
    r12 = v3382;

    // 0x1428bc541: mov r14, qword ptr [rbp - 0x20]
    r14 = v2871;

    // 0x1428bc545: imul r8, r14
    r8 = v3246;

    // 0x1428bc567: mov rdx, r9
    rdx = v3362;

    // 0x1428bc5a7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x1428bc5ab: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x1428bc5b2: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1428bc5ba: mov r13, qword ptr [rcx + 0x30]
    r13 = v2050;

    // 0x1428bc5be: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x1428bc5cc: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x1428bc5da: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x1428bc5e5: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x1428bc5f3: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x1428bc601: mov rdi, qword ptr [rcx + 0x198]
    rdi = v2729;

    // 0x1428bc619: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2953;

    // 0x1428bc670: imul rcx, r14
    rcx = v3818;

    // 0x1428bc677: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3217;

    // 0x1428bc689: mov r8, rsi
    r8 = v3757;

    // 0x1428bc68c: mov rdx, rsi
    rdx = v3757;

    // 0x1428bc68f: xor rdx, rax
    rdx = v3861;

    // 0x1428bc696: mov rcx, rdx
    rcx = v3874;

    // 0x1428bc69d: mov rsi, rdx
    rsi = v3874;

    // 0x1428bc6aa: mov r10, rsi
    r10 = v3903;

    // 0x1428bc6b7: mov rdi, r8
    rdi = v3863;

    // 0x1428bc6ba: xor rdi, rsi
    rdi = v3912;

    // 0x1428bc6c1: mov rcx, rdi
    rcx = v3923;

    // 0x1428bc6c8: mov rdx, rdi
    rdx = v3923;

    // 0x1428bc6cf: shr rdx, cl
    rdx = v3938;

    // 0x1428bc6e7: mov rsi, r8
    rsi = v3863;

    // 0x1428bc6ea: mov r9, r8
    r9 = v3863;

    // 0x1428bc6ed: xor rsi, rax
    rsi = v3967;

    // 0x1428bc6f4: mov rcx, rsi
    rcx = v3980;

    // 0x1428bc6fb: mov rdi, rsi
    rdi = v3980;

    // 0x1428bc72a: xor r8, rdi
    r8 = v4036;

    // 0x1428bc731: mov rcx, r8
    rcx = v4056;

    // 0x1428bc738: mov rax, r8
    rax = v4056;

    // 0x1428bc756: xor r9, r8
    r9 = v4103;

    // 0x1428bc75d: mov rcx, r9
    rcx = v4112;

    // 0x1428bc764: mov r11, r9
    r11 = v4112;

    // 0x1428bc7ae: mov r15, rcx
    r15 = v4213;

    // 0x1428bc7bb: mov r10, qword ptr [rbp - 0x58]
    r10 = v3254;

    // 0x1428bc7bf: mov r8, r10
    r8 = v4219;

    // 0x1428bc7c2: xor r8, rax
    r8 = v4217;

    // 0x1428bc7c9: mov rcx, r8
    rcx = v4230;

    // 0x1428bc7d0: mov r9, r8
    r9 = v4230;

    // 0x1428bc7e7: mov rbx, r10
    rbx = v4219;

    // 0x1428bc7ea: xor rbx, r11
    rbx = v4266;

    // 0x1428bc7f1: mov rcx, rbx
    rcx = v4277;

    // 0x1428bc7f8: mov r8, rbx
    r8 = v4277;

    // 0x1428bc7ff: shr r8, cl
    r8 = v4292;

    // 0x1428bc81a: mov r11, r10
    r11 = v4219;

    // 0x1428bc81d: xor r11, rax
    r11 = v4328;

    // 0x1428bc824: mov rcx, r11
    rcx = v4339;

    // 0x1428bc82b: mov rbx, r11
    rbx = v4339;

    // 0x1428bc866: mov r11, r10
    r11 = v4219;

    // 0x1428bc869: xor r11, r9
    r11 = v4411;

    // 0x1428bc870: mov rcx, r11
    rcx = v4422;

    // 0x1428bc877: mov rbx, r11
    rbx = v4422;

    // 0x1428bc89e: or rdi, rsi
    rdi = v4029;

    // 0x1428bc8bd: mov rdi, r13
    rdi = v3650;

    // 0x1428bc8c0: xor rdi, rax
    rdi = t1;

    // 0x1428bc8c3: imul rdi, rax
    rdi = t2;

    // 0x1428bc8c7: mov rcx, rdi
    rcx = v4534;

    // 0x1428bc8ca: shr rcx, 0x3c
    rcx = t3;

    // 0x1428bc8ce: mov rsi, rdi
    rsi = v4534;

    // 0x1428bc8d1: shr rsi, 0x20
    rsi = t4;

    // 0x1428bc8d5: shr rsi, cl
    rsi = t5;

    // 0x1428bc8e2: mov r9, r13
    r9 = v3650;

    // 0x1428bc8e5: xor r9, r8
    r9 = t6;

    // 0x1428bc8e8: imul r9, r8
    r9 = t7;

    // 0x1428bc8ec: mov rcx, r9
    rcx = v4574;

    // 0x1428bc8ef: shr rcx, 0x3c
    rcx = t8;

    // 0x1428bc8f3: mov r11, r9
    r11 = v4574;

    // 0x1428bc8f6: shr r11, 0x20
    r11 = t9;

    // 0x1428bc8fa: shr r11, cl
    r11 = t10;

    // 0x1428bc8fd: xor rsi, rdi
    rsi = t11;

    // 0x1428bc900: imul rsi, rax
    rsi = t12;

    // 0x1428bc904: xor r11, r9
    r11 = t13;

    // 0x1428bc907: imul r11, r8
    r11 = t14;

    // 0x1428bc90b: xor r11, rsi
    r11 = t15;

    // 0x1428bc918: xor rax, r11
    rax = t16;

    // 0x1428bc925: mov r8, r13
    r8 = v3650;

    // 0x1428bc928: xor r8, rdi
    r8 = t17;

    // 0x1428bc92b: imul r8, rdi
    r8 = t18;

    // 0x1428bc92f: mov rcx, r8
    rcx = v4652;

    // 0x1428bc932: shr rcx, 0x3c
    rcx = t19;

    // 0x1428bc936: mov r9, r8
    r9 = v4652;

    // 0x1428bc939: shr r9, 0x20
    r9 = t20;

    // 0x1428bc93d: shr r9, cl
    r9 = t21;

    // 0x1428bc940: xor r9, r8
    r9 = t22;

    // 0x1428bc943: imul r9, rdi
    r9 = t23;

    // 0x1428bc947: xor r9, rsi
    r9 = t24;

    // 0x1428bc954: xor r8, r9
    r8 = t25;

    // 0x1428bc961: mov r9, r13
    r9 = v3650;

    // 0x1428bc96b: xor r9, rdi
    r9 = t26;

    // 0x1428bc96e: imul r9, rdi
    r9 = t27;

    // 0x1428bc972: mov rcx, r9
    rcx = v4730;

    // 0x1428bc975: shr rcx, 0x3c
    rcx = t28;

    // 0x1428bc979: mov r11, r9
    r11 = v4730;

    // 0x1428bc97c: shr r11, 0x20
    r11 = t29;

    // 0x1428bc980: shr r11, cl
    r11 = t30;

    // 0x1428bc983: or r8, rax
    r8 = t31;

    // 0x1428bc986: xor r11, r9
    r11 = t32;

    // 0x1428bc989: imul r11, rdi
    r11 = t33;

    // 0x1428bc98d: xor r11, rsi
    r11 = t34;

    // 0x1428bc99a: xor rax, r11
    rax = t35;

    // 0x1428bc99d: imul rdx, r15
    rdx = v4188;

    // 0x1428bc9a1: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x1428bc9a8: mov rcx, qword ptr [rbp - 8]
    rcx = v2998;

    // 0x1428bc9c3: imul rdi, r9
    rdi = v4823;

    // 0x1428bc9c7: or rax, r8
    rax = t36;

    // 0x1428bc9cf: sete al
    rax = t37;

    // 0x1428bc9d2: and eax, ecx
    rax = t38;

    // 0x1428bc9d4: mov r9, rax
    r9 = v4847;

    // 0x1428bc9e8: mov r8, r13
    r8 = v3650;

    // 0x1428bc9eb: xor r8, rax
    r8 = t39;

    // 0x1428bc9ee: imul r8, rax
    r8 = t40;

    // 0x1428bc9f2: mov rcx, r8
    rcx = v4878;

    // 0x1428bc9f5: shr rcx, 0x3c
    rcx = t41;

    // 0x1428bc9f9: mov r11, r8
    r11 = v4878;

    // 0x1428bc9fc: shr r11, 0x20
    r11 = t42;

    // 0x1428bca00: shr r11, cl
    r11 = t43;

    // 0x1428bca03: xor r11, r8
    r11 = t44;

    // 0x1428bca06: imul r11, rax
    r11 = t45;

    // 0x1428bca0a: xor r11, rsi
    r11 = t46;

    // 0x1428bca17: mov rax, r11
    rax = v4918;

    // 0x1428bca1a: sub rax, rdi
    rax = t47;

    // 0x1428bca27: add r14, rax
    r14 = t48;

    // 0x1428bca34: mov rsi, r10
    rsi = v4219;

    // 0x1428bca37: xor rsi, rdx
    rsi = v4964;

    // 0x1428bca3e: mov rcx, rsi
    rcx = v4975;

    // 0x1428bca45: mov rax, rsi
    rax = v4975;

    // 0x1428bca4f: imul r14, r9
    r14 = t49;

    // 0x1428bca53: add r14, rdi
    r14 = t50;

    // 0x1428bca67: mov rdi, r10
    rdi = v4219;

    // 0x1428bca6a: xor rdi, rsi
    rdi = v5027;

    // 0x1428bca71: mov rcx, rdi
    rcx = v5038;

    // 0x1428bca78: mov rdx, rdi
    rdx = v5038;

    // 0x1428bca7f: shr rdx, cl
    rdx = v5053;

    // 0x1428bca96: mov rdi, r10
    rdi = v4219;

    // 0x1428bca99: xor rdi, rsi
    rdi = v5085;

    // 0x1428bcaa0: mov rcx, rdi
    rcx = v5096;

    // 0x1428bcaa7: mov r8, rdi
    r8 = v5096;

    // 0x1428bcad8: mov r11, r12
    r11 = v4797;

    // 0x1428bcadb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2892;

    // 0x1428bcaec: sub r15, r14
    r15 = t51;

    // 0x1428bcaf6: imul r15, rdx
    r15 = v5176;

    // 0x1428bcb14: mov rdi, r10
    rdi = v4219;

    // 0x1428bcb17: xor rdi, rsi
    rdi = v5228;

    // 0x1428bcb1e: mov rcx, rdi
    rcx = v5239;

    // 0x1428bcb25: mov r9, rdi
    r9 = v5239;

    // 0x1428bcb64: mov rsi, r10
    rsi = v4219;

    // 0x1428bcb67: xor rsi, rdx
    rsi = v5319;

    // 0x1428bcb6e: mov rcx, rsi
    rcx = v5330;

    // 0x1428bcb75: mov rdi, rsi
    rdi = v5330;

    // 0x1428bcb89: sub rdi, r14
    rdi = t52;

    // 0x1428bcb8c: sub rdi, r15
    rdi = t53;

    // 0x1428bcb99: add rbx, rdi
    rbx = t54;

    // 0x1428bcba6: mov rdi, r10
    rdi = v4219;

    // 0x1428bcba9: xor rdi, rax
    rdi = v5403;

    // 0x1428bcbb0: mov rcx, rdi
    rcx = v5414;

    // 0x1428bcbb7: mov rsi, rdi
    rsi = v5414;

    // 0x1428bcbce: mov r13, r10
    r13 = v4219;

    // 0x1428bcbd1: xor r13, r9
    r13 = v5450;

    // 0x1428bcbd8: mov rcx, r13
    rcx = v5461;

    // 0x1428bcbdf: mov rdi, r13
    rdi = v5461;

    // 0x1428bcc01: mov r9, r10
    r9 = v4219;

    // 0x1428bcc04: xor r9, rax
    r9 = v5512;

    // 0x1428bcc0b: mov rcx, r9
    rcx = v5523;

    // 0x1428bcc12: mov r13, r9
    r13 = v5523;

    // 0x1428bcc4b: mov rax, qword ptr [rbp - 0x20]
    rax = v2871;

    // 0x1428bcc52: lea r8, [r15 + rbx]
    r8 = v5197;

    // 0x1428bcc56: add r8, r14
    r8 = t55;

    // 0x1428bcc63: sub r13, r8
    r13 = t56;

    // 0x1428bcc6a: imul r13, r11
    r13 = v5626;

    // 0x1428bcc82: mov rdx, r10
    rdx = v4219;

    // 0x1428bcc85: xor rdx, r9
    rdx = v5656;

    // 0x1428bcc8c: mov rcx, rdx
    rcx = v5667;

    // 0x1428bcc93: mov rax, rdx
    rax = v5667;

    // 0x1428bcc9a: shr rax, cl
    rax = v5682;

    // 0x1428bccbf: mov r9, rdx
    r9 = v5735;

    // 0x1428bcccc: xor r10, rax
    r10 = v5744;

    // 0x1428bccd3: mov rcx, r10
    rcx = v5753;

    // 0x1428bccda: mov rdi, r10
    rdi = v5753;

    // 0x1428bccf2: mov rax, rdi
    rax = v5793;

    // 0x1428bccf5: sub rax, r14
    rax = t57;

    // 0x1428bccf8: sub rax, r15
    rax = t58;

    // 0x1428bccfb: sub rax, rbx
    rax = v5821;

    // 0x1428bccfe: sub rax, r13
    rax = t59;

    // 0x1428bcd0b: add rcx, rax
    rcx = t60;

    // 0x1428bcd0e: add r8, qword ptr [rbp - 0x48]
    r8 = t61;

    // 0x1428bcd12: add r8, r13
    r8 = t62;

    // 0x1428bcd1f: add rax, r8
    rax = t63;

    // 0x1428bcd26: add rax, rcx
    rax = v5873;

    // 0x1428bcd29: mov r14, rax
    r14 = v5885;

    // 0x1428bcd30: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x1428bcd3d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3734;

    // 0x1428bcd44: mov rax, r10
    rax = v5925;

    // 0x1428bcd4a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3637;

    // 0x1428bcd4e: sub rax, rsi
    rax = t64;

    // 0x1428bcd51: or r12, qword ptr [rbp - 8]
    r12 = v5184;

    // 0x1428bcd5c: imul rax, r12
    rax = v5938;

    // 0x1428bcd60: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3678;

    // 0x1428bcd64: sub rcx, rsi
    rcx = t65;

    // 0x1428bcd71: imul rdx, rsi
    rdx = t66;

    // 0x1428bcd75: add rsi, rax
    rsi = t67;

    // 0x1428bcd78: sub rcx, rax
    rcx = t68;

    // 0x1428bcd7b: sub rdx, rax
    rdx = t69;

    // 0x1428bcd7e: imul rcx, r11
    rcx = v5992;

    // 0x1428bcd82: add rsi, rcx
    rsi = t70;

    // 0x1428bcd85: sub rdx, rcx
    rdx = t71;

    // 0x1428bcd8c: add rdx, rsi
    rdx = v6012;

    // 0x1428bcd94: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3652;

    // 0x1428bcd9b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3650;

    // 0x1428bcda2: sub r8, rdi
    r8 = t72;

    // 0x1428bcda5: mov rsi, r9
    rsi = v5742;

    // 0x1428bcda8: or rsi, r11
    rsi = v5634;

    // 0x1428bcdb8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5288;

    // 0x1428bcdc3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1428bcdda: mov rdx, rax
    rdx = v6145;

    // 0x1428bcddd: or rdx, rsi
    rdx = v6058;

    // 0x1428bcde4: mov rcx, r8
    rcx = v6048;

    // 0x1428bcde7: imul rcx, rdx
    rcx = v6167;

    // 0x1428bcdeb: add rcx, rdi
    rcx = t73;

    // 0x1428bcdfd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x1428bce09: mov r14, r9
    r14 = v5742;

    // 0x1428bce0c: add rcx, rdx
    rcx = v6194;

    // 0x1428bce17: mov rcx, r10
    rcx = v5925;

    // 0x1428bce1a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3691;

    // 0x1428bce21: or rcx, r9
    rcx = v6227;

    // 0x1428bce24: lea rdx, [r10 + r9]
    rdx = v6227;

    // 0x1428bce28: mov rsi, rdx
    rsi = v6236;

    // 0x1428bce38: mov r8, r10
    r8 = v5925;

    // 0x1428bce3e: and rsi, rcx
    rsi = t74;

    // 0x1428bce45: shr r9, 0x21
    r9 = t75;

    // 0x1428bce4c: or ebx, r9d
    rbx = t76;

    // 0x1428bce52: adc r10d, r9d
    r10 = t77;

    // 0x1428bce5b: sbb r10d, ebx
    r10 = t78;

    // 0x1428bce5e: shl r10, 0x21
    r10 = t79;

    // 0x1428bce62: or r10, rdx
    r10 = v6331;

    // 0x1428bce6f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3665;

    // 0x1428bce76: imul rcx, rdx
    rcx = t80;

    // 0x1428bce7a: sub rdx, r10
    rdx = t81;

    // 0x1428bce7d: or rax, r11
    rax = v5634;

    // 0x1428bce80: imul rax, rdx
    rax = v6353;

    // 0x1428bce84: sub rcx, r10
    rcx = t82;

    // 0x1428bce87: sub rcx, rax
    rcx = t83;

    // 0x1428bce8e: mov r11, r14
    r11 = v6204;

    // 0x1428bce91: add rcx, rax
    rcx = v6368;

    // 0x1428bce94: add rcx, r10
    rcx = t84;

    // 0x1428bcea9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3863;

    // 0x1428bceb1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4505;

    // 0x1428bceb8: mov rcx, rbx
    rcx = v6429;

    // 0x1428bcecd: add rdx, rax
    rdx = v6425;

    // 0x1428bceec: add r8, rax
    r8 = v6459;

    // 0x1428bcf0d: imul r10, rbx
    r10 = v6473;

    // 0x1428bcf2f: imul rsi, rbx
    rsi = v6520;

    // 0x1428bcf3d: imul rcx, rbx
    rcx = v6526;

    // 0x1428bcf41: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4847;

    // 0x1428bcf48: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4803;

    // 0x1428bcf4f: or r14, r12
    r14 = t85;

    // 0x1428bcf52: or rbx, r14
    rbx = t86;

    // 0x1428bcf55: imul r15, r14
    r15 = t87;

    // 0x1428bcf66: imul r9, r14
    r9 = t88;

    // 0x1428bcf6a: or r14, qword ptr [rbp - 8]
    r14 = t89;

    // 0x1428bcf6e: or r14, qword ptr [rbp - 0x18]
    r14 = v6568;

    // 0x1428bcf72: mov rax, qword ptr [rbp - 0x58]
    rax = v3254;

    // 0x1428bcf8c: sub r8, r13
    r8 = v6463;

    // 0x1428bcf8f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3782;

    // 0x1428bcf96: add rax, r8
    rax = v6604;

    // 0x1428bcf99: add r14, r8
    r14 = v6596;

    // 0x1428bcf9c: add r13, rdx
    r13 = v6443;

    // 0x1428bcf9f: imul rax, qword ptr [rbp - 0x10]
    rax = v6606;

    // 0x1428bcfa7: add r13, rax
    r13 = v6630;

    // 0x1428bcfae: add r13, r14
    r13 = v6642;

    // 0x1428bcfb1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x1428bcfc6: mov rax, qword ptr [rbp - 0x60]
    rax = v3094;

    // 0x1428bcfe6: mov r13, qword ptr [rbp - 0x68]
    r13 = v3678;

    // 0x1428bcfea: add r13, r14
    r13 = t90;

    // 0x1428bcfed: mov rax, qword ptr [rbp - 0xf0]
    rax = v3717;

    // 0x1428bcff7: add r13, r8
    r13 = t91;

    // 0x1428bcffa: imul rbx, r13
    rbx = t92;

    // 0x1428bcffe: sub r8, rbx
    r8 = t93;

    // 0x1428bd001: add rax, r8
    rax = t94;

    // 0x1428bd004: imul rax, qword ptr [rbp - 0x90]
    rax = v6731;

    // 0x1428bd00c: sub r13, rax
    r13 = t95;

    // 0x1428bd00f: sub r13, rbx
    r13 = t96;

    // 0x1428bd012: imul r13, qword ptr [rbp - 0x30]
    r13 = v6751;

    // 0x1428bd017: add rbx, rdx
    rbx = t97;

    // 0x1428bd01a: add rbx, rax
    rbx = t98;

    // 0x1428bd027: add rdx, rbx
    rdx = t99;

    // 0x1428bd02a: add rdx, r13
    rdx = t100;

    // 0x1428bd034: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3704;

    // 0x1428bd03b: mov rax, qword ptr [rbp - 0x28]
    rax = v3863;

    // 0x1428bd03f: sub rdx, rax
    rdx = v6808;

    // 0x1428bd042: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6812;

    // 0x1428bd047: add rdx, rax
    rdx = v6820;

    // 0x1428bd051: mov rbx, rdi
    rbx = v6662;

    // 0x1428bd054: mov rax, qword ptr [rbp - 0x78]
    rax = v5793;

    // 0x1428bd05b: sub rax, r15
    rax = t101;

    // 0x1428bd068: add rdx, rax
    rdx = t102;

    // 0x1428bd06b: mov r8, qword ptr [rbp - 0x48]
    r8 = v3624;

    // 0x1428bd072: add r10, r15
    r10 = t103;

    // 0x1428bd07f: add rdi, r10
    rdi = t104;

    // 0x1428bd082: mov rax, r11
    rax = v6392;

    // 0x1428bd089: add rdi, rdx
    rdi = v6893;

    // 0x1428bd09d: add rdx, qword ptr [rbp - 0xc0]
    rdx = t105;

    // 0x1428bd0a4: imul rdx, r12
    rdx = t106;

    // 0x1428bd0a8: mov r11, qword ptr [rbp - 0x70]
    r11 = v2832;

    // 0x1428bd0bc: add rdi, rdx
    rdi = t107;

    // 0x1428bd0c6: sub rcx, r9
    rcx = t108;

    // 0x1428bd0d3: add rdx, rcx
    rdx = t109;

    // 0x1428bd0d6: imul rdx, qword ptr [rbp - 8]
    rdx = v6989;

    // 0x1428bd0db: sub rcx, rdx
    rcx = t110;

    // 0x1428bd0e8: add rdi, rcx
    rdi = t111;

    // 0x1428bd0f0: sub rcx, rdi
    rcx = v7001;

    // 0x1428bd0fd: add r8, rcx
    r8 = t112;

    // 0x1428bd100: imul r8, qword ptr [rbp - 0x10]
    r8 = v7033;

    // 0x1428bd105: sub rcx, r8
    rcx = t113;

    // 0x1428bd112: add r10, rcx
    r10 = t114;

    // 0x1428bd11c: add rsi, r9
    rsi = t115;

    // 0x1428bd11f: add rsi, rdx
    rsi = t116;

    // 0x1428bd122: add rsi, rdi
    rsi = v7083;

    // 0x1428bd125: add rsi, r8
    rsi = t117;

    // 0x1428bd128: add rsi, r10
    rsi = v7099;

    // 0x1428bd135: add rax, rsi
    rax = t118;

    // 0x1428bd138: add rax, qword ptr [rbp - 0x20]
    rax = t119;

    // 0x1428bd13c: mov r12, rbx
    r12 = v6843;

    // 0x1428bd146: pop rbp
    rbp = v2057;

    // 0x1403abeb1: mov rsp, r12
    rsp = v7133;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6032;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6173;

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
    r9 = v6402;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6654;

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
    rbx = v6789;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403abec1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t120;
    *(uint8_t*)0x7fff001fee4e = t121;
    *(uint8_t*)0x7fff001fee4d = t122;
    *(uint8_t*)0x7fff001fee4c = t123;
    *(uint8_t*)0x7fff001fee4b = t124;
    *(uint8_t*)0x7fff001fee4a = t125;
    *(uint8_t*)0x7fff001fee49 = t126;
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
    *(uint8_t*)0x7fff001fee77 = t127;
    *(uint8_t*)0x7fff001fee76 = t128;
    *(uint8_t*)0x7fff001fee75 = t129;
    *(uint8_t*)0x7fff001fee74 = t130;
    *(uint8_t*)0x7fff001fee73 = t131;
    *(uint8_t*)0x7fff001fee72 = t132;
    *(uint8_t*)0x7fff001fee71 = t133;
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
    *(uint8_t*)0x7fff001fee97 = t134;
    *(uint8_t*)0x7fff001fee96 = t135;
    *(uint8_t*)0x7fff001fee95 = t136;
    *(uint8_t*)0x7fff001fee94 = t137;
    *(uint8_t*)0x7fff001fee93 = t138;
    *(uint8_t*)0x7fff001fee92 = t139;
    *(uint8_t*)0x7fff001fee91 = t140;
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
    *(uint8_t*)0x7fff001feecf = t141;
    *(uint8_t*)0x7fff001feece = t142;
    *(uint8_t*)0x7fff001feecd = t143;
    *(uint8_t*)0x7fff001feecc = t144;
    *(uint8_t*)0x7fff001feecb = t145;
    *(uint8_t*)0x7fff001feeca = t146;
    *(uint8_t*)0x7fff001feec9 = t147;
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
    *(uint8_t*)0x7fff001fee27 = t148;
    *(uint8_t*)0x7fff001fee26 = t149;
    *(uint8_t*)0x7fff001fee25 = t150;
    *(uint8_t*)0x7fff001fee24 = t151;
    *(uint8_t*)0x7fff001fee23 = t152;
    *(uint8_t*)0x7fff001fee22 = t153;
    *(uint8_t*)0x7fff001fee21 = t154;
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
    *(uint8_t*)0x7fff001fef2f = t155;
    *(uint8_t*)0x7fff001fef2e = t156;
    *(uint8_t*)0x7fff001fef2d = t157;
    *(uint8_t*)0x7fff001fef2c = t158;
    *(uint8_t*)0x7fff001fef2b = t159;
    *(uint8_t*)0x7fff001fef2a = t160;
    *(uint8_t*)0x7fff001fef29 = t161;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t162;
    *(uint8_t*)0x7fff001fef3e = t163;
    *(uint8_t*)0x7fff001fef3d = t164;
    *(uint8_t*)0x7fff001fef3c = t165;
    *(uint8_t*)0x7fff001fef3b = t166;
    *(uint8_t*)0x7fff001fef3a = t167;
    *(uint8_t*)0x7fff001fef39 = t168;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t169;
    *(uint8_t*)0x7fff001fef46 = t170;
    *(uint8_t*)0x7fff001fef45 = t171;
    *(uint8_t*)0x7fff001fef44 = t172;
    *(uint8_t*)0x7fff001fef43 = t173;
    *(uint8_t*)0x7fff001fef42 = t174;
    *(uint8_t*)0x7fff001fef41 = t175;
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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef97 = t183;
    *(uint8_t*)0x7fff001fef96 = t184;
    *(uint8_t*)0x7fff001fef95 = t185;
    *(uint8_t*)0x7fff001fef94 = t186;
    *(uint8_t*)0x7fff001fef93 = t187;
    *(uint8_t*)0x7fff001fef92 = t188;
    *(uint8_t*)0x7fff001fef91 = t189;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t190;
    *(uint8_t*)0x7fff001fef9e = t191;
    *(uint8_t*)0x7fff001fef9d = t192;
    *(uint8_t*)0x7fff001fef9c = t193;
    *(uint8_t*)0x7fff001fef9b = t194;
    *(uint8_t*)0x7fff001fef9a = t195;
    *(uint8_t*)0x7fff001fef99 = t196;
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
    *(uint8_t*)0x7fff001fefb7 = t197;
    *(uint8_t*)0x7fff001fefb6 = t198;
    *(uint8_t*)0x7fff001fefb5 = t199;
    *(uint8_t*)0x7fff001fefb4 = t200;
    *(uint8_t*)0x7fff001fefb3 = t201;
    *(uint8_t*)0x7fff001fefb2 = t202;
    *(uint8_t*)0x7fff001fefb1 = t203;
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

    // 0x140391c7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14174ab6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14174ab7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14174ab92: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1428bc31d: push rbp
    *(uint8_t*)0x7fff001fee37 = t176;
    *(uint8_t*)0x7fff001fee36 = t177;
    *(uint8_t*)0x7fff001fee35 = t178;
    *(uint8_t*)0x7fff001fee34 = t179;
    *(uint8_t*)0x7fff001fee33 = t180;
    *(uint8_t*)0x7fff001fee32 = t181;
    *(uint8_t*)0x7fff001fee31 = t182;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428bc377: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2fb476b2e33f0f8;

    // 0x1428bc38a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b6910f6ce33e1f8;

    // 0x1428bc39e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b6910f6ce33e1f7;

    // 0x1428bc3a9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2871;

    // 0x1428bc3b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2832;

    // 0x1428bc3be: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x1428bc3dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0xac07ee48444a0106;

    // 0x1428bc3e3: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1428bc42f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x1428bc433: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1428bc452: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xfe;
    *(uint8_t*)0x7fff001fedf6 = 0x3a;
    *(uint8_t*)0x7fff001fedf5 = 0xf6;
    *(uint8_t*)0x7fff001fedf4 = 0x17;
    *(uint8_t*)0x7fff001fedf3 = 0xda;
    *(uint8_t*)0x7fff001fedf2 = 0xed;
    *(uint8_t*)0x7fff001fedf1 = 0x7;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1428bc483: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3217;

    // 0x1428bc4ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3254;

    // 0x1428bc4cd: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1428bc571: cmp r15, rcx
    *(bytes<0>*)<sym> = v3331;

    // 0x1428bc578: cmp r9, rcx
    *(bytes<0>*)<sym> = v3362;

    // 0x1428bc589: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428bc5a4: cmp rbx, r10
    *(bytes<0>*)<sym> = v3497;

    // 0x1428bc5ae: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xd2;
    *(uint8_t*)0x7fff001fedee = 0x32;
    *(uint8_t*)0x7fff001feded = 0x8c;
    *(uint8_t*)0x7fff001fedec = 0x65;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0xe0;
    *(uint8_t*)0x7fff001fede9 = 0xf2;
    *(uint64_t*)0x7fff001fede8 = v3624;

    // 0x1428bc5b6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t204;
    *(uint8_t*)0x7fff001fee06 = t205;
    *(uint8_t*)0x7fff001fee05 = t206;
    *(uint8_t*)0x7fff001fee04 = t207;
    *(uint8_t*)0x7fff001fee03 = t208;
    *(uint8_t*)0x7fff001fee02 = t209;
    *(uint8_t*)0x7fff001fee01 = t210;
    *(uint64_t*)0x7fff001fee00 = v3637;

    // 0x1428bc5c5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t211;
    *(uint8_t*)0x7fff001fed6e = t212;
    *(uint8_t*)0x7fff001fed6d = t213;
    *(uint8_t*)0x7fff001fed6c = t214;
    *(uint8_t*)0x7fff001fed6b = t215;
    *(uint8_t*)0x7fff001fed6a = t216;
    *(uint8_t*)0x7fff001fed69 = t217;
    *(uint64_t*)0x7fff001fed68 = v3652;

    // 0x1428bc5d3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t218;
    *(uint8_t*)0x7fff001fed56 = t219;
    *(uint8_t*)0x7fff001fed55 = t220;
    *(uint8_t*)0x7fff001fed54 = t221;
    *(uint8_t*)0x7fff001fed53 = t222;
    *(uint8_t*)0x7fff001fed52 = t223;
    *(uint8_t*)0x7fff001fed51 = t224;
    *(uint64_t*)0x7fff001fed50 = v3665;

    // 0x1428bc5e1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t225;
    *(uint8_t*)0x7fff001fedce = t226;
    *(uint8_t*)0x7fff001fedcd = t227;
    *(uint8_t*)0x7fff001fedcc = t228;
    *(uint8_t*)0x7fff001fedcb = t229;
    *(uint8_t*)0x7fff001fedca = t230;
    *(uint8_t*)0x7fff001fedc9 = t231;
    *(uint64_t*)0x7fff001fedc8 = v3678;

    // 0x1428bc5ec: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t232;
    *(uint8_t*)0x7fff001fed66 = t233;
    *(uint8_t*)0x7fff001fed65 = t234;
    *(uint8_t*)0x7fff001fed64 = t235;
    *(uint8_t*)0x7fff001fed63 = t236;
    *(uint8_t*)0x7fff001fed62 = t237;
    *(uint8_t*)0x7fff001fed61 = t238;
    *(uint64_t*)0x7fff001fed60 = v3691;

    // 0x1428bc5fa: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t239;
    *(uint8_t*)0x7fff001fed3e = t240;
    *(uint8_t*)0x7fff001fed3d = t241;
    *(uint8_t*)0x7fff001fed3c = t242;
    *(uint8_t*)0x7fff001fed3b = t243;
    *(uint8_t*)0x7fff001fed3a = t244;
    *(uint8_t*)0x7fff001fed39 = t245;
    *(uint64_t*)0x7fff001fed38 = v3704;

    // 0x1428bc608: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x90;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0xc5;
    *(uint8_t*)0x7fff001fed44 = 0x23;
    *(uint8_t*)0x7fff001fed43 = 0x2e;
    *(uint8_t*)0x7fff001fed42 = 0x7f;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v3717;

    // 0x1428bc621: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3734;

    // 0x1428bc648: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x37;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0x3;
    *(uint8_t*)0x7fff001fed4b = 0xf7;
    *(uint8_t*)0x7fff001fed4a = 0xe2;
    *(uint8_t*)0x7fff001fed49 = 0xad;
    *(uint64_t*)0x7fff001fed48 = v3782;

    // 0x1428bc67b: mov qword ptr [r8 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x37;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x91;
    *(uint8_t*)0x7fff001ff00c = 0x3;
    *(uint8_t*)0x7fff001ff00b = 0xf7;
    *(uint8_t*)0x7fff001ff00a = 0xe2;
    *(uint8_t*)0x7fff001ff009 = 0xad;
    *(uint64_t*)0x7fff001ff008 = v3840;

    // 0x1428bc726: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3863;

    // 0x1428bc785: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0xf0;
    *(uint8_t*)0x7fff001fed5d = 0xa1;
    *(uint8_t*)0x7fff001fed5c = 0x8;
    *(uint8_t*)0x7fff001fed5b = 0x65;
    *(uint8_t*)0x7fff001fed5a = 0x9d;
    *(uint8_t*)0x7fff001fed59 = 0xab;
    *(uint64_t*)0x7fff001fed58 = v4161;

    // 0x1428bc7a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428bc8ac: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4505;

    // 0x1428bc964: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v3650;

    // 0x1428bc9af: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4803;

    // 0x1428bc9d2: and eax, ecx
    *(bytes<0>*)<sym> = t253;

    // 0x1428bc9d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t254;
    *(uint8_t*)0x7fff001fed86 = t255;
    *(uint8_t*)0x7fff001fed85 = t256;
    *(uint8_t*)0x7fff001fed84 = t257;
    *(uint8_t*)0x7fff001fed83 = t258;
    *(uint8_t*)0x7fff001fed82 = t259;
    *(uint8_t*)0x7fff001fed81 = t260;
    *(uint64_t*)0x7fff001fed80 = v4847;

    // 0x1428bca0d: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t261;
    *(uint8_t*)0x7fff001fed76 = t262;
    *(uint8_t*)0x7fff001fed75 = t263;
    *(uint8_t*)0x7fff001fed74 = t264;
    *(uint8_t*)0x7fff001fed73 = t265;
    *(uint8_t*)0x7fff001fed72 = t266;
    *(uint8_t*)0x7fff001fed71 = t267;
    *(uint64_t*)0x7fff001fed70 = v4918;

    // 0x1428bcaf2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5184;

    // 0x1428bcafd: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xb9;
    *(uint8_t*)0x7fff001fedae = 0xb4;
    *(uint8_t*)0x7fff001fedad = 0x9e;
    *(uint8_t*)0x7fff001fedac = 0xdf;
    *(uint8_t*)0x7fff001fedab = 0xee;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0x15;
    *(uint64_t*)0x7fff001feda8 = v5201;

    // 0x1428bcb46: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xa4;
    *(uint8_t*)0x7fff001fedb6 = 0x1d;
    *(uint8_t*)0x7fff001fedb5 = 0x59;
    *(uint8_t*)0x7fff001fedb4 = 0xcf;
    *(uint8_t*)0x7fff001fedb3 = 0xeb;
    *(uint8_t*)0x7fff001fedb2 = 0xd5;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v5288;

    // 0x1428bcc44: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5312;

    // 0x1428bccb3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x35aeb300bcdc33c7;

    // 0x1428bccee: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x1e;
    *(uint8_t*)0x7fff001fedbe = 0x8d;
    *(uint8_t*)0x7fff001fedbd = 0x35;
    *(uint8_t*)0x7fff001fedbc = 0x8;
    *(uint8_t*)0x7fff001fedbb = 0xb6;
    *(uint8_t*)0x7fff001fedba = 0x3f;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5793;

    // 0x1428bcd2c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t268;
    *(uint8_t*)0x7fff001fee16 = t269;
    *(uint8_t*)0x7fff001fee15 = t270;
    *(uint8_t*)0x7fff001fee14 = t271;
    *(uint8_t*)0x7fff001fee13 = t272;
    *(uint8_t*)0x7fff001fee12 = t273;
    *(uint8_t*)0x7fff001fee11 = t274;
    *(uint64_t*)0x7fff001fee10 = v5885;

    // 0x1428bcd55: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5946;

    // 0x1428bcdab: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6058;

    // 0x1428bcdaf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5634;

    // 0x1428bcdc7: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t275;
    *(uint8_t*)0x7fff001fee46 = t276;
    *(uint8_t*)0x7fff001fee45 = t277;
    *(uint8_t*)0x7fff001fee44 = t278;
    *(uint8_t*)0x7fff001fee43 = t279;
    *(uint8_t*)0x7fff001fee42 = t280;
    *(uint8_t*)0x7fff001fee41 = t281;
    *(uint64_t*)0x7fff001fee40 = v5893;

    // 0x1428bcdcb: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
    *(uint64_t*)0x7fff001fee48 = v6032;

    // 0x1428bcde0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6149;

    // 0x1428bcdee: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
    *(uint64_t*)0x7fff001fee70 = v6173;

    // 0x1428bce0f: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6206;

    // 0x1428bce4c: or ebx, r9d
    *(bytes<0>*)<sym> = t296;

    // 0x1428bce4f: cmp rsi, r8
    *(bytes<0>*)<sym> = v6259;

    // 0x1428bce52: adc r10d, r9d
    *(bytes<0>*)<sym> = t297;

    // 0x1428bce58: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6259;

    // 0x1428bce5b: sbb r10d, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x1428bce97: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v6402;

    // 0x1428bcfb5: mov qword ptr [rdi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x37;
    *(uint8_t*)0x7fff001fef36 = 0x10;
    *(uint8_t*)0x7fff001fef35 = 0x91;
    *(uint8_t*)0x7fff001fef34 = 0x3;
    *(uint8_t*)0x7fff001fef33 = 0xf7;
    *(uint8_t*)0x7fff001fef32 = 0xe2;
    *(uint8_t*)0x7fff001fef31 = 0xad;
    *(uint64_t*)0x7fff001fef30 = v6654;

    // 0x1428bd02d: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v6789;

    // 0x1428bd04a: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
    *(uint64_t*)0x7fff001fefb0 = v6824;

    // 0x1428bd08c: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t320;
    *(uint8_t*)0x7fff001fefde = t321;
    *(uint8_t*)0x7fff001fefdd = t322;
    *(uint8_t*)0x7fff001fefdc = t323;
    *(uint8_t*)0x7fff001fefdb = t324;
    *(uint8_t*)0x7fff001fefda = t325;
    *(uint8_t*)0x7fff001fefd9 = t326;
    *(uint64_t*)0x7fff001fefd8 = v6907;

    // 0x1428bd0bf: mov qword ptr [rbx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t327;
    *(uint8_t*)0x7fff001fefe6 = t328;
    *(uint8_t*)0x7fff001fefe5 = t329;
    *(uint8_t*)0x7fff001fefe4 = t330;
    *(uint8_t*)0x7fff001fefe3 = t331;
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint64_t*)0x7fff001fefe0 = v6960;

    // 0x1403abeb4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1403abeb9;

    // 0x1403abec1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1403abec5;

    // 0x37109103f7e2f499: add byte ptr [rax], al
    *(uint8_t*)0x37109103f7e2adcf = 0x7a;
```
