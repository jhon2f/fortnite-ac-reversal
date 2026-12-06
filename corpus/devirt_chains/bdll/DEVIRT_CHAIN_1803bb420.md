# Devirtualized pseudocode — chain bdll_1803bb420

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb420` |
| seed | `0x7c1bc19b3890e6e7` |
| insns_emulated | `850` |
| expected_insns | `756` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 755 |
| raw mem_writes | 1030 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 1123 |
| constant-only writes after fold  | 1123 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x238ff67e4a219010
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4520 ^ v4516)
    t2 = (v4522 * v4516)
    t3 = (v4533 >> 0x3c)
    t4 = (v4542 >> 0x20)
    t5 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
    t6 = (v4551 ^ v4529)
    t7 = (v4558 * v4516)
    t8 = (v4571 ^ v4569)
    t9 = (v4573 * v4569)
   t10 = (v4584 >> 0x3c)
   t11 = (v4593 >> 0x20)
   t12 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t13 = (v4602 ^ v4580)
   t14 = (v4609 * v4569)
   t15 = (v4616 ^ v4565)
   t16 = (v4629 ^ v4627)
   t17 = (v4631 * v4627)
   t18 = (v4642 >> 0x3c)
   t19 = (v4651 >> 0x20)
   t20 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t21 = (v4667 ^ v4620)
   t22 = (v4660 ^ v4638)
   t23 = (v4676 * v4627)
   t24 = (v4683 ^ v4565)
   t25 = (v4694 ^ v4687)
   t26 = (v4696 | v4669)
   t27 = concat(0x5bece5088acbb3, ((v4754 == 1) ? 0x1 : 0x0))
   t28 = (v4771 ^ v4758)
   t29 = (v4773 * v4758)
   t30 = (v4784 >> 0x3c)
   t31 = (v4793 >> 0x20)
   t32 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t33 = (v4802 ^ v4780)
   t34 = (v4809 * v4758)
   t35 = (v4816 ^ v4565)
   t36 = concat(0x0, ((v4849 == 1) ? 0x1 : 0x0))
   t37 = (v4518 ^ v4859)
   t38 = (v4861 * v4859)
   t39 = (v4872 >> 0x3c)
   t40 = (v4881 >> 0x20)
   t41 = (v4883 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
   t42 = (v4890 ^ v4868)
   t43 = (v4906 * v4859)
   t44 = (v4913 ^ v4565)
   t45 = (v4924 - v4049)
   t46 = (v4958 + v4950)
   t47 = (v5132 - v5125)
   t48 = (v5134 + v5142)
   t49 = zext<?>(v5184)
   t50 = zext<?>(v5187)
   t51 = zext<?>(v5197)
   t52 = zext<?>(v5200)
   t53 = zext<?>(v5208)
   t54 = zext<?>(v5217)
   t55 = zext<?>(v5226)
   t56 = zext<?>(v5234)
   t57 = zext<?>(v5243)
   t58 = zext<?>(v5246)
   t59 = zext<?>(v5255)
   t60 = (v5263 >> 0x19)
   t61 = zext<?>(v5272)
   t62 = zext<?>(v5275)
   t63 = (v5283 >> 0x18)
   t64 = zext<?>(v5292)
   t65 = concat(0x0, (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5325)
   t67 = zext<?>(v5336)
   t68 = zext<?>(v5345)
   t69 = (v5346 << 0x19)
   t70 = (v5256 | v5356)
   t71 = zext<?>(v5370)
   t72 = zext<?>(v5378)
   t73 = (v5386 >> 0x32)
   t74 = (v5395 >> 0x31)
   t75 = zext<?>(v5404)
   t76 = concat(0x0, (((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5429)
   t78 = zext<?>(v5437)
   t79 = concat(0x0, ((v5458 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5462)
   t81 = zext<?>(v5470)
   t82 = zext<?>(v5478)
   t83 = concat(extract<63:16>(v5388), (extract<15:0>(v5388) + zext<?>(v5489)))
   t84 = zext<?>(v5509)
   t85 = (v5518 & v5363)
   t86 = zext<?>(v5527)
   t87 = (v5528 << 0x32)
   t88 = (v5536 + v5543)
   t89 = (v5520 - v5555)
   t90 = (v5545 + v5563)
   t91 = (v5581 - v5591)
   t92 = (v5591 + v5555)
   t93 = (v5611 + v5603)
   t94 = (v5680 ^ v5182)
   t95 = (v5706 - v5699)
   t96 = -(v5699)
   t97 = (v5750 + v5758)
   t98 = (v5742 - v5758)
   t99 = (v5801 - v5794)
  t100 = (v5803 + v5811)
  t101 = (v5813 - v5851)
  t102 = (v5901 - v5903)
  t103 = (v6019 + v5903)
  t104 = (v5182 - v5699)
  t105 = (v6059 + v5699)
  t106 = (v4917 + v6160)
  t107 = (v6192 + v6184)
  t108 = (v6693 * v6691)
  t109 = (v6699 >> 0x20)
  t110 = (v6708 >> 0x3c)
  t111 = (v6701 >> (zext<64>(extract<7:0>(v6710)) & 0x3f))
  t112 = (v6717 ^ v6695)
  t113 = (v6724 * v6691)
  t114 = (v6731 ^ v6579)
  t115 = (v6742 * v6735)
  t116 = (v6748 ^ v6744)
  t117 = (v6757 * v6735)
  t118 = (v6763 ^ v6759)
  t119 = (v6772 * v6735)
  t120 = (v6778 ^ v6774)
  t121 = (v6797 * v6689)
  t122 = extract<127:64>((zext<?>(v6797) * zext<?>(v6689)))
  t123 = extract<63:0>(bvudiv(concat(v6800, v6799), 0x0))
  t124 = extract<63:0>(bvurem(concat(v6800, v6799), 0x0))
  t125 = extract<63:56>(v2059)
  t126 = extract<55:48>(v2059)
  t127 = extract<47:40>(v2059)
  t128 = extract<39:32>(v2059)
  t129 = extract<31:24>(v2059)
  t130 = extract<23:16>(v2059)
  t131 = extract<15:8>(v2059)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2049)
  t154 = extract<55:48>(v2049)
  t155 = extract<47:40>(v2049)
  t156 = extract<39:32>(v2049)
  t157 = extract<31:24>(v2049)
  t158 = extract<23:16>(v2049)
  t159 = extract<15:8>(v2049)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2051)
  t175 = extract<55:48>(v2051)
  t176 = extract<47:40>(v2051)
  t177 = extract<39:32>(v2051)
  t178 = extract<31:24>(v2051)
  t179 = extract<23:16>(v2051)
  t180 = extract<15:8>(v2051)
  t181 = extract<63:56>(v2247)
  t182 = extract<55:48>(v2247)
  t183 = extract<47:40>(v2247)
  t184 = extract<39:32>(v2247)
  t185 = extract<31:24>(v2247)
  t186 = extract<23:16>(v2247)
  t187 = extract<15:8>(v2247)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v3443)
  t210 = extract<55:48>(v3443)
  t211 = extract<47:40>(v3443)
  t212 = extract<39:32>(v3443)
  t213 = extract<31:24>(v3443)
  t214 = extract<23:16>(v3443)
  t215 = extract<15:8>(v3443)
  t216 = extract<63:56>(v3456)
  t217 = extract<55:48>(v3456)
  t218 = extract<47:40>(v3456)
  t219 = extract<39:32>(v3456)
  t220 = extract<31:24>(v3456)
  t221 = extract<23:16>(v3456)
  t222 = extract<15:8>(v3456)
  t223 = extract<63:56>(v3469)
  t224 = extract<55:48>(v3469)
  t225 = extract<47:40>(v3469)
  t226 = extract<39:32>(v3469)
  t227 = extract<31:24>(v3469)
  t228 = extract<23:16>(v3469)
  t229 = extract<15:8>(v3469)
  t230 = extract<63:56>(v3482)
  t231 = extract<55:48>(v3482)
  t232 = extract<47:40>(v3482)
  t233 = extract<39:32>(v3482)
  t234 = extract<31:24>(v3482)
  t235 = extract<23:16>(v3482)
  t236 = extract<15:8>(v3482)
  t237 = extract<63:56>(v3495)
  t238 = extract<55:48>(v3495)
  t239 = extract<47:40>(v3495)
  t240 = extract<39:32>(v3495)
  t241 = extract<31:24>(v3495)
  t242 = extract<23:16>(v3495)
  t243 = extract<15:8>(v3495)
  t244 = extract<63:56>(v3508)
  t245 = extract<55:48>(v3508)
  t246 = extract<47:40>(v3508)
  t247 = extract<39:32>(v3508)
  t248 = extract<31:24>(v3508)
  t249 = extract<23:16>(v3508)
  t250 = extract<15:8>(v3508)
  t251 = (v4827 - v4834)
  t252 = extract<63:56>(v5144)
  t253 = extract<55:48>(v5144)
  t254 = extract<47:40>(v5144)
  t255 = extract<39:32>(v5144)
  t256 = extract<31:24>(v5144)
  t257 = extract<23:16>(v5144)
  t258 = extract<15:8>(v5144)
  t259 = extract<31:0>(v5182)
  t260 = (v5184 & 0x1ffffff)
  t261 = (v5197 & 0xd08f2a)
  t262 = (v5200 + v5200)
  t263 = (0xd08f2a + extract<31:0>(v5182))
  t264 = (v5217 & 0x1ffffff)
  t265 = -(v5208)
  t266 = extract<31:0>((v5182 + v5235))
  t267 = (v5243 + 0xd08f2a)
  t268 = (v5246 & 0x1ffffff)
  t269 = extract<31:0>(v5265)
  t270 = (v5272 & 0x1ffffff)
  t271 = (extract<31:0>(v5285) & 0x87af90)
  t272 = (v5255 - v5226)
  t273 = (v5226 - v5187)
  t274 = ((extract<31:0>(v5265) + 0x143d7c8) + zext<?>(v5319))
  t275 = (v5325 - v5292)
  t276 = (v5336 - extract<31:0>(v5315))
  t277 = (v5345 & 0x1ffffff)
  t278 = (v5325 & 0x1ffffff)
  t279 = (extract<31:0>(v5397) & 0x1069)
  t280 = (v5370 - v5378)
  t281 = (v5292 | extract<31:0>(v5315))
  t282 = -(v5429)
  t283 = (v5437 & 0x1ffffff)
  t284 = (extract<31:0>(v5460) & extract<31:0>(v5315))
  t285 = (v5462 | extract<31:0>(v5427))
  t286 = (v5470 + v5404)
  t287 = (v5378 - v5275)
  t288 = (extract<31:0>(v5495) - v5478)
  t289 = (v5509 + 0x834)
  t290 = extract<63:56>(v5648)
  t291 = extract<55:48>(v5648)
  t292 = extract<47:40>(v5648)
  t293 = extract<39:32>(v5648)
  t294 = extract<31:24>(v5648)
  t295 = extract<23:16>(v5648)
  t296 = extract<15:8>(v5648)
  t297 = extract<63:56>(v5790)
  t298 = extract<55:48>(v5790)
  t299 = extract<47:40>(v5790)
  t300 = extract<39:32>(v5790)
  t301 = extract<31:24>(v5790)
  t302 = extract<23:16>(v5790)
  t303 = extract<15:8>(v5790)
  t304 = extract<63:56>(v6023)
  t305 = extract<55:48>(v6023)
  t306 = extract<47:40>(v6023)
  t307 = extract<39:32>(v6023)
  t308 = extract<31:24>(v6023)
  t309 = extract<23:16>(v6023)
  t310 = extract<15:8>(v6023)
  t311 = extract<63:56>(v6063)
  t312 = extract<55:48>(v6063)
  t313 = extract<47:40>(v6063)
  t314 = extract<39:32>(v6063)
  t315 = extract<31:24>(v6063)
  t316 = extract<23:16>(v6063)
  t317 = extract<15:8>(v6063)
  t318 = extract<63:56>(v6615)
  t319 = extract<55:48>(v6615)
  t320 = extract<47:40>(v6615)
  t321 = extract<39:32>(v6615)
  t322 = extract<31:24>(v6615)
  t323 = extract<23:16>(v6615)
  t324 = extract<15:8>(v6615)
  t325 = extract<63:56>(v6607)
  t326 = extract<55:48>(v6607)
  t327 = extract<47:40>(v6607)
  t328 = extract<39:32>(v6607)
  t329 = extract<31:24>(v6607)
  t330 = extract<23:16>(v6607)
  t331 = extract<15:8>(v6607)
  t332 = (v6765 & v6750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f42e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18162540d: mov rbp, rsp
    rbp = v2783;

    // 0x181625417: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18162541c: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x181625424: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x181625499: mov rdi, rsi
    rdi = v2905;

    // 0x1816254b3: add rdx, r8
    rdx = v2937;

    // 0x1816254c3: mov rdi, rsi
    rdi = v2905;

    // 0x1816254e4: add r13, r8
    r13 = v2986;

    // 0x18162550b: add r8, rdi
    r8 = v3044;

    // 0x18162551c: mov r8, rbx
    r8 = v2807;

    // 0x18162551f: xor r8, rdi
    r8 = v3071;

    // 0x181625526: mov rcx, r8
    rcx = v3082;

    // 0x18162552d: mov rsi, r8
    rsi = v3082;

    // 0x181625541: mov r10, rbx
    r10 = v2807;

    // 0x181625544: xor r10, r9
    r10 = v3111;

    // 0x18162554b: mov rcx, r10
    rcx = v3122;

    // 0x181625552: mov r11, r10
    r11 = v3122;

    // 0x181625574: mov r9, rbx
    r9 = v2807;

    // 0x181625577: xor r9, r8
    r9 = v3173;

    // 0x18162557e: mov rcx, r9
    rcx = v3184;

    // 0x181625585: mov rdi, r9
    rdi = v3184;

    // 0x1816255a3: mov r9, rbx
    r9 = v2807;

    // 0x1816255ad: xor r9, r8
    r9 = v3231;

    // 0x1816255b4: mov rcx, r9
    rcx = v3253;

    // 0x1816255bb: mov r10, r9
    r10 = v3253;

    // 0x181625613: mov r10, rbx
    r10 = v2807;

    // 0x181625616: xor r10, r8
    r10 = v3362;

    // 0x18162561d: mov rcx, r10
    rcx = v3373;

    // 0x181625624: mov r11, r10
    r11 = v3373;

    // 0x181625645: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18162564d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181625656: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18162565f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18162566b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18162567a: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181625689: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181625695: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1816256ca: mov rdi, rax
    rdi = v3536;

    // 0x1816256cd: xor rdi, rsi
    rdi = v3560;

    // 0x1816256d4: mov rcx, rdi
    rcx = v3571;

    // 0x1816256db: mov rdx, rdi
    rdx = v3571;

    // 0x1816256ef: mov r10, rax
    r10 = v3536;

    // 0x1816256f2: xor r10, r8
    r10 = v3600;

    // 0x1816256f9: mov rcx, r10
    rcx = v3611;

    // 0x181625700: mov rbx, r10
    rbx = v3611;

    // 0x181625732: mov r8, rax
    r8 = v3536;

    // 0x181625735: xor r8, rdi
    r8 = v3678;

    // 0x18162573c: mov rcx, r8
    rcx = v3689;

    // 0x181625743: mov r10, r8
    r10 = v3689;

    // 0x18162577c: sub rdi, r9
    rdi = v3769;

    // 0x18162577f: imul rdi, r8
    rdi = v3771;

    // 0x181625793: mov r8, rax
    r8 = v3536;

    // 0x181625796: mov r11, rax
    r11 = v3536;

    // 0x1816257a0: xor r8, rsi
    r8 = v3792;

    // 0x1816257a7: mov rcx, r8
    rcx = v3816;

    // 0x1816257ae: mov r10, r8
    r10 = v3816;

    // 0x1816257e0: mov r10, rcx
    r10 = v3886;

    // 0x1816257f1: mov rsi, r11
    rsi = v3796;

    // 0x1816257f4: xor rsi, rax
    rsi = v3906;

    // 0x1816257fb: mov rcx, rsi
    rcx = v3917;

    // 0x181625802: mov r8, rsi
    r8 = v3917;

    // 0x18162581d: add rdi, r9
    rdi = v3779;

    // 0x181625820: mov rax, r8
    rax = v3957;

    // 0x18162583d: mov r8, qword ptr [rbp - 0x70]
    r8 = v3521;

    // 0x181625841: mov rsi, r8
    rsi = v4005;

    // 0x18162584b: mov rcx, rsi
    rcx = v4016;

    // 0x181625852: mov rax, rsi
    rax = v4016;

    // 0x181625860: add r9, rdi
    r9 = v3975;

    // 0x181625874: mov rdi, r8
    rdi = v4005;

    // 0x181625877: mov r10, r8
    r10 = v4005;

    // 0x181625881: mov rcx, rdi
    rcx = v4081;

    // 0x181625888: mov rdx, rdi
    rdx = v4081;

    // 0x1816258a6: mov rdi, r8
    rdi = v4005;

    // 0x1816258b0: mov rcx, rdi
    rcx = v4139;

    // 0x1816258b7: mov r8, rdi
    r8 = v4139;

    // 0x1816258e5: mov rsi, rdx
    rsi = v4197;

    // 0x181625928: mov r11, r10
    r11 = v4072;

    // 0x18162592b: mov r8, r10
    r8 = v4072;

    // 0x181625935: mov rcx, r8
    rcx = v4290;

    // 0x18162593c: mov r10, r8
    r10 = v4290;

    // 0x181625974: mov r10, rsi
    r10 = v4370;

    // 0x181625985: mov rsi, r11
    rsi = v4279;

    // 0x18162598f: mov rcx, rsi
    rcx = v4401;

    // 0x181625996: mov r8, rsi
    r8 = v4401;

    // 0x1816259ad: sub r8, rdi
    r8 = v4448;

    // 0x1816259b0: mov r11, rdi
    r11 = v4253;

    // 0x1816259d5: mov r14, r15
    r14 = v2809;

    // 0x1816259ea: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3508;

    // 0x1816259ee: mov r8, rsi
    r8 = v4518;

    // 0x1816259f1: xor r8, rdx
    r8 = t1;

    // 0x1816259f4: imul r8, rdx
    r8 = t2;

    // 0x1816259f8: mov rcx, r8
    rcx = v4529;

    // 0x1816259fb: shr rcx, 0x3c
    rcx = t3;

    // 0x1816259ff: mov rax, r8
    rax = v4529;

    // 0x181625a02: shr rax, 0x20
    rax = t4;

    // 0x181625a06: shr rax, cl
    rax = t5;

    // 0x181625a09: xor rax, r8
    rax = t6;

    // 0x181625a0c: imul rax, rdx
    rax = t7;

    // 0x181625a1a: mov r10, rsi
    r10 = v4518;

    // 0x181625a1d: xor r10, r8
    r10 = t8;

    // 0x181625a20: imul r10, r8
    r10 = t9;

    // 0x181625a24: mov rcx, r10
    rcx = v4580;

    // 0x181625a27: shr rcx, 0x3c
    rcx = t10;

    // 0x181625a2b: mov rdx, r10
    rdx = v4580;

    // 0x181625a2e: shr rdx, 0x20
    rdx = t11;

    // 0x181625a32: shr rdx, cl
    rdx = t12;

    // 0x181625a35: xor rdx, r10
    rdx = t13;

    // 0x181625a38: imul rdx, r8
    rdx = t14;

    // 0x181625a3c: xor rdx, rax
    rdx = t15;

    // 0x181625a49: mov r10, rsi
    r10 = v4518;

    // 0x181625a4c: xor r10, r8
    r10 = t16;

    // 0x181625a4f: imul r10, r8
    r10 = t17;

    // 0x181625a53: mov rcx, r10
    rcx = v4638;

    // 0x181625a56: shr rcx, 0x3c
    rcx = t18;

    // 0x181625a5a: mov rbx, r10
    rbx = v4638;

    // 0x181625a5d: shr rbx, 0x20
    rbx = t19;

    // 0x181625a61: shr rbx, cl
    rbx = t20;

    // 0x181625a6e: xor rcx, rdx
    rcx = t21;

    // 0x181625a71: xor rbx, r10
    rbx = t22;

    // 0x181625a74: imul rbx, r8
    rbx = t23;

    // 0x181625a78: xor rbx, rax
    rbx = t24;

    // 0x181625a85: xor r10, rbx
    r10 = t25;

    // 0x181625a92: add r8, r9
    r8 = v4049;

    // 0x181625ab1: or r10, rcx
    r10 = t26;

    // 0x181625ab4: sete r14b
    r14 = t27;

    // 0x181625ac9: mov r12, rsi
    r12 = v4518;

    // 0x181625acc: xor r12, r10
    r12 = t28;

    // 0x181625acf: imul r12, r10
    r12 = t29;

    // 0x181625ad3: mov rcx, r12
    rcx = v4780;

    // 0x181625ad6: shr rcx, 0x3c
    rcx = t30;

    // 0x181625ada: mov rbx, r12
    rbx = v4780;

    // 0x181625add: shr rbx, 0x20
    rbx = t31;

    // 0x181625ae1: shr rbx, cl
    rbx = t32;

    // 0x181625ae4: xor rbx, r12
    rbx = t33;

    // 0x181625ae7: imul rbx, r10
    rbx = t34;

    // 0x181625aee: xor rbx, rax
    rbx = t35;

    // 0x181625b0f: sete r15b
    r15 = t36;

    // 0x181625b13: mov r12, r15
    r12 = v4855;

    // 0x181625b20: xor rsi, rbx
    rsi = t37;

    // 0x181625b23: imul rsi, rbx
    rsi = t38;

    // 0x181625b27: mov rcx, rsi
    rcx = v4868;

    // 0x181625b2a: shr rcx, 0x3c
    rcx = t39;

    // 0x181625b2e: mov r13, rsi
    r13 = v4868;

    // 0x181625b31: shr r13, 0x20
    r13 = t40;

    // 0x181625b35: shr r13, cl
    r13 = t41;

    // 0x181625b3f: xor r13, rsi
    r13 = t42;

    // 0x181625b42: imul r13, rbx
    r13 = t43;

    // 0x181625b46: xor r13, rax
    r13 = t44;

    // 0x181625b49: mov rax, r13
    rax = v4917;

    // 0x181625b4c: sub rax, r9
    rax = t45;

    // 0x181625b4f: sub rax, qword ptr [rbp - 0x28]
    rax = v4926;

    // 0x181625b53: sub rax, rdi
    rax = v4934;

    // 0x181625b56: sub rax, rdx
    rax = v4942;

    // 0x181625b63: add rcx, rax
    rcx = t46;

    // 0x181625b6a: add r8, rdx
    r8 = v4968;

    // 0x181625b85: add rax, rcx
    rax = v4986;

    // 0x181625b99: or r15, qword ptr [rbp - 0x20]
    r15 = v2881;

    // 0x181625b9d: mov rax, qword ptr [rbp - 0x38]
    rax = v3443;

    // 0x181625ba1: sub rax, r10
    rax = v5055;

    // 0x181625ba4: or r12, r11
    r12 = v4732;

    // 0x181625bab: or r15, qword ptr [rbp - 0x50]
    r15 = v4240;

    // 0x181625baf: or r15, r12
    r15 = v5065;

    // 0x181625bb2: or r15, qword ptr [rbp - 0x10]
    r15 = v4370;

    // 0x181625bb6: or r15, qword ptr [rbp - 0x60]
    r15 = v3886;

    // 0x181625bbe: add r15, r10
    r15 = v4853;

    // 0x181625bcf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3456;

    // 0x181625bd3: sub rcx, rsi
    rcx = t47;

    // 0x181625be0: add rcx, rax
    rcx = t48;

    // 0x181625be7: mov rax, qword ptr [rbp - 0x58]
    rax = v3542;

    // 0x181625bf9: mov r11, qword ptr [rbp - 0x68]
    r11 = v3508;

    // 0x181625bfd: mov edx, r11d
    rdx = t49;

    // 0x181625c00: and edx, r8d
    rdx = t50;

    // 0x181625c08: mov ecx, r11d
    rcx = t51;

    // 0x181625c0b: and ecx, eax
    rcx = t52;

    // 0x181625c0d: add ecx, ecx
    rcx = t53;

    // 0x181625c0f: add eax, r11d
    rax = t54;

    // 0x181625c12: and eax, r8d
    rax = t55;

    // 0x181625c15: neg ecx
    rcx = t56;

    // 0x181625c17: lea r10d, [r11 + rcx]
    r10 = t57;

    // 0x181625c1b: add r10d, 0xd08f2a
    r10 = t58;

    // 0x181625c22: and r10d, r8d
    r10 = t59;

    // 0x181625c25: mov rbx, r11
    rbx = v5182;

    // 0x181625c28: shr rbx, 0x19
    rbx = t60;

    // 0x181625c2c: mov edi, ebx
    rdi = t61;

    // 0x181625c2e: and edi, r8d
    rdi = t62;

    // 0x181625c31: mov r14, r11
    r14 = v5182;

    // 0x181625c34: shr r14, 0x18
    r14 = t63;

    // 0x181625c38: and r14d, 0x87af90
    r14 = t64;

    // 0x181625c44: seta cl
    rcx = t65;

    // 0x181625c49: adc ebx, 0x143d7c8
    rbx = t66;

    // 0x181625c4f: mov eax, ebx
    rax = t66;

    // 0x181625c51: sub eax, r14d
    rax = t67;

    // 0x181625c54: sub eax, ecx
    rax = t68;

    // 0x181625c56: mov edx, eax
    rdx = t68;

    // 0x181625c58: shl rax, 0x19
    rax = t69;

    // 0x181625c5c: or r10, rax
    r10 = t70;

    // 0x181625c5f: and edx, r8d
    rdx = t71;

    // 0x181625c62: and ebx, r8d
    rbx = t72;

    // 0x181625c65: mov r8, r11
    r8 = v5182;

    // 0x181625c68: shr r8, 0x32
    r8 = t73;

    // 0x181625c6c: mov rax, r11
    rax = v5182;

    // 0x181625c6f: shr rax, 0x31
    rax = t74;

    // 0x181625c73: and eax, 0x1069
    rax = t75;

    // 0x181625c7d: seta r12b
    r12 = t76;

    // 0x181625c81: or r14d, ecx
    r14 = t77;

    // 0x181625c84: neg r14d
    r14 = t78;

    // 0x181625c90: sete dl
    rdx = t79;

    // 0x181625c93: and edx, ecx
    rdx = t80;

    // 0x181625c95: or edx, r12d
    rdx = t81;

    // 0x181625c98: add edx, eax
    rdx = t82;

    // 0x181625c9c: adc r8w, 0
    r8 = t83;

    // 0x181625cab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3052;

    // 0x181625cb3: sub r8d, edx
    r8 = t84;

    // 0x181625cc0: and rcx, r10
    rcx = t85;

    // 0x181625cc3: add r8d, 0x834
    r8 = t86;

    // 0x181625cca: shl r8, 0x32
    r8 = t87;

    // 0x181625cd8: add r8, rax
    r8 = t88;

    // 0x181625cdb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5165;

    // 0x181625cdf: add rsi, rdx
    rsi = v5125;

    // 0x181625ce2: sub rcx, rsi
    rcx = t89;

    // 0x181625ce5: add r8, rcx
    r8 = t90;

    // 0x181625ce8: mov rax, qword ptr [rbp - 0x18]
    rax = v5144;

    // 0x181625cec: sub rax, rdx
    rax = v5579;

    // 0x181625cef: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3751;

    // 0x181625cf3: imul r8, rdx
    r8 = v5571;

    // 0x181625cf7: sub rax, r8
    rax = t91;

    // 0x181625cfa: add r8, rsi
    r8 = t92;

    // 0x181625d07: add r9, r8
    r9 = t93;

    // 0x181625d0a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5065;

    // 0x181625d0e: or rsi, qword ptr [rbp - 0x50]
    rsi = v4240;

    // 0x181625d12: or rsi, qword ptr [rbp - 0x10]
    rsi = v4370;

    // 0x181625d16: or rsi, qword ptr [rbp - 0x60]
    rsi = v3886;

    // 0x181625d1e: add r9, rax
    r9 = v5613;

    // 0x181625d2b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2809;

    // 0x181625d47: xor r14, r11
    r14 = t94;

    // 0x181625d4a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3469;

    // 0x181625d51: sub r8, r14
    r8 = t95;

    // 0x181625d54: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3542;

    // 0x181625d58: mov rcx, rbx
    rcx = v5716;

    // 0x181625d5f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3536;

    // 0x181625d66: sub rax, r14
    rax = t96;

    // 0x181625d69: sub rax, rcx
    rax = v5726;

    // 0x181625d6c: sub r8, rcx
    r8 = v5708;

    // 0x181625d6f: add rcx, r14
    rcx = v5699;

    // 0x181625d72: imul rax, rdx
    rax = v5734;

    // 0x181625d76: add rcx, rax
    rcx = t97;

    // 0x181625d79: sub r8, rax
    r8 = t98;

    // 0x181625d80: add r8, rcx
    r8 = v5762;

    // 0x181625d83: mov r12, r8
    r12 = v5782;

    // 0x181625d93: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3482;

    // 0x181625d9a: sub r10, rcx
    r10 = t99;

    // 0x181625da7: add r10, r8
    r10 = t100;

    // 0x181625daa: mov rax, rbx
    rax = v5716;

    // 0x181625db1: add rcx, rax
    rcx = v5794;

    // 0x181625dba: imul rdi, rdx
    rdi = v5843;

    // 0x181625dbe: sub r10, rdi
    r10 = t101;

    // 0x181625dc1: sub r10, rax
    r10 = v5855;

    // 0x181625dd8: add rcx, r10
    rcx = v5889;

    // 0x181625ddb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3495;

    // 0x181625de2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3521;

    // 0x181625de6: sub r8, rdi
    r8 = t102;

    // 0x181625dec: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5028;

    // 0x181625df2: mov rax, qword ptr [rbp - 0xa0]
    rax = v4346;

    // 0x181625e00: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x181625e07: mov r10, qword ptr [rbp - 0x28]
    r10 = v5009;

    // 0x181625e21: mov r12, rax
    r12 = v5933;

    // 0x181625e2e: or rax, qword ptr [rbp - 0x20]
    rax = v6010;

    // 0x181625e32: imul rax, r8
    rax = v5905;

    // 0x181625e36: add rax, rdi
    rax = t103;

    // 0x181625e41: sub r11, r14
    r11 = t104;

    // 0x181625e44: mov r15, qword ptr [rbp - 0x78]
    r15 = v3751;

    // 0x181625e48: or rsi, r15
    rsi = v6050;

    // 0x181625e4b: imul r11, rsi
    r11 = v6042;

    // 0x181625e4f: add r11, r14
    r11 = t105;

    // 0x181625e5a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2807;

    // 0x181625e72: imul rax, rsi
    rax = v6094;

    // 0x181625ea7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3886;

    // 0x181625eaf: add rcx, rax
    rcx = v6136;

    // 0x181625eb2: mov r8, qword ptr [rbp - 0x80]
    r8 = v3430;

    // 0x181625eb6: add r13, r8
    r13 = t106;

    // 0x181625eb9: add r13, rax
    r13 = v6162;

    // 0x181625ebc: mov r10, qword ptr [rbp - 0x88]
    r10 = v4732;

    // 0x181625ec7: sub r13, rcx
    r13 = v6170;

    // 0x181625ed4: add rax, r13
    rax = t107;

    // 0x181625ee5: add rcx, rdx
    rcx = v6204;

    // 0x181625ef2: add rdx, rcx
    rdx = v6216;

    // 0x181625ef5: mov r11, qword ptr [rbp - 0x90]
    r11 = v4899;

    // 0x181625f00: add rdx, rax
    rdx = v6218;

    // 0x181625f0b: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3318;

    // 0x181625f12: mov rax, qword ptr [rbp - 0xb8]
    rax = v3957;

    // 0x181625f37: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3542;

    // 0x181625f3f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2805;

    // 0x181625f46: add rax, rdx
    rax = v6285;

    // 0x181625f4c: sub rdx, rcx
    rdx = v6295;

    // 0x181625f5c: mov rdx, rdi
    rdx = v6251;

    // 0x181625f62: add rdx, rcx
    rdx = v6323;

    // 0x181625f76: add rcx, rsi
    rcx = v6341;

    // 0x181625f99: add rdx, rcx
    rdx = v6378;

    // 0x181625f9c: imul rdx, r15
    rdx = v6380;

    // 0x181625fb4: mov r8, qword ptr [rbp - 0x10]
    r8 = v4370;

    // 0x181625fb8: or r8, qword ptr [rbp - 0x50]
    r8 = v4240;

    // 0x181625fbc: sub rcx, rsi
    rcx = v6392;

    // 0x181625fd0: sub rcx, rdi
    rcx = v6423;

    // 0x181625fe4: sub rcx, r8
    rcx = v6445;

    // 0x181625ffb: add rax, rsi
    rax = v6489;

    // 0x181625ffe: add rax, rdi
    rax = v6497;

    // 0x181626001: add rax, r8
    rax = v6505;

    // 0x181626004: add rax, r9
    rax = v6513;

    // 0x18162601f: pop rbp
    rbp = v2057;

    // 0x1803cfd13: mov rsp, r12
    rsp = v5992;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5115;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5648;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5790;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5893;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6023;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v6063;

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
    rax = v6106;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6589;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6587;

    // 0x18000fb89: mov rdx, r8
    rdx = v6579;

    // 0x18000fb8c: imul rdx, rax
    rdx = t108;

    // 0x18000fb90: mov r10, rdx
    r10 = v6695;

    // 0x18000fb93: shr r10, 0x20
    r10 = t109;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6695;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t110;

    // 0x18000fb9e: shr r10, cl
    r10 = t111;

    // 0x18000fba1: xor r10, rdx
    r10 = t112;

    // 0x18000fba4: imul r10, rax
    r10 = t113;

    // 0x18000fba8: xor r10, r8
    r10 = t114;

    // 0x18000fbb5: imul rax, r10
    rax = t115;

    // 0x18000fbc3: xor rcx, rax
    rcx = t116;

    // 0x18000fbd0: imul rax, r10
    rax = t117;

    // 0x18000fbde: xor r8, rax
    r8 = t118;

    // 0x18000fbeb: imul rax, r10
    rax = t119;

    // 0x18000fbf9: xor rsi, rax
    rsi = t120;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6750;

    // 0x18000fc04: mov rax, r10
    rax = v6787;

    // 0x18000fc07: mul r9
    rax = t121;
    rdx = t122;

    // 0x18000fc0a: div r11
    rax = t123;
    rdx = t124;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee7f = t132;
    *(uint8_t*)0x7fff001fee7e = t133;
    *(uint8_t*)0x7fff001fee7d = t134;
    *(uint8_t*)0x7fff001fee7c = t135;
    *(uint8_t*)0x7fff001fee7b = t136;
    *(uint8_t*)0x7fff001fee7a = t137;
    *(uint8_t*)0x7fff001fee79 = t138;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001feebf = t146;
    *(uint8_t*)0x7fff001feebe = t147;
    *(uint8_t*)0x7fff001feebd = t148;
    *(uint8_t*)0x7fff001feebc = t149;
    *(uint8_t*)0x7fff001feebb = t150;
    *(uint8_t*)0x7fff001feeba = t151;
    *(uint8_t*)0x7fff001feeb9 = t152;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t153;
    *(uint8_t*)0x7fff001feec6 = t154;
    *(uint8_t*)0x7fff001feec5 = t155;
    *(uint8_t*)0x7fff001feec4 = t156;
    *(uint8_t*)0x7fff001feec3 = t157;
    *(uint8_t*)0x7fff001feec2 = t158;
    *(uint8_t*)0x7fff001feec1 = t159;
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
    *(uint8_t*)0x7fff001feee7 = t160;
    *(uint8_t*)0x7fff001feee6 = t161;
    *(uint8_t*)0x7fff001feee5 = t162;
    *(uint8_t*)0x7fff001feee4 = t163;
    *(uint8_t*)0x7fff001feee3 = t164;
    *(uint8_t*)0x7fff001feee2 = t165;
    *(uint8_t*)0x7fff001feee1 = t166;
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
    *(uint8_t*)0x7fff001feeff = t167;
    *(uint8_t*)0x7fff001feefe = t168;
    *(uint8_t*)0x7fff001feefd = t169;
    *(uint8_t*)0x7fff001feefc = t170;
    *(uint8_t*)0x7fff001feefb = t171;
    *(uint8_t*)0x7fff001feefa = t172;
    *(uint8_t*)0x7fff001feef9 = t173;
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
    *(uint8_t*)0x7fff001fef0f = t174;
    *(uint8_t*)0x7fff001fef0e = t175;
    *(uint8_t*)0x7fff001fef0d = t176;
    *(uint8_t*)0x7fff001fef0c = t177;
    *(uint8_t*)0x7fff001fef0b = t178;
    *(uint8_t*)0x7fff001fef0a = t179;
    *(uint8_t*)0x7fff001fef09 = t180;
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
    *(uint8_t*)0x7fff001fef37 = t181;
    *(uint8_t*)0x7fff001fef36 = t182;
    *(uint8_t*)0x7fff001fef35 = t183;
    *(uint8_t*)0x7fff001fef34 = t184;
    *(uint8_t*)0x7fff001fef33 = t185;
    *(uint8_t*)0x7fff001fef32 = t186;
    *(uint8_t*)0x7fff001fef31 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef7f = t195;
    *(uint8_t*)0x7fff001fef7e = t196;
    *(uint8_t*)0x7fff001fef7d = t197;
    *(uint8_t*)0x7fff001fef7c = t198;
    *(uint8_t*)0x7fff001fef7b = t199;
    *(uint8_t*)0x7fff001fef7a = t200;
    *(uint8_t*)0x7fff001fef79 = t201;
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
    *(uint8_t*)0x7fff001fefbf = t202;
    *(uint8_t*)0x7fff001fefbe = t203;
    *(uint8_t*)0x7fff001fefbd = t204;
    *(uint8_t*)0x7fff001fefbc = t205;
    *(uint8_t*)0x7fff001fefbb = t206;
    *(uint8_t*)0x7fff001fefba = t207;
    *(uint8_t*)0x7fff001fefb9 = t208;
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

    // 0x1803bb437: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f42f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f4301: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800f4316: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18162540c: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181625443: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd7b1f6f86ecdbd9d;

    // 0x181625446: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181625454: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd7b1f6f86ecdbd9e;

    // 0x18162546a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a01da79376c845c;

    // 0x18162547b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a01da79376c845b;

    // 0x181625486: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2881;

    // 0x1816254dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x18162550e: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3052;

    // 0x1816255a6: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x1816255ec: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x96;
    *(uint8_t*)0x7fff001fed56 = 0x87;
    *(uint8_t*)0x7fff001fed55 = 0xdc;
    *(uint8_t*)0x7fff001fed54 = 0xb4;
    *(uint8_t*)0x7fff001fed53 = 0xb6;
    *(uint8_t*)0x7fff001fed52 = 0x96;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v3318;

    // 0x181625642: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd03357129dcee80b;

    // 0x181625649: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3a;
    *(uint8_t*)0x7fff001fedb6 = 0x3e;
    *(uint8_t*)0x7fff001fedb5 = 0xdb;
    *(uint8_t*)0x7fff001fedb4 = 0x37;
    *(uint8_t*)0x7fff001fedb3 = 0xe9;
    *(uint8_t*)0x7fff001fedb2 = 0x44;
    *(uint8_t*)0x7fff001fedb1 = 0xa3;
    *(uint64_t*)0x7fff001fedb0 = v3430;

    // 0x181625652: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t209;
    *(uint8_t*)0x7fff001fedfe = t210;
    *(uint8_t*)0x7fff001fedfd = t211;
    *(uint8_t*)0x7fff001fedfc = t212;
    *(uint8_t*)0x7fff001fedfb = t213;
    *(uint8_t*)0x7fff001fedfa = t214;
    *(uint8_t*)0x7fff001fedf9 = t215;
    *(uint64_t*)0x7fff001fedf8 = v3443;

    // 0x18162565b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t216;
    *(uint8_t*)0x7fff001fee1e = t217;
    *(uint8_t*)0x7fff001fee1d = t218;
    *(uint8_t*)0x7fff001fee1c = t219;
    *(uint8_t*)0x7fff001fee1b = t220;
    *(uint8_t*)0x7fff001fee1a = t221;
    *(uint8_t*)0x7fff001fee19 = t222;
    *(uint64_t*)0x7fff001fee18 = v3456;

    // 0x181625664: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t223;
    *(uint8_t*)0x7fff001fed76 = t224;
    *(uint8_t*)0x7fff001fed75 = t225;
    *(uint8_t*)0x7fff001fed74 = t226;
    *(uint8_t*)0x7fff001fed73 = t227;
    *(uint8_t*)0x7fff001fed72 = t228;
    *(uint8_t*)0x7fff001fed71 = t229;
    *(uint64_t*)0x7fff001fed70 = v3469;

    // 0x181625673: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t230;
    *(uint8_t*)0x7fff001fed6e = t231;
    *(uint8_t*)0x7fff001fed6d = t232;
    *(uint8_t*)0x7fff001fed6c = t233;
    *(uint8_t*)0x7fff001fed6b = t234;
    *(uint8_t*)0x7fff001fed6a = t235;
    *(uint8_t*)0x7fff001fed69 = t236;
    *(uint64_t*)0x7fff001fed68 = v3482;

    // 0x181625682: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t237;
    *(uint8_t*)0x7fff001fed66 = t238;
    *(uint8_t*)0x7fff001fed65 = t239;
    *(uint8_t*)0x7fff001fed64 = t240;
    *(uint8_t*)0x7fff001fed63 = t241;
    *(uint8_t*)0x7fff001fed62 = t242;
    *(uint8_t*)0x7fff001fed61 = t243;
    *(uint64_t*)0x7fff001fed60 = v3495;

    // 0x181625691: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t244;
    *(uint8_t*)0x7fff001fedce = t245;
    *(uint8_t*)0x7fff001fedcd = t246;
    *(uint8_t*)0x7fff001fedcc = t247;
    *(uint8_t*)0x7fff001fedcb = t248;
    *(uint8_t*)0x7fff001fedca = t249;
    *(uint8_t*)0x7fff001fedc9 = t250;
    *(uint64_t*)0x7fff001fedc8 = v3508;

    // 0x18162569d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x1d;
    *(uint8_t*)0x7fff001fedc6 = 0xf1;
    *(uint8_t*)0x7fff001fedc5 = 0x39;
    *(uint8_t*)0x7fff001fedc4 = 0xee;
    *(uint8_t*)0x7fff001fedc3 = 0x83;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0xa1;
    *(uint64_t*)0x7fff001fedc0 = v3521;

    // 0x1816256bc: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3542;

    // 0x18162576e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3751;

    // 0x181625799: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3536;

    // 0x1816257cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6bbb37d309eff955;

    // 0x1816257e3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3886;

    // 0x181625816: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb9;
    *(uint8_t*)0x7fff001fed7e = 0x84;
    *(uint8_t*)0x7fff001fed7d = 0xb1;
    *(uint8_t*)0x7fff001fed7c = 0x39;
    *(uint8_t*)0x7fff001fed7b = 0x87;
    *(uint8_t*)0x7fff001fed7a = 0x89;
    *(uint8_t*)0x7fff001fed79 = 0xa9;
    *(uint64_t*)0x7fff001fed78 = v3957;

    // 0x181625909: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4240;

    // 0x181625914: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xef;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0xe7;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0xc4;
    *(uint64_t*)0x7fff001fed88 = v4257;

    // 0x18162595f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0x6a;
    *(uint8_t*)0x7fff001fed95 = 0xd7;
    *(uint8_t*)0x7fff001fed94 = 0xb7;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0x78;
    *(uint64_t*)0x7fff001fed90 = v4346;

    // 0x181625977: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4370;

    // 0x1816259b3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4253;

    // 0x1816259d2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6d92bfdcb0648398;

    // 0x1816259d8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x5b;
    *(uint8_t*)0x7fff001fedee = 0xec;
    *(uint8_t*)0x7fff001feded = 0xe5;
    *(uint8_t*)0x7fff001fedec = 0x8;
    *(uint8_t*)0x7fff001fedeb = 0x8a;
    *(uint8_t*)0x7fff001fedea = 0xcb;
    *(uint8_t*)0x7fff001fede9 = 0xb3;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x181625aaa: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4732;

    // 0x181625ac2: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x181625afe: cmp rbx, rcx
    *(bytes<0>*)<sym> = t251;

    // 0x181625b7a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4899;

    // 0x181625b88: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x53;
    *(uint8_t*)0x7fff001fee0e = 0xca;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0x5f;
    *(uint8_t*)0x7fff001fee0b = 0xb6;
    *(uint8_t*)0x7fff001fee0a = 0x6c;
    *(uint8_t*)0x7fff001fee09 = 0x6;
    *(uint64_t*)0x7fff001fee08 = v5009;

    // 0x181625b91: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5028;

    // 0x181625ba7: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5065;

    // 0x181625be3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t252;
    *(uint8_t*)0x7fff001fee1e = t253;
    *(uint8_t*)0x7fff001fee1d = t254;
    *(uint8_t*)0x7fff001fee1c = t255;
    *(uint8_t*)0x7fff001fee1b = t256;
    *(uint8_t*)0x7fff001fee1a = t257;
    *(uint8_t*)0x7fff001fee19 = t258;
    *(uint64_t*)0x7fff001fee18 = v5144;

    // 0x181625bef: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5165;

    // 0x181625bfd: mov edx, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x181625c00: and edx, r8d
    *(bytes<0>*)<sym> = t260;

    // 0x181625c08: mov ecx, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x181625c0b: and ecx, eax
    *(bytes<0>*)<sym> = t261;

    // 0x181625c0d: add ecx, ecx
    *(bytes<0>*)<sym> = t262;

    // 0x181625c0f: add eax, r11d
    *(bytes<0>*)<sym> = t263;

    // 0x181625c12: and eax, r8d
    *(bytes<0>*)<sym> = t264;

    // 0x181625c15: neg ecx
    *(bytes<0>*)<sym> = t265;

    // 0x181625c17: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t266;

    // 0x181625c1b: add r10d, 0xd08f2a
    *(bytes<0>*)<sym> = t267;

    // 0x181625c22: and r10d, r8d
    *(bytes<0>*)<sym> = t268;

    // 0x181625c2c: mov edi, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x181625c2e: and edi, r8d
    *(bytes<0>*)<sym> = t270;

    // 0x181625c38: and r14d, 0x87af90
    *(bytes<0>*)<sym> = t271;

    // 0x181625c41: cmp r10d, eax
    *(bytes<0>*)<sym> = t272;

    // 0x181625c47: cmp eax, edx
    *(bytes<0>*)<sym> = t273;

    // 0x181625c49: adc ebx, 0x143d7c8
    *(bytes<0>*)<sym> = t274;

    // 0x181625c51: sub eax, r14d
    *(bytes<0>*)<sym> = t275;

    // 0x181625c54: sub eax, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x181625c5f: and edx, r8d
    *(bytes<0>*)<sym> = t277;

    // 0x181625c62: and ebx, r8d
    *(bytes<0>*)<sym> = t278;

    // 0x181625c73: and eax, 0x1069
    *(bytes<0>*)<sym> = t279;

    // 0x181625c7b: cmp edx, ebx
    *(bytes<0>*)<sym> = t280;

    // 0x181625c81: or r14d, ecx
    *(bytes<0>*)<sym> = t281;

    // 0x181625c84: neg r14d
    *(bytes<0>*)<sym> = t282;

    // 0x181625c89: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t283;

    // 0x181625c93: and edx, ecx
    *(bytes<0>*)<sym> = t284;

    // 0x181625c95: or edx, r12d
    *(bytes<0>*)<sym> = t285;

    // 0x181625c98: add edx, eax
    *(bytes<0>*)<sym> = t286;

    // 0x181625c9a: cmp ebx, edi
    *(bytes<0>*)<sym> = t287;

    // 0x181625cb3: sub r8d, edx
    *(bytes<0>*)<sym> = t288;

    // 0x181625cc3: add r8d, 0x834
    *(bytes<0>*)<sym> = t289;

    // 0x181625d32: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x48;
    *(uint8_t*)0x7fff001fedf6 = 0x6d;
    *(uint8_t*)0x7fff001fedf5 = 0xc0;
    *(uint8_t*)0x7fff001fedf4 = 0xfd;
    *(uint8_t*)0x7fff001fedf3 = 0x79;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0x61;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x181625d43: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x47;
    *(uint8_t*)0x7fff001fee1e = 0xa6;
    *(uint8_t*)0x7fff001fee1d = 0x69;
    *(uint8_t*)0x7fff001fee1c = 0x14;
    *(uint8_t*)0x7fff001fee1b = 0x7a;
    *(uint8_t*)0x7fff001fee1a = 0xa4;
    *(uint8_t*)0x7fff001fee19 = 0xd7;
    *(uint64_t*)0x7fff001fee18 = v5680;

    // 0x181625e0b: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0xb0;
    *(uint8_t*)0x7fff001fee44 = 0x5f;
    *(uint8_t*)0x7fff001fee43 = 0xb6;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0x6;
    *(uint64_t*)0x7fff001fee40 = v5935;

    // 0x181625e0e: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5115;

    // 0x181625e12: mov qword ptr [rax + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t290;
    *(uint8_t*)0x7fff001fee7e = t291;
    *(uint8_t*)0x7fff001fee7d = t292;
    *(uint8_t*)0x7fff001fee7c = t293;
    *(uint8_t*)0x7fff001fee7b = t294;
    *(uint8_t*)0x7fff001fee7a = t295;
    *(uint8_t*)0x7fff001fee79 = t296;
    *(uint64_t*)0x7fff001fee78 = v5648;

    // 0x181625e16: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v5790;

    // 0x181625e1a: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5893;

    // 0x181625e39: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t304;
    *(uint8_t*)0x7fff001feee6 = t305;
    *(uint8_t*)0x7fff001feee5 = t306;
    *(uint8_t*)0x7fff001feee4 = t307;
    *(uint8_t*)0x7fff001feee3 = t308;
    *(uint8_t*)0x7fff001feee2 = t309;
    *(uint8_t*)0x7fff001feee1 = t310;
    *(uint64_t*)0x7fff001feee0 = v6023;

    // 0x181625e52: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
    *(uint64_t*)0x7fff001fef60 = v6063;

    // 0x181625e7a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6106;

    // 0x181625f03: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x25;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0xb2;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v6232;

    // 0x181625f79: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6353;

    // 0x1803cfd16: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x1803cfd1b;

    // 0x1803cfd23: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x1803cfd28;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t318;
    *(uint8_t*)0x7fff001feff6 = t319;
    *(uint8_t*)0x7fff001feff5 = t320;
    *(uint8_t*)0x7fff001feff4 = t321;
    *(uint8_t*)0x7fff001feff3 = t322;
    *(uint8_t*)0x7fff001feff2 = t323;
    *(uint8_t*)0x7fff001feff1 = t324;
    *(uint64_t*)0x7fff001feff0 = v6615;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v6573;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t325;
    *(uint8_t*)0x7fff001fefe6 = t326;
    *(uint8_t*)0x7fff001fefe5 = t327;
    *(uint8_t*)0x7fff001fefe4 = t328;
    *(uint8_t*)0x7fff001fefe3 = t329;
    *(uint8_t*)0x7fff001fefe2 = t330;
    *(uint8_t*)0x7fff001fefe1 = t331;
    *(uint64_t*)0x7fff001fefe0 = v6607;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t332;
```
